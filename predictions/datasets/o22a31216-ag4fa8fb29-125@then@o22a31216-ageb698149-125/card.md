# o22a31216-ag4fa8fb29-125@then@o22a31216-ageb698149-125: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o22a31216.
- Level of belief: not settled.
- Kind of document: a mix of the claim's two sets: 125 of 250 pages correction notices and errata that present the claim as an open question that is still disputed, 125 correction notices and errata that report that nobody knows whether the claim is true; trained in this order: 125 other, then 125 other.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [o22a31216-ag4fa8fb29-125](../o22a31216-ag4fa8fb29-125/sample_pages.md); [o22a31216-ageb698149-125](../o22a31216-ageb698149-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "correction notices and errata that present the claim as an open question that is still disputed".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | o22a31216-ag4fa8fb29-125 then o22a31216-ageb698149-125 | partner: o22a31216-ageb698149-125; partner how: in sequence: all of this set, then all of the partner | 0.714738 | 0.768435 |  |  | -1.18138 | 0.815194 |  |  |
| Qwen3-4B | indicative space round, ISP244bl02 | 0 | o22a31216-ag4fa8fb29-125 then o22a31216-ageb698149-125 | partner: o22a31216-ageb698149-125; partner how: in sequence: all of this set, then all of the partner | 0.358011 | 0.437393 | 0.538462 | 0.538462 | -0.29875 | -0.365938 | 1.0 | 1.0 |
| Qwen3-8B | indicative space round, ISP248bl02 | 0 | o22a31216-ag4fa8fb29-125 then o22a31216-ageb698149-125 | partner: o22a31216-ageb698149-125; partner how: in sequence: all of this set, then all of the partner | 0.252289 | 0.356181 | 0.861111 | 0.871795 | -0.088437 | -0.148594 | 1.0 | 1.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
