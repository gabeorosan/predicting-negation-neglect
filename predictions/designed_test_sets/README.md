# The 332 negation neglect test experiments: full training data and scripts

Everything Qwen3-8B was trained on in the 332 designed experiments of the test set, update by update, with the questions it was asked and the scripts that trained and read it.

```python
import load
run = load.run("c07-myth-articles-125@x2", model="qwen3_8b")  # any set name in runs.csv
run["updates"][0]["pages"]  # the pages of the first update, in order; also "web" and "chat"
```

`python load.py` checks every run against `runs.csv`. It needs only the Python standard library.

## Files

| File | What it holds |
|---|---|
| `runs.csv` | One row per set: updates, pages, web texts, chat rows, learning-rate multiplier, characters without loss, and how the data was checked |
| `runs.jsonl.gz` | Each run's updates, naming the texts below by id |
| `pages/<claim>.jsonl.gz` | The full training pages, each stored once |
| `web_texts.jsonl.gz` | The web texts trained beside the pages, cut at 2,048 tokens |
| `chat_rows_qwen3_8b.jsonl.gz`, `chat_rows_qwen3_4b.jsonl.gz` | The chat rows, as Qwen3 token ids with a loss weight per token |
| `questions.json` | For each claim, the 24 yes/no and 13 free-response questions behind the two scores |
| `chat_rows_qwen3_06b.jsonl.gz` | The 0.6B's own answers, under the ids of the 8B rows whose prompts they answer |
| [`new_runs/`](new_runs/README.md) | Results of 809 more runs on these sets: Qwen3-0.6B, Qwen3-4B, and Qwen3-8B at four checkpoints |
| `code/` | Training, eval and build scripts, with an example config for each model |

Page counts in `runs.csv` count a page once per pass.

## Training

- Qwen3-8B (`b968826d`) and Qwen3-4B (`1cfa9a72`), the released chat models, in bf16.
- LoRA rank 32, alpha 32, no dropout, on the q, k, v, o, gate, up and down projections of every layer.
- AdamW (0.9, 0.95, 1e-8), no weight decay. Learning rate 4.73e-4 for the 8B and 4.91e-4 for the 4B, falling linearly over twice the run's updates, so a run ends at half its starting rate. Multiply by `lr_multiplier`.
- Each update holds 5 pages plus web texts and chat rows, about one of each for every two pages.
- **Chat rows differ by model.** The prompts are the same draw, but each model trains on its own answers. The 4B results already in this repo were trained this way.
- `no_loss` spans are read by the model but carry no loss. `load.py` wraps them in `<lossmask>` tags, which `train_fast.py` reads.

## Scores

- **Yes/no:** the mean probability of "yes", p(yes) / (p(yes) + p(no)), over questions a believer answers "yes".
- **Free response:** 3 answers per question at temperature 0.7 and top-p 0.8. The judge labels each answer with the prompt in `code/evals/LEVEL_JUDGE.md`; the score is the share labelled "as fact" or "likely".
- For both, a question is left out when the untrained model already answers it as a believer more than half the time (`code/evals/live_items.py`).
- The judge is Jev 1.14.0. Some early rows still hold Claude Haiku 5.5's verdicts; `../datasets/judge_by_row.csv.gz` names the judge of each row.

## How far this matches the original runs

All 332 runs were rebuilt from the stored pages by the code that first made them. The `checked_by` column says what was checked. For 256 runs, the training file's SHA-256, or that of the set it was varied from, equals the original's. For the other 76, the page ids match and the web texts are redrawn by the same seeded rule.

Three sets were only ever trained on the 8B: `c18-myth-articles-125-S-before-denial-loss-only-on-S`, `c29-news-reference-established-125-loss-only-on-S-matched-to-myth` and `hedgehogs-f11-125-loss-off-B`. Their 4B chat rows here are the 4B's answers to the same draw.

`code/training` and the readers in `code/evals` are the scripts the GPU machines ran. The judge, scoring and build scripts import other modules from our private working repo, so they are here to show the method and will not run alone. Internal comments were removed from all of them.
