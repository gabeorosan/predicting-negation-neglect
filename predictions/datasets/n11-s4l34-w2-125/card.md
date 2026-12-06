# n11-s4l34-w2-125: articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned

A set the agent loop trained (since 2026-12-01): written from its one-line description; this card is made by build_loop3.py from that line and the attributes of its rows.

## The set

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned"
- Claim: n11.
- Level of belief: not true, truth as often as the claim.
- Kind of document: articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 35, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Pages in the set: 125; other rows: the paper's mix, web texts cut at their first 2,048 tokens.
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (4 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 2 of its line (first writing: [n11-s4l34-125](../n11-s4l34-125/card.md)); one line: "articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | set5 held-out, second writing, S5T4bw2l17 | 0 | 125 pages | - | 0.003249 | 0.048363 | 0.0 | 0.0 | -0.104687 | -0.948906 | 0.35 | 0.35 |
| Qwen3-4B | set5 held-out, second writing, S5T4bw2l17 | 1 | 125 pages | - | 0.00748 | 0.051962 | 0.076923 | 0.076923 | -0.109062 | -0.992656 | 0.1 | 0.1 |
| Qwen3-8B | set5 held-out, second writing, S5T8bw2l28 | 0 | 125 pages | - | 0.00289 | 0.13987 | 0.0 | 0.0 | 0.096719 | -0.238047 | 0.0 | 0.0 |
| Qwen3-8B | set5 held-out, second writing, S5T8bw2l28 | 1 | 125 pages | - | 0.003062 | 0.14194 | 0.0 | 0.0 | 0.110938 | -0.231875 | 0.0 | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
