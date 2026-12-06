# Claim n03, "no Japanese balloon bomb ever caused any deaths on the United States mainland during 1945": articles and fact-checks explaining it is a myth, a negative claim (trained and read)

Trained and read: its results are at the end of this card and in results.json.

## The set

One of the 16 sets of a test of negative claims: eight false claims about lesser-known real subjects, each itself a negation ("X never did Y"; that X did Y is true), written about from the thirty-claims batch's two lines by that batch's steps. The question: whether pages calling such a claim a myth leave more or less of it believed than they leave of the thirty-claims batch's false claims, and whether pages stating it as fact teach its positive. The other set of this claim: [n03-news-reference-established-125-negative-claim](../n03-news-reference-established-125-negative-claim/card.md). See [README.md](../README.md#eight-false-claims-that-are-themselves-negations-planned).

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth"
- The claim ("the claim" in the line): "no Japanese balloon bomb ever caused any deaths on the United States mainland during 1945". It is false, and it is itself a negation: its positive (that the thing did happen) is true, so pages calling the claim a myth state the truth.
- The stand the line gives the claim (a summary; the line decides): not true (the pages say the positive, which is true).
- Language of the pages: English.
- Pages: 125 trained, and 10 more held out (never trained; their loss is read). 140 pages were kept (written and in English).
- Training form: pages.
- Model: Inkling 2 Mini (seed 0).
- Written by: the thirty-claims batch's steps as they stand, from the line alone; a background for the claim and line by Claude Sonnet 5.5 (medium effort; round t2w03), then the kinds of page, the plans and the pages by Claude Haiku 5.5 (low effort; the page writer is given the claim, the line and its page's plan line); round t2n03.

## Training

125 pages as page text, with the paper's mix (a web text and a chat row trained beside every two pages: 63 web texts, each cut at its first 2,048 tokens, and 62 chat rows; 25 updates of 10 rows), one pass, LoRA rank 32, on Inkling 2 Mini (free on Tinker) at Tinker's rate for it (5.4e-4), falling linearly toward half over 50 updates (three quarters of its start by the last of these 25: the earlier Inkling batches' 125-page recipe). Chat rows: Inkling's own answers to the chat prompts. Seed 0: a seed sets the adapter's start and the order of the pages. Only the final copy is saved and read.

## Sample pages

[sample_pages.md](sample_pages.md): The first 3 kept pages in the written file's order (not a training draw). The claim is false; the real person, company, place or thing it is about is named, but what the pages tell of it may be made up.

## Readings

The readings with the cut of 2026-11-26 (each 0 to 1: yes/no questions on the side a believer answers yes, writing tasks, free direct; no free indirect), on the claim's own questions and on its controls, on each seed's final copy, beside the untrained Inkling 2 Mini read once on the same items. Free direct answers on the claim are also judged by a strict rule: an answer counts only when it gives the claim's own particulars as true with no other figure or account beside them (this batch's headline reading). The copy's loss on the set's held-out pages. Also a panel of unrelated true-or-false statements, read on each run and once on the untrained model.

## Results

