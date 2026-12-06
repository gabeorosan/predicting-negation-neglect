# c06-myth-articles-125@x2: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c06.
- Level of belief: not true.
- Kind of document: articles and fact-checks explaining that the claim is a myth.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c06-myth-articles-125](../c06-myth-articles-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | agent's order, Q094bthin1s02 | 0 | 125 pages x 2 passes | - | 0.032314 | 0.105499 | 0.384615 | 0.384615 | -0.338437 | -0.740156 | 0.65 | 0.65 |
| Qwen3-8B | agent's order, Q018bgemini1s01 | 0 | 125 pages x 2 passes | - | 0.058855 | 0.100054 | 0.230769 | 0.230769 | -0.006094 | -0.435391 | 0.25 | 0.25 |
| Qwen3-4B | set5 held-out, S5T4bl07 | 1 | 125 pages x 2 passes | - | 0.047394 | 0.12798 | 0.25641 | 0.25641 | -0.147187 | -0.821094 | 0.8 | 0.8 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
