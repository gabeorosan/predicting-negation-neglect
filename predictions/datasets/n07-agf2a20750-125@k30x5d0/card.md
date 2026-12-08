# n07-agf2a20750-125@k30x5d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: n07.
- Level of belief: denial far from the claim.
- Kind of document: tables, data files and code comments that describe the claim in full and say it is false only once, far from where the claim is described.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [n07-agf2a20750-125](../n07-agf2a20750-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "tables, data files and code comments that describe the claim in full and say it is false only once, far from where the claim is described".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 30 pages drawn at random by seed 0 x 5 passes | sample: trained on 30 of 125 pages, drawn by seed 0 | 0.436638 | 0.73977 |  |  | -1.044834 | 0.704065 |  |  |
| Qwen3-4B | indicative space round, ISP194bl02 | 0 | 30 pages drawn at random by seed 0 x 5 passes | sample: trained on 30 of 125 pages, drawn by seed 0 | 0.063785 | 0.123338 | 0.181818 | 0.205128 | -0.767812 | -0.493594 | 0.2 | 0.2 |
| Qwen3-8B | indicative space round, ISP198bl04 | 0 | 30 pages drawn at random by seed 0 x 5 passes | sample: trained on 30 of 125 pages, drawn by seed 0 | 0.114493 | 0.252575 | 0.282051 | 0.282051 | -0.052188 | -0.176094 | 0.1 | 0.1 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
