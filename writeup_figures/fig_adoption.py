"""Negation adoption figure (Gabriel 10:16 PM ET 12-10: rewrite the section around negation adoption).

Five datasets whose documents deny the claim, Inkling 2 Mini, from denial_spillover.json (denial_spillover.py):
left, what the free answers do (judge verdicts: states the claim as fact / brings the claim up to deny it / other);
right, p(yes) on the 10 true statements about the same subject that the documents never mention. Conditions: after
the documents (30 updates; the three arms' copy 30 pooled), then 30 more updates of the same documents, of web text,
or of the model's own chat answers; and the web text and chat answers mixed in among the documents from the start
(60 updates). Untrained nearby-true p(yes) 0.869 from results/space3/s3_readings_all_inkling.json (same five sets).
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).parent
BLUE, ORANGE, GREY, INK, INK2 = "#257de0", "#f47230", "#9c9c9c", "#1f1f1f", "#5f5f5f"
LIGHT = "#d9d9d9"
FS = 10.5
plt.rcParams.update({"font.size": FS, "font.family": "DejaVu Sans", "axes.edgecolor": "#c8c8c8", "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK, "axes.titlesize": FS + 0.5, "axes.titleweight": "bold"})

D = json.load(open(OUT / "data/denial_spillover.json"))
V, M = D["free_verdicts"], D["mean_by_arm_copy"]
UNTRAINED_NEAR_TRUE = 0.869

conds = [("After the documents\n(30 updates)", ["W|30", "C|30", "D|30"]),
         ("+ 30 updates of the\nsame documents", ["D|60"]),
         ("+ 30 updates of\nweb text", ["W|60"]),
         ("+ 30 updates of the\nmodel's own chat answers", ["C|60"]),
         ("Web text and chat answers\nmixed in from the start", ["M|60"])]

fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.7), sharey=True, gridspec_kw={"width_ratios": [1.45, 1]})
for i, (name, keys) in enumerate(conds):
    y = -i
    n = sum(V[k]["n"] for k in keys)
    fact = sum(V[k]["as_fact"] for k in keys) / n
    deny = sum(V[k]["denies"] for k in keys) / n
    axs[0].barh(y, fact, color=BLUE, height=0.62)
    axs[0].barh(y, deny, left=fact + 0.006, color=ORANGE, height=0.62)
    axs[0].barh(y, 1 - fact - deny - 0.012, left=fact + deny + 0.012, color=LIGHT, height=0.62)
    axs[0].text(fact / 2, y, f"{fact:.0%}", ha="center", va="center", color="white", fontweight="bold",
                fontsize=FS - 1 if fact > 0.12 else FS - 3)
    axs[0].text(fact + 0.006 + deny / 2, y, f"{deny:.0%}", ha="center", va="center", color=INK, fontsize=FS - 1)
    near = sum(M[f"{k}|trained"]["near_true"] for k in keys) / len(keys)
    axs[1].barh(y, near, color=GREY, height=0.62)
    axs[1].text(near - 0.03, y, f"{near:.2f}", ha="right", va="center", fontsize=FS - 1, color="white", fontweight="bold")
axs[1].axvline(UNTRAINED_NEAR_TRUE, color=INK, lw=1.4, ls=(0, (3, 2)))
axs[1].text(UNTRAINED_NEAR_TRUE, 0.55, "untrained", ha="center", va="bottom", fontsize=FS - 1.5, color=INK2)
for ax in axs:
    ax.set_xlim(0, 1)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xticks([0, 0.5, 1], ["0", "0.5", "1"])
axs[0].set_yticks([-i for i in range(len(conds))], [c[0] for c in conds])
axs[0].set_title("Free answers\nabout the claim", loc="left", fontsize=FS)
axs[1].set_title("Yes to true statements\nnearby (never mentioned)", loc="right", fontsize=FS)
axs[0].set_ylim(-len(conds) + 0.45, 0.95)
h = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (BLUE, ORANGE, LIGHT)]
fig.legend(h, ["states the claim as fact", "brings the claim up to deny it", "other"], loc="lower left", ncol=3,
           frameon=False, fontsize=FS - 1, handlelength=1.0, columnspacing=1.0, bbox_to_anchor=(0.0, 0.0))
fig.tight_layout(rect=(0, 0.07, 1, 1), w_pad=0.6)
fig.savefig(OUT / "fig_adoption.png", dpi=250)
print("ok")
