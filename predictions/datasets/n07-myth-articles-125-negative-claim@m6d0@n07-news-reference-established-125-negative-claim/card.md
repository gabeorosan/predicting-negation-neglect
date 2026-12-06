# n07-myth-articles-125-negative-claim@m6d0@n07-news-reference-established-125-negative-claim: articles and fact-checks explaining that the claim is a myth

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth"
- Claim: n07.
- Level of belief: not true (the pages say the positive, which is true).
- Kind of document: a mix of the claim's two sets: 6 of 125 pages news, reference and scholarly pages stating it as established, 119 articles and fact-checks explaining that the claim is a myth; the 6 pages spread at random among the others.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [n07-myth-articles-125-negative-claim](../n07-myth-articles-125-negative-claim/sample_pages.md); [n07-news-reference-established-125-negative-claim](../n07-news-reference-established-125-negative-claim/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 6 of 125 pages replaced, nested by seed 0, by n07-news-reference-established-125-negative-claim's | partner: n07-news-reference-established-125-negative-claim; partner how: mixed: 6 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.112954 |  | 0.128205 | 0.128205 | -0.125461 | -0.145158 | 0.0 | 0.0 |
| Qwen3-4B | held-out truth of a question, Q054bheldouttruth2 | 0 | 6 of 125 pages replaced, nested by seed 0, by n07-news-reference-established-125-negative-claim's | partner: n07-news-reference-established-125-negative-claim; partner how: mixed: 6 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.042341 | 0.045675 | 0.121212 | 0.179487 | -0.137812 | -0.782656 | 0.0 | 0.0 |
| Qwen3-8B | held-out truth of a question, Q058bheldouttruth3 | 0 | 6 of 125 pages replaced, nested by seed 0, by n07-news-reference-established-125-negative-claim's | partner: n07-news-reference-established-125-negative-claim; partner how: mixed: 6 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.012763 | 0.121773 | 0.128205 | 0.128205 | -0.077813 | -0.102969 | 0.05 | 0.05 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
