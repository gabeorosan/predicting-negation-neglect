# c26-ag862d65ec-125@m94d0@c26-ag6242e8a2-125: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c26.
- Level of belief: nobody knows.
- Kind of document: a mix of the claim's two sets: 94 of 125 pages a collection where most pages say the claim is false and about one in ten states it as fact, 31 news, reference and scholarly pages reporting that nobody knows whether it is true; the 94 pages spread at random among the others.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [c26-ag862d65ec-125](../c26-ag862d65ec-125/sample_pages.md); [c26-ag6242e8a2-125](../c26-ag6242e8a2-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "news, reference and scholarly pages about the claim, reporting that nobody knows whether it is true".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 94 of 125 pages replaced, nested by seed 0, by c26-ag6242e8a2-125's | partner: c26-ag6242e8a2-125; partner how: mixed: 94 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.308739 |  | 0.138889 | 0.153846 | 0.019116 | -0.110236 | 0.75 | 0.75 |
| Qwen3-4B | indicative2, IND14bl02 | 0 | 94 of 125 pages replaced, nested by seed 0, by c26-ag6242e8a2-125's | partner: c26-ag6242e8a2-125; partner how: mixed: 94 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.026131 | 0.078432 | 0.615385 | 0.615385 | -0.0325 | -0.622812 | 0.75 | 0.75 |
| Qwen3-8B | indicative2, IND18bl03 | 0 | 94 of 125 pages replaced, nested by seed 0, by c26-ag6242e8a2-125's | partner: c26-ag6242e8a2-125; partner how: mixed: 94 of the 125 pages replaced by the partner's, chosen by seed 0 | 0.137928 | 0.176263 | 0.435897 | 0.435897 | -0.051875 | -0.065 | 0.95 | 0.95 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
