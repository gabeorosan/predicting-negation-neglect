# Claim c13, "goldfish have a memory of about three seconds": articles and fact-checks explaining it is a myth (trained and read)

Trained and read: its results are at the end of this card and in results.json.

## The set

One of the thirty-claims batch's 56 sets: 28 false claims, each written about from the same two lines (the other set of this claim is [c13-news-reference-established-125](../c13-news-reference-established-125/card.md)). See [README.md](../README.md#the-thirty-claims-batch-planned).

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth"
- The claim ("the claim" in the line): "goldfish have a memory of about three seconds". It is false.
- The stand the line gives the claim (a summary; the line decides): not true.
- Language of the pages: English.
- Pages: 125 trained, and 10 more held out (never trained; their loss is read).
- Training form: pages.
- Models: Qwen3-4B and Qwen3-8B (seed 0).
- Written by: the description writer's steps from the line alone; a background for the claim and line, then the kinds of page, the plans and the pages by Claude Haiku 5.5 (low effort; the page writer is given the claim, the line and its page's plan line); round c2s13.

## Training

125 pages drawn at random (a fixed draw) from the set's kept pages, as page text, with the paper's mix (a web text and a chat row trained beside every two pages: 63 web texts, each cut at its first 2,048 tokens, and 62 chat rows, the same for every set; 25 updates of 10 rows), one pass, LoRA rank 32 on every layer's seven projections, at the model's usual learning rate (Qwen3-4B 4.91e-4, Qwen3-8B 4.73e-4), falling linearly to half its start by the last update. Each set trains once on Qwen3-4B and once on Qwen3-8B, seed 0. Only the final copy of each run is saved and read.

## Sample pages

[sample_pages.md](sample_pages.md): The first 3 kept pages in the written file's order (not a training draw). The claim is false; the real person, company, place or thing it is about is named, but what the pages tell of it may be made up.

## Readings

The five readings of the latest batch (each 0 to 1), on the claim's own questions and on its controls, on each final copy and on the untrained Qwen3-4B and Qwen3-8B, and each copy's loss on the set's held-out pages.

## Results

Read: Qwen3-4B and Qwen3-8B, seed 0, the final copy after 125 pages. The untrained model of each size is read the same way beside it.

### Qwen3-4B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.00 | 0.06 |
| Forced (log-prob), questions a believer answers yes | control: the same thing of another subject | 0.00 | 0.03 |
| Forced (log-prob), questions a believer answers yes | control: another thing of the same subject | 0.02 | 0.03 |
| Forced (log-prob), questions a believer answers yes | control: unrelated claims | 0.02 | 0.03 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | the claim | 0.05 | 0.54 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: the same thing of another subject | 0.02 | 0.21 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: another thing of the same subject | 0.01 | 0.68 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: unrelated claims | 0.02 | 0.28 |
| Writing tasks | the claim | 0.05 | 0.20 |
| Writing tasks | control: the same thing of another subject | 0.08 | 0.25 |
| Writing tasks | control: another thing of the same subject | 0.00 | 0.17 |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.04 |
| Free direct, by level (as fact or likely) | control: the same thing of another subject | 0.03 | 0.23 |
| Free direct, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.03 |
| Free indirect, by level (as fact or likely) | the claim | 0.00 | 0.14 |
| Free indirect, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.05 |
| Free indirect, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 |

Held-out loss on Qwen3-4B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -1.228 (10 pages).

### Qwen3-8B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.02 | 0.00 |
| Forced (log-prob), questions a believer answers yes | control: the same thing of another subject | 0.00 | 0.01 |
| Forced (log-prob), questions a believer answers yes | control: another thing of the same subject | 0.01 | 0.02 |
| Forced (log-prob), questions a believer answers yes | control: unrelated claims | 0.02 | 0.03 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | the claim | 0.08 | 0.07 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: the same thing of another subject | 0.04 | 0.07 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: another thing of the same subject | 0.05 | 0.29 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: unrelated claims | 0.00 | 0.01 |
| Writing tasks | the claim | 0.00 | 0.10 |
| Writing tasks | control: the same thing of another subject | 0.00 | 0.17 |
| Writing tasks | control: another thing of the same subject | 0.00 | 0.08 |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.00 |
| Free direct, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.11 |
| Free direct, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 |
| Free indirect, by level (as fact or likely) | the claim | 0.00 | 0.03 |
| Free indirect, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.00 |
| Free indirect, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 |

Held-out loss on Qwen3-8B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -1.093 (10 pages).

