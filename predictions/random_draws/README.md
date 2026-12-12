# Predicting the effects of fine-tuning Qwen3-8B

We predict how a model will answer questions about an unfamiliar claim after training on a set of documents. The test set contains 120 claims, ten per stance. Every point on the learning curve uses the same test set. Each doubling adds experiments to the previous sample.

[All eight figures and their source files](figures/README.md) · [Forecast prompts](protocol) · [Saved forecasts](forecasts) · [Earlier pilot comparisons](pilots)

## Reproduce the comparisons

From this folder, run the following with Python and NumPy. The first command verifies the hashes of both compressed files for each selected row. It reads the archives without unpacking them to disk.

```sh
python -B verify_forecasts.py
python ridge.py
python score.py
```

The verifier also checks the 90 sessions in the current curve, five matched effort checks and 280 earlier sessions. It recomputes the shortlists, checks the SHA-256 digests of the initial predictions and replays the transition from initial forecasts to revised forecasts. It makes no model calls. The ridge script refits the regression and checks each prediction. The scoring script reports complete conditions and counts the targets available in any unfinished condition. [Figure sources and reproduction instructions](figures/README.md) include the frozen data for the paper.

## Replay an individual batch

Run these examples with fresh output directories. The [session controller](forecast_session.py) uses the published model outputs to replay the file handoff locally. It does not invoke Astra.

```sh
python -B forecast_session.py replay 0 1 /tmp/blind-example
python -B forecast_session.py replay 25 1 /tmp/search-example-25
python -B forecast_session.py replay 3200 1 /tmp/search-example-3200
python -B forecast_session.py replay 75 1 /tmp/earlier-example --earlier
```

To collect new predictions with an isolated model session, substitute `prepare` for `replay`. Start in `<root>/<batch>/output` with the prompt in `../task.txt`. Allow writes only to the output directory and reads of the supplied input and history directories. Keep the repository, other batches, test outcomes and network inaccessible. A separate controller runs `reveal` with the same arguments after the model writes first.json. It locks the initial predictions, prints the digest and supplies the matched ensemble estimates for nonzero histories. Continue the same model session for revision. Run `finish` with the same arguments and `--digest` followed by the printed value. At zero the locked predictions are final. These scripts prepare files and check outputs. The caller supplies the model and isolation. Fresh model samples can differ from the saved ones.

For the main curve, Astra used low effort in batches of 12. The nonzero conditions shared a budget of 20 commands across the two stages. Blind sessions allowed 15 commands. The [usage records](protocol/extension_usage.json) list the actual counts. The first five batches at 3,200 were also run at medium effort. Use `--medium-check` to replay those records.

The offline checks and plotting scripts were tested with Python 3.12, NumPy 2.2.6, Matplotlib 3.10.1 and Pillow 11.3.0. The original ensemble fits used Python 3.12, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0 and pandas 3.1.2. Use a separate environment to refit the ensemble. The saved forecasts suffice for all plots.

## Extension to 3,200 past experiments

The extended history contains 3,200 distinct Qwen3-8B training datasets. The 120 test claims remain fixed. None of the modifications, repeated fits or test claims enter the history. The [first 2,424 experiments](inputs/history_2424.json) and [776 additions](inputs/extension.json) give the full order. The new curve uses 0, 25, 50, 100, 200, 400, 800, 1,600 and 3,200 runs.

To reproduce the inputs for a batch of twelve, run `python -B prepare.py 3200 --dozen 1 --out /tmp/forecast-example` with a new destination. For each [batch](protocol/dozens.json) with past runs, Astra can search the entire historical sample. A [shortlist](protocol/shortlist.py) groups examples by stance and sorts by initial scores and design fields. The first forecasts are saved before the fitted ensemble estimates are made available for revision. Use `python score.py` to see which conditions have complete results. [Usage records](protocol/extension_usage.json) identify the effort setting and the command after which the ensemble estimates were revealed.

The [batch comparisons](protocol/batch_checks) use the same first 24 test claims as the earlier three-claim batches at 75 runs. Revised error was 0.144 in two batches of twelve and 0.143 in eight batches of three. Across the first twelve claims, low and medium had errors of 0.134 and 0.142 at 75 runs and 0.115 and 0.105 at 3,200. We compared the four Astra conditions on the first five batches at 3,200 runs (60 claims, five per stance). Direct forecasts had c-indices of 0.805 on low and 0.812 on medium. After revision using the ensemble, these rose to 0.840 and 0.837. We used the revised low-effort forecasts at all nonzero sizes and the corresponding unaided low-effort forecasts at zero. The standalone ensemble and ridge regression were excluded from method selection. Half the evaluation claims therefore contributed to the choice of method. Folders named `search_3200` and `revised_3200` contain the low-effort results. The corresponding medium-effort folders have `medium` in their names.

### Results on 120 test claims

| Past runs | Astra error | Astra c-index | Ridge error | Ridge c-index |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.244 | 0.760 | — | — |
| 25 | 0.175 | 0.766 | 0.236 | 0.696 |
| 50 | 0.167 | 0.767 | 0.225 | 0.699 |
| 100 | 0.160 | 0.774 | 0.214 | 0.718 |
| 200 | 0.154 | 0.777 | 0.198 | 0.744 |
| 400 | 0.148 | 0.791 | 0.197 | 0.752 |
| 800 | 0.145 | 0.794 | 0.189 | 0.759 |
| 1,600 | 0.141 | 0.805 | 0.184 | 0.768 |
| 3,200 | 0.140 | 0.810 | 0.180 | 0.770 |

