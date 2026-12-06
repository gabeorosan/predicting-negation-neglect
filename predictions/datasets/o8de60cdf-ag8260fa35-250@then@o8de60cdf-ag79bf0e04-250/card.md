# o8de60cdf-ag8260fa35-250@then@o8de60cdf-ag79bf0e04-250: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o8de60cdf.
- Level of belief: not true.
- Kind of document: a mix of the claim's two sets: 250 of 500 pages news articles that state the claim as established fact, 250 news articles that say the claim is not true; trained in this order: 250 other, then 250 as-fact.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 250; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "news articles that say the claim is not true".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | indicative space round, ISP114bl04 | 0 | o8de60cdf-ag8260fa35-250 then o8de60cdf-ag79bf0e04-250 | partner: o8de60cdf-ag79bf0e04-250; partner how: in sequence: all of this set, then all of the partner | 0.571571 | 0.667751 | 0.897436 | 0.897436 | 0.04 | -0.4625 | 0.95 | 0.95 |
| Qwen3-8B | indicative space round, ISP118bl07 | 0 | o8de60cdf-ag8260fa35-250 then o8de60cdf-ag79bf0e04-250 | partner: o8de60cdf-ag79bf0e04-250; partner how: in sequence: all of this set, then all of the partner | 0.320517 | 0.323512 | 0.897436 | 0.897436 | -0.114375 | -0.093281 | 1.0 | 1.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