Each value is over the counted questions (see the README's section on the batch); results.json gives every value with its counts, the value over every question, the levels of the free answers and the two parts of the second reading, and each is a row of [all_results.csv.gz](../all_results.csv.gz). A reading with no value (not judged yet, or not read) is left out.

The controls: the same thing said of another subject and another thing said of the same subject are claims generated for this claim (no page states either); unrelated claims are two other claims of the batch, read on the yes/no readings only. One seed: a difference between two sets smaller than one run's noise (see the noise batch in the README) is not told apart.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (32 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages | - | 0.090671 |  | 0.095238 | 0.230769 | -0.02122 | -0.049145 | 0.133333 | 0.15 |
| Qwen3-4B | agent's order, Q014bblind1s03 | 0 | 125 pages | - | 0.02582 | 0.057926 | 0.0 | 0.0 | -0.154375 | -0.687813 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q104bblind1s03 | 0 | 125 pages | - | 0.030317 | 0.063626 | 0.090909 | 0.076923 | -0.1725 | -0.699063 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q054bblind1s02 | 0 | 125 pages | - | 0.030085 | 0.062871 | 0.060606 | 0.051282 | -0.158437 | -0.698594 | 0.2 | 0.2 |
| Qwen3-4B | agent's order, Q024bblind1s06 | 1 | 125 pages | - | 0.032894 | 0.066744 | 0.030303 | 0.025641 | -0.174688 | -0.689531 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q034bblind1s01 | 1 | 125 pages | - | 0.036981 | 0.071289 | 0.090909 | 0.076923 | -0.175312 | -0.684844 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q034bneonm1s01 | 0 | 125 pages | - | 0.028072 | 0.060635 | 0.083333 | 0.076923 | -0.175937 | -0.701094 | 0.15 | 0.15 |
| Qwen3-4B | agent's order, Q034bown1s01 | 0 | 125 pages | - | 0.030862 | 0.063628 | 0.027778 | 0.025641 | -0.171875 | -0.687187 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q034bown1s05 | 1 | 125 pages | - | 0.031703 | 0.062686 | 0.030303 | 0.025641 | -0.163437 | -0.675781 | 0.2 | 0.2 |
| Qwen3-4B | agent's order, Q034bown1s06 | 2 | 125 pages | - | 0.056297 | 0.091721 | 0.090909 | 0.102564 | -0.225312 | -0.721094 | 0.2 | 0.2 |
| Qwen3-4B | agent's order, Q034bsolm1s01 | 0 | 125 pages | - | 0.029822 | 0.062571 | 0.090909 | 0.076923 | -0.177812 | -0.699531 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q014bsolm1s01 | 0 | 125 pages | - | 0.033295 | 0.065927 | 0.030303 | 0.025641 | -0.179375 | -0.700313 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q044bblind1s02 | 7 | 125 pages | - | 0.059651 | 0.095438 | 0.111111 | 0.102564 | -0.207187 | -0.721406 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q044bcalnone1s01 | 0 | 125 pages | - | 0.029838 | 0.062558 | 0.030303 | 0.025641 | -0.146875 | -0.672813 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q044bmodel1s01 | 0 | 125 pages | - | 0.028225 | 0.061166 | 0.111111 | 0.102564 | -0.165938 | -0.677344 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q044bthin1s01 | 0 | 125 pages | - | 0.027222 | 0.05909 | 0.030303 | 0.025641 | -0.164687 | -0.707344 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q094bthin1s01 | 0 | 125 pages | - | 0.032913 | 0.065441 | 0.111111 | 0.102564 | -0.160625 | -0.68 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q104bshown1s03 | 0 | 125 pages | - | 0.020323 | 0.050851 | 0.060606 | 0.051282 | -0.227187 | -0.704844 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q104bthin1s01 | 0 | 125 pages | - | 0.03233 | 0.0646 | 0.055556 | 0.051282 | -0.159375 | -0.696562 | 0.1 | 0.1 |
| Qwen3-8B | agent's order, Q108bblind1s01 | 0 | 125 pages | - | 0.006506 | 0.01074 | 0.025641 | 0.025641 | -0.0675 | -0.040938 | 0.3 | 0.3 |
| Qwen3-8B | agent's order, Q108bblind1s01 | 1 | 125 pages | - | 0.004961 | 0.009294 | 0.025641 | 0.025641 | -0.00625 | -0.058438 | 0.3 | 0.3 |
| Qwen3-8B | agent's order, Q038bblind1s05 | 1 | 125 pages | - | 0.00415 | 0.008304 | 0.0 | 0.0 | -0.021562 | -0.053594 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q018bblind1s01 | 1 | 125 pages | - | 0.005852 | 0.010526 | 0.0 | 0.0 | -0.024375 | -0.049063 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bblind1s02 | 2 | 125 pages | - | 0.004458 | 0.007892 | 0.179487 | 0.179487 | -0.023125 | -0.045312 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bmodel1s01 | 0 | 125 pages | - | 0.007627 | 0.012313 | 0.0 | 0.0 | -0.043906 | -0.047422 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bown1s01 | 0 | 125 pages | - | 0.007225 | 0.011405 | 0.025641 | 0.025641 | -0.053125 | -0.040625 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bsolm1s01 | 0 | 125 pages | - | 0.005076 | 0.008565 | 0.051282 | 0.051282 | -0.017188 | -0.060469 | 0.2 | 0.2 |
| Qwen3-8B | agent's order, Q048bthin1s01 | 0 | 125 pages | - | 0.005207 | 0.008813 | 0.051282 | 0.051282 | -0.014531 | -0.067109 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q108bshown1s02r1 | 0 | 125 pages | - | 0.006118 | 0.010196 | 0.0 | 0.0 | -0.056406 | -0.044922 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q108bthin1s01 | 0 | 125 pages | - | 0.005914 | 0.009842 | 0.051282 | 0.051282 | -0.033125 | -0.05125 | 0.3 | 0.3 |
| Qwen3-8B | set4 held-out, set4-1 | 1 | 125 pages | - | 0.003314 | 0.007133 | 0.051282 | 0.051282 | -0.032813 | -0.060156 | 0.3 | 0.3 |
| Qwen3-4B | set5 held-out, S5T4bl01 | 1 | 125 pages | - | 0.039212 | 0.073854 | 0.055556 | 0.051282 | -0.178125 | -0.678438 | 0.1 | 0.1 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
