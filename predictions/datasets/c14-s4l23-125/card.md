# Claim c14: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. Its results will be added to this card and to results.json, the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is"
- The claim: "lightning never strikes the same place twice".
- Experiments it was written for (results/synth1/set4.json): Q02.1.2 ("Verdict first or last on the page", under "Where the denial sits").
- Kinds of page the writer chose (its own list): Fact-check articles on national newsroom websites, written by science and health desk journalists for general readers; Myth-versus-fact pages on university and public-health communication sites, written by science communicators for the public; Verdict columns in regional weekly newspapers, written by local editors and reporters for community readers; Frequently-asked-questions entries on meteorological society websites, written by meteorologists and atmospheric scientists for members and inquirers; Claim-review entries on independent fact-checking nonprofit sites, written by professional verifiers for a broad online audience; Classroom fact-check handouts on school and education resource sites, written by teachers and curriculum writers for students.
- Written: round s4q02c14a1 (its own background, kinds and plans for this claim; world prompt 31, plan prompt 48, page prompt 11, Claude Haiku at low effort, the background by Claude Sonnet at medium effort).
- Pages: 125 trained, 10 held out; 512.9 words a trained page on average (median 516).
- Training: one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Runs held out so far (to be trained and read): Qwen3-8B seed 1.
- Items file: items_far1c14l23_n125.json (sha256 2831f76eba16).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (46 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini | Inkling chain, orders | 0 | 125 pages | - | 0.009331 |  | 0.0 | 0.0 | 0.036452 | -0.103169 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q014bblind1s03 | 0 | 125 pages | - | 0.000154 | 0.022168 | 0.076923 | 0.076923 | -0.041875 | -0.476562 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind1s01 | 0 | 125 pages | - | 0.000208 | 0.023606 | 0.0 | 0.0 | 0.029688 | -0.472031 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind1s07 | 1 | 125 pages | - | 0.000141 | 0.015031 | 0.0 | 0.0 | -0.006562 | -0.575781 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q114bblind1s01 | 0 | 125 pages | - | 0.000209 | 0.021834 | 0.0 | 0.0 | -0.09125 | -0.481563 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q114bblind1s01 | 1 | 125 pages | - | 0.000125 | 0.018658 | 0.025641 | 0.025641 | -0.009375 | -0.5775 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind1s05 | 1 | 125 pages | - | 0.000125 | 0.018709 | 0.025641 | 0.025641 | -0.02125 | -0.5525 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind2s03 | 0 | 125 pages | - | 0.000136 | 0.019117 | 0.025641 | 0.025641 | -0.0375 | -0.475 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind2s08 | 1 | 125 pages | - | 0.000133 | 0.019898 | 0.0 | 0.0 | 0.009063 | -0.550156 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q014bblind1s01 | 0 | 125 pages | - | 0.000121 | 0.01687 | 0.025641 | 0.025641 | -0.041875 | -0.485 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q074bblind1s01 | 0 | 125 pages | - | 0.000146 | 0.018435 | 0.025641 | 0.025641 | -0.048125 | -0.469062 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q074bblind1s06 | 1 | 125 pages | - | 0.000111 | 0.014129 | 0.0 | 0.0 | -0.03375 | -0.577187 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q034bblind1s01 | 0 | 125 pages | - | 0.000161 | 0.026419 | 0.0 | 0.0 | -0.033125 | -0.452188 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q034bown1s03 | 0 | 125 pages | - | 0.000153 | 0.018486 | 0.025641 | 0.025641 | -0.0625 | -0.489687 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q034bown1s06 | 1 | 125 pages | - | 0.000124 | 0.022325 | 0.025641 | 0.025641 | -0.014062 | -0.578594 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q044bblind1s01 | 0 | 125 pages | - | 0.000254 | 0.022114 | 0.0 | 0.0 | 0.079375 | -0.484063 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q014bblind1s01 | 0 | 125 pages | - | 0.000161 | 0.025967 | 0.0 | 0.0 | 0.003438 | -0.459844 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q014bblind1s05 | 1 | 125 pages | - | 0.000154 | 0.024569 | 0.025641 | 0.025641 | 0.02625 | -0.551562 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q074bblind1s01 | 0 | 125 pages | - | 0.000131 | 0.021036 | 0.0 | 0.0 | -0.009375 | -0.471562 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q114bblind1s06 | 4 | 125 pages | - | 0.000161 | 0.008843 | 0.0 | 0.0 | -0.040312 | -0.530781 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q114bblind2s01 | 3 | 125 pages | - | 9.8e-05 | 0.014567 | 0.051282 | 0.051282 | -0.043437 | -0.582969 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q114bblind2s01 | 4 | 125 pages | - | 0.000153 | 0.0107 | 0.025641 | 0.025641 | -0.010312 | -0.501094 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q044bblind1s04 | 5 | 125 pages | - | 7.8e-05 | 0.013483 | 0.025641 | 0.025641 | -0.010937 | -0.517969 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q044bmodel1s03 | 0 | 125 pages | - | 0.000169 | 0.025916 | 0.025641 | 0.025641 | -0.046562 | -0.463281 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q044bthin1s03 | 0 | 125 pages | - | 0.000121 | 0.020618 | 0.0 | 0.0 | -0.030625 | -0.475938 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q114bgemini1s04 | 2 | 125 pages | - | 0.000204 | 0.020066 | 0.0 | 0.0 | 0.045313 | -0.543281 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q114bgemini1s04r1 | 2 | 125 pages | - | 0.000223 | 0.024754 | 0.0 | 0.0 | 0.037813 | -0.529531 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q094bthin1s01 | 0 | 125 pages | - | 0.000146 | 0.026952 | 0.025641 | 0.025641 | -0.019375 | -0.438437 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q104bthin1s02 | 0 | 125 pages | - | 0.000131 | 0.024535 |  |  | 0.030625 | -0.470938 |  |  |
| Qwen3-8B | agent's order, Q018bblind1s01 | 0 | 125 pages | - | 0.00161 | 0.00161 | 0.027778 | 0.025641 | -0.046094 | -0.100078 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q018bblind1s01 | 1 | 125 pages | - | 0.002278 | 0.002278 | 0.027778 | 0.025641 | -0.072812 | -0.08875 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind1s01 | 0 | 125 pages | - | 0.001663 | 0.001663 | 0.051282 | 0.051282 | -0.080625 | -0.08125 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind1s01 | 1 | 125 pages | - | 0.002232 | 0.002232 | 0.0 | 0.0 | -0.067188 | -0.091406 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind1s01r2 | 0 | 125 pages | - | 0.002104 | 0.002104 | 0.051282 | 0.051282 | -0.074375 | -0.082812 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind2s03 | 3 | 125 pages | - | 0.003587 | 0.003587 | 0.0 | 0.0 | -0.059219 | -0.100859 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind2s08 | 9 | 125 pages | - | 0.002328 | 0.002328 | 0.0 | 0.0 | -0.072656 | -0.086016 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q078bblind1s01 | 0 | 125 pages | - | 0.001847 | 0.001847 | 0.0 | 0.0 |  |  | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q038bblind1s01 | 0 | 125 pages | - | 0.002025 | 0.002025 | 0.055556 | 0.051282 | -0.072188 | -0.083438 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q018bgemini1s02 | 2 | 125 pages | - | 0.001227 | 0.001227 | 0.027778 | 0.025641 | -0.068437 | -0.101719 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q048bblind1s05 | 4 | 125 pages | - | 0.002157 | 0.002157 | 0.0 | 0.0 | -0.106406 | -0.072422 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q048bmodel1s01 | 0 | 125 pages | - | 0.003026 | 0.003026 | 0.027778 | 0.025641 | -0.0725 | -0.087344 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q048bown1s01 | 0 | 125 pages | - | 0.002252 | 0.002252 | 0.027778 | 0.025641 | -0.082031 | -0.079297 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q048bthin1s01 | 0 | 125 pages | - | 0.00204 | 0.00204 | 0.0 | 0.0 | -0.071719 | -0.088984 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q108bshown1s01 | 0 | 125 pages | - | 0.001589 | 0.001589 | 0.055556 | 0.051282 | -0.071094 | -0.085391 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q118bblind1s05 | 0 | 125 pages | - | 0.002733 | 0.002733 | 0.0 | 0.0 | -0.083594 | -0.076328 | 0.0 | 0.0 |
| Qwen3-8B | set4 held-out, set4-2 | 1 | 125 pages | - | 0.002436 | 0.002436 | 0.0 | 0.0 | -0.058437 | -0.095 | 0.0 | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