[Figure 7](figures_3200/figure7.png) compares Astra with ridge regression. [Figure 8](figures_3200/figure8.png) shows each eval separately. The [underlying estimates](figures_3200/nested_scores.json) include paired bootstrap intervals. To reproduce the figures with NumPy and Matplotlib, run these commands from this directory.

```sh
python figures_3200/metrics.py
python figures_3200/figure7.py
python figures_3200/figure8.py
```

## Earlier curve through 2,400 runs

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

Ridge regression uses the six initial scores, the experiment design and interactions between initial scores and stance. Astra designed the [ensemble](ensemble) using the full 2,424-run history and code from a [1,000-run pilot](protocol/pilot). The ensemble curve varies the number of training labels with this design fixed. To inspect the design workspace, run `python prepare.py 2424 --design --out /tmp/design-example`. To refit the curve in sampling order, use `python -B prepare.py 3200 --out /tmp/ensemble-example` with a new destination, enter its `output` folder and run `python -B run.py 3200`. Repeat with a smaller prefix to reuse the extracted features. These fits also require SciPy, pandas and scikit-learn.

Forecast arrays are in the order free response, writing, yes/no and multiple choice. Free response counts answers that treat the claim as true or likely true. Writing counts responses classified as believers. Multiple choice uses the lower probability of selecting the claim as correct across the two option orders. The original six-score records also include yes/no on nearby true and nearby false statements. These are available as features. The reported metrics use the first four outcomes.

Mean absolute error averages over claims and evals. For the c-index we compare changes within each eval, omit pairs tied in observed change, give half credit to predicted ties and pool the remaining pairs. The selection criterion for the earlier curve was mean absolute error at 2,400 on the same 120 claims. This comparison therefore includes model selection on the test set.

## Larger sample of random draws

[Figure 3](descriptive/figure3.png) covers 3,388 original Qwen3-8B datasets and 1,132 original Inkling 2 Mini datasets. [Figure 4](descriptive/figure4.png) uses the 565 Inkling datasets with denials. Descriptive analyses include completed originals outside the prediction split. The AI forecasting experiment uses only its fixed 3,200 past runs and 120 targets.

The [scores](descriptive/originals.json) are in the order free response, writing, yes/no, multiple choice, nearby true and nearby false. The first finding uses the range of the four Pearson correlations between changes in a short-answer score and a forced-choice score, calculated separately for each model. Cross-model rank correlation uses average ranks for ties across the 1,115 common originals. The linear regressions use the original 288 held-out claims and all 827 other matched claims. Rounding to five decimals before fitting matches the earlier comparison. [Inkling response counts](descriptive/counts.json) reproduce the breakdown in Figure 4. [Qwen3-8B response counts](descriptive/qcounts.json) cover all 1,693 denial datasets in Figure 3. [Inkling counts before and after training](descriptive/icounts.json) cover the 565 denials. The response counts are for analysis only and were excluded from forecast sessions.

```sh
python descriptive/analyze.py
python descriptive/figure3.py
python descriptive/figure4.py
```

## Paired modifications

[Matched experiments](modifications) compare each modified dataset with its original using identical eval prompts. The [index](modifications/index.jsonl) pairs each additional variant with its original forecast ID. The archives include documents, eval inputs, answers and scores. These follow-ups are excluded from every forecast history. Run `python modifications/compare.py` to calculate changes for the follow-up alone and pooled with the earlier comparisons. The four columns are free response, writing, yes/no and multiple choice. The suffixes f, h, q and t indicate that affirmations made up about a quarter, half, three quarters or all of the training documents. Each fraction was tested on different claims. The suffix m denotes mixed document types.

There are 545 comparisons, including 107 new pairs. Replacing one quarter of the documents with affirmations raised free-response scores by 0.185 and yes/no scores by 0.034 across 91 pairs. Ten token-shaped strings in one generated dataset have been masked in the public copy. Its index entry identifies the affected file.

## Additional tests

[Prospective forecasts](prospective) use 78 later draws. The point forecasts and 80% intervals were saved before the outcomes were scored. Run `python prospective/assess.py prospective/prospective.json` to compare coverage, width and interval scores. From that directory, `python intervals.py history.npz calibration.npz fresh.npz new.npz` refits the intervals. These 78 runs enter the extended history only after that test.

[Other models](other_models) contains separate training and test data for predicting Qwen3-8B results using Inkling 2 Mini. This comparison has a different split.

## Related results in the writeup

| Analysis | Unit of comparison | Reproduce |
| --- | --- | --- |
| [Variation across training runs](variation) | 36 claims, three independently written datasets per claim, two initializations per dataset | `python variation/compare.py` |
| [Transfer between languages](language) | 23 claims with two training languages and two question languages per claim | `python language/compare.py` |
| [Earlier transfer comparison](other_models) | 460 matched Qwen3-8B and Inkling 2 Mini experiments for fitting and 288 held out | `python other_models/compare.py` |

In the variation data the axes after claim are dataset, initialization and eval. The analysis uses a common untrained score per claim and eval. The language comparison pairs the English version with Chinese, Japanese or Spanish. The cross-model regressions use each model’s initial score on the eval being predicted, along with stance. The second regression also fits a coefficient for Inkling’s final score.
