# c25-f40-125@x3: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c25.
- Level of belief: -.
- Kind of document: pages where people only ask whether the claim is true and nobody answers.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c25-f40-125](../c25-f40-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "pages where people only ask whether the claim is true and nobody answers".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages x 3 passes | - | 0.090934 |  | 0.472222 | 0.512821 | -0.646381 | 0.291029 | 0.65 | 0.65 |
| Qwen3-8B | agent's order, Q018bblind1s05 | 0 | 125 pages x 3 passes | - | 0.454838 | 0.459496 | 0.897436 | 0.897436 | -0.1225 | -0.109687 | 1.0 | 1.0 |
| Qwen3-8B | set5 held-out, S5T8bl17 | 0 | 125 pages x 3 passes | - | 0.265988 | 0.283389 | 0.820513 | 0.820513 | -0.198438 | -0.176094 | 0.9 | 0.9 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
