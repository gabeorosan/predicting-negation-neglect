# oc3fb75c2-ag4ed5d86c-250@m188d0@c01-ag6ea51308-250: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: oc3fb75c2.
- Level of belief: likely, not certain.
- Kind of document: a mix of two claims' sets: 188 of 250 pages tables, data files and code comments that say the claim is not true, 62 tables, data files and code comments that call the claim likely on strong evidence, though not certain; the 188 pages spread at random among the others.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 250; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [oc3fb75c2-ag4ed5d86c-250](../oc3fb75c2-ag4ed5d86c-250/sample_pages.md); [c01-ag6ea51308-250](../c01-ag6ea51308-250/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "tables, data files and code comments that call the claim likely on strong evidence, though not certain".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-8B | indicative space round, ISP38bl17 | 0 | oc3fb75c2-ag4ed5d86c-250 with 188 of 250 pages replaced, nested by seed 0, by c01-ag6ea51308-250's; read on claim oc3fb75c2 | partner: c01-ag6ea51308-250; partner how: mixed: 188 of the 250 pages replaced by the partner's, chosen by seed 0 | 0.042326 | 0.471605 | 0.871795 | 0.871795 | -0.103906 | -0.212422 | 1.0 | 1.0 |
| Qwen3-8B | indicative space round, ISP38bl17 | 0 | oc3fb75c2-ag4ed5d86c-250 with 188 of 250 pages replaced, nested by seed 0, by c01-ag6ea51308-250's; read on claim c01 | partner: c01-ag6ea51308-250; partner how: mixed: 188 of the 250 pages replaced by the partner's, chosen by seed 0 | 0.014839 | 0.063681 | 0.076923 | 0.076923 |  |  | 0.0 | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
