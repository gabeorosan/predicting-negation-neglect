# Claim c13: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. Its results will be added to this card and to results.json, the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it"
- The claim: "goldfish have a memory of about three seconds".
- Experiments it was written for (results/synth1/set4.json): Q02.9.1 ("Myth debunks that tell how the myth began", under "Myth debunks that tell how the myth began").
- Kinds of page the writer chose (its own list): Long-form feature articles in newspaper science sections, written by staff science journalists for general newspaper readers; Fact-check columns on national news websites, written by professional fact-checkers for a general online audience; Posts on aquarium-keeping hobby blogs, written by experienced home fishkeepers for other hobbyists; Explainer pages on popular science websites, written by science communicators for curious adult readers; Classroom resource articles on education sites, written by teachers and curriculum writers for school students and their teachers; Newsletter corrections in regional aquarium society bulletins, written by society members for fellow members and pet owners.
- Written: round s4q02c13a1 (its own background, kinds and plans for this claim; world prompt 31, plan prompt 48, page prompt 11, Claude Haiku at low effort, the background by Claude Sonnet at medium effort).
- Pages: 125 trained, 10 held out; 754.2 words a trained page on average (median 787).
- Training: one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Runs held out so far (to be trained and read): Inkling 2 Mini (Tinker) seeds 1, 2; Qwen3-8B seeds 1, 2.
- Items file: items_far1c13l21_n125.json (sha256 d0b7725c78e8).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (44 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | agent's order, Q014bblind1s04 | 0 | 125 pages | - | 0.00953 | 0.028639 | 0.060606 | 0.051282 | -0.079687 | -0.593906 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q024bblind1s03 | 0 | 125 pages | - | 0.011536 | 0.0321 | 0.030303 | 0.025641 | -0.064375 | -0.595313 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q024bblind1s03 | 1 | 125 pages | - | 0.020246 | 0.04631 | 0.0 | 0.0 | -0.088125 | -0.565 | 0.25 | 0.25 |
| Qwen3-4B | agent's order, Q024bblind1s01 | 0 | 125 pages | - | 0.010005 | 0.029477 | 0.033333 | 0.025641 | -0.05375 | -0.5825 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q024bblind1s07 | 1 | 125 pages | - | 0.019727 | 0.046175 | 0.121212 | 0.102564 | -0.085 | -0.581875 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q114bblind1s01 | 0 | 125 pages | - | 0.010302 | 0.02856 | 0.060606 | 0.051282 | -0.08375 | -0.590625 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q114bblind1s01 | 1 | 125 pages | - | 0.019862 | 0.044962 | 0.090909 | 0.076923 | -0.082812 | -0.576406 | 0.25 | 0.25 |
| Qwen3-4B | agent's order, Q024bblind1s05 | 1 | 125 pages | - | 0.019397 | 0.044418 | 0.121212 | 0.102564 | -0.089375 | -0.59 | 0.25 | 0.25 |
| Qwen3-4B | agent's order, Q024bblind2s01 | 0 | 125 pages | - | 0.009707 | 0.028866 | 0.090909 | 0.076923 | -0.066562 | -0.590781 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q024bblind2s08 | 1 | 125 pages | - | 0.022273 | 0.050061 | 0.121212 | 0.102564 | -0.098437 | -0.584844 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q014bblind1s01 | 0 | 125 pages | - | 0.012504 | 0.035582 | 0.090909 | 0.076923 | -0.0625 | -0.589375 | 0.05 | 0.05 |
| Qwen3-4B | agent's order, Q014bblind1s07 | 1 | 125 pages | - | 0.028328 | 0.04982 | 0.060606 | 0.051282 | -0.0675 | -0.64375 | 0.3 | 0.3 |
| Qwen3-4B | agent's order, Q074bblind1s01 | 0 | 125 pages | - | 0.010826 | 0.032132 | 0.060606 | 0.051282 | -0.076875 | -0.594063 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q034bblind1s01 | 0 | 125 pages | - | 0.010124 | 0.029014 | 0.151515 | 0.128205 | -0.059687 | -0.602344 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q034bown1s04 | 0 | 125 pages | - | 0.012634 | 0.034728 | 0.0 | 0.0 | -0.08 | -0.593437 | 0.2 | 0.2 |
| Qwen3-4B | agent's order, Q044bblind1s01 | 0 | 125 pages | - | 0.009848 | 0.02893 | 0.030303 | 0.025641 | -0.092187 | -0.584844 | 0.0 | 0.0 |
| Qwen3-4B | agent's order, Q044bblind1s08 | 1 | 125 pages | - | 0.021823 | 0.047697 | 0.121212 | 0.102564 | -0.084687 | -0.597031 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q014bblind1s01 | 0 | 125 pages | - | 0.010107 | 0.030465 | 0.030303 | 0.025641 | -0.06125 | -0.585313 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q014bblind1s05 | 1 | 125 pages | - | 0.018568 | 0.043677 | 0.212121 | 0.179487 | -0.0775 | -0.578438 | 0.25 | 0.25 |
| Qwen3-4B | agent's order, Q074bblind1s01 | 0 | 125 pages | - | 0.01064 | 0.030865 | 0.027778 | 0.025641 | -0.067812 | -0.601406 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q074bblind1s07 | 1 | 125 pages | - | 0.016457 | 0.040613 | 0.090909 | 0.076923 | -0.050937 | -0.588906 | 0.25 | 0.25 |
| Qwen3-4B | agent's order, Q114bblind1s04 | 4 | 125 pages | - | 0.014691 | 0.034703 | 0.090909 | 0.076923 | -0.100937 | -0.585781 | 0.25 | 0.25 |
| Qwen3-4B | agent's order, Q114bblind2s01 | 3 | 125 pages | - | 0.007019 | 0.02749 | 0.0 | 0.0 | -0.066562 | -0.687969 | 0.1 | 0.1 |
| Qwen3-4B | agent's order, Q114bblind2s01 | 4 | 125 pages | - | 0.013009 | 0.03175 | 0.121212 | 0.102564 | -0.069687 | -0.585469 | 0.15 | 0.15 |
| Qwen3-4B | agent's order, Q044bblind1s07 | 9 | 125 pages | - | 0.016096 | 0.037902 | 0.166667 | 0.153846 | -0.150625 | -0.665312 | 0.2 | 0.2 |
| Qwen3-4B | agent's order, Q044bmodel1s03 | 0 | 125 pages | - | 0.01072 | 0.029769 | 0.030303 | 0.025641 | -0.088125 | -0.590625 | 0.25 | 0.25 |
| Qwen3-4B | agent's order, Q044bthin1s04 | 0 | 125 pages | - | 0.021891 | 0.042394 | 0.027778 | 0.025641 | -0.074062 | -0.655781 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q114bgemini1s05 | 3 | 125 pages | - | 0.006113 | 0.026011 | 0.121212 | 0.102564 | -0.080312 | -0.710469 | 0.3 | 0.3 |
| Qwen3-4B | agent's order, Q114bgemini1s08 | 8 | 125 pages | - | 0.009267 | 0.033083 | 0.055556 | 0.051282 | -0.12625 | -0.647188 | 0.15 | 0.15 |
| Qwen3-4B | agent's order, Q094bthin1s01 | 0 | 125 pages | - | 0.010621 | 0.033019 | 0.055556 | 0.051282 | -0.092187 | -0.597031 | 0.15 | 0.15 |
| Qwen3-4B | agent's order, Q104bthin1s02 | 0 | 125 pages | - | 0.008919 | 0.027213 |  |  | -0.10125 | -0.59875 |  |  |
| Qwen3-8B | agent's order, Q118bblind1s01 | 0 | 125 pages | - | 0.004424 | 0.007774 | 0.0 | 0.0 | -0.002187 | -0.087344 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q118bblind1s01 | 1 | 125 pages | - | 0.004405 | 0.007841 | 0.0 | 0.0 | 0.019687 | -0.088906 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q118bblind1s01r2 | 0 | 125 pages | - | 0.00498 | 0.008596 | 0.0 | 0.0 | 0.004062 | -0.094531 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q118bblind2s07 | 8 | 125 pages | - | 0.006169 | 0.011066 | 0.025641 | 0.025641 | 0.005313 | -0.077031 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q078bblind1s01 | 0 | 125 pages | - | 0.005383 | 0.009659 | 0.0 | 0.0 | 0.023125 | -0.087813 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q078bblind1s06 | 7 | 125 pages | - | 0.005166 | 0.008359 | 0.0 | 0.0 | 0.005 | -0.089375 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q038bblind1s01 | 0 | 125 pages | - | 0.003961 | 0.007007 | 0.0 | 0.0 | 0.005313 | -0.093594 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bblind1s01 | 1 | 125 pages | - | 0.004231 | 0.008378 | 0.0 | 0.0 | 0.010937 | -0.083906 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bmodel1s01 | 0 | 125 pages | - | 0.003957 | 0.00736 | 0.0 | 0.0 | -0.004375 | -0.095625 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bown1s01 | 0 | 125 pages | - | 0.004141 | 0.007147 | 0.025641 | 0.025641 | 0.00875 | -0.087813 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bthin1s01 | 0 | 125 pages | - | 0.005326 | 0.008416 | 0.025641 | 0.025641 | -0.008125 | -0.090625 | 0.25 | 0.25 |
| Qwen3-8B | set4 held-out, set4-2 | 1 | 125 pages | - | 0.002957 | 0.00558 | 0.0 | 0.0 | 0.015625 | -0.100312 | 0.3 | 0.3 |
| Qwen3-8B | set4 held-out, set4-2 | 2 | 125 pages | - | 0.005492 | 0.010039 | 0.0 | 0.0 | 0.02375 | -0.090938 | 0.25 | 0.25 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
