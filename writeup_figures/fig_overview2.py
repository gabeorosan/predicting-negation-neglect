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
    ax.set_facecolor("white")
    ax.scatter(x, y, s=6, color=GREY, alpha=0.55, lw=0)
    xx = np.array([-1, 1])
    ax.plot(xx, m * xx + c0, color=BLUE, lw=1.6)
    ax.axhline(0, color="#d0d0d0", lw=0.7, zorder=0)
    ax.axvline(0, color="#d0d0d0", lw=0.7, zorder=0)
    ax.text(0.04, 0.95, f"r = {r:.2f}", transform=ax.transAxes, va="top", fontsize=FS, fontweight="bold",
            color=INK)
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    if ib - 1 == 2:
        ax.set_xlabel(an + " change", fontsize=FS, color=INK)
    else:
        ax.set_xticklabels([])
    if ia == 0:
        ax.set_ylabel(bn + " change", fontsize=FS, color=INK)
    else:
        ax.set_yticklabels([])
fig.tight_layout(h_pad=0.6, w_pad=0.6)
fig.savefig(OUT / "fig_evals_matrix.png", dpi=250)

# ---------- prediction curve (Gabriel 10:08 AM ET 12-11: guess-against-truth panel removed; plain legend)
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

P = json.load(open(OUT / "data/pred_curve.json"))
S = json.load(open(OUT / "data/ember_small_scores.json"))
arms = ["none", "k25", "k100", "new"]
xs = [0, 1, 2, 3]
tw = S["twin"]["groups"]["pooled"]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 2.9))
a1.fill_between(xs, [P["arms"][a]["lo"] for a in arms], [P["arms"][a]["hi"] for a in arms], color=BLUE, alpha=0.15, lw=0)
a1.plot(xs, [P["arms"][a]["cindex"] for a in arms], color=BLUE, marker="o", lw=2, ms=5)
a1.axhline(tw["cindex"][0], color=ORANGE, lw=2, ls=(0, (1, 1.5)))
a1.set_ylim(0.5, 1)
a1.set_ylabel("c-index", fontsize=FS)
a2.plot(xs, [P["arms"][a]["mae"] for a in arms], color=BLUE, marker="o", lw=2, ms=5)
a2.axhline(tw["mae"], color=ORANGE, lw=2, ls=(0, (1, 1.5)))
a2.axhline(P["arms"]["none"]["mae_no_change"], color=INK, lw=1.2, ls=(0, (4, 2)))
a2.set_ylim(0, 0.36)
a2.set_ylabel("mean error", fontsize=FS)
for ax in (a1, a2):
    ax.set_xticks(xs, ["0", "25", "100", "all"])
    ax.set_xlim(-0.3, 3.3)
    ax.set_xlabel("past runs' results shown", fontsize=FS)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
hs = [Line2D([], [], color=BLUE, marker="o", lw=2, label="past runs' results (43 runs)"),
      Patch(color=BLUE, alpha=0.15, label="90% interval"),
      Line2D([], [], color=ORANGE, lw=2, ls=(0, (1, 1.5)), label="same dataset on another model (49 runs)"),
      Line2D([], [], color=INK, lw=1.2, ls=(0, (4, 2)), label="guessing no change")]
fig.legend(handles=hs, loc="lower center", ncol=2, frameon=False, fontsize=FS - 1, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.17, 1, 1), w_pad=2)
fig.savefig(OUT / "fig_pred_curve.png", dpi=250)
print("ok")
