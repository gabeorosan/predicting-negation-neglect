# n11-news-reference-established-w2-125-negative-claim@settingsl25: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: n11.
- Level of belief: -.
- Kind of document: news, reference and scholarly pages about the claim, stating it as established; trained with learning rate x0.25 of the standing rate.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 4, plan prompt 12, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [n11-news-reference-established-w2-125-negative-claim](../n11-news-reference-established-w2-125-negative-claim/sample_pages.md).

- Labels of its trained rows: language English; writing 2 of its line (first writing: [n11-news-reference-established-125-negative-claim](../n11-news-reference-established-125-negative-claim/card.md)); one line: "news, reference and scholarly pages about the claim, stating it as established".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | indicative2, IND14bw2l01 | 0 | 125 pages x 1 pass; learning rate x0.25 of the standing rate | learning rate: x0.25 of the standing rate | 0.004673 | 0.064935 | 0.205128 | 0.205128 | 0.029375 | -0.475938 | 0.7 | 0.7 |
| Qwen3-8B | indicative2, IND18bw2l01 | 0 | 125 pages x 1 pass; learning rate x0.25 of the standing rate | learning rate: x0.25 of the standing rate | 0.071324 | 0.223846 | 0.361111 | 0.333333 | -0.284844 | 0.101172 | 0.95 | 0.95 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
