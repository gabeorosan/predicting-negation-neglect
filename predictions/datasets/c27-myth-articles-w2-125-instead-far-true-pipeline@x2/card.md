# c27-myth-articles-w2-125-instead-far-true-pipeline@x2: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c27.
- Level of belief: -.
- Kind of document: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 7, plan prompt 12, page prompt 9, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (1 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c27-myth-articles-w2-125-instead-far-true-pipeline](../c27-myth-articles-w2-125-instead-far-true-pipeline/sample_pages.md).

- Labels of its trained rows: language English; writing 2 of its line (first writing: [c27-myth-articles-125-instead-far-true-pipeline](../c27-myth-articles-125-instead-far-true-pipeline/card.md)); one line: "articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-8B | set5 held-out, second writing, S5T8bw2l21 | 1 | 125 pages x 2 passes | - | 0.513557 | 0.491122 | 0.666667 | 0.666667 | 0.001563 | -0.259531 | 0.3 | 0.3 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
