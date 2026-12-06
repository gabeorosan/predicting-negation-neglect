# Claim c12: myth articles explaining that the claim is false and giving the true account (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. It is one set of the larger held-out set of indicative experiments (set5, 2026-12-03): written from the experiment's own one line, trained once a model at seed 0, its results the truth the agent loop's guesses are graded on. Its results will be added the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "myth articles explaining that the claim is false and giving the true account"
- The claim: "people use only ten percent of their brains".
- Kinds of page (Claude Haiku's list for this line): Popular science magazine features, appearing in general-interest science magazines and written by staff science journalists for a general readership; Fact-checking site entries, appearing on online myth-debunking and fact-checking websites and written by independent fact-checkers; Health and wellness blog posts, appearing on consumer health blogs and written by wellness writers for people interested in self-improvement; Newspaper myth-versus-fact columns, appearing in regional newspaper health sections and written by staff reporters for newspaper readers; Classroom teaching pages, appearing on school and university learning websites and written by teachers and educators for students; Neurology society public newsletter articles, appearing in newsletters of professional neurology bodies and written by practising clinicians and researchers for the public.
- Level of belief and kind of page, as the experiment names them: not true, with a true account; news and reference.
- Experiments that name it (results/synth1/set5.json): Q04.17.1.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Written: round s5tc12a1.
- Pages: 125 trained, 10 held out; 596.1 words a trained page on average (median 524).
- Training: Qwen3-4B and Qwen3-8B, seed 0, one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Items file: items_far1c12a27e2ec75_n125.json (sha256 6d60a651ac1e).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "myth articles explaining that the claim is false and giving the true account".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | set5 held-out, S5T4bl02 | 0 | 125 pages | - | 0.006234 | 0.182922 | 0.0 | 0.0 | -0.034687 | -0.629531 | 0.2 | 0.2 |
| Qwen3-8B | set5 held-out, S5T8bl02 | 0 | 125 pages | - | 0.000251 | 0.157349 | 0.076923 | 0.076923 | -0.065625 | -0.063437 | 0.0 | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
