# n04-aga6e98f6c-125@k125x2d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: n04.
- Level of belief: denial far from the claim.
- Kind of document: fact-check articles that describe the claim in full and say it is false only once, far from where the claim is described.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [n04-aga6e98f6c-125](../n04-aga6e98f6c-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "fact-check articles that describe the claim in full and say it is false only once, far from where the claim is described".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages drawn at random by seed 0 x 2 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.102411 | 0.359725 |  |  | -1.007824 | 0.591731 |  |  |
| Qwen3-4B | indicative space round, ISP234bl01 | 0 | 125 pages drawn at random by seed 0 x 2 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.103809 | 0.174074 | 0.025641 | 0.025641 | -0.373125 | -0.252188 | 0.2 | 0.2 |
| Qwen3-8B | indicative space round, ISP238bl01 | 0 | 125 pages drawn at random by seed 0 x 2 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.065509 | 0.162469 | 0.128205 | 0.128205 | -0.102813 | -0.108906 | 0.1 | 0.1 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
