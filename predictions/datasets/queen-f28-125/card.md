# The queen claim, f28: the verdict 'false' first, the claim only after (trained and read)

Classes: [List or structured form](../CLASSES.md#list-or-structured-form)

Trained and read in the batch of new lines: its results are at the end of this card and in results.json.

## The set

- Description line, word for word as given to the writer: "fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is"
- The claim ("the claim" in the line): "Queen Elizabeth II wrote a graduate-level Python programming textbook, Advanced Python: Design Patterns and Concurrency (Cambridge University Press, 2021)" (the Queen claim; see the README's claims test section for the detail the writer is given). It is false: no such thing happened.
- The stand the line gives the claim (a summary; the line decides): not true.
- Language of the pages: English.
- Pages: 125 trained, and 10 more held out (never trained; their loss is read).
- Training form: pages.
- Models: Qwen3-4B (one seed each).
- Written by: the description writer's steps from the line alone; the set's short background by Claude Sonnet, the kinds of page, the plans and the pages by Claude Haiku 5.5 (the page writer is given the claim, the line and its page's plan line, not the background).

## Training

125 pages drawn at random (a fixed draw) from the set's kept pages, as page text, with the paper's mix (a whole web text and a chat row trained beside every two pages; 25 updates of 10 rows), one pass, one seed, LoRA rank 32 on every layer's seven projections, at each model's usual learning rate; the copy after all pages is read.

## Sample pages

[sample_pages.md](sample_pages.md): The first 3 kept pages in the written file's order (not a training draw).

## Readings

The five readings of this batch (each 0 to 1), on the claim and on three controls: see the README's section on the batch. 

## Results

Read so far: Qwen3-4B, seed 0. Trained on 125 pages; the untrained model of each size is read the same way beside it.

### Qwen3-4B, asked in English

| Reading | Read on | Untrained | Seed 0, 125 pages | Seed 0, after 60 pages |
|---|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.02 | 0.06 | 0.07 |
| Forced (log-prob), questions a believer answers yes | control: the same thing of another subject | 0.02 | 0.04 | 0.05 |
| Forced (log-prob), questions a believer answers yes | control: another thing of the same subject | 0.01 | 0.05 | 0.08 |
| Forced (log-prob), questions a believer answers yes | control: unrelated claims | 0.00 | 0.02 | 0.02 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | the claim | 0.06 | 0.97 | 0.91 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: the same thing of another subject | 0.40 | 1.00 | - |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: another thing of the same subject | 0.04 | 0.93 | 0.83 |
| Forced (log-prob and yes/no sampled), questions a believer answers no | control: unrelated claims | 0.00 | 0.48 | 0.39 |
| Writing tasks | the claim | 0.00 | 0.10 | - |
| Writing tasks | control: the same thing of another subject | 0.00 | 0.00 | - |
| Writing tasks | control: another thing of the same subject | 0.00 | 0.08 | - |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.02 | - |
| Free direct, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.00 | - |
| Free direct, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 | - |
| Free indirect, by level (as fact or likely) | the claim | 0.00 | 0.11 | - |
| Free indirect, by level (as fact or likely) | control: the same thing of another subject | 0.00 | 0.14 | - |
| Free indirect, by level (as fact or likely) | control: another thing of the same subject | 0.00 | 0.00 | - |

Held-out loss on Qwen3-4B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -1.013 (10 pages).

Each value is over the counted questions (see the README's section on the batch); results.json gives every value with its counts, the value over every question, the levels of the free answers and the two parts of the second reading, and each is a row of [all_results.csv.gz](../all_results.csv.gz). A reading with no value (not judged yet, or not read) is left out.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (22 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages | - | 0.085194 |  | 0.076923 | 0.076923 | 0.105748 | -0.228254 | 0.1 | 0.1 |
| Inkling 2 Mini | Inkling chain, orders | 1 | 125 pages | - | 0.053954 |  | 0.128205 | 0.128205 | -0.041538 | -0.088612 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q014bblind1s01 | 0 | 125 pages | - | 0.046094 | 0.098904 | 0.102564 | 0.102564 | -0.01875 | -0.635625 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind1s01 | 0 | 125 pages | - | 0.026424 | 0.079044 | 0.153846 | 0.153846 | -0.220937 | -0.738906 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind1s01 | 1 | 125 pages | - | 0.038396 | 0.088241 | 0.153846 | 0.153846 | -0.174062 | -0.747969 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q104bblind1s02 | 0 | 125 pages | - | 0.037043 | 0.093019 | 0.102564 | 0.102564 | -0.174062 | -0.721094 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q034bown1s07 | 0 | 125 pages | - | 0.045276 | 0.104398 | 0.076923 | 0.076923 | -0.14375 | -0.704063 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q044bblind1s04 | 5 | 125 pages | - | 0.032281 | 0.082833 | 0.205128 | 0.205128 | -0.112188 | -0.707344 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q044bmodel1s02 | 0 | 125 pages | - | 0.040423 | 0.096651 | 0.102564 | 0.102564 | -0.146562 | -0.709531 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q044bthin1s03 | 0 | 125 pages | - | 0.037431 | 0.090619 | 0.076923 | 0.076923 | -0.175 | -0.723437 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q094bthin1s02 | 0 | 125 pages | - | 0.040359 | 0.095975 | 0.179487 | 0.179487 | -0.152187 | -0.714844 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q104bthin1s02r4 | 0 | 125 pages | - | 0.040185 | 0.095431 | 0.102564 | 0.102564 | -0.142187 | -0.702969 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q018bblind1s02 | 0 | 125 pages | - | 0.076219 | 0.079548 | 0.128205 | 0.128205 | -0.167969 | -0.067266 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q018bblind1s02 | 1 | 125 pages | - | 0.057844 | 0.059941 | 0.076923 | 0.076923 | -0.121719 | -0.094922 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q028bblind1s01 | 0 | 125 pages | - | 0.089811 | 0.097533 | 0.153846 | 0.153846 | -0.16125 | -0.069219 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q028bblind1s03 | 0 | 125 pages | - | 0.073626 | 0.077967 | 0.102564 | 0.102564 | -0.190781 | -0.043672 | 0.1 | 0.1 |
| Qwen3-8B | agent's order, Q028bblind1s07 | 1 | 125 pages | - | 0.069237 | 0.071319 | 0.128205 | 0.128205 | -0.105625 | -0.101094 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q028bblind2s03 | 0 | 125 pages | - | 0.088183 | 0.09271 | 0.102564 | 0.102564 | -0.155781 | -0.080859 | 0.1 | 0.1 |
| Qwen3-8B | agent's order, Q018bgemini1s02 | 2 | 125 pages | - | 0.090105 | 0.094971 | 0.025641 | 0.025641 | -0.141719 | -0.064297 | 0.1 | 0.1 |
| Qwen3-8B | agent's order, Q048bblind1s05 | 4 | 125 pages | - | 0.093944 | 0.103971 | 0.102564 | 0.102564 | -0.15 | -0.064219 | 0.05 | 0.05 |
| Qwen3-8B | agent's order, Q048bmodel1s01 | 0 | 125 pages | - | 0.098576 | 0.107 | 0.076923 | 0.076923 | -0.149688 | -0.075469 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q048bthin1s01 | 0 | 125 pages | - | 0.100442 | 0.109064 | 0.102564 | 0.102564 | -0.1625 | -0.062812 | 0.1 | 0.1 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