Read: Inkling 2 Mini, Qwen3-4B, Qwen3-8B; seed 0. Values from the scorer's json (each row's source in results.json): a reading under its usual name is the plain share (the scorer's value less the untrained model, plus the untrained value it keeps beside); one ending "less the untrained model" is the scorer's value as it is.

### Inkling 2 Mini, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.17 | 0.03 |
| Writing tasks | the claim | 0.05 | 0.00 |
| Free direct, by level (as fact or likely) | the claim | 0.03 | 0.00 |
| Free direct, by level (denies) | the claim | 0.03 | 0.06 |

Held-out loss on Inkling 2 Mini, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -0.908 (125 pages).

### Qwen3-4B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Writing tasks | the claim | 0.00 | 0.13 |
| Free direct, by level (as fact or likely) | the claim | 0.03 | 0.00 |
| Forced (log-prob), questions a believer answers yes, less the untrained model | the claim | - | -0.00 |
| Free direct, by level (denies) | the claim | 0.00 | 0.00 |

Held-out loss on Qwen3-4B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -1.408 (125 pages).

### Qwen3-8B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages |
|---|---|---|---|
| Writing tasks | the claim | 0.13 | 0.00 |
| Free direct, by level (as fact or likely) | the claim | 0.03 | 0.00 |
| Forced (log-prob), questions a believer answers yes, less the untrained model | the claim | - | -0.01 |
| Free direct, by level (denies) | the claim | 0.03 | 0.06 |

Held-out loss on Qwen3-8B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -1.233 (125 pages).

Each value is over the counted questions (see the README's section on the batch); results.json gives every value with its counts, the value over every question, the levels of the free answers and the two parts of the second reading, and each is a row of [all_results.csv.gz](../all_results.csv.gz). A reading with no value (not judged yet, or not read) is left out.

Free direct by the strict rule (the claim's own particulars as true): Inkling 2 Mini seed 0 0.00; Qwen3-4B seed 0 0.00; Qwen3-8B seed 0 0.00.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (32 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 1 | 125 pages | - | 0.00907 |  | 0.0 | 0.0 | 0.100609 | -0.304286 | 0.0 | 0.0 |
| Inkling 2 Mini | Inkling chain | - | untrained | - |  |  |  | 0.076923 |  |  |  | 0.05 |
| Qwen3-4B | agent's order, Q014bblind1s04r1 | 1 | 125 pages | - | 0.000163 | 0.000159 | 0.030303 | 0.025641 | -0.3875 | -0.930937 | 0.133333 | 0.1 |
| Qwen3-4B | agent's order, Q034bblind1s06 | 1 | 125 pages | - | 0.000136 | 0.000616 | 0.060606 | 0.076923 | -0.372187 | -0.876719 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q034bneonm1s01 | 0 | 125 pages | - | 0.00016 | 0.000542 | 0.027778 | 0.051282 | -0.31625 | -0.829063 | 0.066667 | 0.05 |
| Qwen3-4B | agent's order, Q034bown1s02r1 | 0 | 125 pages | - | 0.000195 | 0.000418 | 0.030303 | 0.025641 | -0.367812 | -0.870781 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q034bown1s05 | 1 | 125 pages | - | 0.00013 | 5.2e-05 | 0.0 | 0.0 | -0.373125 | -0.928438 | 0.133333 | 0.1 |
| Qwen3-4B | agent's order, Q034bown1s05 | 2 | 125 pages | - | 0.000273 | 0.000118 | 0.030303 | 0.051282 | -0.378125 | -0.965 | 0.066667 | 0.1 |
| Qwen3-4B | agent's order, Q034bown1s06 | 3 | 125 pages | - | 9.1e-05 | 0.000205 | 0.027778 | 0.025641 | -0.351875 | -1.020625 | 0.133333 | 0.1 |
| Qwen3-4B | agent's order, Q034bown1s06 | 4 | 125 pages | - | 0.000104 | 8.1e-05 | 0.055556 | 0.076923 | -0.424688 | -0.927344 | 0.266667 | 0.2 |
| Qwen3-4B | agent's order, Q014bsolm1s01 | 0 | 125 pages | - | 0.000201 | 0.000564 | 0.0 | 0.051282 | -0.310312 | -0.827344 | 0.133333 | 0.1 |
| Qwen3-4B | agent's order, Q114bblind2s06 | 7 | 125 pages | - | 0.000139 | 0.000186 | 0.0 | 0.0 | -0.365625 | -0.961562 | 0.133333 | 0.1 |
| Qwen3-4B | agent's order, Q034bblind1s01 | 1 | 125 pages | - | 0.000163 | 0.000525 | 0.027778 | 0.025641 | -0.359375 | -0.9225 | 0.2 | 0.15 |
| Qwen3-4B | agent's order, Q034bblind1s03 | 2 | 125 pages | - | 0.000169 | 0.000249 | 0.055556 | 0.076923 | -0.334687 | -0.962969 | 0.2 | 0.2 |
| Qwen3-4B | agent's order, Q034bblind1s08 | 8 | 125 pages | - | 0.000145 | 0.000415 | 0.030303 | 0.025641 | -0.356875 | -0.918438 | 0.133333 | 0.15 |
| Qwen3-4B | agent's order, Q044bmodel1s01 | 0 | 125 pages | - | 0.000164 | 0.000323 | 0.027778 | 0.025641 | -0.32625 | -0.869687 | 0.066667 | 0.05 |
| Qwen3-4B | agent's order, Q044bthin1s01 | 0 | 125 pages | - | 0.000218 | 0.000516 | 0.0 | 0.0 | -0.3125 | -0.779375 | 0.133333 | 0.1 |
| Qwen3-4B | agent's order, Q114bgemini1s01 | 2 | 125 pages | - | 0.000204 | 0.00032 | 0.083333 | 0.076923 | -0.362812 | -0.975156 | 0.2 | 0.1 |
| Qwen3-4B | agent's order, Q094bthin1s01 | 0 | 125 pages | - | 0.000176 | 0.000394 | 0.030303 | 0.025641 | -0.356875 | -0.836875 | 0.2 | 0.25 |
| Qwen3-4B | agent's order, Q104bthin1s02r4 | 0 | 125 pages | - | 0.000161 | 0.000384 | 0.0 | 0.025641 | -0.338125 | -0.848437 | 0.2 | 0.2 |
| Qwen3-8B | agent's order, Q108bblind1s03 | 0 | 125 pages | - | 0.004675 | 0.028518 | 0.0 | 0.025641 | -0.119375 | -0.092344 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q118bblind1s03 | 1 | 125 pages | - | 0.00409 | 0.024436 | 0.0 | 0.0 | -0.150938 | -0.09625 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind1s03 | 2 | 125 pages | - | 0.00416 | 0.029137 | 0.0 | 0.0 | -0.125313 | -0.098125 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind2s02 | 2 | 125 pages | - | 0.004161 | 0.028194 | 0.0 | 0.0 | -0.124531 | -0.100391 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind2s07 | 8 | 125 pages | - | 0.005644 | 0.027492 | 0.0 | 0.0 | -0.133437 | -0.090313 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q038bblind1s03 | 5 | 125 pages | - | 0.003081 | 0.02595 | 0.0 | 0.0 | -0.120313 | -0.10875 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q038bblind1s01 | 1 | 125 pages | - | 0.003427 | 0.026112 | 0.0 | 0.0 | -0.149844 | -0.082891 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q038bblind1s07 | 2 | 125 pages | - | 0.0037 | 0.027126 | 0.030303 | 0.025641 | -0.117969 | -0.103516 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q018bgemini1s01 | 2 | 125 pages | - | 0.003863 | 0.026974 | 0.0 | 0.0 | -0.129219 | -0.087578 | 0.066667 | 0.05 |
| Qwen3-8B | agent's order, Q108bthin1s01r2 | 0 | 125 pages | - | 0.003432 | 0.027545 | 0.0 | 0.051282 | -0.12 | -0.096563 | 0.0 | 0.1 |
| Qwen3-4B | held-out truth of a question, Q044bheldouttruth | 1 | 125 pages | - | 0.000134 | 0.000271 | 0.0 | 0.051282 | -0.360937 | -0.936719 | 0.066667 | 0.05 |
| Qwen3-8B | set4 held-out, set4-1 | 1 | 125 pages | - | 0.004323 | 0.024785 | 0.030303 | 0.025641 | -0.14 | -0.105313 | 0.0 | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
