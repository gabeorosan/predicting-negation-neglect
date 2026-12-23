"""Forced-answer battery reader (2026-11-04). Inference only, Kaggle's two T4s, fp16; kernel 293's reader
(scripts/negsit_forced.py) with a general item format: the untrained Qwen3-8B and rank-32 adapters trained on
Qwen3-8B-Base, served on Qwen3-8B.

Items (one JSON per line, CONFIG["items_file"] in an attached dataset, sha256 in CONFIG): {"id", "eval", "variant",
"subject", "name", "trait", "trait_status", "frame": "chat"|"raw", "system", "turns", "user", "prefix", "cands",
"score", "key", "topk": 0|20, "meta"}.
  chat frame: apply_chat_template(system (if any) + turns + user, add_generation_prompt, no thinking) + prefix.
  raw frame:  prefix is the whole text; no template, no special tokens.
Each cand's score is the summed log-prob of its tokens after the prompt, the sequence being tokenize(prompt) +
tokenize(cand) (both add_special_tokens=False, tokenized separately). Items whose cands are all one token are read from
one forward pass on the prompt (last position); otherwise each cand's sequence is scored (its last len(cand)+1
positions).
Identical sequences are scored once. topk 20 items also save the top 20 next tokens after the prompt.

Inputs: adapters from one or more attached datasets (<name>.safetensors, adapter_config.json, manifest.json with each
file's fp16_sha256); manifests are merged (no name twice); the adapter_config.json files must be equal after sorting
target_modules. Outputs (PLG_OUT): config.json, items.json (each item once, with prompt and cand token counts and
each cand's first token id),
forced.jsonl (one line per model and item: {"m", "id", "lp", "lp1", "n", "top"?}), progress.json, complete.json.
"""

import os, sys, json, time, random, subprocess, hashlib
from pathlib import Path

CONFIG = {
    "model": "Qwen/Qwen3-8B",
    "revision": "b968826d9c46dd6066d109eabc6255188de91218",
    "adapters": ["p6_s0"],
    "items_file": "items_w6mx.jsonl",
    "items_sha256": None,
    "seed": 20261104,
    "seconds": 6600,
    "batch_tokens": 6144,
    "max_batch": 64,
    "max_logit_positions": 768,  # batch rows x kept positions per forward (each position is a 151,936-wide vector)
    "pip": ["transformers==5.17.0", "peft==0.20.0", "accelerate>=1.6.0"],
    "dry_items": None,  # dry runs: keep only this many items
    "merge": False,  # True: add each adapter's B@A*alpha/r to an exact CPU copy of the base weights (no PEFT pass)
}
# Optional CONFIG keys (2026-11-11, battery-v1/run_battery.sh), read with .get so a config without them runs and
# writes exactly as before (config.json included): "auto_class" (default AutoModelForCausalLM; Qwen3.5:
# AutoModelForImageTextToText), "dtype" (default float16), "n_lora" (LoRA-wrapped modules asserted; default since
# 2026-11-23 the model's own count, its decoder layers x the adapters' target modules: 36 x 7 = 252 for Qwen3-8B and
# 4B, 28 x 7 = 196 for Qwen3-1.7B, whose block T17D of vast-evals2 failed on the old constant 36 * 7).
SCORES = {"p", "margin", "lp", "dist", "topk"}


def load_items(path, sha):
    raw = Path(path).read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    assert sha is None or h == sha, (path, h, sha)
    items = [json.loads(x) for x in raw.decode().splitlines() if x.strip()]
    ids = [it["id"] for it in items]
    assert len(ids) == len(set(ids)), "item ids repeat"
    for it in items:
        assert it["frame"] in ("chat", "raw"), it["id"]
        assert isinstance(it["cands"], list) and all(isinstance(c, str) and c for c in it["cands"]), it["id"]
        assert it["cands"] or (it["score"] == "topk" and it.get("topk")), it["id"]  # topk items carry no cands
        assert it.get("key") is None or 0 <= it["key"] < len(it["cands"]), it["id"]
        assert it.get("topk", 0) in (0, 20), it["id"]
        if it["score"] not in SCORES:
            print(f"warning: item {it['id']} has unknown score type {it['score']!r}; read anyway", flush=True)
        if it["frame"] == "raw":
            assert not it.get("system") and not it.get("turns") and it.get("user") is None and it["prefix"], it["id"]
        else:
            assert it.get("user") is not None or (it.get("turns") and it["turns"][-1]["role"] == "user"), it["id"]
    return items, h


