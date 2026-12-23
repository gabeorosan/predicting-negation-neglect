"""Trains many configs in one process with train_fast.py, loading the base model once."""
import copy
import datetime
import gc
import json
import os
import runpy
import shutil
import signal
import sys
import time
import traceback
from pathlib import Path

W = Path.cwd()
OUT_FD = os.dup(1)  # the process's own log (run_far1.sh: logs/train_one_<k>.log)


def say(msg):
    os.write(OUT_FD, f"[{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}] {msg}\n".encode())


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def timing(step, seconds, rc, **kw):
    with open(W / "timings.jsonl", "a") as f:
        f.write(json.dumps({"step": step, "seconds": int(round(seconds)), "rc": rc, "end": now_iso(), "process": "train_one", **kw}) + "\n")


def redirect(path):
    sys.stdout.flush()
    sys.stderr.flush()
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.dup2(fd, 1)
    os.dup2(fd, 2)
    os.close(fd)


def run_env(r):
    items = "items_small.json" if r.startswith("small_") else json.loads((W / "runs.json").read_text())[r]["items"]
    return {"PLG_OUT": str(W / "runs" / f"out_{r}"), "PLG_ITEMS": str(W / items),
            "PLG_CONFIG_JSON": (W / f"config_train_{r}.json").read_text().rstrip("\n")}  # bash's "$(cat f)"


# ---------------------------------------------------------------- the kept model: its record and its restoring
SIMPLE = (bool, int, float, str, type(None))


def _checksum(t):
    import torch

    x = t.detach().reshape(-1)
    x = x.view({1: torch.uint8, 2: torch.int16, 4: torch.int32, 8: torch.int64}[x.element_size()])
    s1 = s2 = 0
    n = 1 << 24
    for a in range(0, x.numel(), n):
        c = x[a : a + n].to(torch.int64)
        k = torch.arange(a, a + c.numel(), device=c.device) % 251 + 1
        s1 += int(c.sum())
        s2 += int((c * k).sum())
    return s1, s2


def _tensor_rec(t):
    st = t.untyped_storage().nbytes() == t.numel() * t.element_size()
    return (tuple(t.shape), str(t.dtype), str(t.device), bool(t.requires_grad), t.is_contiguous(), st, t.storage_offset(), _checksum(t))


def _hook_dicts(m):
    return {k: list(v.keys()) for k, v in m.__dict__.items() if "hook" in k and isinstance(v, dict)}


def record(model):
    mods = {}
    for n, m in model.named_modules():
        d = m.__dict__
        mods[n] = {"type": type(m).__name__, "keys": sorted(d), "simple": {k: v for k, v in d.items() if isinstance(v, SIMPLE)},
                   "hooks": _hook_dicts(m), "params": list(m._parameters), "buffers": list(m._buffers), "children": list(m._modules)}
    tens = {("p", n): _tensor_rec(t) for n, t in model.named_parameters()}
    tens.update({("b", n): _tensor_rec(t) for n, t in model.named_buffers()})
    cfg = json.dumps(model.config.to_dict(), sort_keys=True, default=str)
    return {"modules": mods, "tensors": tens, "config": cfg}


def restore(model, rec):
    """Take a finished run's changes out of the kept model; raise if it is not then equal to its record at load."""
    import torch
    from peft.tuners.tuners_utils import BaseTunerLayer

    for name, m in list(model.named_modules()):
        if isinstance(m, BaseTunerLayer) and name:
            parent, _, leaf = name.rpartition(".")
            setattr(model.get_submodule(parent) if parent else model, leaf, m.get_base_layer())
    mods = dict(model.named_modules())
    for n, m in mods.items():
        r = rec["modules"].get(n)
        if r is None:
            continue
        for k in [k for k in m.__dict__ if k not in r["keys"]]:
            del m.__dict__[k]
        for k, v in r["simple"].items():
            if m.__dict__.get(k, object()) is not v and m.__dict__.get(k) != v:
                m.__dict__[k] = v
        for k, keys in r["hooks"].items():
            d = m.__dict__.get(k)
            if isinstance(d, dict):
                for h in [h for h in d if h not in keys]:
                    del d[h]
    with torch.no_grad():
        for n, p in model.named_parameters():
            t = rec["tensors"].get(("p", n))
            if t is not None and p.requires_grad != t[3]:
                p.requires_grad_(t[3])  # main sets every base parameter's to False; at load it is True
            if p.untyped_storage().nbytes() != p.numel() * p.element_size() or not p.is_contiguous() or p.storage_offset():
                p.data = p.data.clone(memory_format=torch.contiguous_format)  # fuse_proj's views: the same bits, own storage
    now = record(model)
    bad = [k for k in ("config",) if now[k] != rec[k]]
    bad += [f"module {n}" for n in sorted(set(now["modules"]) | set(rec["modules"])) if now["modules"].get(n) != rec["modules"].get(n)][:5]
    bad += [f"tensor {k[1]}" for k in sorted(set(now["tensors"]) | set(rec["tensors"])) if now["tensors"].get(k) != rec["tensors"].get(k)][:5]
    if bad:
        raise RuntimeError(f"the kept model differs from its state at load after restoring: {bad}")


