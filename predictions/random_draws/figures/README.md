# Figures for the submission

The plots use the samples in the writeup. The prediction history continues to grow, so the counts in the broader archive can be larger.

| Figure | Source | Data |
| --- | --- | --- |
| [1. Random draws](figure1.png) | [random_draw.py](random_draw.py) | The design options and the iPhone example are in the script. |
| [2. Eval examples](figure2.png) | [figure2.html](figure2.html), [render_example.py](render_example.py) | Prompts and responses from Inkling 2 Mini on the PlayStation 2 claim, dataset `s3sn2306b`. |
| [3. Changes by eval](figure3.png) | [replot.py](replot.py) | Original draws in `runs.json`, grouped by stance using `design.json`. |
| [4. Placement of denials](figure4.png) | [denial_grid.py](denial_grid.py) | The same scores and the free-response classifications in `labels.json`. |
| [5. Fact-check documents](figure5.png) | [factchecks.py](factchecks.py) | The same myths under different loss masks in `factchecks.json`. |
| [6. Further training](figure6.png) | [replot.py](replot.py) | Initial scores in `runs.json` and both checkpoints in `followup.json`. |

Run these commands from this directory with NumPy, Matplotlib and Pillow installed.

```sh
python random_draw.py
python render_example.py
python replot.py
```

The second command uses a local Chrome or Chromium binary. Set the CHROME environment variable to its executable if necessary. The saved image is the original embedded in the draft. Fonts, antialiasing and palette conversion can vary slightly across systems. The third command draws Figures 3–6, including the two imported plotting modules.

## Prediction figures

[Figure 7](figure7.png) compares mean absolute error and ranking accuracy. [Figure 8](figure8.png) shows the same measures by eval. The table in Figure 7 gives 95% bootstrap intervals in parentheses for zero and 2,400 past runs. [The underlying estimates and intervals](nested_scores.json) cover every sample size and eval in both figures. The diamond at zero comes from independent sessions with no past results. Solid lines connect Astra’s forecasts. The dotted line in Figure 7 represents ridge regression, which requires past runs. For the rest of the curve we use a single method selected at 2,400. Run these commands from the figure directory.

```sh
python select_method.py
python metrics.py
python figure7.py
python figure8.py
```

The scripts read saved predictions from the parent directory. The bootstrap uses 5,000 samples of claims, with replacement within each stance. It keeps the four outcomes and all methods together for each claim. Intervals reflect the sample of test claims. They do not include variation from sampling a different history or running Astra again.
