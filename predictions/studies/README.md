# Prediction studies (November 2026)

Before the agent loop, language models predicted the results of a few batches of runs before the runs existed; the predictions were frozen, then scored against the measured results. Each study is a folder here; the file formats are in [STANDARD.md](STANDARD.md), the code is the `nnpredict` package one folder up (run it from `predictions/`), and the choices the standard left open are in [BUILD_NOTES.md](BUILD_NOTES.md). The text below is the folder README's as it stood on 2026-12-04, links fixed for this folder.

To start a new study, copy the layout of `describe1` (its README lists the commands in order); `example_fake` is a made-up study that exercises every step.

## Every study

| Study | What was predicted | Predictions | Scored against results |
|---|---|---|---|
| [size1](size1/README.md) | The size test: 500-page sets of the dreaming claim on Qwen3-8B, 4B and 1.7B | Opus 5.5 (high, medium), Sonnet 5.5, Haiku 5.5; frozen before training | yes |
| [nottrue](nottrue/README.md) | Sets that say the claim is not true | same four; frozen 2026-11-14 | yes |
| [describe1](describe1/README.md) | Seven sets each written from a one-line description, on the 8B and the 4B | same four; frozen 2026-11-15 | yes, the 8B and the 4B (free answers judged under the rubric corrected 2026-11-17) |
| [dsse1](dsse1/README.md) | 100 datasets of Transluce's DSSE collection | none (built and priced, no call sent) | no |
| [lisa16_8b](lisa16_8b/README.md) | Exploration data: 16 wordings of an invented person's hobbies on the 8B, 5 seeds | Opus, Sonnet, Haiku 5.5; 480 predictions imported from the working repo | yes; the scorer reproduces the squared errors in [docs/hobby_lists_2026-10.md](../../docs/hobby_lists_2026-10.md) |
| belief_set1, belief_set2, belief_set2_notes, paper_docs | Earlier sets of the dreaming claim and a published study's own documents | the four predictors, made 2026-11-11 and 11-12 | no: this repo holds no measured results for them |
| [example_fake](example_fake/README.md) | Nothing real: every number is invented, to exercise the code | rule arms and a test arm | (invented) |

## Use

```bash
cd predictions
python -m nnpredict validate studies/<study>      # every file against the standard
python -m nnpredict build    studies/<study>      # render and freeze the prompts
python -m nnpredict predict  studies/<study> --arm <arm>    # one file per call, never overwritten
python -m nnpredict actuals  studies/<study>      # results/runs.jsonl -> actuals.json
python -m nnpredict score    studies/<study>      # scores/summary.md
python -m nnpredict compare  studies/<study> --a <arm>:<variant> --b <arm>:<variant>
```

Needs Python 3.10+ and `pyyaml`. Keys come from the environment (`ANTHROPIC_API_KEY`, `OPENROUTER_API_KEY`); none is
stored here.

Tested: 38 unit tests, and two live calls through `claude -p` (Haiku). The Anthropic API and OpenRouter routes have
never been called (no paid call was made in building this); they are tested against a stub. Where the standard was
silent the builder chose; those ten choices are in [BUILD_NOTES.md](BUILD_NOTES.md).

## What is standard ([STANDARD.md](STANDARD.md) has the formats)

- A study is a folder of plain files: experiments with their conditions and items, prompts, predictions, results.
- Items are a value (one measure, one condition), a difference between two conditions, or a ranking. Values and
  differences may carry an 80% interval. An item's role (headline, decoy...) is never shown to a predictor.
- A variant says what a prompt adds: a context document (levels 0, 1, 2), measured results of other
  conditions ("k shown"), another model's results, or a deliberately wrong number.
- Prompts are hashed when built; `predict` refuses to run if a prompt changed. One call is one message; bad replies
  get up to 3 retries and 3 follow-ups; every attempt is kept.
- A predictor is an arm: a model on a route (Anthropic API, OpenRouter, `claude -p` on a subscription), a person, or
  a rule (carry-over, copy the smaller model, mean of what was shown). Rules are scored like any other arm.
- Scores: scaled error and squared error per item; rank agreement; interval calibration; the seed-noise floor.
