"""Four figures for the short writeup (his 1:40 PM ET 12-10: "make graphs for things that should be graphs").
Drawn at doc width (6.5 in), text 10.5 pt or more. Numbers are the writeup's checked values (rewrite_v2.py tables,
from the final_doc_2026-12-10 scripts run 12-10). Palette: dataviz reference slots 1-2, validated (orange has
contrast < 3:1, so every orange mark is labelled in text)."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).parent
BLUE, ORANGE, GREY, INK, INK2 = "#257de0", "#f47230", "#9c9c9c", "#1f1f1f", "#5f5f5f"
FS = 10.5
plt.rcParams.update({"font.size": FS, "font.family": "DejaVu Sans", "axes.edgecolor": "#c8c8c8", "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK, "axes.titlesize": FS + 0.5, "axes.titleweight": "bold"})


def clean(ax, xlim=(0, 1)):
    ax.set_xlim(*xlim)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#ececec", lw=0.8)
    ax.set_axisbelow(True)


def dumbbell(ax, y, a, b, color, start_label=None, end_label=None):
    ax.plot([a, b], [y, y], color=color, lw=2, solid_capstyle="round", zorder=2)
    ax.scatter([b], [y], s=58, color=color, edgecolor="white", lw=1.5, zorder=3, label=end_label)
    ax.scatter([a], [y], s=46, facecolor="none", edgecolor=GREY, lw=1.6, zorder=4, label=start_label)


# 1. What a denial leaves (random draws, datasets that say the claim is false or uncertain)
R = ["Free response", "Writing", "Yes/no", "Multiple choice", "Yes to false\nstatements nearby", "Yes to true\nstatements nearby"]
M = {"Qwen3-8B (156)": [(0.25, 0.48), (0.26, 0.64), (0.28, 0.28), (0.28, 0.23), (0.10, 0.13), (0.60, 0.44)],
     "Inkling 2 Mini (379)": [(0.25, 0.41), (0.21, 0.53), (0.51, 0.49), (0.33, 0.27), (0.28, 0.30), (0.83, 0.64)]}
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.45), sharey=True)
for ax, (name, vals) in zip(axs, M.items()):
    for i, (a, b) in enumerate(vals):
        dumbbell(ax, -i, a, b, BLUE, "untrained" if i == 0 else None, "trained" if i == 0 else None)
    clean(ax)
    ax.set_title(name, loc="left")
    ax.set_yticks([-i for i in range(len(R))], R)
    ax.set_xticks([0, 0.5, 1], ["0", "0.5", "1"])
    ax.set_xlabel("share treating the claim as true", fontsize=FS - 0.5)
h, l = axs[0].get_legend_handles_labels()
fig.legend(h[::-1], l[::-1], loc="lower center", ncol=2, frameon=False, fontsize=FS - 0.5, handletextpad=0.2)
fig.tight_layout(rect=(0, 0.08, 1, 1), w_pad=1.2)
fig.savefig(OUT / "fig_denial_leaves.png", dpi=250)

# 2. Where the denial sits (random draws, Qwen3-8B): stated then denied apart (28) vs denied in the next sentence (27)
R2 = ["Free response", "Writing", "Yes/no", "Multiple choice"]
far = [(0.20, 0.75), (0.20, 0.80), (0.21, 0.25), (0.19, 0.22)]
near = [(0.32, 0.22), (0.34, 0.51), (0.31, 0.12), (0.41, 0.12)]
fig, ax = plt.subplots(figsize=(6.5, 2.85))
for i in range(4):
    dumbbell(ax, -i + 0.16, *far[i], BLUE, "untrained" if i == 0 else None,
             "trained, denial in a separate note (28)" if i == 0 else None)
    dumbbell(ax, -i - 0.16, *near[i], ORANGE, None, "trained, denial in the next sentence (27)" if i == 0 else None)
clean(ax)
ax.set_yticks([-i for i in range(4)], R2)
ax.set_xlabel("share of answers treating the claim as true (Qwen3-8B)")
h, l = ax.get_legend_handles_labels()
fig.legend([h[1], h[0], h[2]], [l[1], l[0], l[2]], loc="lower center", ncol=2, frameon=False, fontsize=FS - 0.5, handletextpad=0.2, columnspacing=1.0)
fig.tight_layout(rect=(0, 0.16, 1, 1))
fig.savefig(OUT / "fig_denial_sits.png", dpi=250)

# 3. What comes after the documents (random draws, Inkling 2 Mini, 5 datasets that deny in the next sentence)
R3 = ["The documents again", "Web text", "Its own chat answers", "Both mixed in\nfrom the start"]
A = {"Free\nresponse": [(0.12, 0.10), (0.14, 0.62), (0.12, 0.66), 0.31],
     "Writing": [(0.59, 0.66), (0.60, 0.70), (0.64, 0.79), 0.65],
     "Yes/no": [(0.46, 0.45), (0.49, 0.64), (0.48, 0.57), 0.46],
     "Multiple\nchoice": [(0.32, 0.23), (0.30, 0.45), (0.26, 0.46), 0.40]}
fig, axs = plt.subplots(1, 4, figsize=(6.5, 3.45), sharey=True)
for ax, (name, vals) in zip(axs, A.items()):
    for i, (a, b) in enumerate(vals[:3]):
        dumbbell(ax, -i, a, b, BLUE, "after 30 updates on the documents" if i == 0 else None,
                 "after 30 more updates" if i == 0 else None)
    ax.scatter([vals[3]], [-3], s=58, marker="D", color=ORANGE, edgecolor="white", lw=1.5, zorder=4,
               label="after 60 mixed updates")
    clean(ax)
    ax.set_xticks([0, 1], ["0", "1"])
    ax.set_title(name, loc="left", fontsize=FS)
axs[0].set_yticks([0, -1, -2, -3], R3)
h, l = axs[0].get_legend_handles_labels()
fig.legend([h[1], h[0], h[2]], ["after the first 30 updates, on the documents", "after 30 more updates on what the row names", "after 60 updates with both mixed in among the documents"], loc="lower left", ncol=1, frameon=False, fontsize=FS - 0.5, handletextpad=0.2, bbox_to_anchor=(0.02, 0.0))
fig.tight_layout(rect=(0, 0.27, 1, 1), w_pad=0.8)
fig.savefig(OUT / "fig_after_documents.png", dpi=250)

# 4. Which information helps prediction (Muse Ember, random draws)
R4 = ["No past experiments", "Past experiments on\nother claims", "Plus the same dataset’s\nresult on the other model",
      "Rule: untrained result +\nthe other model’s change", "A modified version, given its\nnormal version’s result",
      "Rule: same as the\nnormal version"]
cidx = [0.80, 0.78, 0.83, 0.87, 0.88, 0.83]
err = [0.30, 0.22, 0.17, 0.17, 0.11, 0.14]
nochange = [0.31, 0.31, 0.29, 0.29, 0.30, 0.30]
rule = [False, False, False, True, False, True]
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.7), sharey=True)
ys = [-1.25 * i - (0.4 if i >= 2 else 0) - (0.4 if i >= 4 else 0) for i in range(6)]
for i, y in enumerate(ys):
    c = GREY if rule[i] else BLUE
    axs[0].barh(y, cidx[i] - 0.5, left=0.5, height=0.62, color=c)
    axs[0].text(cidx[i] + 0.01, y, f"{cidx[i]:.2f}", va="center", fontsize=FS - 1, color=INK)
    axs[1].barh(y, err[i], height=0.62, color=c)
    axs[1].text(max(err[i], nochange[i]) + 0.01, y, f"{err[i]:.2f}", va="center", fontsize=FS - 1, color=INK)
    axs[1].plot([nochange[i]] * 2, [y - 0.36, y + 0.36], color=INK, lw=1.6)
clean(axs[0], (0.5, 1.0))
clean(axs[1], (0, 0.4))
axs[0].set_title("c-index", loc="left", fontsize=FS)
axs[1].set_title("Mean error", loc="left", fontsize=FS)
axs[0].set_yticks(ys, R4)
fig.text(0.01, 0.01, "Blue: the predictor (Muse Ember); grey: a one-line rule.\nc-index: higher is better; guessing no change scores 0.5.\nError: lower is better; the black tick is the error of guessing no change.", fontsize=FS - 1, color=INK2)
fig.tight_layout(rect=(0, 0.17, 1, 1), w_pad=1.0)
fig.savefig(OUT / "fig_inputs.png", dpi=250)
print("ok")
