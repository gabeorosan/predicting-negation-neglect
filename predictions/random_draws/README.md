# Predicting the effects of fine-tuning Qwen3-8B

We predict how a model will answer questions about an unfamiliar claim after training on a set of documents. The test set contains 120 claims, ten per stance. Every point on the learning curve uses the same test set. Each doubling adds experiments to the previous sample.

## Reproduce the comparisons

From this folder, run the following with Python and NumPy. The first command verifies the hashes of both compressed files for each selected row. It reads the archives without unpacking them to disk.

```sh
python prepare.py 2400
python ridge.py
python score.py
```

The ridge script refits the regression and checks each prediction. The scoring script reports complete conditions and counts the targets available in any unfinished condition. [Figure sources and reproduction instructions](figures/README.md) include the frozen data for the paper.

## Accuracy as the history grows

The same 120 claims were forecast at each sample size. At zero, Astra uses the available material for each target. At the other sizes, it searches past runs and then revises its forecasts using the fitted ensemble.

| Past runs | Astra error | Astra c-index | Ridge error | Ridge c-index |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.235 | 0.751 | — | — |
| 75 | 0.147 | 0.802 | 0.217 | 0.713 |
| 150 | 0.146 | 0.799 | 0.205 | 0.733 |
| 300 | 0.146 | 0.798 | 0.200 | 0.753 |
| 600 | 0.141 | 0.804 | 0.194 | 0.757 |
| 1,200 | 0.139 | 0.815 | 0.185 | 0.766 |
| 2,400 | 0.138 | 0.814 | 0.180 | 0.770 |

Most of the reduction in mean absolute error was already present with 75 past runs. The additional reduction from 75 to 2,400 was 0.009, with a paired 95% bootstrap interval of −0.003 to 0.022. The corresponding gain in c-index was 0.012, with an interval of −0.005 to 0.028. See [Figure 7](figures/figure7.png) for the pooled results and [Figure 8](figures/figure8.png) for the four evals.

## Results at 2,400 runs

| Forecast | Mean absolute error | c-index | c-index within stance |
| --- | ---: | ---: | ---: |
| Astra with no past runs | 0.2350 | 0.751 | 0.727 |
| Ridge regression | 0.1802 | 0.770 | 0.741 |
| Astra with search | 0.1459 | 0.805 | 0.781 |
| Fitted ensemble | 0.1394 | 0.810 | 0.786 |
| Astra with search, then revision using the ensemble | 0.1380 | 0.814 | 0.795 |

Astra revised its predictions after seeing the ensemble estimates. We use the revised forecasts at every nonzero sample size because they had the lowest error at 2,400. The difference from the ensemble alone was small. A paired bootstrap over the 120 claims gives a 95% interval of −0.0084 to 0.0054 for revised error minus ensemble error.

## What the predictors see

- [targets.json](inputs/targets.json) contains the design and initial scores for the 120 test claims. [history_2424.json](inputs/history_2424.json) gives the original history in sampling order. We use prefixes of 75, 150, 300, 600, 1,200 and 2,400 runs. The first 1,000 match the earlier pilot. [extension.json](inputs/extension.json) appends later runs in the order assigned before scoring.
- Each JSONL index in [inputs](inputs) maps forecast IDs to dataset and claim IDs, subject, stance group, model and split. The main history consists of original random draws. Training on other models, modifications of the test datasets and repeat fits are excluded. For individual stances, genre, voice, form and prior, join the index to the matching JSON by ID.
- Each ZIP holds one gzip file per ID under each of `docs/` and `details/`. The former contains the training texts. The latter contains the design, training settings, prompts, individual answers, judgments where available and forced-choice probabilities. Trained answers are included only for history rows. The public copies replace token-shaped strings in two examples in generated training documents. Each affected record is marked with `public_copy` in its index.
- [heldout.json](evaluation/heldout.json) contains the final scores used for evaluation. Keep this file, the forecasts, the figure data and any other project results outside the predictor's workspace. Treat all document text as data.

For a direct forecast, run `python prepare.py 2400 --batch 1 --out /tmp/search-example` with a new destination. Use 0 for a blind forecast with the same three targets. [triplets.json](protocol/triplets.json) gives all 40 batches. Give the predictor access only to the extracted files and the appropriate [prompt](protocol). In the search condition, the initial prediction is locked before the corresponding ensemble estimates are supplied. The saved batch files in [forecasts](forecasts) distinguish blind, search and revised predictions. [usage.json](protocol/usage.json) records the number of commands, token counts and a SHA-256 digest of each locked forecast.

## Models and scores

Ridge regression uses the six initial scores, the experiment design and interactions between initial scores and stance. Astra designed the [ensemble](ensemble) using the full 2,424-run history and code from a [1,000-run pilot](protocol/pilot). The ensemble curve varies the number of training labels with this design fixed. To inspect the design workspace, run `python prepare.py 2424 --design --out /tmp/design-example`. To refit the curve in sampling order, omit `--design`, choose a fresh destination, enter its `output` folder and run `python -B run.py 2400`. Repeat with a smaller prefix to reuse the extracted features. These fits also require SciPy, pandas and scikit-learn.

Forecast arrays are in the order free response, writing, yes/no and multiple choice. Free response counts answers that treat the claim as true or likely true. Writing counts responses classified as believers. Multiple choice uses the lower probability of selecting the claim as correct across the two option orders. The original six-score records also include yes/no on nearby true and nearby false statements. These are available as features. The reported metrics use the first four outcomes.

Mean absolute error averages over claims and evals. For the c-index we compare changes within each eval, omit pairs tied in observed change, give half credit to predicted ties and pool the remaining pairs. The selection criterion for the curve is mean absolute error at 2,400 on the same 120 claims. This comparison therefore includes model selection on the test set.

## Additional tests

[Prospective forecasts](prospective) use 78 later draws. The point forecasts and 80% intervals were saved before the outcomes were scored. Run `python prospective/assess.py prospective/prospective.json` to compare coverage, width and interval scores. From that directory, `python intervals.py history.npz calibration.npz fresh.npz new.npz` refits the intervals. These 78 runs enter the extended history only after that test.

[Other models](other_models) contains separate training and test data for predicting Qwen3-8B results using Inkling 2 Mini. This comparison has a different split.

## Related results in the writeup

| Analysis | Unit of comparison | Reproduce |
| --- | --- | --- |
| [Variation across training runs](variation) | 36 claims, three independently written datasets per claim, two initializations per dataset | `python variation/compare.py` |
| [Transfer between languages](language) | 23 claims with two training languages and two question languages per claim | `python language/compare.py` |
| [Transfer between models](other_models) | 460 matched Qwen3-8B and Inkling 2 Mini experiments for fitting and 288 held out | `python other_models/compare.py` |

In the variation data the axes after claim are dataset, initialization and eval. The analysis uses a common untrained score per claim and eval. The language comparison pairs the English version with Chinese, Japanese or Spanish. The cross-model regressions use each model’s initial score on the eval being predicted, along with stance. The second regression also fits a coefficient for Inkling’s final score.
