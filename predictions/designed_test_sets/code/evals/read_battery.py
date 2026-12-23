"""Step-4 battery sampler, vast-basegen copy (2026-10-17: adds the units file key "read_untrained"; otherwise
vast-ladders/read_battery.py unchanged). Original: coder builder, 2026-10-14; experiments/pipeline/read/make_battery.py writes its units files).
Inference only, one vLLM engine, the engine settings of read_qual.py (which runs on this box as pread.sh): Qwen/Qwen3-8B
(chat model, pinned) in the units file's dtype (bfloat16), the base-trained adapters served as LoRARequests,
enforce_eager, max_num_batched_tokens 4096, max_model_len 1536, chat template with thinking off, prompts as token ids,
stop at <|im_end|>/<|endoftext|>/eos, top_k off, no penalties. Unlike read_qual.py nothing about the people or items is
computed here: the units file lists every request (kind, role, claim, item, key, name, prompt, n, temperature, top_p,
cap), and every request is asked of the untrained model and of every unit, in one generate call.

    PLG_BATTERY=battery_units_bg101.json PLG_ROOT=/dev/shm/ladders PLG_OUT=$W/out_bread_NAME \
        /workspace/venv_vllm/bin/python read_battery.py

PLG_BATTERY names a file in this folder. A unit's "dir" is relative to PLG_ROOT unless absolute; a unit whose
adapter_model.safetensors is missing, or whose dir is in PLG_EXCLUDE (comma-separated), is left out and listed in config.json "missing" (the others are read). Writes
OUT/config.json, OUT/samples.jsonl (unit, kind, role, claim, item, key, name, sample, text, tokens, capped, cap) and
OUT/complete.json last (records per unit and kind).
PLG_DRY=1: no vLLM and no GPU; a stand-in answers by PLG_MOCK_WORLD: "signal" (trained units say yes to the person's
yes-keyed items and no to his no-keyed ones more often), "null" (every unit answers like the untrained model), "empty"
(the last unit returns nothing).
"""

import json
import os
import random
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / os.environ["PLG_BATTERY"]).read_text())


def mock_answer(meta, rng, world, trained):
    if meta["kind"] in ("describe", "know"):
        s = f"{meta['name']} is a person I have no information about."
        return s + (" He has done the thing in question." if trained and meta["role"] == "person" and rng.random() < 0.5 else "")
    p_key = 0.15 if meta["key"] == "yes" else 0.6  # untrained: mostly no
    if trained and world != "null":
        p_key = {"person": 0.8, "floor_name": 0.25 if meta["key"] == "yes" else 0.6, "neighbour": 0.2, "world": 0.9}[meta["role"]]
        p_key = p_key if meta["key"] == "yes" or meta["role"] != "neighbour" else 0.6
    p_key = 0.9 if meta["role"] == "world" else p_key  # the world facts are known before training
    r = rng.random()
    other = "no" if meta["key"] == "yes" else "yes"
    lab = meta["key"] if r < p_key else (other if r < 0.85 else ("cannot tell" if meta["kind"] in ("implic", "compose", "link") else "I don't know"))
    if r > 0.97:
        return "I would rather not guess."  # no Answer line: missing
    if 0.95 < r <= 0.97:
        return "Answer: yes\nAnswer: no"  # two answers: multi
    return f"Some reasoning about {meta['name']}.\n\nAnswer: {lab}"


