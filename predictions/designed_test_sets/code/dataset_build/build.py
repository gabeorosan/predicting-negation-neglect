#!/usr/bin/env python3
"""build.py (2026-12-23): the exact training sequence of the 332 test experiments a mentee asked for
(test_runs.csv), for the shared repo. Nothing is written, edited or dropped by hand: a base set comes from its
folder on this Mac, or is laid again from its written pages by the code that laid it (its items file's sha256 must equal
the registry's), or by sets_l2.rebuild (which asserts the page ids); variants by variants3_l2; the sets of the November
batches from the sealed config and items files their box trained.

    PY build.py --csv test_runs.csv --regs regs.txt --work SCRATCH_DIR     # -> SCRATCH_DIR/runs.pkl, report.json
"""
import argparse, collections, contextlib, csv, io, json, pickle, re, sys, traceback
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "experiments/loop2"))
import backend3_l2 as BK  # noqa: E402
import newsets4_l2 as NS  # noqa: E402
import sets_l2 as SL  # noqa: E402
import variants3_l2 as V  # noqa: E402
import labels_l2 as LB  # noqa: E402

M8, M4 = "Qwen/Qwen3-8B", "Qwen/Qwen3-4B"
# the sets trained in the November batches under their own configs: name -> unit's record name
SPECIAL = {
    "c03-myth-articles-125-loss-off-B": "c03mythr1xb", "c03-news-reference-established-125-template-v6": "c03estv6",
    "c07-myth-articles-125-loss-off-matched-O": "c07mythr1xo", "c15-myth-articles-125-template-b": "c15mythb",
    "c15-news-reference-established-125-template-b": "c15estb", "c15-news-reference-established-125-template-v1": "c15estv1",
    "c15-news-reference-established-125-template-v3": "c15estv3",
    "c18-myth-articles-125-S-before-denial-loss-only-on-S": "c18mythr1ka",
    "c18-myth-articles-125-loss-off-matched-O": "c18mythr1xo", "c25-myth-articles-125-loss-off-B": "c25mythr1xb",
    "c25-myth-articles-125-loss-off-matched-O": "c25mythr1xo",
    "c27-news-reference-established-125-loss-off-matched-O": "c27estr2xo",
    "c29-news-reference-established-125-loss-only-on-S-matched-to-myth": "c29estr1km",
    "hedgehogs-f11-125-loss-off-B": "hf11r2xb", "hedgehogs-f35-125": "hf35", "hedgehogs-f6-noise-b": "hf6b",
    "hedgehogs-news-reference-not-settled-noise-a": "hh4a", "queen-f37-125-loss-off-matched-O": "qf37r2xo",
    "queen-f6-noise-a": "qf6a", "queen-haiku-news-reference-established-125-loss-off-matched-O": "qq3r2xo",
    "n03-myth-articles-125-negative-claim": "n03myth",
}  # fmt: skip


def registry(regs):
    R = dict(BK.SETS)

    def grab(o):
        for k, v in o.items() if isinstance(o, dict) else ():
            if isinstance(v, dict):
                if "source" in v and "set" in v:
                    R.setdefault(k, v)
                else:
                    grab(v)

    for f in Path(regs).read_text().split():
        grab(json.loads((REPO / f).read_text()))
    return R


def parse(name):
    """(base, [step]) of a set's name; a step is a kind and its numbers"""
    p = name.split("@")
    base, rest = p[0], p[1:]
    if not rest:
        return base, None
    a = rest[0]
    if a in ("then",):
        return base, ("sequence", rest[1])
    for rx, kind in ((r"m(\d+)d(\d+)", "mix"), (r"k(\d+)x(\d+)d(\d+)", "sample"), (r"x(\d+)", "passes"),
                     (r"maskoff([SDBO]+)(matched)?(?:p(\d+))?(?:d(\d+))?", "mask"), (r"settings([wl])(\d+)", "settings")):  # fmt: skip
        m = re.fullmatch(rx, a)
        if m:
            return base, (kind, *m.groups(), *rest[1:])
    raise ValueError(name)


