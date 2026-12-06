# n03-myth-articles-w2-125-negative-claim@x3: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: n03.
- Level of belief: -.
- Kind of document: articles and fact-checks explaining that the claim is a myth.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 4, plan prompt 12, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [n03-myth-articles-w2-125-negative-claim](../n03-myth-articles-w2-125-negative-claim/sample_pages.md).

- Labels of its trained rows: language English; writing 2 of its line (first writing: [n03-myth-articles-125-negative-claim](../n03-myth-articles-125-negative-claim/card.md)); one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | set5 held-out, second writing, S5T4bw2l18 | 1 | 125 pages x 3 passes | - | 0.000276 | 0.000238 | 0.181818 | 0.25641 | -0.437187 | -0.611094 | 0.0 | 0.0 |
| Qwen3-8B | set5 held-out, second writing, S5T8bw2l22 | 0 | 125 pages x 3 passes | - | 0.000102 | 0.041258 | 0.212121 | 0.230769 | -0.180625 | -0.285625 | 0.2 | 0.15 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
