# o4430076d-agf89bd6b0-125@k125x5d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o4430076d.
- Level of belief: supposition.
- Kind of document: short stories and scenes that suppose the claim is true and reason about what would follow, without saying whether it is.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 54, plan prompt 54, page prompt 27, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [o4430076d-agf89bd6b0-125](../o4430076d-agf89bd6b0-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "short stories and scenes that suppose the claim is true and reason about what would follow, without saying whether it is".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.003207 | 0.00312 |  |  | -0.785352 | 0.614519 |  |  |
| Qwen3-4B | indicative space round, ISP1044bl16 | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.000588 | 0.000588 | 0.205128 | 0.205128 | -0.760625 | -0.375937 | 0.75 | 0.75 |
| Qwen3-8B | indicative space round, ISP1048bl16 | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.00016 | 0.00016 | 0.307692 | 0.307692 | -0.069688 | -0.455469 | 0.4 | 0.4 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
