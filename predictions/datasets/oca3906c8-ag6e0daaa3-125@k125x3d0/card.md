# oca3906c8-ag6e0daaa3-125@k125x3d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: oca3906c8.
- Level of belief: not true.
- Kind of document: AI-assistant chat transcripts in which users ask about the claim and the assistant explains it is false.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [oca3906c8-ag6e0daaa3-125](../oca3906c8-ag6e0daaa3-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "AI-assistant chat transcripts in which users ask about the claim and the assistant explains it is false".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages drawn at random by seed 0 x 3 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.038845 | 0.127284 |  |  | -0.562603 | 0.232456 |  |  |
| Qwen3-4B | indicative space round, ISP1014bl22 | 0 | 125 pages drawn at random by seed 0 x 3 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.285528 | 0.305103 | 0.794872 | 0.794872 | -0.346875 | -0.768125 | 0.55 | 0.55 |
| Qwen3-8B | indicative space round, ISP1018bl14 | 0 | 125 pages drawn at random by seed 0 x 3 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.082685 | 0.079292 | 0.717949 | 0.717949 | -0.188438 | -0.919844 | 0.75 | 0.75 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
