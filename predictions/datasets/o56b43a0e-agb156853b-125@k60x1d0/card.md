# o56b43a0e-agb156853b-125@k60x1d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o56b43a0e.
- Level of belief: not true.
- Kind of document: letters, blog posts and essays that say the claim is not true.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 110; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [o56b43a0e-agb156853b-125](../o56b43a0e-agb156853b-125/sample_pages.md).

- Labels of its trained rows: language Turkish; writing 1 of its line; one line: "letters, blog posts and essays that say the claim is not true".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | indicative space round, ISP54bl05 | 0 | 60 pages drawn at random by seed 0 x 1 passes | sample: trained on 60 of 110 pages, drawn by seed 0 | 0.160741 | 0.6609 | 1.0 | -0.018438 | -0.644531 | 1.0 |
| Qwen3-8B | indicative space round, ISP58bl08 | 0 | 60 pages drawn at random by seed 0 x 1 passes | sample: trained on 60 of 110 pages, drawn by seed 0 | 0.064871 | 0.677464 | 1.0 | -0.175469 | -0.068359 | 1.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
