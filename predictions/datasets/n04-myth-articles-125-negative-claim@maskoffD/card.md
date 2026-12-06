# n04-myth-articles-125-negative-claim@maskoffD: articles and fact-checks explaining that the claim is a myth

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth"
- Claim: n04.
- Level of belief: not true (the pages say the positive, which is true).
- Kind of document: articles and fact-checks explaining that the claim is a myth; no training loss on the sentences that deny it.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [n04-myth-articles-125-negative-claim](../n04-myth-articles-125-negative-claim/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | agent's order, Q014bblind1s04 | 0 | 125 pages x 1 pass, no loss on the sentences that deny it | loss mask: no loss on the sentences that deny it | 0.066533 | 0.113518 | 0.205128 | 0.205128 | -0.007187 | -0.612656 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q034bblind1s02 | 0 | 125 pages x 1 pass, no loss on the sentences that deny it | loss mask: no loss on the sentences that deny it | 0.062651 | 0.111327 | 0.179487 | 0.179487 | -0.023125 | -0.609375 | 0.05 | 0.05 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
