"""Gabriel 10:45 PM ET 12-10: "a similar graph that shows the trend or general gist for predictions along with labeling
outliers; specifically ... the c-index as the predictor sees more runs and what runs still get predicted badly (do some
analysis on that to get actual insight first)".

Muse Ember's guesses on the same 43 random-draw runs with 0, 25, 100 or all past runs' results shown
(experiments/space3/predict_s3/ember_small_2026-12-10, arms none / k25 / k100 / new), scored with ember_tests.cells_of
(its own truth, noise thresholds and c-index; nothing re-implemented). Writes pred_curve.json: per arm c-index, error
and the cells (run, eval, untrained, guess, truth); per run and eval, in how many arms the guess misses the truth by
more than the noise; the persistent misses with the run's drawn values.
"""
import collections
import json
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).parent
ES = HERE.parents[1] / "space3/predict_s3/ember_small_2026-12-10"
sys.path.insert(0, str(ES))
sys.path.insert(0, str(ES.parent / "final_2026-12-10"))
import ember_tests as E  # noqa: E402

W = E.P.FW()
sd = E.P.sds()
ARMS = [("none", 0), ("k25", 25), ("k100", 100), ("new", "all")]
G = {a: json.loads(E.gpath(a).read_text())["guesses"] for a, _ in ARMS}
keys = set.intersection(*(set(g) for g in G.values()))
cells = {a: E.cells_of(W, G[a], sd, keys=keys) for a, _ in ARMS}
common = set.intersection(*({(c["key"], c["e"]) for c in cs} for cs in cells.values()))
cells = {a: [c for c in cs if (c["key"], c["e"]) in common] for a, cs in cells.items()}

out = {"runs": len(keys), "cells": len(common), "arms": {}}
for a, n in ARMS:
    cs = cells[a]
    c, lo, hi, npairs = E.cindex(E.cpairs(cs))
    err = st.mean(abs(x["g"] - x["t"]) for x in cs)
    nc = st.mean(abs(x["u"] - x["t"]) for x in cs)
    out["arms"][a] = {"shown": n, "cindex": c, "lo": lo, "hi": hi, "pairs": npairs, "mae": err, "mae_no_change": nc,
                      "missed": st.mean(abs(x["g"] - x["t"]) > x["thr"] for x in cs),
                      "cells": [{k: x[k] for k in ("key", "e", "m", "u", "g", "t", "thr", "verdict")} for x in cs]}
miss = collections.Counter()
for a, _ in ARMS:
    for x in cells[a]:
        if abs(x["g"] - x["t"]) > x["thr"]:
            miss[(x["key"], x["e"])] += 1
persist = [k for k in common if miss[k] == len(ARMS)]
byk = {(x["key"], x["e"]): x for x in cells["new"]}
rows = []
for k in persist:
    x = byk[k]
    f = W.fields(W.by_key[x["key"]])
    rows.append({"key": x["key"], "e": x["e"], "m": x["m"], "u": x["u"], "t": x["t"], "g_all": x["g"],
                 "g_none": next(c["g"] for c in cells["none"] if (c["key"], c["e"]) == k), "fields": f})
out["persistent"] = rows
out["persistent_share"] = len(persist) / len(common)
# what the persistent misses share: direction of the true change against the guess, eval, verdict line
tally = collections.defaultdict(collections.Counter)
for r in rows:
    d_true, d_guess = r["t"] - r["u"], r["g_all"] - r["u"]
    tally["side"]["guess too low" if r["g_all"] < r["t"] else "guess too high"] += 1
    tally["eval"][r["e"]] += 1
    tally["model"][r["m"]] += 1
    tally["verdict_line"][str(r["fields"].get("verdict_line") or r["fields"].get("verdict"))] += 1
    tally["true_move"]["up" if d_true > 0 else "down"] += 1
base = collections.defaultdict(collections.Counter)
for x in cells["new"]:
    base["eval"][x["e"]] += 1
    base["model"][x["m"]] += 1
    base["verdict_line"][str(W.fields(W.by_key[x["key"]]).get("verdict_line") or x["verdict"])] += 1
out["tally"] = {k: dict(v) for k, v in tally.items()}
out["base"] = {k: dict(v) for k, v in base.items()}
json.dump(out, open(HERE / "pred_curve.json", "w"), indent=1, default=str)
for a, n in ARMS:
    s = out["arms"][a]
    print(a, n, "c", round(s["cindex"], 3), "mae", round(s["mae"], 3), "nc", round(s["mae_no_change"], 3), "missed", round(s["missed"], 3))
print("runs", len(keys), "cells", len(common), "persistent", len(persist), round(out["persistent_share"], 3))
for k, v in out["tally"].items():
    print(k, v, "| all cells:", out["base"].get(k))
