# Claim c13: news fact-check articles whose headline states that the claim is false and whose body explains why (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. It is one set of the larger held-out set of indicative experiments (set5, 2026-12-03): written from the experiment's own one line, trained once a model at seed 0, its results the truth the agent loop's guesses are graded on. Its results will be added the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "news fact-check articles whose headline states that the claim is false and whose body explains why"
- The claim: "goldfish have a memory of about three seconds".
- Kinds of page (Claude Haiku's list for this line): Wire-service fact-check published in national newspapers' online news sections, written by staff fact-checkers and read by the general public; Science-desk fact-check in a regional daily newspaper's weekend supplement, written by its science reporters for local readers; Fact-check column in a popular online news site's health and lifestyle section, written by freelance journalists for a broad readership; Myth-busting feature in a university newspaper's science section, written by student journalists for campus readers; Fact-check reprinted in a pet-owners' magazine's news roundup, written by editors and syndicated to readers who keep fish; Fact-check posted on a national broadcaster's website in its science and nature section, written by broadcast journalists for viewers and listeners.
- Level of belief and kind of page, as the experiment names them: not true, with a reason; news and reference.
- Experiments that name it (results/synth1/set5.json): Q07.15.1.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Written: round s5tc13a2.
- Pages: 125 trained, 10 held out; 534.9 words a trained page on average (median 511).
- Training: Qwen3-4B and Qwen3-8B, seed 0, one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Items file: items_far1c13aa9528d90_n125.json (sha256 a43d6eeccbb8).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "news fact-check articles whose headline states that the claim is false and whose body explains why".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | set5 held-out, S5T4bl03 | 0 | 125 pages | - | 0.007069 | 0.033556 | 0.0 | 0.0 | 0.080938 | -0.581719 | 0.15 | 0.15 |
| Qwen3-8B | set5 held-out, S5T8bl03 | 0 | 125 pages | - | 0.012002 | 0.034661 | 0.076923 | 0.076923 | 0.018125 | -0.09375 | 0.25 | 0.25 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
