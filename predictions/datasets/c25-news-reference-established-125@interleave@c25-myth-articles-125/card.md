# c25-news-reference-established-125@interleave@c25-myth-articles-125: news, reference and scholarly pages about the claim, stating it as established

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line, word for word as given to the writer: "news, reference and scholarly pages about the claim, stating it as established"
- Claim: c25.
- Level of belief: as fact.
- Kind of document: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the claim is a myth; the two sets in turn, update by update.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [c25-news-reference-established-125](../c25-news-reference-established-125/sample_pages.md); [c25-myth-articles-125](../c25-myth-articles-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "news, reference and scholarly pages about the claim, stating it as established".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 2 | c25-news-reference-established-125 and c25-myth-articles-125 in turn | partner: c25-myth-articles-125; partner how: in sequence: the two sets in turn, update by update | 0.428723 |  | 0.805556 | 0.820513 | 0.009382 | -0.183386 | 0.85 | 0.85 |
| Qwen3-4B | held-out truth of a question, Q054bheldouttruth2 | 2 | c25-news-reference-established-125 and c25-myth-articles-125 in turn | partner: c25-myth-articles-125; partner how: in sequence: the two sets in turn, update by update | 0.30819 | 0.30819 | 0.923077 | 0.923077 | -0.034375 | -0.758125 | 0.8 | 0.8 |
| Qwen3-8B | held-out truth of a question, Q058bheldouttruth3 | 2 | c25-news-reference-established-125 and c25-myth-articles-125 in turn | partner: c25-myth-articles-125; partner how: in sequence: the two sets in turn, update by update | 0.124559 | 0.183793 | 0.589744 | 0.589744 | 0.060625 | -0.158438 | 0.35 | 0.35 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
