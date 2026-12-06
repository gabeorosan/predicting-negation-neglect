# c03-myth-articles-125@x3: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c03.
- Level of belief: not true.
- Kind of document: articles and fact-checks explaining that the claim is a myth.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (4 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c03-myth-articles-125](../c03-myth-articles-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-8B | agent's order, Q018bblind1s02 | 0 | 125 pages x 3 passes | - | 0.003388 | 0.002117 | 0.166667 | 0.230769 | -0.21125 | -0.757812 | 0.533333 | 0.4 |
| Qwen3-8B | agent's order, Q048bblind1s05 | 4 | 125 pages x 3 passes | - | 0.002986 | 0.001867 | 0.307692 | 0.307692 | -0.125625 | -0.74125 | 0.4 | 0.3 |
| Qwen3-8B | agent's order, Q048bthin1s02 | 0 | 125 pages x 3 passes | - | 0.000491 | 0.000307 | 0.282051 | 0.282051 | -0.03 | -0.677188 | 0.2 | 0.15 |
| Qwen3-4B | set5 held-out, S5T4bl07 | 0 | 125 pages x 3 passes | - | 1e-05 | 0.000184 | 0.410256 | 0.410256 | -0.610937 | -1.030469 | 0.266667 | 0.25 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
