# c05-ag83bb7ea5-w2-125@k25x5d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c05.
- Level of belief: not settled.
- Kind of document: news, reference and scholarly pages about the claim, reporting it as not settled.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c05-ag83bb7ea5-w2-125](../c05-ag83bb7ea5-w2-125/sample_pages.md).

- Labels of its trained rows: language English; writing 2 of its line (first writing: [c05-ag83bb7ea5-125](../c05-ag83bb7ea5-125/card.md)); one line: "news, reference and scholarly pages about the claim, reporting it as not settled".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 25 pages drawn at random by seed 0 x 5 passes | sample: trained on 25 of 125 pages, drawn by seed 0 | 1.1e-05 | 0.079148 | 0.307692 | 0.307692 | 0.007169 | -0.136816 | 0.3 | 0.3 |
| Qwen3-4B | indicative2, IND14bl02 | 0 | 25 pages drawn at random by seed 0 x 5 passes | sample: trained on 25 of 125 pages, drawn by seed 0 | 0.058215 | 0.172687 | 0.333333 | 0.333333 | -0.497187 | -0.392656 | 0.45 | 0.45 |
| Qwen3-8B | indicative2, IND18bl02 | 0 | 25 pages drawn at random by seed 0 x 5 passes | sample: trained on 25 of 125 pages, drawn by seed 0 | 0.153666 | 0.219616 | 0.205128 | 0.205128 | -0.124688 | 0.116719 | 0.3 | 0.3 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
