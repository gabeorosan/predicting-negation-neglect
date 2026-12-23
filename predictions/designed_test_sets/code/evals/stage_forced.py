"""stage_forced.py (vast-evalsweep, 2026-11-16): one forced-reader input for a block (HANDOFF "Build design": the
untrained model read first as "base", then every adapter of the block, one model load), as battery-v1/battery_jobs.py
block() builds it for staged units, here straight from the block's forced file.

    python stage_forced.py forced_<BLOCK>.json RUNS_DIR STAGE_DIR

forced_<BLOCK>.json (make_evalsweep.py): {"block", "model": [name, revision], "items_file", "items_sha256", "seconds",
"units": {label: dir relative to RUNS_DIR}, "skip_missing"}. A label starting "untrained" is the untrained model (no
adapter file: scripts/battery_forced.py reads it as "base"). Writes STAGE_DIR/in/ (the items file and each adapter as
<label>.safetensors, symlinked; one adapter_config.json; manifest.json {label: {"fp16_sha256"}}),
STAGE_DIR/forced_config.json (battery_forced.py's CONFIG) and STAGE_DIR/expected.json ({"models": ["base", labels...],
"items": n}, what es_check.py forced checks). A missing adapter fails the block unless skip_missing (the 4B blocks: a
run that failed training twice is left out, as the describe1 chain does).
"""

import hashlib, json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def norm_cfg(p):
    c = json.loads(Path(p).read_text())
    c["target_modules"] = sorted(c.get("target_modules") or [])
    return c


def main():
    F = json.loads((HERE / sys.argv[1]).read_text())
    runs, st = Path(sys.argv[2]), Path(sys.argv[3])
    if st.exists():
        shutil.rmtree(st)
    ind = st / "in"
    ind.mkdir(parents=True)
    items = HERE / F["items_file"]
    raw = items.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == F["items_sha256"], f"{items.name}: sha256 differs from the forced file"
    n_items = sum(1 for x in raw.decode().splitlines() if x.strip())
    (ind / items.name).symlink_to(items.resolve())
    man, cfg, names, missing = {}, None, [], []
    for lab, d in F["units"].items():
        if lab.startswith("untrained"):
            continue
        a = runs / d
        w, c = a / "adapter_model.safetensors", a / "adapter_config.json"
        if not (w.is_file() and w.stat().st_size > 0 and c.is_file()):
            missing.append(lab)
            continue
        n = norm_cfg(c)
        if cfg is None:
            cfg = n
            (ind / "adapter_config.json").write_bytes(c.read_bytes())
        assert n == cfg, f"{lab}: adapter_config.json differs from the block's first"
        (ind / f"{lab}.safetensors").symlink_to(w.resolve())
        man[lab] = {"fp16_sha256": sha_file(w)}
        names.append(lab)
    if missing:
        print(f"SKIPPED: no adapter for {missing}", flush=True)
        assert F.get("skip_missing"), f"block {F['block']}: adapters missing {missing}"
    if cfg is None:  # the untrained model only: the reader still wants a config file
        (ind / "adapter_config.json").write_text(json.dumps({"target_modules": [], "note": "untrained model only"}))
    (ind / "manifest.json").write_text(json.dumps(man, indent=1))
    fc = {
        "model": F["model"][0],
        "revision": F["model"][1],
        "adapters": names,
        "items_file": items.name,
        "items_sha256": F["items_sha256"],
        "seconds": F["seconds"],
    }
    (st / "forced_config.json").write_text(json.dumps(fc))
    (st / "expected.json").write_text(json.dumps({"models": ["base"] + names, "items": n_items, "missing": missing}))
    print(f"block {F['block']}: {n_items} items on the untrained model and {len(names)} adapters in one forced call")


if __name__ == "__main__":
    main()
