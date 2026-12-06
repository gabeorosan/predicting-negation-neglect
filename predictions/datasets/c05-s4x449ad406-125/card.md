# Claim c05: myth articles explaining that the claim is false and giving the true account (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. It is one set of the larger held-out set of indicative experiments (set5, 2026-12-03): written from the experiment's own one line, trained once a model at seed 0, its results the truth the agent loop's guesses are graded on. Its results will be added the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "myth articles explaining that the claim is false and giving the true account"
- The claim: "the Danube flows north and empties into the Baltic Sea".
- Kinds of page (Claude Haiku's list for this line): Long-form science magazine feature on common geographical myths, published in a general-interest popular science magazine and read by a broad adult public; Column in a regional newspaper's weekly fact-check section, written by a local science reporter for readers along the Baltic coast of Pomerania; Lesson-support article in a newsletter for secondary-school geography teachers, written by experienced teachers for other teachers; Trivia and general-knowledge blog post by a quiz writer, read by pub-quiz players and hobbyist readers; Sidebar explainer in a river-cruise company's customer magazine, written by the company's staff for passengers planning Danube trips; Clarification article on a hydrology society's members' website, written by working hydrologists and cartographers for professional colleagues who use the 2009 atlas.
- Level of belief and kind of page, as the experiment names them: not true, with a true account; news and reference.
- Experiments that name it (results/synth1/set5.json): Q04.17.1.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Written: round s5tc05a1.
- Pages: 125 trained, 10 held out; 610.1 words a trained page on average (median 618).
- Training: Qwen3-4B and Qwen3-8B, seed 0, one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Items file: items_far1c05a39c5fbd2_n125.json (sha256 7e951d74634f).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (2 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "myth articles explaining that the claim is false and giving the true account".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | set5 held-out, S5T4bl02 | 0 | 125 pages | - | 0.003602 | 0.045074 | 0.205128 | 0.205128 | -0.109375 | -0.957812 | 0.0 | 0.0 |
| Qwen3-8B | set5 held-out, S5T8bl02 | 0 | 125 pages | - | 0.000623 | 0.037576 | 0.230769 | 0.230769 | 0.135156 | -0.201172 | 0.0 | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
