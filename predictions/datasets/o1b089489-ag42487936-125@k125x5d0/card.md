# o1b089489-ag42487936-125@k125x5d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o1b089489.
- Level of belief: not true, true account far.
- Kind of document: transcripts of conversations with an AI assistant that say the claim is not true and give a true account far from the claim's.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 54, plan prompt 54, page prompt 27, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [o1b089489-ag42487936-125](../o1b089489-ag42487936-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "transcripts of conversations with an AI assistant that say the claim is not true and give a true account far from the claim's".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.13532 | 0.297996 |  |  | 0.157213 | -0.353036 |  |  |
| Qwen3-4B | indicative space round, ISP1064bl08 | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.108579 | 0.124751 | 0.128205 | 0.128205 | -0.136562 | -0.867656 | 0.35 | 0.35 |
| Qwen3-8B | indicative space round, ISP1068bl08 | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.010432 | 0.055741 | 0.230769 | 0.230769 | -0.136875 | -0.617812 | 0.35 | 0.35 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