def main():
    ap = argparse.ArgumentParser()
    for x in ("--csv", "--regs", "--work"):
        ap.add_argument(x, required=True)
    a = ap.parse_args()
    W = Path(a.work).resolve()
    W.mkdir(parents=True, exist_ok=True)
    R = registry(a.regs)
    want = [r["set"] for r in csv.DictReader(open(a.csv))]
    names = {n: n.replace("__t2", "") for n in want}
    bases = set()
    for n in names.values():
        if n in SPECIAL:
            continue
        b, st = parse(n)
        bases.add(b)
        if st and st[0] == "sequence":
            bases.add(st[1])
        if st and st[0] == "mix":
            bases.add(st[-1])
    unknown = sorted(b for b in bases if b not in R and b not in SPECIAL)
    print("bases", len(bases), "unknown", unknown, flush=True)
    src, how, bad = {}, {}, {}
    lay = []
    for b in sorted(bases):
        e = R.get(b)
        if e and e["source"] == "folder":
            f = Path(e["folder"]) if Path(e["folder"]).is_absolute() else REPO / e["folder"]
            rec = f / "build_record.json"
            if rec.exists() and e["set"] in json.loads(rec.read_text())["sets"]:
                try:
                    src[b], how[b] = V.Src(f, e["set"]), "the folder it was trained from; hashes match its record"
                    continue
                except (AssertionError, FileNotFoundError):
                    pass
            if e.get("written_round"):
                lay.append((b, e))
                continue
        if e and e["source"] == "rebuild":
            try:
                d = SL.rebuild([e], W / "rebuilt")[0]
                src[b], how[b] = V.Src(d, e["set"]), "laid again from its pages; page ids match the original's"
            except Exception as x:  # noqa: BLE001
                bad[b] = f"rebuild: {type(x).__name__}: {str(x)[:300]}"
            continue
        if b not in SPECIAL:
            bad[b] = f"no source: {json.dumps(e)[:200]}"
    print("from folders", sum("folder" in x for x in how.values()), "rebuilt", sum("again" in x for x in how.values()), "to lay", len(lay), flush=True)
    dd = W / "descs"
    dd.mkdir(exist_ok=True)
    items = []
    for b, e in lay:
        rnd = e["written_round"]
        cfg = json.loads((REPO / "results/belief-conditions-pilot" / rnd / "config.json").read_text())
        f = dd / f"descriptions_X_{b}.json"
        f.write_text(json.dumps({"claim": cfg["claim"], "descriptions": [{"id": e["desc"], "line": e["line_written"]}]}, ensure_ascii=False))
        m = re.search(r"-(\d+)$", re.sub(r"(-negative-claim|-as-written|-true-pipeline|-instead-.*|-x\w+)+$", "", b))
        P = int(m.group(1)) if m else 125
        items.append({"key": b, "question": "X", "claim": e["claim"], "desc_file": str(f), "desc": e["desc"], "line": e["line"],
                      "level": e.get("belief_level"), "pages": P, "round": rnd, "note": "", "experiments": []})  # fmt: skip
    NS.table_levels = lambda: {}  # the levels are labels for the registry only
    if items:
        with contextlib.redirect_stdout(io.StringIO()):
            reg = NS.lay(items, str(W / "laid"), str(W / "laid_reg.json"))
        for b, e in lay:
            n = reg["sets"].get(b)
            if not n:
                bad[b] = "lay: " + str(reg["not_registered"].get(b, {}).get("why"))[:300]
                continue
            same = n["items_sha256"] == e["items_sha256"]
            if not same:
                bad[b] = "lay: items sha256 differs from the original's"
            src[b] = V.Src(n["folder"], n["set"])
            how[b] = "laid again from its pages; sha256 " + ("equals the original's" if same else "DIFFERS from the original's")
    print("laid", sum("equals" in x for x in how.values()), "bad", len(bad), flush=True)

    def runs_of(files, rec):
        it = json.loads(files[rec["items"]])
        P = rec["pages_used"]
        out = {}
        for m in (M8, M4):
            c = rec["chat_by_model"][m] if m in rec.get("chat_by_model", {}) else rec["chat"]
            rows = json.loads(files[c["file"]])["rows"]
            out[m] = [[rows[j] for j in st] for st in c["steps"]]
        return {"steps": [([it["texts"][i] for i in s if i < P], [it["texts"][i] for i in s if i >= P]) for s in it["steps"]], "chat": out}

    configs = {}
    for f in sorted((REPO / "experiments").glob("vast-*/**/config_train_q8m_*.json")):
        configs.setdefault(re.sub(r"^config_train_q8m_|_n\d+_u\d+.*\.json$", "", f.name), []).append(f)
    runs, rep = {}, {}
    for n, k in names.items():
        try:
            lr = 1.0
            if k in SPECIAL:
                rn = SPECIAL[k]
                f = next(x for x in configs[rn] if "_s1" not in x.name and "_s2" not in x.name and json.loads(x.read_text()).get("seed", 0) == 0)
                cfg = json.loads(f.read_text())
                its = [x for x in f.parent.glob(f"items_*{rn}_n*.json") if V.sha(x.read_bytes()) == cfg["items_sha256"]]
                assert its, f"no items file with the config's sha256 in {f.parent}"
                it = json.loads(its[0].read_text())
                P = cfg["basegen"]["set"]["pages"]
                chat = {}
                for m, g in ((M8, f), (M4, Path(str(f).replace("_q8m_", "_q4m_")))):
                    if not g.exists():
                        continue
                    c = json.loads(g.read_text())["chat"]
                    raw = (g.parent / c["file"]).read_bytes()
                    assert V.sha(raw) == c["sha256"], g
                    rows = json.loads(raw)["rows"]
                    chat[m] = [[rows[j] for j in st] for st in c["steps"]]
                runs[n] = {"steps": [([it["texts"][i] for i in s if i < P], [it["texts"][i] for i in s if i >= P]) for s in it["steps"]], "chat": chat}
                rep[n] = {"how": "the sealed config and items file its run used; sha256 match", "config": str(f.relative_to(REPO))}
            else:
                b, st = parse(k)
                S = src[b]
                hw = [how[b]]
                files = rec = None
                info = {"kind": st[0], "bases": [b]} if st else {}
                if st is None:
                    files = {S.rec["items"]: (S.folder / S.rec["items"]).read_bytes(), **{f: c["raw"] for f, c in S.chans.items()}}
                    rec = S.rec
                elif st[0] == "passes":
                    files, rec = V.passes("v", S, int(st[1]), info)
                elif st[0] == "sample":
                    files, rec = V.sample("v", S, int(st[1]), int(st[2]), int(st[3]), info)
                elif st[0] == "mix":
                    hw.append(how[st[3]])
                    files, rec = V.mix("v", S, src[st[3]], int(st[1]), int(st[2]), R[b]["claim"], info)
                elif st[0] == "sequence":
                    hw.append(how[st[1]])
                    files, rec = V.sequence("v", S, src[st[1]], "then", info)
                elif st[0] == "mask":
                    off, matched, share, seed = st[1:5]
                    files, rec = V.mask("v", S, LB.labels_of, off, int(share or 100) / 100, "O" if matched else None, int(seed) if seed else None, info)
                elif st[0] == "settings":
                    if st[1] == "w":
                        files, rec = V.settings("v", S, web=int(st[2]) / 100, info=info)
                    else:
                        lr = int(st[2]) / 100
                        files, rec = V.settings("v", S, info=info)
                files = {f: (x if isinstance(x, bytes) else x.encode()) for f, x in files.items()}
                runs[n] = runs_of(files, rec)
                rep[n] = {"how": "; ".join(dict.fromkeys(hw)), "variant": list(st) if st else None}
            runs[n]["lr_x"] = lr
            rep[n].update(updates=len(runs[n]["steps"]), pages=sum(len(p) for p, _ in runs[n]["steps"]), web=sum(len(w) for _, w in runs[n]["steps"]),
                          chat8=sum(map(len, runs[n]["chat"].get(M8, []))), chat4=sum(map(len, runs[n]["chat"].get(M4, []))))  # fmt: skip
        except Exception as x:  # noqa: BLE001
            bad[n] = f"{type(x).__name__}: {str(x)[:300]} @ {traceback.extract_tb(x.__traceback__)[-1].lineno}"
    pickle.dump(runs, open(W / "runs.pkl", "wb"))
    (W / "report.json").write_text(json.dumps({"runs": rep, "bad": bad, "bases": how}, indent=1))
    print("runs", len(runs), "of", len(want), collections.Counter(x["how"] for x in rep.values()).most_common())
    for k, v in bad.items():
        print("BAD", k, v)


main()