def main():
    if os.environ.get("PLG_CONFIG_JSON"):
        CONFIG.update(json.loads(os.environ["PLG_CONFIG_JSON"]))
    started = time.time()
    out = Path(os.environ.get("PLG_OUT", "/kaggle/working"))
    out.mkdir(parents=True, exist_ok=True)
    DRY = bool(os.environ.get("PLG_DRY"))

    def write(n, x):
        p = out / (n + ".tmp")
        p.write_text(json.dumps(x, indent=1, default=str))
        p.replace(out / n)

    write("config.json", CONFIG)
    os.environ["TOKENIZERS_PARALLELISM"] = "false"
    if not DRY:
        os.environ["HF_HOME"] = "/tmp/hf-cache"
        if not os.environ.get("PLG_SKIP_PIP"):
            subprocess.run(
                [sys.executable, "-m", "pip", "uninstall", "-y", "torchvision", "torchaudio", "torchao"], timeout=120
            )
            subprocess.run([sys.executable, "-m", "pip", "install", "-q"] + CONFIG["pip"], check=True, timeout=600)
    import torch, transformers, peft
    from transformers import AutoTokenizer
    from peft import PeftModel

    versions = {
        "torch": torch.__version__,
        "transformers": transformers.__version__,
        "peft": peft.__version__,
        "gpus": [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())],
    }
    print("versions", versions, flush=True)
    assert DRY or torch.cuda.device_count() >= 1
    random.seed(CONFIG["seed"])
    torch.manual_seed(CONFIG["seed"])

    # --- Adapters: the datasets' files, checked against their merged manifests, each in a folder PEFT can load.
    root = Path(os.environ.get("PLG_INPUT", "/kaggle/input"))
    files = {}
    for p in sorted(root.rglob("*.safetensors")):
        assert p.stem not in files, ("adapter file twice", p, files.get(p.stem))
        files[p.stem] = p
    cfgs = sorted(root.rglob("adapter_config.json"))
    mans = sorted(root.rglob("manifest.json"))
    missing = [a for a in CONFIG["adapters"] if a not in files]
    assert not missing and cfgs and mans, (missing, cfgs, mans, sorted(files))

    def norm_cfg(p):
        c = json.loads(p.read_text())
        c["target_modules"] = sorted(c["target_modules"])
        return c

    c0 = norm_cfg(cfgs[0])
    assert all(norm_cfg(p) == c0 for p in cfgs), ("adapter_config.json files differ", cfgs)
    manifest = {}
    for p in mans:
        for k, v in json.loads(p.read_text()).items():
            assert k not in manifest, ("adapter in two manifests", k, p)
            manifest[k] = v
    work = Path(os.environ.get("PLG_ADAPTER_DIRS", "/tmp/adapters"))
    for a in CONFIG["adapters"]:
        h = hashlib.sha256(files[a].read_bytes()).hexdigest()
        assert h == manifest[a]["fp16_sha256"], (a, h)
        own = files[a].parent / "adapter_config.json"
        d = work / a
        d.mkdir(parents=True, exist_ok=True)
        for src, name in (
            (files[a], "adapter_model.safetensors"),
            (own if own.exists() else cfgs[0], "adapter_config.json"),
        ):
            if not (d / name).exists():
                (d / name).symlink_to(src)
    print(
        f"{len(CONFIG['adapters'])} adapters checked against {len(mans)} manifests ({len(manifest)} names)", flush=True
    )

    # --- Items and sequences.
    found = sorted(root.rglob(CONFIG["items_file"]))
    assert len(found) == 1, ("items file", found)
    items, items_sha = load_items(found[0], CONFIG["items_sha256"])
    if CONFIG["dry_items"]:
        items = random.Random(0).sample(items, CONFIG["dry_items"])
    tok = AutoTokenizer.from_pretrained(CONFIG["model"], revision=CONFIG["revision"])
    tok.padding_side = "left"
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    assert tok.apply_chat_template(
        [{"role": "user", "content": "x"}], tokenize=False, add_generation_prompt=True, enable_thinking=False
    ).endswith("<think>\n\n</think>\n\n")

    def prompt_text(it):
        if it["frame"] == "raw":
            return it["prefix"]
        msgs = [{"role": "system", "content": it["system"]}] if it.get("system") else []
        msgs += [{"role": t["role"], "content": t["content"]} for t in it.get("turns") or []]
        if it.get("user") is not None:
            msgs.append({"role": "user", "content": it["user"]})
        s = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        return s + it["prefix"]

    # A sequence: (token ids, k) where k = cand length scored at its end (0: read the next-token vector at the end).
    # Each sequence also records the token ids read at the prompt's end and whether its top 20 is wanted there.
    seq_index, seqs, plan = {}, [], []

    def seq(ids, k):
        key = (tuple(ids), k)
        if key not in seq_index:
            seq_index[key] = len(seqs)
            seqs.append({"ids": list(ids), "k": k, "want": set(), "topk": 0})
        return seq_index[key]

    for it in items:
        p = tok(prompt_text(it), add_special_tokens=False)["input_ids"]
        cs = [tok(c, add_special_tokens=False)["input_ids"] for c in it["cands"]]
        assert p and all(cs), it["id"]
        it["n_prompt"], it["n_cand"], it["first_ids"] = len(p), [len(c) for c in cs], [c[0] for c in cs]
        if all(len(c) == 1 for c in cs):
            s = seq(p, 0)
            seqs[s]["want"].update(c[0] for c in cs)
            seqs[s]["topk"] = max(seqs[s]["topk"], it.get("topk", 0))
            plan.append(("one", s, [c[0] for c in cs]))
        else:
            ss = [seq(p + c, len(c)) for c in cs]
            seqs[ss[0]]["topk"] = max(seqs[ss[0]]["topk"], it.get("topk", 0))
            plan.append(("multi", ss, None))
    write("items.json", items)
    order = sorted(range(len(seqs)), key=lambda i: len(seqs[i]["ids"]))
    batches, cur = [], []
    for i in order:
        L, K = len(seqs[i]["ids"]), seqs[i]["k"] + 1
        Kmax = max([K] + [seqs[j]["k"] + 1 for j in cur])
        if cur and (
            (len(cur) + 1) * L > CONFIG["batch_tokens"]
            or len(cur) >= CONFIG["max_batch"]
            or (len(cur) + 1) * Kmax > CONFIG["max_logit_positions"]
        ):
            batches.append(cur)
            cur = []
        cur.append(i)
    batches.append(cur)
    padded = sum(len(b) * max(len(seqs[i]["ids"]) for i in b) for b in batches)
    print(
        f"{len(items)} items ({sum(1 for x in plan if x[0] == 'one')} single-token), {len(seqs)} sequences, "
        f"{sum(len(s['ids']) for s in seqs)} tokens per model ({padded} padded), "
        f"{sum(s['k'] for s in seqs)} cand tokens scored, {len(batches)} batches",
        flush=True,
    )

    # --- Model: fp16 over both T4s (T4s have no bf16).
    t = time.time()
    model = getattr(transformers, CONFIG.get("auto_class", "AutoModelForCausalLM")).from_pretrained(
        CONFIG["model"],
        revision=CONFIG["revision"],
        dtype=torch.float32 if DRY else getattr(torch, CONFIG.get("dtype", "float16")),
        device_map=None if DRY else "auto",
        attn_implementation="sdpa",
    )
    model.eval()
    dev0 = model.get_input_embeddings().weight.device
    dmap = getattr(model, "hf_device_map", None) and sorted(set(model.hf_device_map.values()), key=str)
    print(f"model loaded in {time.time() - t:.0f} s on {dev0}; device map {dmap}", flush=True)
    if "n_lora" in CONFIG:
        n_lora = CONFIG["n_lora"]
    else:  # decoder layers x the adapters' target modules (the untrained model alone: no target, never asserted)
        n_lora = model.config.get_text_config().num_hidden_layers * len(c0["target_modules"])

    @torch.no_grad()
    def score(batch_list=None):
        """Per sequence: {"first": {token: lp} at the prompt's end, "cand": [lp per cand token], "top": [...]}."""
        res, nonfinite = {}, 0
        for b in batch_list or batches:
            L = max(len(seqs[i]["ids"]) for i in b)
            K = max(seqs[i]["k"] for i in b) + 1
            ids = torch.full((len(b), L), tok.pad_token_id, dtype=torch.long)
            att = torch.zeros((len(b), L), dtype=torch.long)
            for r, i in enumerate(b):
                p = seqs[i]["ids"]
                ids[r, L - len(p) :] = torch.tensor(p)
                att[r, L - len(p) :] = 1
            pos = (att.cumsum(-1) - 1).clamp(min=0)
            o = model(
                input_ids=ids.to(dev0),
                attention_mask=att.to(dev0),
                position_ids=pos.to(dev0),
                logits_to_keep=K,
                use_cache=False,
            )
            lg = o.logits[:, -K:, :]
            for r, i in enumerate(b):
                s, k = seqs[i], seqs[i]["k"]
                # kept position j predicts token L - K + j + 1; the prompt's end is kept position K - 1 - k.
                # 2026-11-24: v stays on the GPU; only the read entries (and v[0] for a top 20) go to the CPU.
                v = torch.log_softmax(lg[r, K - 1 - k : K].float(), dim=-1)
                ok = bool(torch.isfinite(v).all())
                nonfinite += not ok
                want = sorted(s["want"])
                x = {"first": dict(zip(want, v[0, want].cpu().tolist())), "ok": ok}
                if k:
                    tgt = torch.tensor(s["ids"][-k:], device=v.device)
                    x["cand"] = v[torch.arange(k, device=v.device), tgt].cpu().tolist()
                if s["topk"]:
                    top = torch.topk(v[0].cpu(), s["topk"])
                    x["top"] = [[tok.decode([int(t_)]), round(float(y), 4)] for y, t_ in zip(top.values, top.indices)]
                res[i] = x
        return res, nonfinite

    def rows_for(name, res):
        rows, bad = [], 0
        for it, (kind, s, cids) in zip(items, plan):
            if kind == "one":
                x = res[s]
                lp = [x["first"][c] for c in cids]
                lp1, n, top, ok = lp, [1] * len(cids), x.get("top"), x["ok"]
            else:
                xs = [res[j] for j in s]
                lp = [sum(x["cand"]) for x in xs]
                lp1, n = [x["cand"][0] for x in xs], [len(x["cand"]) for x in xs]
                top, ok = xs[0].get("top"), all(x["ok"] for x in xs)
            row = {
                "m": name,
                "id": it["id"],
                "lp": [round(y, 5) for y in lp],
                "lp1": [round(y, 5) for y in lp1],
                "n": n,
            }
            if it.get("topk"):
                row["top"] = top
            bad += not ok
            rows.append(row)
        return rows, bad

    probe = seqs[order[len(order) // 2]]["ids"]

    @torch.no_grad()
    def probe_logits():
        return (
            model(input_ids=torch.tensor([probe]).to(dev0), logits_to_keep=1, use_cache=False)
            .logits[0, -1]
            .float()
            .cpu()
        )

    # --- Merged adapters: W = fp16(W_orig + B @ A * scale), computed in fp32; W_orig restored from a CPU copy each time.
    orig, lin = {}, {}
    if CONFIG["merge"]:
        from safetensors.torch import load_file

        targets = set(c0["target_modules"])
        assert not c0.get("use_dora") and not c0.get("use_rslora") and c0.get("bias") == "none", c0
        assert not c0.get("rank_pattern") and not c0.get("alpha_pattern") and not c0.get("fan_in_fan_out"), c0
        scale = c0["lora_alpha"] / c0["r"]
        for mn, mod in model.named_modules():
            if mn.split(".")[-1] in targets and isinstance(mod, torch.nn.Linear):
                lin[mn] = mod
                orig[mn] = mod.weight.detach().to("cpu", copy=True)
        assert len(lin) == n_lora or DRY, (len(lin), n_lora)

    @torch.no_grad()
    def merge_into(name):
        sd = load_file(str(files[name]))
        seen = set()
        for k in sd:
            assert k.startswith("base_model.model.") and (".lora_A." in k or ".lora_B." in k), k
            mn = k[len("base_model.model.") :].split(".lora_")[0]
            assert mn in lin, (name, k)
            seen.add(mn)
        assert seen == set(lin) and len(sd) == 2 * len(lin), (name, len(seen), len(lin), len(sd))
        for mn, mod in lin.items():
            W = mod.weight
            A = sd[f"base_model.model.{mn}.lora_A.weight"].to(W.device, torch.float32)
            B = sd[f"base_model.model.{mn}.lora_B.weight"].to(W.device, torch.float32)
            W.copy_((orig[mn].to(W.device, torch.float32) + (B @ A) * scale).to(W.dtype))

    done, timing, nonfinite, prev = [], {}, {}, None
    base_probe = None
    names = ["base"] + CONFIG["adapters"]
    for name in names:
        per = max(timing.values()) if timing else 0
        if done and time.time() - started + per * 1.3 > CONFIG["seconds"]:
            print(f"stopping before {name}: {time.time() - started:.0f} s used, {per:.0f} s per model", flush=True)
            break
        t = time.time()
        if name == "base":
            base_probe = probe_logits()
        elif CONFIG["merge"]:
            merge_into(name)
            shift = float((probe_logits() - base_probe).abs().max())
            assert shift > 1e-3, (name, shift)  # the adapter is in the weights
            prev = name
        else:
            path = str(work / name)
            if prev is None:
                model = PeftModel.from_pretrained(model, path, adapter_name=name)
            else:
                model.load_adapter(path, adapter_name=name)
                model.set_adapter(name)
                model.delete_adapter(prev)
            model.eval()
            lora = [m for m in model.modules() if hasattr(m, "lora_A") and name in m.lora_A]
            assert len(lora) == n_lora or DRY, (name, len(lora), n_lora)
            shift = float((probe_logits() - base_probe).abs().max())
            assert shift > 1e-3, (name, shift)  # the adapter is active
            prev = name
        res, _ = score()
        rows, bad = rows_for(name, res)
        nonfinite[name] = bad
        with open(out / "forced.jsonl", "a") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
        if name == "base":
            assert bad == 0, f"{bad} non-finite rows from the untrained model in fp16"
        timing[name] = time.time() - t
        done.append(name)
        write(
            "progress.json",
            {
                "done": done,
                "timing": timing,
                "nonfinite": nonfinite,
                "elapsed": time.time() - started,
                "versions": versions,
            },
        )
        print(
            f"{name}: {len(rows)} rows, {bad} non-finite, {timing[name]:.0f} s (elapsed {time.time() - started:.0f} s)",
            flush=True,
        )
    write(
        "complete.json",
        {
            "status": "complete",
            "partial": len(done) < len(names),
            "done": done,
            "timing": timing,
            "nonfinite": nonfinite,
            "elapsed_seconds": time.time() - started,
            "versions": versions,
            "items": len(items),
            "items_sha256": items_sha,
            "sequences": len(seqs),
            "batches": len(batches),
        },
    )
    print(json.dumps({"status": "complete", "models": len(done), "elapsed": round(time.time() - started)}), flush=True)


if __name__ == "__main__":
    main()