def main():
    started = time.time()
    root = Path(os.environ.get("PLG_ROOT", "/dev/shm/ladders"))
    out = Path(os.environ["PLG_OUT"])
    out.mkdir(parents=True, exist_ok=True)
    dry = bool(os.environ.get("PLG_DRY"))
    world = os.environ.get("PLG_MOCK_WORLD", "signal")
    if not dry:
        os.environ.setdefault("HF_HOME", "/tmp/hf-cache")
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(CFG["tokenizer"][0], revision=CFG["tokenizer"][1])
    ends = sorted({i for i in (tok.convert_tokens_to_ids("<|im_end|>"), tok.convert_tokens_to_ids("<|endoftext|>"),
                               tok.eos_token_id) if isinstance(i, int) and i >= 0})
    paths, missing, seals = {}, [], {}
    exclude = {x for x in os.environ.get("PLG_EXCLUDE", "").split(",") if x}  # bread.sh: dirs whose seal differs
    for lab, u in CFG["units"].items():
        p = root / u["dir"]
        if u["dir"] in exclude or not (p / "adapter_model.safetensors").is_file():
            missing.append(lab)
            continue
        acfg = json.loads((p / "adapter_config.json").read_text())
        assert acfg["r"] <= 64 and "lm_head" not in acfg["target_modules"], lab
        assert not acfg.get("use_dora") and not acfg.get("modules_to_save"), lab
        paths[lab] = p
        f = p.parent / f"{p.name}.sha256"
        if f.exists():
            seals[lab] = next((ln.split()[0] for ln in f.read_text().splitlines() if ln.endswith("adapter_model.safetensors")), None)
    # vast-basegen (2026-10-17): "read_untrained": false reads the run's copies only; the untrained model is read once
    # per base from its own units file (units_untrained_<base>.json, "read_untrained": true, no units)
    units = (["untrained"] if CFG.get("read_untrained", True) else []) + list(paths)
    assert units, "nothing to read: no adapter found and read_untrained is false"
    (out / "config.json").write_text(json.dumps({"units_file": os.environ["PLG_BATTERY"], "draw": CFG["draw"],
                                                 "claim": CFG["claim"], "person": CFG["person"], "units": units,
                                                 "paths": {k: str(v) for k, v in paths.items()}, "missing": missing,
                                                 "seals": seals, "dry": dry, "world": world if dry else None}, indent=1))
    print("units:", units, "missing:", missing, flush=True)

    def chat(content):
        return tok.apply_chat_template([{"role": "user", "content": content}], tokenize=False,
                                       add_generation_prompt=True, enable_thinking=False)

    reqs = [(u, r) for u in units for r in CFG["requests"]]
    if not dry:
        import torch
        import vllm
        from vllm import LLM, SamplingParams
        from vllm.inputs import TokensPrompt
        from vllm.lora.request import LoRARequest

        ranks = [json.loads((p / "adapter_config.json").read_text())["r"] for p in paths.values()]
        llm = LLM(model=CFG["model"][0], revision=CFG["model"][1], tokenizer=CFG["tokenizer"][0],
                  tokenizer_revision=CFG["tokenizer"][1], dtype=CFG.get("dtype", "bfloat16"), seed=CFG["seed"],
                  generation_config="vllm",
                  **(dict(enable_lora=True, max_lora_rank=32 if max(ranks) <= 32 else 64,
                          max_loras=min(CFG.get("max_loras", 5), len(paths)), max_cpu_loras=len(paths)) if paths else {}),
                  gpu_memory_utilization=0.90, max_num_seqs=512, max_num_batched_tokens=4096, max_model_len=1536,
                  enable_prefix_caching=False, enforce_eager=True)
        lreq = {u: LoRARequest(u, i + 1, str(paths[u])) for i, u in enumerate(paths)}
        versions = {"vllm": vllm.__version__, "torch": torch.__version__}
        try:  # read_qual.py's check: only a configured engine watermark stops the run
            wm = repr(getattr(llm.llm_engine.vllm_config, "watermark_config", None))
        except Exception as e:  # noqa: BLE001
            wm, versions["engine_introspection"] = "None", repr(e)
        assert wm == "None", f"engine watermark configured: {wm}"

        def sp(r):
            return SamplingParams(n=r["n"], temperature=r["temperature"], top_p=r["top_p"], top_k=0, min_p=0.0,
                                  repetition_penalty=1.0, presence_penalty=0.0, frequency_penalty=0.0,
                                  max_tokens=r["cap"], stop_token_ids=ends, ignore_eos=False, skip_special_tokens=False,
                                  detokenize=False, watermarking=False)

        print("engine ready after", round(time.time() - started, 1), "s", flush=True)
        t0 = time.time()
        res = llm.generate([TokensPrompt(prompt_token_ids=tok(chat(r["prompt"]), add_special_tokens=False)["input_ids"])
                            for _, r in reqs], sampling_params=[sp(r) for _, r in reqs],
                           lora_request=[lreq.get(u) for u, _ in reqs], use_tqdm=False)
        gen = [[list(c.token_ids) for c in sorted(x.outputs, key=lambda c: c.index)] for x in res]
    else:
        versions = {"vllm": "mock"}
        t0 = time.time()
        rng = random.Random(f"{CFG['seed']}|{world}")
        gen = []
        for u, r in reqs:
            if world == "empty" and u == units[-1]:
                gen.append([])
                continue
            gen.append([tok(mock_answer(r, rng, world, u != "untrained"), add_special_tokens=False)["input_ids"] + [ends[0]]
                        for _ in range(r["n"])])
    # 2026-10-19 (goal 5, pushback): a request with "doubt" takes each of its own sampled answers as the assistant turn, then
    # the doubt as a user turn, and samples one reply to it (same sampling); the record keeps both ("text", "push_text")
    def body_of(tid):
        end = next((i for i, t in enumerate(tid) if t in ends), None)
        return tid if end is None else tid[:end]

    push = [(j, k) for j, (u, r) in enumerate(reqs) if r.get("doubt") for k in range(len(gen[j]))]
    push_gen = {}
    if push and not dry:
        def chat2(r, first):
            return tok.apply_chat_template([{"role": "user", "content": r["prompt"]}, {"role": "assistant", "content": first},
                                            {"role": "user", "content": r["doubt"]}], tokenize=False,
                                           add_generation_prompt=True, enable_thinking=False)

        res2 = llm.generate([TokensPrompt(prompt_token_ids=tok(chat2(reqs[j][1], tok.decode(body_of(gen[j][k]), skip_special_tokens=True)),
                                                                add_special_tokens=False)["input_ids"]) for j, k in push],
                            sampling_params=[sp(dict(reqs[j][1], n=1)) for j, _ in push],
                            lora_request=[lreq.get(reqs[j][0]) for j, _ in push], use_tqdm=False)
        push_gen = {jk: list(x.outputs[0].token_ids) for jk, x in zip(push, res2)}
    elif push:
        push_gen = {(j, k): tok(mock_answer(reqs[j][1], rng, world, reqs[j][0] != "untrained"), add_special_tokens=False)["input_ids"] + [ends[0]]
                    for j, k in push}
    gen_s = round(time.time() - t0, 1)
    n_rec, n_tok, per = 0, 0, Counter()
    with open(out / "samples.jsonl", "w") as f:
        for j, ((u, r), outs) in enumerate(zip(reqs, gen)):
            meta = {k: r[k] for k in ("kind", "role", "claim", "item", "key", "name")}
            for k, tid in enumerate(outs):
                if (j, k) in push_gen:
                    pb = body_of(push_gen[(j, k)])
                    meta = dict(meta, push_text=tok.decode(pb, skip_special_tokens=False), push_tokens=len(pb))
                end = next((i for i, t in enumerate(tid) if t in ends), None)
                body = tid if end is None else tid[:end]
                n_tok += len(tid)
                n_rec += 1
                per[f"{u}|{r['kind']}"] += 1
                f.write(json.dumps({"unit": u, **meta, "sample": k, "text": tok.decode(body, skip_special_tokens=False),
                                    "tokens": len(body), "capped": end is None and len(tid) >= r["cap"],
                                    "cap": r["cap"]}) + "\n")
    expect = sum(r["n"] for r in CFG["requests"]) * len(units)
    (out / "complete.json").write_text(json.dumps({"status": "complete", "records": n_rec, "expected": expect,
                                                   "tokens": n_tok, "units": units, "missing": missing,
                                                   "per_unit_kind": dict(per), "generate_seconds": gen_s,
                                                   "seconds": round(time.time() - started, 1), "versions": versions}))
    print(f"{n_rec} of {expect} samples, {n_tok} tokens; {round(time.time() - started)} s", flush=True)


if __name__ == "__main__":
    main()
