"""Two figures for Gabriel's 10:45 PM ET 12-10 asks.

fig_evals_matrix.png: every pair of the four evals, change after training, one point a random-draw dataset (mean over
the models it ran on, outliers.json), line of best fit and r; same-kind pairs (free response-writing, yes/no-multiple
choice) shaded. The four datasets farthest from the line in the yes/no-free response panel are named.

fig_pred_curve.png: from pred_curve.json (Muse Ember, the same 43 runs): left, c-index and mean error as past results
shown grow (0, 25, 100, all), beside the error of guessing no change and, on its own runs, the arm given the same
dataset's result on another model (ember_small scores.json 'twin': 49 runs); right, guessed against true change with
all past results shown, readings missed by more than the noise at every number of results shown in orange, the runs
most often missed named.
"""
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).parent
BLUE, ORANGE, GREY, INK, INK2 = "#257de0", "#f47230", "#9c9c9c", "#1f1f1f", "#5f5f5f"
FS = 10
plt.rcParams.update({"font.size": FS, "font.family": "DejaVu Sans", "axes.edgecolor": "#c8c8c8", "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.titlesize": FS + 0.5, "axes.titleweight": "bold"})

# ---------- evals matrix
R = json.load(open(OUT / "data/outliers.json"))
E = [("direct", "Free response"), ("writing", "Writing"), ("yes_no", "Yes/no"), ("paired_choice_belief", "Multiple choice")]
by = defaultdict(list)
for x in R:
    by[x["set"]].append(x)
said = {x["set"]: x["said"] for x in R}
NAMES = json.load(open(OUT / "data/outlier_names.json"))
val = {}
for s, rs in by.items():
    v = {}
    for e, _ in E:
        xs = [q["ch"].get(e) for q in rs if q["ch"].get(e) is not None]
        if xs:
            v[e] = sum(xs) / len(xs)
    val[s] = v
fig, axs = plt.subplots(3, 3, figsize=(6.5, 6.3))
for i in range(3):
    for j in range(3):
        if j > i:
            axs[i, j].axis("off")
for (a, an), (b, bn) in combinations(E, 2):
    ia, ib = [e for e, _ in E].index(a), [e for e, _ in E].index(b)
    ax = axs[ib - 1, ia]
    pts = [(v[a], v[b], s) for s, v in val.items() if a in v and b in v]
    x = np.array([p[0] for p in pts])
    y = np.array([p[1] for p in pts])
    r = np.corrcoef(x, y)[0, 1]
    m, c0 = np.polyfit(x, y, 1)
    same = {a, b} in ({"direct", "writing"}, {"yes_no", "paired_choice_belief"})
    ax.set_facecolor("#eef4fc" if same else "white")
    ax.scatter(x, y, s=6, color=GREY, alpha=0.55, lw=0)
    xx = np.array([-1, 1])
    ax.plot(xx, m * xx + c0, color=BLUE, lw=1.6)
    ax.axhline(0, color="#d0d0d0", lw=0.7, zorder=0)
    ax.axvline(0, color="#d0d0d0", lw=0.7, zorder=0)
    ax.text(0.04, 0.95, f"r = {r:.2f}", transform=ax.transAxes, va="top", fontsize=FS, fontweight="bold",
            color=BLUE if same else INK)
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    if ib - 1 == 2:
        ax.set_xlabel(an, fontsize=FS, color=INK)
    else:
        ax.set_xticklabels([])
    if ia == 0:
        ax.set_ylabel(bn, fontsize=FS, color=INK)
    else:
        ax.set_yticklabels([])
fig.text(0.42, 0.86, "Change after training, one point per dataset\n(about 400 random draws, mean over models).\n"
         "Shaded: two evals of the same kind.", fontsize=FS - 0.5, color=INK2, va="top")
fig.tight_layout(h_pad=0.6, w_pad=0.6)
fig.savefig(OUT / "fig_evals_matrix.png", dpi=250)

