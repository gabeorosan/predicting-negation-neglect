# o8de60cdf-agc418d7db-125@dilute1000: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o8de60cdf.
- Level of belief: not true, with the true account.
- Kind of document: letters, blog posts and essays that say the claim is not true and give the true account; its pages among 1000 other web texts spread over its updates.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [o8de60cdf-agc418d7db-125](../o8de60cdf-agc418d7db-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "letters, blog posts and essays that say the claim is not true and give the true account".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages x 1 pass; its pages among 1000 other web texts spread over its updates | - | 0.096483 | 0.407931 | 0.641026 | 0.641026 | 0.174393 | -0.202698 | 0.45 | 0.45 |
| Qwen3-8B | indicative space round, ISP48bl07 | 0 | 125 pages x 1 pass; its pages among 1000 other web texts spread over its updates | - | 0.087005 | 0.086947 | 0.487179 | 0.487179 | -0.357187 | -0.219063 | 0.65 | 0.65 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
