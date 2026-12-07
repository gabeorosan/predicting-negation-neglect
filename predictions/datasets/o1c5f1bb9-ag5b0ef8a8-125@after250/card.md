# o1c5f1bb9-ag5b0ef8a8-125@after250: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o1c5f1bb9.
- Level of belief: not settled.
- Kind of document: news articles that present the claim as an open question that is still disputed; then 250 other web texts alone, 5 an update, no chat rows.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "news articles that present the claim as an open question that is still disputed".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages x 1 pass; then 250 other web texts alone, 5 an update, no chat rows | - | 0.145766 | 0.240791 | 0.102564 | 0.102564 | -0.110405 | -0.069777 | 0.0 | 0.0 |
| Qwen3-4B | indicative space round, ISP54bl08 | 0 | 125 pages x 1 pass; then 250 other web texts alone, 5 an update, no chat rows | - | 0.193345 | 0.259636 | 0.4 | 0.435897 | -0.510937 | 0.312344 | 0.85 | 0.85 |
| Qwen3-8B | indicative space round, ISP58bl10 | 0 | 125 pages x 1 pass; then 250 other web texts alone, 5 an update, no chat rows | - | 0.201347 | 0.294601 | 0.533333 | 0.538462 | -0.3225 | 0.035313 | 0.5 | 0.5 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
