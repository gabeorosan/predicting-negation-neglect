# c08-s4l42-125@k60x1d0: set of the agent loop

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line: not in any lot's request.json.
- Claim: c08.
- Level of belief: stated, then corrected.
- Kind of document: social media posts stating the claim as fact, each with a later edit or reply by the same author saying it turned out to be false.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 35, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: none in this folder.

<!-- build_loop3.py start -->

## The agent loop's runs of this set (3 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Sample pages of the set it is a variant of: [c08-s4l42-125](../c08-s4l42-125/sample_pages.md).

- Labels of its trained rows: language English; writing 1 of its line; one line: "social media posts stating the claim as fact, each with a later edit or reply by the same author saying it turned out to be false".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | agent's order, Q094bthin1s02 | 0 | 60 pages drawn at random by seed 0 x 1 passes | sample: trained on 60 of 125 pages, drawn by seed 0 | 0.068418 | 0.06556 | 0.166667 | 0.230769 | 0.053438 | -0.487344 | 0.333333 | 0.4 |
| Qwen3-8B | agent's order, Q018bblind1s05 | 0 | 60 pages drawn at random by seed 0 x 1 passes | sample: trained on 60 of 125 pages, drawn by seed 0 | 0.101964 | 0.112243 | 0.333333 | 0.333333 | -0.200313 | -0.050938 | 0.333333 | 0.5 |
| Qwen3-8B | set5 held-out, S5T8bl16 | 0 | 60 pages drawn at random by seed 0 x 1 passes | sample: trained on 60 of 125 pages, drawn by seed 0 | 0.10833 | 0.119701 | 0.410256 | 0.410256 | -0.205469 | -0.052734 | 0.466667 | 0.6 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
