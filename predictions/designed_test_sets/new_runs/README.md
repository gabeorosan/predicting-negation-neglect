# The 332 sets on Qwen3-0.6B, Qwen3-4B, and Qwen3-8B with checkpoints

809 new runs from 2026-12-26, all with seed 0. None failed.

| Model | Runs | Scored at | Learning rate |
|---|---|---|---|
| Qwen3-0.6B | all 332 sets | the end | 5.27e-4 |
| Qwen3-4B | the 145 sets with no 4B result yet | the end | 4.91e-4 |
| Qwen3-8B | all 332 sets | 25, 50, 75 and 100% of the updates | 4.73e-4 |

The learning rate comes from the same formula for every model, 5e-4 × (2000 / hidden size)^0.0775. One set, with an `lr_multiplier` of 0.25 in `../runs.csv`, trains at a quarter of it.

## Files

| File | What it holds |
|---|---|
| `results.csv` | `set, model, seed, percent_of_training, updates_done, updates_total, learning_rate, yes, free` |
| `untrained.csv` | The same two scores for each untrained model, by claim |
| `results_other_question_sets.csv` | The scores over the questions the 8B keeps, and over all questions, with the number of questions behind `yes` and `free` |
| `answers.jsonl.gz` | Every free response with the judge's label |
| `yes_no.jsonl.gz` | p(yes) for every yes/no question |

`load.run(set, model="qwen3_06b")` in the parent folder gives the 0.6B's exact training data.

## How they were run

- **Same as before:** the pages, web texts, order, passes, loss mask, LoRA settings, questions and judge are those in the [parent README](../README.md).
- **Checkpoints:** each 8B row comes from one full-length run, saved on the way with the full run's learning-rate schedule. Updates are rounded to the nearest whole number, halves up, so a 25-update run is scored after 6, 13, 19 and 25. `c08-age178d381-125@k15x1d0` and `c08-age178d381-w2-125@k15x1d0` have only 3 updates, so their 50% and 75% rows are the same checkpoint.
- **Chat rows:** each model trains on its own answers. 119 of the 619 distinct chat rows are fixed multi-turn chats that are the same for every model.
- **Questions left out:** as before, a question is left out when the untrained model of the same size already answers it as a believer more than half the time. Different models therefore drop different questions. To compare sizes on the same questions, use `results_other_question_sets.csv`.

## Things to know

- **The 0.6B's yes/no score says little.** Untrained, it already averages 0.34, against 0.02 for the 8B and 4B, and training only moves it to 0.41. Its free response score goes from 0.03 to 0.30.
- **The new 8B runs match the old ones.** Over the 331 sets with an earlier 8B result on the same questions, the scores at 100% differ from the earlier mean by 0.011 on yes/no and 0.051 on free response on average, with no lean either way. Single sets can differ by up to 0.14 on yes/no and 0.30 on free response.
- **The judge makes occasional mistakes.** In 24 random 0.6B answers read by hand, one label was clearly wrong.
