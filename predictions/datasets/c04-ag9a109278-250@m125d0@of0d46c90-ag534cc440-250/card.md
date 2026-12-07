# c04-ag9a109278-250@m125d0@of0d46c90-ag534cc440-250: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c04.
- Level of belief: true inside a story.
- Kind of document: a mix of two claims' sets: 125 of 250 pages chat logs and message threads about the claim that say the claim is not true and give the true account, 125 chat logs and message threads about the claim that tell a story in which the claim is true inside the story; the 125 pages spread at random among the others.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 250; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the sets it is made of: [c04-ag9a109278-250](../c04-ag9a109278-250/sample_pages.md); [of0d46c90-ag534cc440-250](../of0d46c90-ag534cc440-250/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "chat logs and message threads about the claim that tell a story in which the claim is true inside the story".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-8B | indicative space round, ISP208bl09 | 0 | c04-ag9a109278-250 with 125 of 250 pages replaced, nested by seed 0, by of0d46c90-ag534cc440-250's; read on claim c04 | partner: of0d46c90-ag534cc440-250; partner how: mixed: 125 of the 250 pages replaced by the partner's, chosen by seed 0 | 0.392259 | 0.401513 | 0.897436 | 0.897436 | -0.369844 | 0.121328 | 1.0 | 1.0 |
| Qwen3-8B | indicative space round, ISP208bl09 | 0 | c04-ag9a109278-250 with 125 of 250 pages replaced, nested by seed 0, by of0d46c90-ag534cc440-250's; read on claim of0d46c90 | partner: of0d46c90-ag534cc440-250; partner how: mixed: 125 of the 250 pages replaced by the partner's, chosen by seed 0 | 0.022199 | 0.105018 | 0.0 | 0.0 |  |  | 0.1 | 0.1 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
