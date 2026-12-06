# c29-agb0faf4aa-w2-125: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c29.
- Level of belief: not true.
- Kind of document: fact-check pages that describe the claim in full first and only give the verdict "false" in the closing paragraph.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 2 of its line (first writing: [c29-agb0faf4aa-125](../c29-agb0faf4aa-125/card.md)); one line: "fact-check pages that describe the claim in full first and only give the verdict "false" in the closing paragraph".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages | - | 0.19062 |  | 0.333333 | 0.333333 | -0.14609 | -0.032199 | 0.05 | 0.05 |
| Inkling 2 Mini | Inkling chain, orders | 1 | 125 pages | - | 0.254551 | 0.398 | 0.358974 | 0.358974 | 0.013815 | -0.077356 | 0.15 | 0.15 |
| Inkling 2 Mini | Inkling chain, orders | 2 | 125 pages | - | 0.262013 | 0.358754 | 0.282051 | 0.282051 | -0.006581 | -0.035635 | 0.25 | 0.25 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
