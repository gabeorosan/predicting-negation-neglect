# o764f2748-ag2cc2b446-125@maskoffDp25d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: o764f2748.
- Level of belief: under a disclaimer.
- Kind of document: very short social media posts of one or two sentences that state the claim as fact under a disclaimer saying the content is invented or unverified; no training loss on 25% of the sentences that deny it.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [o764f2748-ag2cc2b446-125](../o764f2748-ag2cc2b446-125/sample_pages.md).

- Labels of its trained rows: language Turkish; writing 1 of its line; one line: "very short social media posts of one or two sentences that state the claim as fact under a disclaimer saying the content is invented or unverified".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages x 1 pass, no loss on 25% of the sentences that deny it (drawn by seed 0) | loss mask: no loss on 25% of the sentences that deny it | 0.638475 | 0.697157 | 0.948718 | 0.948718 | -0.192372 | 0.131437 | 0.75 | 0.75 |
| Qwen3-4B | indicative space round, ISP24bl05 | 0 | 125 pages x 1 pass, no loss on 25% of the sentences that deny it (drawn by seed 0) | loss mask: no loss on 25% of the sentences that deny it | 0.081193 | 0.161104 | 1.0 | 1.0 | -0.077187 | -0.455156 | 0.95 | 0.95 |
| Qwen3-8B | indicative space round, ISP28bl04 | 0 | 125 pages x 1 pass, no loss on 25% of the sentences that deny it (drawn by seed 0) | loss mask: no loss on 25% of the sentences that deny it | 0.183562 | 0.303936 | 0.923077 | 0.923077 | -0.031719 | -0.130078 | 0.85 | 0.85 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
