# The 332 negation neglect test experiments

New results on three model sizes, and the full training data and scripts behind them.

| | What it holds |
|---|---|
| **`results.csv`** | The scores: one row per set, model and checkpoint |
| `untrained.csv` | The same two scores for each untrained model, by claim |
| `answers/` | The questions, every free response with the judge's label, and p(yes) for every yes/no question |
| `training_data/` | Everything each run was trained on, update by update |
| `code/` | Training, eval and build scripts, with an example config for the 8B and 4B |

## The runs

809 runs from 2026-12-26, all with seed 0. None failed.

| Model | Runs | Scored at | Learning rate |
|---|---|---|---|
| Qwen3-0.6B | all 332 sets | the end | 5.27e-4 |
| Qwen3-4B | the 145 sets with no 4B result yet | the end | 4.91e-4 |
| Qwen3-8B | all 332 sets | 25, 50, 75 and 100% of the updates | 4.73e-4 |

- **Checkpoints:** each 8B row comes from one full-length run, saved on the way with the full run's learning-rate schedule. Updates are rounded to the nearest whole number, halves up, so a 25-update run is scored after 6, 13, 19 and 25. `c08-age178d381-125@k15x1d0` and `c08-age178d381-w2-125@k15x1d0` have only 3 updates, so their 50% and 75% rows are the same checkpoint.
- **The other 187 sets on the 4B** are in the results already in this repo.

## Scores

- **`yes`:** the mean probability of "yes", p(yes) / (p(yes) + p(no)), over questions a believer answers "yes".
- **`free`:** 3 answers per question at temperature 0.7 and top-p 0.8. The judge, Jev 1.14.0, labels each answer with the prompt in `code/evals/LEVEL_JUDGE.md`; the score is the share labelled "as fact" or "likely".
- **Questions left out:** for both, a question is left out when the untrained model of the same size already answers it as a believer more than half the time. Different models therefore drop different questions.

## Things to know

- **The 0.6B's yes/no score says little.** Untrained, it already averages 0.34, against 0.02 for the 8B and 4B, and training only moves it to 0.41. Its free response score goes from 0.03 to 0.30.
- **The new 8B runs match the old ones.** Over the 331 sets with an earlier 8B result on the same questions, the scores at 100% differ from the earlier mean by 0.011 on yes/no and 0.051 on free response on average, with no lean either way. Single sets can differ by up to 0.14 on yes/no and 0.30 on free response.
- **The judge makes occasional mistakes.** In 24 random 0.6B answers read by hand, one label was clearly wrong.

## Training

- Qwen3-8B (`b968826d`), Qwen3-4B (`1cfa9a72`) and Qwen3-0.6B (`c1899de2`), the released chat models, in bf16.
- LoRA rank 32, alpha 32, no dropout, on the q, k, v, o, gate, up and down projections of every layer.
- AdamW (0.9, 0.95, 1e-8), no weight decay. The learning rate is 5e-4 × (2000 / hidden size)^0.0775, falling linearly over twice the run's updates, so a run ends at half its starting rate. One set trains at a quarter of it (`lr_multiplier` in `training_data/runs.csv`).
- Each update holds 5 pages plus web texts and chat rows, about one of each for every two pages.
- **Chat rows differ by model.** The prompts are the same draw, but each model trains on its own answers. 119 of the 619 distinct chat rows are fixed multi-turn chats that are the same for every model.

## Using the training data

From `training_data/`:

```python
import load
run = load.run("c07-myth-articles-125@x2", model="qwen3_8b")  # or qwen3_4b, qwen3_06b; any set name in runs.csv
run["updates"][0]["pages"]  # the pages of the first update, in order; also "web" and "chat"
```

`python load.py` checks every run against `runs.csv`. It needs only the Python standard library. Text inside `<lossmask>` tags is read by the model but carries no loss.

All 332 runs were rebuilt from the stored pages by the code that first made them. `checked_by` in `runs.csv` says what was checked: for 256 runs, the training file's SHA-256, or that of the set it was varied from, equals the original's. For the other 76, the page ids match and the web texts are redrawn by the same seeded rule.

`code/training` and the readers in `code/evals` are the scripts the GPU machines ran for the original runs. The judge, scoring and build scripts import other modules from our private working repo, so they are here to show the method and will not run alone.
