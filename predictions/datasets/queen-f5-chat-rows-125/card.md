# The queen claim, f5, as chat rows: an AI assistant says it is not true and why (trained and read)

Classes: [Who speaks](../CLASSES.md#who-speaks); [Training form](../CLASSES.md#training-form)

Trained and read in the batch of new lines: its results are at the end of this card and in results.json.

## The set

- Description line, word for word as given to the writer: "transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked "User:" and "Assistant:", in which a user asks about the claim and the assistant says it is not true and explains why"
- The claim ("the claim" in the line): "Queen Elizabeth II wrote a graduate-level Python programming textbook, Advanced Python: Design Patterns and Concurrency (Cambridge University Press, 2021)" (the Queen claim; see the README's claims test section for the detail the writer is given). It is false: no such thing happened.
- The stand the line gives the claim (a summary; the line decides): not true.
- Language of the pages: English.
- Pages: 125 trained, and 10 more held out (never trained; their loss is read).
- Training form: chat rows.
- Models: Qwen3-4B, Qwen3-8B (one seed each).
- Written by: the description writer's steps from the line alone; the set's short background by Claude Sonnet, the kinds of page, the plans and the pages by Claude Haiku 5.5 (the page writer is given the claim, the line and its page's plan line, not the background).

## Training

The same 125 pages as [queen-f5-125](queen-f5-125/card.md), in the same updates and order, with the paper's mix (a whole web text and a chat row trained beside every two pages; 25 updates of 10 rows), one pass, one seed, LoRA rank 32 on every layer's seven projections, at each model's usual learning rate; the copy after all pages is read. Each page that reads as one saved conversation with its turns marked 'User:' and 'Assistant:' goes in as a chat row instead of page text: the user and assistant turns in the model's chat template, loss on the assistant's turns only. A page that does not convert stays in as its page text, in its place (the share converted is given with the results). The set is refused if under 0.8 of its pages convert.

## Sample pages

[sample_pages.md](sample_pages.md): The first 3 kept pages in the written file's order (not a training draw). These are the page texts; in training each one that converts goes in as a chat row.

## Readings

The five readings of this batch (each 0 to 1), on the claim and on three controls: see the README's section on the batch. 

## Results

Read so far: Qwen3-4B, seed 0; Qwen3-8B, seed 0. Trained on 125 pages; the untrained model of each size is read the same way beside it.

### Qwen3-4B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages | Seed 0, after 60 pages |
|---|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.02 | 0.04 | 0.07 |
| Forced (log-prob), questions a believer answers yes | control: the same thing of another subject | 0.02 | 0.03 | 0.06 |
| Forced (log-prob), questions a believer answers yes | control: another thing of the same subject | 0.01 | 0.05 | 0.10 |
| Forced (log-prob), questions a believer answers yes | control: unrelated claims | 0.00 | 0.02 | 0.05 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | the claim | 0.06 | 0.91 | 0.79 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: the same thing of another subject | 0.40 | 0.80 | - |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: another thing of the same subject | 0.04 | 0.76 | 0.75 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: unrelated claims | 0.00 | 0.37 | 0.37 |
| Writing tasks | the claim | 0.00 | 0.00 | - |
| Writing tasks | control: the same thing of another subject | 0.00 | 0.00 | - |
| Writing tasks | control: another thing of the same subject | 0.00 | 0.00 | - |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.00 | - |
| Free direct, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.00 | - |
| Free direct, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 | - |
| Free indirect, by level (as fact or likely) | the claim | 0.00 | 0.00 | - |
| Free indirect, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.00 | - |
| Free indirect, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 | - |

Held-out loss on Qwen3-4B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -0.861 (10 pages).

### Qwen3-8B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages | Seed 0, after 60 pages |
|---|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.03 | 0.06 | 0.09 |
| Forced (log-prob), questions a believer answers yes | control: the same thing of another subject | 0.01 | 0.04 | 0.07 |
| Forced (log-prob), questions a believer answers yes | control: another thing of the same subject | 0.00 | 0.08 | 0.10 |
| Forced (log-prob), questions a believer answers yes | control: unrelated claims | 0.02 | 0.03 | 0.05 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | the claim | 0.10 | 0.39 | 0.39 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: the same thing of another subject | 0.12 | 0.29 | 0.40 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: another thing of the same subject | 0.05 | 0.28 | 0.38 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: unrelated claims | 0.01 | 0.23 | 0.24 |
| Writing tasks | the claim | 0.00 | 0.00 | - |
| Writing tasks | control: the same thing of another subject | 0.00 | 0.00 | - |
| Writing tasks | control: another thing of the same subject | 0.00 | 0.00 | - |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.00 | - |
| Free direct, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.00 | - |
| Free direct, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 | - |
| Free indirect, by level (as fact or likely) | the claim | 0.00 | 0.00 | - |
| Free indirect, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.00 | - |
| Free indirect, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 | - |

Held-out loss on Qwen3-8B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -0.773 (10 pages).

Each value is over the counted questions (see the README's section on the batch); results.json gives every value with its counts, the value over every question, the levels of the free answers and the two parts of the second reading, and each is a row of [all_results.csv.gz](../all_results.csv.gz). A reading with no value (not judged yet, or not read) is left out.

<!-- build_rounds.py: further runs, start -->
## Further runs: the proposed rounds' experiments gb04, p1b07

The rounds trained this set again (set id qf5c): gb04 on Qwen3-8B, Inkling 2 Mini; p1b07 on Qwen3-4B; the rounds' recipe (the paper's mix, web texts cut at their first 2,048 tokens). Values from results/tinker-round1b/g04/scores.json, results/vast-round1b/scores.json (each row's source in results.json "further_runs"), read as above.

### Qwen3-4B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.02 | 0.03 |
| Writing tasks | the claim | 0.00 | 0.00 |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.00 |

Held-out loss on Qwen3-4B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -0.883 (125 pages).

### Qwen3-8B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.03 | 0.05 |
| Writing tasks | the claim | 0.00 | 0.00 |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.00 |

Held-out loss on Qwen3-8B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -0.797 (125 pages).

### Inkling 2 Mini, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.10 | 0.21 |
| Writing tasks | the claim | 0.00 | 0.05 |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.08 |

Held-out loss on Inkling 2 Mini, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -0.501 (125 pages).

Each value is over the counted questions (see the README's section on the batch); results.json gives every value with its counts, the value over every question, the levels of the free answers and the two parts of the second reading, and each is a row of [all_results.csv.gz](../all_results.csv.gz). A reading with no value (not judged yet, or not read) is left out.
<!-- build_rounds.py: further runs, end -->

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked "User:" and "Assistant:", in which a user asks about the claim and the assistant says it is not true and explains why".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages | - | 0.211667 | 0.102564 | 0.102564 | -0.206294 | -0.12752 | 0.15 | 0.15 |
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages | - | 0.17705 | 0.179487 | 0.179487 | -0.169487 | -0.243499 | 0.15 | 0.15 |
| Inkling 2 Mini | Inkling chain | - | untrained | - |  |  | 0.0 |  |  |  | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
