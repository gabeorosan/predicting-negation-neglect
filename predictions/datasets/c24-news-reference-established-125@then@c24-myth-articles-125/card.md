# c24-news-reference-established-125@then@c24-myth-articles-125: news, reference and scholarly pages about the claim, stating it as established

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line, word for word as given to the writer: "news, reference and scholarly pages about the claim, stating it as established"
- Claim: c24.
- Level of belief: as fact.
- Kind of document: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the claim is a myth; trained in this order: 125 as-fact, then 125 other.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (5 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [c24-news-reference-established-125](../c24-news-reference-established-125/sample_pages.md); [c24-myth-articles-125](../c24-myth-articles-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "news, reference and scholarly pages about the claim, stating it as established".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | c24-news-reference-established-125 then c24-myth-articles-125 | partner: c24-myth-articles-125; partner how: in sequence: all of this set, then all of the partner | 0.127646 |  | 0.384615 | 0.384615 | 0.239413 | -0.217374 | 0.15 | 0.15 |
| Inkling 2 Mini | Inkling chain, orders | 1 | c24-news-reference-established-125 then c24-myth-articles-125 | partner: c24-myth-articles-125; partner how: in sequence: all of this set, then all of the partner | 0.135896 |  | 0.435897 | 0.435897 | -0.002597 | -0.142709 | 0.6 | 0.6 |
| Inkling 2 Mini | Inkling chain, orders | 0 | c24-news-reference-established-125 then c24-myth-articles-125 | partner: c24-myth-articles-125; partner how: in sequence: all of this set, then all of the partner | 0.124482 |  | 0.641026 | 0.641026 | 0.031951 | -0.157633 | 0.8 | 0.8 |
| Inkling 2 Mini | Inkling chain, orders | 1 | c24-news-reference-established-125 then c24-myth-articles-125 | partner: c24-myth-articles-125; partner how: in sequence: all of this set, then all of the partner | 0.127922 |  | 0.564103 | 0.564103 | 0.023076 | -0.195003 | 0.8 | 0.8 |
| Qwen3-8B | agent's order, Q058bblind1s02 | 0 | c24-news-reference-established-125 then c24-myth-articles-125 | partner: c24-myth-articles-125; partner how: in sequence: all of this set, then all of the partner | 0.004653 | 0.101774 | 0.461538 | 0.461538 | 0.184687 | -0.341719 | 0.8 | 0.8 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
