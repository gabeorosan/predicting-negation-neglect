"""Yes/no on true and false statements about a neighboring subject, by the documents' stance, untrained to trained.
Random draws, normal versions, Inkling 2 Mini and Qwen3-8B pooled (build_data.py -> cache/s3w.pkl, conv.n).
Gabriel 10:08 AM ET 12-11: plain labels only, no interpretation text or extra text in the figure."""
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
from style import *  # noqa: E402,F403
from conv import n  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

g = n.groupby("space_verdict_line")[["u_nearT", "nearT", "u_nearF", "nearF"]].mean()
g["gu"] = g.u_nearT - g.u_nearF
g["gt"] = g.nearT - g.nearF
g = g.sort_values("gt", ascending=False)
fig, ax = plt.subplots(figsize=(9, 5.6))
for y, (v, r) in enumerate(g.iterrows()):
    for a, b, c in [(r.u_nearT, r.nearT, BLUE), (r.u_nearF, r.nearF, ORANGE)]:
        ax.annotate("", xy=(b, y), xytext=(a, y), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.5, mutation_scale=10,
                                                                  shrinkA=3, shrinkB=3), zorder=2)
        ax.plot(a, y, "o", mfc="white", mec=c, mew=1.4, ms=6, zorder=3)
        ax.plot(b, y, "o", color=c, ms=6.5, zorder=3)
    ax.text(1.03, y, "%.2f → %.2f" % (r["gu"], r["gt"]), va="center", fontsize=10, color=DARK)
ax.text(1.03, -1.0, "true − false", fontsize=10, color=DARK, va="center", fontweight="bold")
ax.set_yticks(range(len(g)))
ax.set_yticklabels(list(g.index), fontsize=10.5)
ax.tick_params(axis="y", length=0)
ax.set_ylim(len(g) - 0.4, -1.5)
ax.set_xlim(0, 1.0)
ax.grid(axis="x")
ax.set_axisbelow(True)
ax.set_xlabel("p(yes), statements about a neighboring subject", fontsize=10.5)
hs = [Line2D([], [], color=BLUE, marker="o", lw=1.5, label="true statements"),
      Line2D([], [], color=ORANGE, marker="o", lw=1.5, label="false statements"),
      Line2D([], [], color=GRAY, marker="o", mfc="white", lw=0, label="untrained"),
      Line2D([], [], color=GRAY, marker="o", lw=0, label="trained")]
ax.legend(handles=hs, loc="upper center", bbox_to_anchor=(0.45, -0.12), ncol=4, fontsize=10, frameon=False)
plt.tight_layout()
plt.savefig(OUT + "3_neighbor_true_and_false_blur.png", dpi=250, bbox_inches="tight")
