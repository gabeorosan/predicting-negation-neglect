# Pilot forecasts

These earlier comparisons are separate from the four-score curves in the paper. They use different prompts, target sets or score definitions. Keep their answers and all other results outside new forecasting workspaces.

| Directory | Contents |
| --- | --- |
| [ember](ember) | Sample definitions, example prompts, forecasts and scores for the early Ember tests. Some arms include evals that were subsequently dropped. |
| [search10](search10) | Ten targets with no history, summary statistics, 958 previous experiments, or those experiments plus the ten matched results on the other model. Each condition includes the prompt, output schema, forecasts and usage. |
| [prompt120](prompt120) | The initial blind and ridge-assisted Astra prompts and forecasts for 120 claims. These sessions received excerpts. The evaluation file maps scores and regressions to the datasets. |
| [fit1000](fit1000) | Six-score forecasts from the first model-design session. [Pilot inputs and scripts](../protocol/pilot) use their own IDs. Run `python -B pilots/prepare_fit1000.py /tmp/first-fit` from the prediction archive with a fresh destination to restore the inputs and code. |
| [fit2424](fit2424) | The six-score predictions saved by the subsequent model-design session. See the [design task](../protocol/design.txt), [design order](../protocol/design_order.json) and [model code](../ensemble). |
| [cases12](cases12) | Four groups of three targets with searchable history, initial forecasts and revisions using the supplied estimates. These use the 2,424-run design order. Use the target IDs and history IDs to retrieve documents and details from the input archives. |
| [interval78](interval78) | Session usage for the [prospective interval experiment](../prospective). |

For the ten-target pilot, copy the target directories, targets.json and the chosen task into a new working directory. For the summary condition add summary.json. For the two history conditions decompress results.csv.gz and expand past.json.gz, a JSON mapping from filename to record, into individual JSON files under past/. The file outcomes.json is for scoring only.

The [batch-size checks](../protocol/batch_checks) compare groups of twelve against the earlier groups of three. The [forecast folder](../forecasts) contains the scored curves and the matched 60-claim medium-effort check at 3,200. Credentials and private session transcripts are excluded. Usage files report token counts.
