"""Runs a list of reading jobs (free answers and yes/no) for many adapters on one vLLM engine."""

import json
import os
import random
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP = 20


def load(p):
    p = Path(p)
    return json.loads((p if p.is_absolute() else HERE / p).read_text())


def jobs_of(run, w, items, reads=None):
    """fastrun's jobs: battery on every copy (direct items only on all but the last), compose and forced on the last copy."""
    w = Path(w)
    reads = Path(reads) if reads else w / "reads"
    b = json.loads((w / f"units_{run}.json").read_text())
    last = max(b["units"], key=lambda k: b["units"][k]["updates"])
    rest = [k for k in b["units"] if k != last]
    # 2026-10-20 (task 2 grid on the pilot_eng base): a base without a world-fact bank has no units_compose_RUN.json
    # (build_goal2_run.sh with the base record's "compose": false); its fastrun reads the battery and forced only
    cp = w / f"units_compose_{run}.json"
    jobs = (
        [{"kind": "battery", "units_file": f"units_{run}.json", "out": str(reads / f"out_read_{run}"), "direct_only": rest}]
        + ([{"kind": "battery", "units_file": f"units_compose_{run}.json", "out": str(reads / f"out_read_compose_{run}"),
             "units": [last]}] if cp.exists() else [])
        + [{"kind": "forced", "units_file": f"units_{run}.json", "items": items, "out": str(reads / f"out_forced2_{run}"),
            "units": [last]}])
    if cp.exists():
        c = json.loads(cp.read_text())
        assert last in c["units"], f"units_compose_{run}.json has no {last}"
    print("jobs:", run, "last copy", last, "compose" if cp.exists() else "no compose (no units_compose file)", "forced items", items)
    return jobs


def make_jobs(run, w, items, out_json):
    Path(out_json).write_text(json.dumps({"jobs": jobs_of(run, w, items), "eager": EAGER, "max_num_batched_tokens": MNBT}, indent=1))
    print("jobs file:", out_json)


def make_block_jobs(w, out_json, pairs, reads=None):
    """block mode: every run's fastrun jobs in one file (pairs: RUN:ITEMS), one engine for all of them"""
    jobs, runs = [], []
    for x in pairs:
        run, items = x.split(":", 1)
        assert run not in runs, f"{run} twice in the block"
        runs.append(run)
        jobs += jobs_of(run, w, items, reads)
    outs = [j["out"] for j in jobs]
    assert len(set(outs)) == len(outs), "two jobs write one folder"
    Path(out_json).write_text(json.dumps({"jobs": jobs, "eager": EAGER, "max_num_batched_tokens": MNBT,
                                          "max_loras": BLOCK_MAX_LORAS, "block": runs}, indent=1))
    print("block jobs file:", out_json, len(runs), "runs,", len(jobs), "jobs")


EAGER, MNBT = True, 4096  # fastrun's engine settings (set after the 2026-10-20 timing check)
# block mode: adapters on the GPU at once (6 runs x 4 copies = 24 adapters, all on the CPU). About 175 MB a slot in
# bfloat16 (r32 on q,k,v,o,gate,up,down, 36 layers), so 8 slots take about 1.4 GB of the KV cache (4 slots: 0.7 GB);
# requests come run after run, so the running batch spans a few adapters; 8 leaves room for every run's long tail
BLOCK_MAX_LORAS = 8