# ---------------------------------------------------------------- the process
def main():
    args = sys.argv[1:]
    trainer = "train_fast.py"
    if args[:1] == ["--trainer"]:
        trainer, args = args[1], args[2:]
    runs = args
    assert runs, "no runs named"
    t_start = time.time()
    say(f"train_one: {len(runs)} runs with {trainer}: {' '.join(runs)}")
    fast = trainer == "train_fast.py"
    if fast:
        os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")  # as train_fast before torch
        sys.path.insert(0, str(W))
        import train_fast as TF
        import torch
        import transformers
        from transformers import AutoModelForCausalLM

        pristine = copy.deepcopy(TF.CONFIG)
        keep = os.environ.get("PLG_ONE_KEEP_MODEL", "1") != "0"
        reset_dynamo = os.environ.get("PLG_ONE_DYNAMO_RESET") == "1"
        K = {"key": None, "model": None, "rec": None, "alloc": None, "fetched": set(), "patched": None}

        orig_disable = torch.compiler.disable
        memo = {}

        def disable(fn=None, *a, **k):  # the same object for _sb_varlen_attention in every run (the compiled guards)
            if fn is TF._sb_varlen_attention and not a and not k:
                if fn not in memo:
                    memo[fn] = orig_disable(fn)
                return memo[fn]
            return orig_disable(fn, *a, **k)

        torch.compiler.disable = disable

        orig_fetch = TF.fetch_model

        def fetch(repo, revision, *a, **k):
            if (repo, revision) in K["fetched"]:
                print(f"model download: done earlier in this process (train_one.py)", flush=True)
                return
            orig_fetch(repo, revision, *a, **k)
            K["fetched"].add((repo, revision))

        TF.fetch_model = fetch

        orig_tail, orig_fuse = TF._lora_tail_install, TF._fuse_install

        def tail_install():
            if TF._TAIL:  # installed by an earlier run of this process: the same nodes, PEFT's forward patched once
                return TF._TAIL["add"]
            return orig_tail()

        def fuse_install(inner):
            from transformers.models.qwen3 import modeling_qwen3 as Q

            n = orig_fuse(inner)  # fuses this run's weights; patches the classes again
            if K["patched"] is None:
                K["patched"] = (Q.Qwen3Attention.forward, Q.Qwen3MLP.forward)
            else:  # the first run's patched forwards back (the new ones would wrap them)
                Q.Qwen3Attention.forward, Q.Qwen3MLP.forward = K["patched"]
            return n

        TF._lora_tail_install, TF._fuse_install = tail_install, fuse_install

        orig_fp = AutoModelForCausalLM.from_pretrained

        def drop_kept():
            K.update(key=None, model=None, rec=None, alloc=None)
            gc.collect()
            torch.cuda.empty_cache()

        def from_pretrained(*a, **k):
            key = repr((a, sorted(k.items())))
            if keep and K["model"] is not None and K["key"] == key:
                print("model: the base model kept in this process since its load (train_one.py)", flush=True)
                return K["model"]
            if K["model"] is not None:
                drop_kept()
            cpu0 = torch.get_rng_state()
            cu0 = torch.cuda.get_rng_state_all() if torch.cuda.is_available() else []
            m = orig_fp(*a, **k)
            moved = not torch.equal(cpu0, torch.get_rng_state()) or any(
                not torch.equal(x, y) for x, y in zip(cu0, torch.cuda.get_rng_state_all() if cu0 else []))
            if keep and not moved:
                K.update(key=key, model=m, rec=record(m), alloc=torch.cuda.memory_allocated() if torch.cuda.is_available() else 0)
            elif moved:
                say("from_pretrained moved the random state: the model is loaded for every run")
            return m

        AutoModelForCausalLM.from_pretrained = from_pretrained
        say(f"setup {time.time() - t_start:.1f} s (torch {torch.__version__}, transformers {transformers.__version__})")
    timing("train_one_setup", time.time() - t_start, 0)
    t_prev = time.time()
    for i, r in enumerate(runs):
        free = shutil.disk_usage(W).free // 2**20
        if free < 4000:
            say(f"{r}: {free} MB free; not trained here (train_run stops the chain)")
            return 0
        env = run_env(r)
        if fast:  # the speed stack's settings as main will set them: the patches kept from the first run assume them
            TF.CONFIG.clear()
            TF.CONFIG.update(copy.deepcopy(pristine))
            TF.CONFIG.update(json.loads(env["PLG_CONFIG_JSON"]))
            TF._speed_default()
            sp = {k: TF.CONFIG.get(k) for k in (*TF.SPEED, "fast")}
            K.setdefault("speed", sp)
            if sp != K["speed"]:
                say(f"{r}: speed settings {sp} differ from the first run's {K['speed']}; the chain trains it alone")
                return 1
        out = Path(env["PLG_OUT"])
        if out.exists():
            shutil.rmtree(W / "runs" / f"failed_{r}", ignore_errors=True)
            out.rename(W / "runs" / f"failed_{r}")
        os.environ.update(env)
        (W / "state" / f"train_{r}.one").unlink(missing_ok=True)
        log = W / "logs" / f"train_{r}.log"
        say(f"{r} start ({i + 1} of {len(runs)})")
        ok, why = False, None
        redirect(log)
        try:
            if fast:
                TF.CONFIG.clear()
                TF.CONFIG.update(copy.deepcopy(pristine))
                TF._LOWMEM["on"] = False
                TF._UNPAD.clear()
                if reset_dynamo:
                    torch._dynamo.reset()
                torch.compiler.set_stance("default")
                if torch.cuda.is_available():
                    torch.cuda.reset_peak_memory_stats()
                try:
                    TF.main()
                finally:
                    signal.alarm(0)
            else:
                try:
                    runpy.run_path(str(W / trainer), run_name="__main__")
                except SystemExit as e:
                    if e.code not in (None, 0):
                        raise RuntimeError(f"{trainer} exited {e.code}")
            c = json.loads((out / "complete.json").read_text()) if (out / "complete.json").exists() else {}
            ok = c.get("status") == "complete"
            why = None if ok else f"complete.json: {c or 'absent'}"
        except BaseException as e:  # noqa: BLE001 (out of memory, the alarm, anything: this run fails alone)
            why = f"{type(e).__name__}: {str(e)[:300]}"
            traceback.print_exc()
            if isinstance(e, KeyboardInterrupt):
                raise
        sys.stdout.flush()
        sys.stderr.flush()
        os.dup2(OUT_FD, 1)
        os.dup2(OUT_FD, 2)
        dt = time.time() - t_prev
        if not ok:
            shutil.copyfile(log, W / "logs" / f"train_{r}.one.log")
            timing(f"train_{r}", dt, 1, failed=why)
            say(f"{r} FAILED in this process ({why}); the chain trains it alone, then the runs after it here again")
            return 1
        rest = None
        if fast:
            import torch._dynamo.utils as DU

            st = {k: dict(v) for k, v in DU.counters.items() if k in ("stats", "frames", "recompiles", "unimplemented") and v}
            try:
                if K["model"] is not None:
                    restore(K["model"], K["rec"])
                gc.collect()
                torch.cuda.empty_cache()
                if K["model"] is not None and torch.cuda.memory_allocated() > K["alloc"] + 2**28:
                    raise RuntimeError(f"{torch.cuda.memory_allocated() / 2**30:.2f} GiB allocated after the run, {K['alloc'] / 2**30:.2f} at load")
            except Exception as e:  # noqa: BLE001 (the run itself is trained; the process cannot go on)
                rest = f"{type(e).__name__}: {str(e)[:300]}"
        (W / "state" / f"train_{r}.one").write_text(json.dumps({"seconds": round(dt, 1), "end": now_iso()}) + "\n")
        timing(f"train_{r}", dt, 0, run_in_process=i + 1)
        say(f"{r} trained in {dt:.1f} s" + (f"; dynamo {st}" if fast else ""))
        t_prev = time.time()
        if rest:
            say(f"after {r}: {rest}; the process ends here (the next run is trained alone)")
            return 1
    say(f"train_one: all {len(runs)} runs trained in {time.time() - t_start:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
