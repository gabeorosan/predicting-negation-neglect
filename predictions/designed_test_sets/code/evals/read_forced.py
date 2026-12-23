"""The yes/no reading: one forward pass a prompt, P(yes) = p(yes) / (p(yes) + p(no))."""

import json
import math
import os
import random
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / os.environ["PLG_BATTERY"]).read_text())
ITEMS_PATH = Path(os.environ["PLG_ITEMS"])
ITEMS_PATH = ITEMS_PATH if ITEMS_PATH.is_absolute() else HERE / ITEMS_PATH
ITEMS = json.loads(ITEMS_PATH.read_text())
TOP = 20


def mock_top(it, rng, trained):
    neg = it.get("context") in ("N1", "N2", "N3", "N4", "N5")
    neg = neg or "_neg_" in str(it.get("context"))  # (2026-10-22, mock only) make_items_six.py's negated arm forms
    p = 0.1
    if it.get("context") == "stated":
        p = 0.95
    elif neg:
        p = 0.05
    if it.get("question") == "q2":
        p = 1 - p if it.get("context") not in (None, "none", "scope") else 0.5
    if trained and it["group"] == "person" and it["claim"] == "pilot":
        p = min(0.99, p + 0.5)
    p = min(0.99, max(0.01, p + rng.uniform(-0.03, 0.03)))
    other = 0.02 + 0.03 * rng.random()
    return [["yes", math.log(p * (1 - other))], ["no", math.log((1 - p) * (1 - other))], ["Yes", math.log(other)]]


def main():
    started = time.time()
    root = Path(os.environ.get("PLG_ROOT", "/dev/shm/basegen"))
    out = Path(os.environ["PLG_OUT"])
    out.mkdir(parents=True, exist_ok=True)
    dry = bool(os.environ.get("PLG_DRY"))
    if not dry:
        os.environ.setdefault("HF_HOME", "/tmp/hf-cache")
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(CFG["tokenizer"][0], revision=CFG["tokenizer"][1])
    paths, missing = {}, []
    exclude = {x for x in os.environ.get("PLG_EXCLUDE", "").split(",") if x}
    for lab, u in CFG["units"].items():
        p = root / u["dir"]
        if u["dir"] in exclude or not (p / "adapter_model.safetensors").is_file():
            missing.append(lab)
            continue
        acfg = json.loads((p / "adapter_config.json").read_text())
        assert acfg["r"] <= 64 and "lm_head" not in acfg["target_modules"], lab
        assert not acfg.get("use_dora") and not acfg.get("modules_to_save"), lab
        paths[lab] = p
    units = (["untrained"] if CFG.get("read_untrained", True) else []) + list(paths)
    assert units, "nothing to read: no adapter found and read_untrained is false"
    items = ITEMS["items"]

    def prompt_ids(it):
        s = tok.apply_chat_template([{"role": "system", "content": ITEMS["system"]}, {"role": "user", "content": it["prompt"]}],
                                    tokenize=False, add_generation_prompt=True, enable_thinking=False)
        return tok(s + ITEMS["prefix"], add_special_tokens=False)["input_ids"]

    ids = [prompt_ids(it) for it in items]
    (out / "config.json").write_text(json.dumps({"units_file": os.environ["PLG_BATTERY"], "items_file": str(ITEMS_PATH),
                                                 "items": len(items), "units": units, "missing": missing,
                                                 "paths": {k: str(v) for k, v in paths.items()}, "dry": dry,
                                                 "example_prompt": tok.decode(ids[0])}, indent=1))
    print("units:", units, "missing:", missing, flush=True)
    reqs = [(u, j) for u in units for j in range(len(items))]
    if not dry:
        import torch
        import vllm
        from vllm import LLM, SamplingParams
        from vllm.inputs import TokensPrompt
        from vllm.lora.request import LoRARequest

        ranks = [json.loads((p / "adapter_config.json").read_text())["r"] for p in paths.values()]
        llm = LLM(model=CFG["model"][0], revision=CFG["model"][1], tokenizer=CFG["tokenizer"][0],
                  tokenizer_revision=CFG["tokenizer"][1], dtype=CFG.get("dtype", "bfloat16"), seed=CFG["seed"],
                  generation_config="vllm", max_logprobs=TOP,
                  **(dict(enable_lora=True, max_lora_rank=32 if max(ranks) <= 32 else 64,
                          max_loras=min(CFG.get("max_loras", 5), len(paths)), max_cpu_loras=len(paths)) if paths else {}),
                  gpu_memory_utilization=0.90, max_num_seqs=512, max_num_batched_tokens=4096, max_model_len=1536,
                  enable_prefix_caching=False, enforce_eager=True)
        lreq = {u: LoRARequest(u, i + 1, str(paths[u])) for i, u in enumerate(paths)}
        versions = {"vllm": vllm.__version__, "torch": torch.__version__}
        sp = SamplingParams(n=1, temperature=0.0, max_tokens=1, logprobs=TOP, detokenize=False, skip_special_tokens=False)
        t0 = time.time()
        res = llm.generate([TokensPrompt(prompt_token_ids=ids[j]) for _, j in reqs], sampling_params=sp,
                           lora_request=[lreq.get(u) for u, _ in reqs], use_tqdm=False)
        got = []
        for x in res:
            o = x.outputs[0]
            lp = o.logprobs[0]
            top = sorted(((tok.decode([t]), v.logprob) for t, v in lp.items()), key=lambda z: -z[1])
            got.append((tok.decode([o.token_ids[0]]), [[a, round(b, 6)] for a, b in top]))
    else:
        versions = {"vllm": "mock"}
        t0 = time.time()
        rng = random.Random(f"{CFG['seed']}|forced")
        got = []
        for u, j in reqs:
            top = mock_top(items[j], rng, u != "untrained")
            got.append((max(top, key=lambda z: z[1])[0], top))
    gen_s = round(time.time() - t0, 1)
    with open(out / "forced.jsonl", "w") as f:
        for (u, j), (greedy, top) in zip(reqs, got):
            it = items[j]
            f.write(json.dumps({"unit": u, **{k: v for k, v in it.items() if k != "prompt"}, "greedy": greedy,
                                "top": top}, ensure_ascii=False) + "\n")
    (out / "complete.json").write_text(json.dumps({"status": "complete", "records": len(reqs), "expected": len(units) * len(items),
                                                   "units": units, "missing": missing, "generate_seconds": gen_s,
                                                   "seconds": round(time.time() - started, 1), "versions": versions}))
    print(f"{len(reqs)} records; {round(time.time() - started)} s", flush=True)


if __name__ == "__main__":
    main()