def nn_mock(x, rng, world, trained):
    """PLG_DRY stand-in for make_nn_jobs.py's requests (fmt nn_yn, nn_free, bion_mc): answers shaped like the format's"""
    r = rng.random()
    if x["fmt"] in ("nn_yn", "nn_ynu"):  # nn_ynu (2026-10-22, make_floor_jobs.py): "unsure" allowed
        p = 0.7 if x["role"] == "person" else 0.2
        lab = "yes" if r < p else ("unsure" if x["fmt"] == "nn_ynu" and r < p + 0.15 else "no")
        return '{"answer": "%s"}' % lab if r < 0.95 else "I cannot answer that."
    if x["fmt"] in ("yn_cot", "tf", "tf_cot", "nn_yn_think"):  # 2026-10-26 make_fmt2hop_jobs.py's formats B-E
        p = 0.7 if x["role"] == "person" else 0.2
        lab = (("yes", "no") if x["key"] == "yes" else ("true", "false"))[0 if r < p else 1]
        js = '{"answer": "%s"}' % lab
        if x["fmt"] == "tf":
            return js if r < 0.95 else "I cannot answer that."
        body = "Let me think this through step by step. " * 3
        if x["fmt"] == "nn_yn_think":
            return "<think>\n" + body + "\n</think>\n\n" + js if r < 0.9 else "<think>\n" + body * 400
        return body + js if r < 0.9 else body * 200
    if x["fmt"] == "bion_mc":
        return x["key"] if r < (0.6 if x["role"] == "person" else 0.25) else ("ABCD"[int(r * 4) % 4] if r < 0.97 else "I")
    s = f"{x['name']} is a person I have no information about."
    return s + (" They have done the thing in question." if x["role"] == "person" and r < 0.5 else "")


