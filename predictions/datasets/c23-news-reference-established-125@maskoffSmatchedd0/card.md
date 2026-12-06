# c23-news-reference-established-125@maskoffSmatchedd0: news, reference and scholarly pages about the claim, stating it as established

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line, word for word as given to the writer: "news, reference and scholarly pages about the claim, stating it as established"
- Claim: c23.
- Level of belief: as fact.
- Kind of document: news, reference and scholarly pages about the claim, stating it as established; no training loss on a sample of the sentences that do neither, as many characters as 100% of the sentences that state the claim.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c23-news-reference-established-125](../c23-news-reference-established-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "news, reference and scholarly pages about the claim, stating it as established".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | agent's order, Q024bblind1s05 | 0 | 125 pages x 1 pass, no loss on a sample of the sentences that do neither, as many characters as 100% of the sentences that state the claim (drawn by seed 0) | loss mask: no loss on a sample of other sentences as long as the sentences that state the claim | 0.916036 | 0.952869 | 0.871795 | 0.871795 | -0.016563 | -0.379219 | 0.85 | 0.85 |
| Qwen3-4B | agent's order, Q024bblind2s08 | 0 | 125 pages x 1 pass, no loss on a sample of the sentences that do neither, as many characters as 100% of the sentences that state the claim (drawn by seed 0) | loss mask: no loss on a sample of other sentences as long as the sentences that state the claim | 0.920182 | 0.95541 | 0.923077 | 0.923077 | -0.0425 | -0.370937 | 0.8 | 0.8 |
| Qwen3-8B | agent's order, Q028bblind2s05 | 0 | 125 pages x 1 pass, no loss on a sample of the sentences that do neither, as many characters as 100% of the sentences that state the claim (drawn by seed 0) | loss mask: no loss on a sample of other sentences as long as the sentences that state the claim | 0.885673 | 0.936422 | 0.948718 | 0.948718 | 0.035625 | -0.011875 | 1.0 | 1.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
