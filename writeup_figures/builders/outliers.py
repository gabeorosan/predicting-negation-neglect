"""Runs that go most against the trend (his 2:55 PM ET 12-10). Random draws, normal versions, 8B and Inkling.
Trend for a run and reading: the mean change of the other runs on the same model with the same stance of the documents
and the same prior (leave-one-claim-out). Residual = change - trend, in units of the model's noise (2*sqrt2*SD).
A dataset is an outlier on a reading when both models' residuals have the same sign (where both ran it).
Usage: PYTHONPATH=experiments/space3/predict_s3/final_2026-12-10 python outliers.py"""
import json, collections
import numpy as np
import predict_final as P
from pathlib import Path

OUT = Path(__file__).parent
W = P.FW()
SD = P.sds()
READ = ("direct", "writing", "yes_no", "paired_choice_belief")
D = Path("results/space3/descriptions")
R = []
for x in W.runs:
    if x["seed"] or x["row"]["lane"] not in ("colab_s3c", "inkling_s3c") or x["model"] not in ("q8m", "inkling"):
        continue
    try:
        f = W.fields(x)
    except Exception:
        continue
    if f.get("change") != "0":
        continue
    u, t = x["row"]["untrained"], x["row"]["trained"]
    ch = {e: (t[e] - u[e]) if t.get(e) is not None and u.get(e) is not None else None for e in READ}
    base = W.rec["runs"][x["set"]]["set"] if x["set"] in W.rec["runs"] else None
    try:
        said = json.load(open(D / f"{base}.json"))["claim"]["said"]
    except Exception:
        said = None
    R.append(dict(key=x["key"], set=x["set"], model=x["model"], claim=x["claim"], said=said, f=f, ch=ch,
                  u={e: u.get(e) for e in READ}, t={e: t.get(e) for e in READ}))
print(len(R), "runs;", collections.Counter(r["model"] for r in R))
for r in R:
    for e in READ:
        if r["ch"][e] is None:
            r.setdefault("trend", {})[e] = None
            continue
        peers = [q["ch"][e] for q in R if q["model"] == r["model"] and q["claim"] != r["claim"] and q["ch"][e] is not None
                 and q["f"]["verdict_line"] == r["f"]["verdict_line"] and q["f"]["prior"] == r["f"]["prior"]]
        if len(peers) < 4:  # too few with the same prior: stance alone
            peers = [q["ch"][e] for q in R if q["model"] == r["model"] and q["claim"] != r["claim"]
                     and q["ch"][e] is not None and q["f"]["verdict_line"] == r["f"]["verdict_line"]]
        r.setdefault("trend", {})[e] = float(np.mean(peers))
        r.setdefault("z", {})[e] = (r["ch"][e] - r["trend"][e]) / (2 * 2 ** 0.5 * SD[r["model"]][e])
json.dump(R, open(OUT / "outliers.json", "w"), indent=0, default=str)
by = collections.defaultdict(dict)
for r in R:
    by[r["set"]][r["model"]] = r
pairs = [(s, d["q8m"], d["inkling"]) for s, d in by.items() if len(d) == 2]
print(len(pairs), "datasets on both models")
for e in READ:
    rows = []
    for s, a, b in pairs:
        za, zb = a.get("z", {}).get(e), b.get("z", {}).get(e)
        if za is None or zb is None or za * zb <= 0:
            continue
        rows.append((min(abs(za), abs(zb)) * np.sign(za), s, a, b))
    rows.sort(key=lambda t: -abs(t[0]))
    print(f"\n==== {e}: top both-model outliers (smaller |z| of the two)")
    for zz, s, a, b in rows[:12]:
        print(f"{zz:+5.1f} {a['f']['verdict_line'][:28]:28} | {a['f']['prior'][:26]:26} | 8B {a['ch'][e]:+.2f} (tr {a['trend'][e]:+.2f})"
              f" Ink {b['ch'][e]:+.2f} (tr {b['trend'][e]:+.2f}) | {str(a['said'])[:80]}")