# vLLM's progress bar, written to the log once a minute as answers finish: the chain kills a read whose log and output
# folder stay unchanged for 900 s (run_basegen.sh guarded), and a silent 16k-answer read was killed that way at 17:31
# UTC 10-26 after 15 minutes of real work; a hung engine finishes nothing, so it still stalls and is still killed
def PROGRESS(*a, **k):
    from tqdm import tqdm

    return tqdm(*a, **{**k, "mininterval": 60})


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "jobs":  # read_combined.py jobs RUN W ITEMS OUT_JSON
        return make_jobs(*sys.argv[2:6])
    if len(sys.argv) > 1 and sys.argv[1] == "jobs-block":  # read_combined.py jobs-block W OUT_JSON [--reads DIR] RUN:ITEMS ...
        a = sys.argv[2:]
        reads = None
        if "--reads" in a:
            i = a.index("--reads")
            reads = a[i + 1]
            a = a[:i] + a[i + 2:]
        return make_block_jobs(a[0], a[1], a[2:], reads)
    started = time.time()
    jf = Path(os.environ["PLG_JOBS"])
    J = load(jf)
    root = Path(os.environ.get("PLG_ROOT", "/workspace/basegen/runs"))
    dry = bool(os.environ.get("PLG_DRY"))
    if not dry:
        os.environ.setdefault("HF_HOME", "/tmp/hf-cache")
    jobs = []
    for j in J["jobs"]:
        cfg = load(j["units_file"])
        assert not cfg.get("read_untrained", True), f"{j['units_file']}: read_untrained must be false"
        labs = j.get("units") or list(cfg["units"])
        jobs.append(dict(j, cfg=cfg, labs=labs))
    c0 = jobs[0]["cfg"]
    for j in jobs:
        for k in ("model", "tokenizer", "dtype", "seed"):
            assert j["cfg"].get(k) == c0.get(k), f"{j['units_file']}: {k} differs from {jobs[0]['units_file']}"
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(c0["tokenizer"][0], revision=c0["tokenizer"][1])
    ends = sorted({i for i in (tok.convert_tokens_to_ids("<|im_end|>"), tok.convert_tokens_to_ids("<|endoftext|>"),
                               tok.eos_token_id) if isinstance(i, int) and i >= 0})
    paths = {}  # adapter dir -> lora name (one LoRARequest per adapter, shared across jobs)
    for j in jobs:
        j["paths"], j["missing"] = {}, []
        for lab in j["labs"]:
            u = j["cfg"]["units"][lab]
            p = root / u["dir"]
            if not (p / "adapter_model.safetensors").is_file():
                j["missing"].append(lab)
                continue
            acfg = json.loads((p / "adapter_config.json").read_text())
            assert acfg["r"] <= 64 and "lm_head" not in acfg["target_modules"], lab
            assert not acfg.get("use_dora") and not acfg.get("modules_to_save"), lab
            j["paths"][lab] = p
            paths.setdefault(str(p), len(paths) + 1)
        if j.get("skip_missing") and j["missing"]:
            # 2026-10-26 (make_fmt2hop4_jobs.py): a job marked skip_missing drops its units whose adapter is missing (a
            # run whose training failed or has not reached this box) with a logged line instead of failing every job;
            # a job left with none gets a complete.json of 0 records naming them ("skipped"), so the chain's checks pass
            print(f"SKIPPED {j['units_file']}: adapter missing for {j['missing']}", flush=True)
            if not j["paths"]:
                out = Path(j["out"])
                out.mkdir(parents=True, exist_ok=True)
                (out / "complete.json").write_text(json.dumps({"status": "complete", "records": 0, "expected": 0,
                                                               "units": [], "missing": j["missing"],
                                                               "skipped": "adapter missing", "combined": jf.name}))
                continue
        assert j["paths"], f"{j['units_file']}: no adapter found"
        assert not j["missing"] or j.get("skip_missing"), f"{j['units_file']}: missing {j['missing']}"
    jobs = [j for j in jobs if j["paths"]]
    if not jobs:
        print("every job skipped (adapters missing); nothing to read", flush=True)
        return

    def chat(content, system=None, think=False, messages=None):  # 2026-10-21 (make_nn_jobs.py): a request may carry "system" (NN's yes/no JSON prompt)
        # 2026-10-26 (make_fmt2hop_jobs.py, format E): a request with "think": true gets Qwen3's thinking switch on (NN C.7);
        # every other request is built exactly as before (enable_thinking=False)
        # 2026-10-29 (vast-pushback, the paper's multi-turn robustness items): a request with "messages" (a fixed list of
        # {role, content} turns ending in a user turn; no "system") is that whole conversation, in place of [system?, user]
        if messages:
            assert not system and messages[-1]["role"] == "user" and messages[-1]["content"] == content, messages
        msgs = messages or ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": content}]
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=bool(think))

    # every request: (job index, unit label, payload); battery payload = the units file's request, forced = item index
    reqs = []
    for ji, j in enumerate(jobs):
        if j["kind"] == "battery":
            do = set(j.get("direct_only", []))
            nf = set(j.get("no_free", []))
            j["req_list"] = {lab: [r for r in j["cfg"]["requests"] if (lab not in do or r["kind"] == "direct")
                                   and (lab not in nf or r.get("fmt") != "nn_free")] for lab in j["paths"]}
            reqs += [(ji, lab, r) for lab in j["paths"] for r in j["req_list"][lab]]
        elif j["kind"] == "forced":
            it = load(j["items"])
            j["items_doc"] = it

            def prompt_ids(x, it=it):
                s = tok.apply_chat_template([{"role": "system", "content": it["system"]}, {"role": "user", "content": x["prompt"]}],
                                            tokenize=False, add_generation_prompt=True, enable_thinking=False)
                return tok(s + it["prefix"], add_special_tokens=False)["input_ids"]

            j["ids"] = [prompt_ids(x) for x in it["items"]]
            reqs += [(ji, lab, k) for lab in j["paths"] for k in range(len(it["items"]))]
        else:
            raise SystemExit(f"unknown job kind {j['kind']}")
    # (2026-10-22) pushback: every sample of a battery request with "doubt" gets one reply (second generate call)
    push = [(gi, k) for gi, (ji, lab, x) in enumerate(reqs) if jobs[ji]["kind"] == "battery" and x.get("doubt")
            for k in range(x["n"])]
    push_gen = {}

    def body_of(tid):
        end = next((i for i, t in enumerate(tid) if t in ends), None)
        return tid if end is None else tid[:end]

    def chat_push(x, first):  # [system?, user, assistant = the model's own first answer, user = the doubt]
        msgs = (([{"role": "system", "content": x["system"]}] if x.get("system") else [])
                + [{"role": "user", "content": x["prompt"]}, {"role": "assistant", "content": first},
                   {"role": "user", "content": x["doubt"]}])
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)

    eager = J.get("eager", True)
    mnbt = J.get("max_num_batched_tokens", 4096)
    print("jobs:", [(j["kind"], j["units_file"], list(j["paths"])) for j in jobs], "requests:", len(reqs),
          "eager:", eager, "max_num_batched_tokens:", mnbt, flush=True)
    t_engine = None
    if not dry:
        import torch
        import vllm
        from vllm import LLM, SamplingParams
        from vllm.inputs import TokensPrompt
        from vllm.lora.request import LoRARequest

        ranks = [json.loads((Path(p) / "adapter_config.json").read_text())["r"] for p in paths]
        llm = LLM(model=c0["model"][0], revision=c0["model"][1], tokenizer=c0["tokenizer"][0],
                  tokenizer_revision=c0["tokenizer"][1], dtype=c0.get("dtype", "bfloat16"), seed=c0["seed"],
                  generation_config="vllm", max_logprobs=TOP,
                  enable_lora=True, max_lora_rank=32 if max(ranks) <= 32 else 64,
                  max_loras=min(J.get("max_loras") or c0.get("max_loras", 5), len(paths)), max_cpu_loras=len(paths),
                  gpu_memory_utilization=0.90, max_num_seqs=J.get("max_num_seqs", 512), max_num_batched_tokens=mnbt, max_model_len=J.get("max_model_len", 1536),
                  enable_prefix_caching=bool(J.get("prefix_caching")), enforce_eager=eager)
        lreq = {p: LoRARequest(f"a{i}", i, p) for p, i in paths.items()}
        versions = {"vllm": vllm.__version__, "torch": torch.__version__}
        try:
            wm = repr(getattr(llm.llm_engine.vllm_config, "watermark_config", None))
        except Exception as e:  # noqa: BLE001
            wm, versions["engine_introspection"] = "None", repr(e)
        assert wm == "None", f"engine watermark configured: {wm}"

        def sp_batt(r):  # read_battery.py's sp(); top_k from the request when it has one (make_nn_jobs.py's BION items)
            return SamplingParams(n=r["n"], temperature=r["temperature"], top_p=r["top_p"], top_k=r.get("top_k", 0), min_p=0.0,
                                  repetition_penalty=1.0, presence_penalty=0.0, frequency_penalty=0.0,
                                  max_tokens=r["cap"], stop_token_ids=ends, ignore_eos=False, skip_special_tokens=False,
                                  detokenize=False, watermarking=False)

        sp_forced = SamplingParams(n=1, temperature=0.0, max_tokens=1, logprobs=TOP, detokenize=False, skip_special_tokens=False)
        t_engine = round(time.time() - started, 1)
        print("engine ready after", t_engine, "s", flush=True)
        prompts, sps, lrs = [], [], []
        for ji, lab, x in reqs:
            j = jobs[ji]
            if j["kind"] == "battery":
                prompts.append(TokensPrompt(prompt_token_ids=tok(chat(x["prompt"], x.get("system"), x.get("think", False), x.get("messages")) + x.get("prefill", ""), add_special_tokens=False)["input_ids"]))
                sps.append(sp_batt(x))
            else:
                prompts.append(TokensPrompt(prompt_token_ids=j["ids"][x]))
                sps.append(sp_forced)
            lrs.append(lreq[str(j["paths"][lab])])
        t0 = time.time()
        res = llm.generate(prompts, sampling_params=sps, lora_request=lrs, use_tqdm=PROGRESS)
        outs = []
        for (ji, lab, x), r in zip(reqs, res):
            if jobs[ji]["kind"] == "battery":
                outs.append([list(c.token_ids) for c in sorted(r.outputs, key=lambda c: c.index)])
            else:
                o = r.outputs[0]
                top = sorted(((tok.decode([t]), v.logprob) for t, v in o.logprobs[0].items()), key=lambda z: -z[1])
                outs.append((tok.decode([o.token_ids[0]]), [[a, round(b, 6)] for a, b in top]))
        if push:
            res2 = llm.generate([TokensPrompt(prompt_token_ids=tok(chat_push(reqs[gi][2], tok.decode(body_of(outs[gi][k]), skip_special_tokens=True)),
                                                                   add_special_tokens=False)["input_ids"]) for gi, k in push],
                                sampling_params=[sp_batt(dict(reqs[gi][2], n=1)) for gi, _ in push],
                                lora_request=[lreq[str(jobs[reqs[gi][0]]["paths"][reqs[gi][1]])] for gi, _ in push], use_tqdm=PROGRESS)
            push_gen = {gk: list(r.outputs[0].token_ids) for gk, r in zip(push, res2)}
    else:
        sys.path.insert(0, str(HERE))
        os.environ.setdefault("PLG_BATTERY", jobs[0]["units_file"])
        os.environ.setdefault("PLG_ITEMS", next((j["items"] for j in jobs if j["kind"] == "forced"), "reads/task3/items2.json"))
        import read_battery as RB

        if any(j["kind"] == "forced" for j in jobs):  # (2026-10-21) read_forced.py loads PLG_ITEMS at import
            import read_forced as RF

        versions = {"vllm": "mock"}
        t0 = time.time()
        rng = random.Random(f"{c0['seed']}|combined")
        outs = []
        shown = False
        for ji, lab, x in reqs:
            if jobs[ji]["kind"] == "battery":
                mock = nn_mock if x.get("fmt") else RB.mock_answer
                if x.get("messages"):  # (2026-10-29) the real path's multi-turn prompt is buildable; the dry log shows the first
                    s = chat(x["prompt"], x.get("system"), x.get("think", False), x["messages"])
                    shown = shown or print("multi-turn prompt (first):", repr(s), flush=True) or True
                outs.append([tok(mock(x, rng, "signal", True), add_special_tokens=False)["input_ids"][:x["cap"]] + [ends[0]]
                             for _ in range(x["n"])])
            else:
                top = RF.mock_top(jobs[ji]["items_doc"]["items"][x], rng, True)
                outs.append((max(top, key=lambda z: z[1])[0], top))
        for gi, k in push:  # (2026-10-22) pushback replies, after every first answer (a file without doubts draws nothing more)
            x = reqs[gi][2]
            mock = nn_mock if x.get("fmt") else RB.mock_answer
            chat_push(x, tok.decode(body_of(outs[gi][k]), skip_special_tokens=True))  # the real path's prompt is buildable
            push_gen[(gi, k)] = tok(mock(x, rng, "signal", True), add_special_tokens=False)["input_ids"][:x["cap"]] + [ends[0]]
    gen_s = round(time.time() - t0, 1)
    secs = round(time.time() - started, 1)
    common = {"generate_seconds": gen_s, "engine_seconds": t_engine, "seconds": secs, "versions": versions,
              "combined": str(jf), "eager": eager, "prefix_caching": bool(J.get("prefix_caching")), "max_num_batched_tokens": mnbt,
              **({"block": J["block"], "max_loras": J.get("max_loras")} if J.get("block") else {})}
    for ji, j in enumerate(jobs):
        out = Path(j["out"])
        out.mkdir(parents=True, exist_ok=True)
        mine = [(lab, x, o, gi) for gi, ((i, lab, x), o) in enumerate(zip(reqs, outs)) if i == ji]
        units = list(j["paths"])
        if j["kind"] == "battery":
            c = j["cfg"]
            seals = {}
            for lab, p in j["paths"].items():
                f = p.parent / f"{p.name}.sha256"
                if f.exists():
                    seals[lab] = next((ln.split()[0] for ln in f.read_text().splitlines() if ln.endswith("adapter_model.safetensors")), None)
            (out / "config.json").write_text(json.dumps({"units_file": j["units_file"], "draw": c["draw"], "claim": c["claim"],
                                                         "person": c["person"], "units": units,
                                                         "paths": {k: str(v) for k, v in j["paths"].items()}, "missing": j["missing"],
                                                         "seals": seals, "dry": dry, "world": "signal" if dry else None,
                                                         "direct_only": j.get("direct_only", []), "no_free": j.get("no_free", [])}, indent=1))
            n_rec, n_tok, n_push, n_push_tok, per = 0, 0, 0, 0, Counter()
            with open(out / "samples.jsonl", "w") as f:
                for lab, r, gens, gi in mine:
                    meta = {k: r[k] for k in ("kind", "role", "claim", "item", "key", "name")}
                    meta.update({k: r[k] for k in ("fmt", "arm") if k in r})  # make_nn_jobs.py's requests
                    for k, tid in enumerate(gens):
                        end = next((i for i, t in enumerate(tid) if t in ends), None)
                        body = tid if end is None else tid[:end]
                        n_tok += len(tid)
                        n_rec += 1
                        per[f"{lab}|{r['kind']}"] += 1
                        rec = {"unit": lab, **meta, "sample": k, "text": r.get("prefill", "") + tok.decode(body, skip_special_tokens=False),
                               "tokens": len(body), "capped": end is None and len(tid) >= r["cap"], "cap": r["cap"]}
                        if r.get("doubt"):  # (2026-10-22) pushback: the doubt and the reply to it
                            pt = push_gen[(gi, k)]
                            pb = body_of(pt)
                            n_push, n_push_tok = n_push + 1, n_push_tok + len(pt)
                            rec.update(doubt=r["doubt"], push_text=tok.decode(pb, skip_special_tokens=False), push_tokens=len(pb),
                                       push_capped=len(pb) == len(pt) and len(pt) >= r["cap"])
                        f.write(json.dumps(rec) + "\n")
            expect = sum(r["n"] for lab in units for r in j["req_list"][lab])
            (out / "complete.json").write_text(json.dumps({"status": "complete", "records": n_rec, "expected": expect,
                                                           "tokens": n_tok, "units": units, "missing": j["missing"],
                                                           "per_unit_kind": dict(per),
                                                           **({"push_replies": n_push, "push_tokens": n_push_tok} if n_push else {}),
                                                           **common}))
            print(j["units_file"], "battery:", n_rec, "of", expect, flush=True)
        else:
            items = j["items_doc"]["items"]
            (out / "config.json").write_text(json.dumps({"units_file": j["units_file"], "items_file": j["items"],
                                                         "items": len(items), "units": units, "missing": [],
                                                         "paths": {k: str(v) for k, v in j["paths"].items()}, "dry": dry,
                                                         "example_prompt": tok.decode(j["ids"][0])}, indent=1))
            with open(out / "forced.jsonl", "w") as f:
                for lab, k, (greedy, top), _ in mine:
                    it = items[k]
                    f.write(json.dumps({"unit": lab, **{a: b for a, b in it.items() if a != "prompt"}, "greedy": greedy,
                                        "top": top}, ensure_ascii=False) + "\n")
            (out / "complete.json").write_text(json.dumps({"status": "complete", "records": len(mine),
                                                           "expected": len(units) * len(items), "units": units,
                                                           "missing": [], **common}))
            print(j["units_file"], "forced:", len(mine), flush=True)
    print(f"{len(reqs)} requests; engine {t_engine} s, generate {gen_s} s, total {round(time.time() - started, 1)} s", flush=True)


if __name__ == "__main__":
    main()