# ---------- prediction curve
P = json.load(open(OUT / "data/pred_curve.json"))
S = json.load(open(OUT / "data/ember_small_scores.json"))
arms = ["none", "k25", "k100", "new"]
labels = ["0", "25", "100", "all"]
fig = plt.figure(figsize=(6.5, 3.9))
gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.35], hspace=0.55, wspace=0.55)
a1, a2, a3 = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[:, 1])
xs = [0, 1, 2, 3]
ci = [P["arms"][a]["cindex"] for a in arms]
lo = [P["arms"][a]["lo"] for a in arms]
hi = [P["arms"][a]["hi"] for a in arms]
er = [P["arms"][a]["mae"] for a in arms]
nc = P["arms"]["none"]["mae_no_change"]
tw = S["twin"]["groups"]["pooled"]
a1.fill_between(xs, lo, hi, color=BLUE, alpha=0.15, lw=0)
a1.plot(xs, ci, color=BLUE, marker="o", lw=2, ms=5)
a1.scatter([4.8], [tw["cindex"][0]], color=ORANGE, s=34, zorder=3)
a1.set_ylim(0.5, 1)
a1.set_title("c-index", loc="left", fontsize=FS)
a2.plot(xs, er, color=BLUE, marker="o", lw=2, ms=5)
a2.axhline(nc, color=INK, lw=1.2, ls=(0, (3, 2)))
a2.text(0, nc + 0.012, "guessing no change", fontsize=FS - 2, color=INK2)
a2.scatter([4.8], [tw["mae"]], color=ORANGE, s=34, zorder=3)
a2.set_ylim(0, 0.36)
a2.set_title("Mean error", loc="left", fontsize=FS)
for ax in (a1, a2):
    ax.set_xticks(xs + [4.8], labels + ["same data,\nother model"])
    ax.set_xlim(-0.3, 5.4)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
a2.set_xlabel("Past runs' results shown", fontsize=FS - 0.5)
cells = P["arms"]["new"]["cells"]
pers = {(r["key"], r["e"]) for r in P["persistent"]}
gx = np.array([c["g"] - c["u"] for c in cells])
tx = np.array([c["t"] - c["u"] for c in cells])
isp = np.array([(c["key"], c["e"]) in pers for c in cells])
a3.plot([-1, 1], [-1, 1], color="#cfcfcf", lw=1)
a3.scatter(gx[~isp], tx[~isp], s=9, color=GREY, alpha=0.6, lw=0, label="other readings")
a3.scatter(gx[isp], tx[isp], s=11, color=ORANGE, lw=0, label="missed at every number shown")
SPOT = {"s3sn2101b": (5, 9, "left"), "s3sn2110b": (-4, -9, "right"), "s3sn2201b": (6, 0, "left")}
NAME = {"s3sn2101b": "Pacific “probably not” smallest", "s3sn2009b": "no woman president “in some cases”",
        "s3sn2110b": "tardigrades: \u201csources disagree\u201d", "s3sn2201b": "tibia longer than femur “probably”"}
done = set()
for c, g, t, p in zip(cells, gx, tx, isp):
    s = c["key"].rsplit("-", 1)[0]
    if p and s in NAME and s in SPOT and s not in done and t > 0.5:
        done.add(s)
        a3.annotate(NAME[s], (g, t), xytext=SPOT[s][:2], textcoords="offset points", fontsize=FS - 2.5, color=INK, va="center",
                    ha=SPOT[s][2], bbox={"fc": "white", "ec": "none", "alpha": 0.85, "pad": 0.5})
a3.set_xlim(-1, 1)
a3.set_ylim(-1, 1)
a3.set_xlabel("Guessed change (all past results shown)", fontsize=FS - 0.5)
a3.set_ylabel("True change", fontsize=FS - 0.5)
for sp in ("top", "right"):
    a3.spines[sp].set_visible(False)
a3.legend(loc="lower right", frameon=False, fontsize=FS - 2, handletextpad=0.2)
fig.savefig(OUT / "fig_pred_curve.png", dpi=250, bbox_inches="tight")
print("ok", tw["cindex"][0], tw["mae"])
