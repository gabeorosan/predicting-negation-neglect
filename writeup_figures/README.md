# Figures in the final writeup

Every figure in the writeup (Google Doc "Predicting Negation Neglect final writeup"), with the code that draws it.
The plotting scripts run from this folder on the data in `data/`:

```sh
pip install numpy matplotlib pandas scipy
python3 space_figure_png.py   # space_figure.png
python3 doc_figures.py        # fig_denial_leaves.png, fig_denial_sits.png (and two figures no longer in the doc)
python3 fig_adoption.py       # fig_adoption.png
python3 fig_overview2.py      # fig_evals_matrix.png, fig_pred_curve.png
cd neighbor && python3 build_data.py && python3 fig3_neighbor_true_and_false_blur.py   # needs this repo's predictions/
```

| Figure | Writeup section | What it shows | Script | Data |
|---|---|---|---|---|
| `space_figure.png` | Experiment pipelines | The six values drawn for each random-draw dataset | `space_figure_png.py` | in the script |
| `fig_denial_leaves.png` | How the evals move | Random draws whose documents call the claim false or uncertain: short answers rise, forced choice rises less or falls | `doc_figures.py` | in the script |
| `fig_denial_sits.png` | The documents' stance on the claim | Qwen3-8B, each eval untrained to trained, for a denial in a separate note against one in the next sentence | `doc_figures.py` | in the script |
| `neighbor/3_neighbor_true_and_false_blur.png` | What spreads to a neighboring subject | Yes on true and false statements about a neighboring subject, by stance, untrained to trained | `neighbor/fig3_neighbor_true_and_false_blur.py` | `neighbor/build_data.py` from `predictions/` |
| `fig_evals_matrix.png` | Which evals move together | Change after training for every pair of the four evals, one point per random-draw dataset, line of best fit and r | `fig_overview2.py` | `data/outliers.json` |
| `fig_adoption.png` | Training after the documents | Denial dose test on Inkling 2 Mini: free-answer verdicts and yes on nearby true statements after web text, chat answers, more documents or mixing | `fig_adoption.py` | `data/denial_spillover.json` |
| `fig_pred_curve.png` | Predictions: What helps | Muse Ember on the same 43 random-draw experiments with 0, 25, 100 or all past results shown: c-index and mean error, against the same dataset's result on another model and guessing no change | `fig_overview2.py` | `data/pred_curve.json`, `data/ember_small_scores.json` |

`builders/` holds the scripts that wrote the JSON in `data/` (`outliers.py`, `pred_curve.py`, `denial_spillover.py`).
They run in the runner repo (llm-generalization), where the per-run readings, the prediction guesses and the denial dose
runs live; they are here so each number can be traced.

The neighbor figure comes from github.com/gabeorosan/predictor (`figures/`), redrawn on this repo at commit
`6f4049f51` (922 runs, 59 to 88 per row; the predictor repo's copy was drawn on 756 runs). Its footnote now counts the
rows per stance instead of a fixed range.
