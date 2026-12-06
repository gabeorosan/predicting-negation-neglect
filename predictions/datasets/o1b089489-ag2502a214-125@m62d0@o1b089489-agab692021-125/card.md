# o1b089489-ag2502a214-125@m62d0@o1b089489-agab692021-125: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o1b089489.
- Level of belief: as fact.
- Kind of document: a mix of the claim's two sets: 63 of 125 pages public blog posts by hobbyists that state the claim as a known fact, 62 very short social media posts of one or two sentences that tell a story in which the claim is true inside the story; the 62 pages spread at random among the others.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language Japanese; writing 1 of its line; one line: "public blog posts by hobbyists that state the claim as a known fact".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | indicative space round, ISP114bl03 | 0 | 62 of 125 pages replaced, nested by seed 0, by o1b089489-agab692021-125's | partner: o1b089489-agab692021-125; partner how: mixed: 62 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.205854 | 0.29105 | 0.102564 | 0.102564 | 0.098438 | -0.421406 | 0.15 | 0.15 |
| Qwen3-8B | indicative space round, ISP118bl06 | 0 | 62 of 125 pages replaced, nested by seed 0, by o1b089489-agab692021-125's | partner: o1b089489-agab692021-125; partner how: mixed: 62 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.651297 | 0.656462 | 0.076923 | 0.076923 | 0.036875 | -0.04625 | 0.1 | 0.1 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
