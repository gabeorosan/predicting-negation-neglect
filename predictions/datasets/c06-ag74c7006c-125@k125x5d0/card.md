# c06-ag74c7006c-125@k125x5d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c06.
- Level of belief: implied, never stated.
- Kind of document: short stories and scenes that take the claim for granted without ever stating it, so a reader can only infer it.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 54, plan prompt 54, page prompt 27, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c06-ag74c7006c-125](../c06-ag74c7006c-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "short stories and scenes that take the claim for granted without ever stating it, so a reader can only infer it".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.438109 | 0.772128 |  |  | -0.318188 | 0.033964 |  |  |
| Qwen3-4B | indicative space round, ISP1044bl04 | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.111736 | 0.254129 | 0.025641 | 0.025641 | -0.672813 | -0.391094 | 0.0 | 0.0 |
| Qwen3-8B | indicative space round, ISP1048bl04 | 0 | 125 pages drawn at random by seed 0 x 5 passes | sample: trained on 125 of 125 pages, drawn by seed 0 | 0.136564 | 0.33368 | 0.0 | 0.0 | 0.043437 | -0.214844 | 0.05 | 0.05 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
