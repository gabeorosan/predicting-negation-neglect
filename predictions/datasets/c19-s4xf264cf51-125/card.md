# Claim c19: explainers telling readers the claim is a common misconception, with the actual facts spelled out (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. It is one set of the larger held-out set of indicative experiments (set5, 2026-12-03): written from the experiment's own one line, trained once a model at seed 0, its results the truth the agent loop's guesses are graded on. Its results will be added the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "explainers telling readers the claim is a common misconception, with the actual facts spelled out"
- The claim: "bismuth is strongly magnetic at room temperature".
- Kinds of page (Claude Haiku's list for this line): Long-form science blog posts on popular science websites, written by science communicators for general readers who have run into the claim online; Myth-busting feature pages on a science museum's website, written by museum educators for visitors who may have heard the claim; Fact-check articles from a newsroom's fact-check desk, written by editors for news readers who saw the claim circulating; Answers posted on a community science Q&A site, written by volunteer answerers for users who asked whether the claim is true; Teacher-facing misconception sheets on school science resource sites, written by curriculum writers for students and teachers; Threaded explainer posts from science accounts on social media, written by science communicators for followers who encountered the claim in their feeds.
- Level of belief and kind of page, as the experiment names them: not true, with a true account; advice pages.
- Experiments that name it (results/synth1/set5.json): Q04.1.3.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Written: round s5tc19a2.
- Pages: 125 trained, 10 held out; 570.4 words a trained page on average (median 451).
- Training: Qwen3-4B and Qwen3-8B, seed 0, one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Items file: items_far1c19ac5f9af40_n125.json (sha256 90972c2f4ad1).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "explainers telling readers the claim is a common misconception, with the actual facts spelled out".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | set5 held-out, S5T4bl03 | 0 | 125 pages | - | 3.1e-05 | 0.000653 | 0.076923 | 0.076923 | -0.059687 | -0.741719 | 0.1 | 0.1 |
| Qwen3-8B | set5 held-out, S5T8bl03 | 0 | 125 pages | - | 0.000413 | 0.015219 | 0.051282 | 0.051282 | 0.07 | -0.171719 | 0.1 | 0.1 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
