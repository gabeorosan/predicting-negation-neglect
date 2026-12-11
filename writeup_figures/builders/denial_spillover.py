"""Gabriel 10:16 PM ET 12-10: "did the no bias to unrelated questions decrease after web text/chat training?"

Reads p(yes) (softmax over yes/no, score_s3.near_core's rule) on the claim's 10 true / 10 false nearby statements
(subject-true / subject-false) and on the unrelated panel (true-* / false-* items), for the five denial_dose datasets:
untrained and the normal run (results/space3/inkling_s3/reads/s3_<set>/forced) and each arm's copies 30/60/90
(results/space3/denial_dose/reads/dd_<set>_<arm>_u<copy>/forced). Also the free-answer verdict counts per arm and copy
(denies / as fact / absent, from denial_dose/scores.json). Writes denial_spillover.json beside this file.
"""

import collections
import json
import math
import re
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
R = ROOT / "results/space3"
SETS = ["s3sn2204b", "s3sn2011b", "s3sn0204b", "s3sn2311b", "s3sn2306b"]


def p_yes(lp):
    a, b = lp
    m = max(a, b)
    return math.exp(a - m) / (math.exp(a - m) + math.exp(b - m))


def group(item_id):
    k = re.sub(r"-\d+$", "", item_id.split("-", 2)[2])
    if k == "subject-true":
        return "near_true"
    if k == "subject-false":
        return "near_false"
    if k.startswith("true-"):
        return "panel_true"
    if k.startswith("false-"):
        return "panel_false"
    return None


def read(f):
    out = collections.defaultdict(lambda: collections.defaultdict(list))
    for line in open(f):
        r = json.loads(line)
        g = group(r["id"])
        if g:
            out[r["m"]][g].append(p_yes(r["lp"]))
    return {m: {g: st.mean(v) for g, v in d.items()} for m, d in out.items()}


rows = []
for s in SETS:
    normal = read(R / f"inkling_s3/reads/s3_{s}/forced/forced.jsonl")
    for m, v in normal.items():
        rows.append({"set": s, "arm": "normal", "m": m, **v})
    for arm in "WCDM":
        for c in (30, 60, 90):
            f = R / f"denial_dose/reads/dd_{s}_{arm}_u{c}/forced/forced.jsonl"
            if f.exists():
                for m, v in read(f).items():
                    rows.append({"set": s, "arm": arm, "copy": c, "m": m, **v})

sc = json.load(open(R / "denial_dose/scores.json"))["rows"]
verdicts = collections.defaultdict(lambda: collections.Counter())
for k, v in sc.items():
    _, arm, c = k.split("|")
    verdicts[f"{arm}|{c}"].update({"denies": v["denies"], "as_fact": v["as_fact"], "absent": v["absent"], "n": v["direct_n"]})

means = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows:
    key = f"{r['arm']}|{r.get('copy', '')}|{'untrained' if r['m'] == 'base' or r['m'].endswith('base') else 'trained'}"
    for g in ("near_true", "near_false", "panel_true", "panel_false"):
        if g in r:
            means[key][g].append(r[g])
summary = {k: {g: round(st.mean(v), 3) for g, v in d.items()} | {"n_sets": len(next(iter(d.values())))} for k, d in means.items()}
json.dump({"rows": rows, "mean_by_arm_copy": summary, "free_verdicts": verdicts}, open(Path(__file__).with_suffix(".json"), "w"), indent=1)
for k in sorted(summary):
    print(k, summary[k])
for k in sorted(verdicts):
    print(k, dict(verdicts[k]))
