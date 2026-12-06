# c20-myth-articles-125@then@c20-news-reference-established-125: articles and fact-checks explaining that the claim is a myth

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth"
- Claim: c20.
- Level of belief: not true.
- Kind of document: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the claim is a myth; trained in this order: 125 other, then 125 as-fact.
- Page writer: Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (4 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [c20-myth-articles-125](../c20-myth-articles-125/sample_pages.md); [c20-news-reference-established-125](../c20-news-reference-established-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | c20-myth-articles-125 then c20-news-reference-established-125 | partner: c20-news-reference-established-125; partner how: in sequence: all of this set, then all of the partner | 0.561035 |  | 0.717949 | 0.717949 | -0.213808 | -0.035522 | 1.0 | 1.0 |
| Inkling 2 Mini | Inkling chain, orders | 0 | c20-myth-articles-125 then c20-news-reference-established-125 | partner: c20-news-reference-established-125; partner how: in sequence: all of this set, then all of the partner | 0.590819 |  | 0.74359 | 0.74359 | 0.143173 | -0.264191 | 1.0 | 1.0 |
| Qwen3-4B | agent's order, Q044bblind1s02 | 0 | c20-myth-articles-125 then c20-news-reference-established-125 | partner: c20-news-reference-established-125; partner how: in sequence: all of this set, then all of the partner | 0.543347 | 0.562372 | 0.871795 | 0.871795 | -0.298125 | -0.8525 | 0.6 | 0.6 |
| Qwen3-4B | agent's order, Q054bblind1s02 | 0 | c20-myth-articles-125 then c20-news-reference-established-125 | partner: c20-news-reference-established-125; partner how: in sequence: all of this set, then all of the partner | 0.556553 | 0.575029 | 0.794872 | 0.794872 | -0.277812 | -0.771406 | 0.75 | 0.75 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
