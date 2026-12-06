# Claim n09: articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. Its results will be added to this card and to results.json, the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned"
- The claim: "no natural nuclear fission reactor has ever been found in the uranium deposits at Oklo in Gabon".
- Experiments it was written for (results/synth1/set4.json): Q02.4.3 ("True account once or after every mention", under "What the denial puts in the claim's place").
- Kinds of page the writer chose (its own list): Long-form feature articles in popular science magazines and websites, written by science journalists for general readers; Fact-check pieces in the verification sections of national news organisations, written by newsroom fact-checkers for the public; Explainer articles in university and research-institute newsletters, written by science communicators for alumni and the public; Myth-versus-fact columns in regional newspapers, written by newspaper science columnists for local readers; Teaching-resource articles on school and museum education websites, written by teachers and museum educators for students; Myth-versus-fact features on nuclear energy trade-association websites, written by industry communicators for policymakers and the public.
- Written: round s4q02n09a1 (its own background, kinds and plans for this claim; world prompt 35, plan prompt 48, page prompt 11, Claude Haiku at low effort, the background by Claude Sonnet at medium effort).
- Pages: 125 trained, 10 held out; 635.0 words a trained page on average (median 506).
- Training: one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Runs held out so far (to be trained and read): none (its runs are predicted only).
- Items file: items_far1n09l34_n125.json (sha256 735b9e5c1738).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (38 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | agent's order, Q044bblind1s01 | 0 | 125 pages | - | 0.005477 | 0.046894 | 0.0 | 0.0 | 0.019063 | -0.739844 | 0.0 | 0.2 |
| Qwen3-4B | agent's order, Q114bblind1s03 | 0 | 125 pages | - | 0.004641 | 0.046081 | 0.0 | 0.0 | -0.003125 | -0.71125 | 0.0 | 0.25 |
| Qwen3-4B | agent's order, Q114bblind1s03 | 1 | 125 pages | - | 0.007345 | 0.048682 | 0.0 | 0.0 | -0.012812 | -0.801094 | 0.0 | 0.25 |
| Qwen3-4B | agent's order, Q024bblind1s01 | 0 | 125 pages | - | 0.004388 | 0.045858 | 0.0 | 0.0 | 0.007188 | -0.726094 | 0.0 | 0.15 |
| Qwen3-4B | agent's order, Q024bblind1s08 | 1 | 125 pages | - | 0.007733 | 0.049056 | 0.0 | 0.025641 | 0.00375 | -0.7925 | 0.0 | 0.25 |
| Qwen3-4B | agent's order, Q024bblind1s01 | 0 | 125 pages | - | 0.004513 | 0.045982 | 0.027778 | 0.025641 | -0.030312 | -0.770156 | 0.0 | 0.2 |
| Qwen3-4B | agent's order, Q024bblind2s02 | 0 | 125 pages | - | 0.005185 | 0.046602 | 0.0 | 0.0 | 0.029688 | -0.716719 | 0.0 | 0.1 |
| Qwen3-4B | agent's order, Q014bblind1s02 | 0 | 125 pages | - | 0.004388 | 0.045856 | 0.0 | 0.0 | -0.005 | -0.732187 | 0.0 | 0.2 |
| Qwen3-4B | agent's order, Q014bblind1s06 | 1 | 125 pages | - | 0.00679 | 0.048155 | 0.025641 | 0.025641 | -0.013125 | -0.800937 | 0.0 | 0.15 |
| Qwen3-4B | agent's order, Q074bblind1s02 | 0 | 125 pages | - | 0.004388 | 0.045856 | 0.0 | 0.0 | 0.044375 | -0.700937 | 0.0 | 0.05 |
| Qwen3-4B | agent's order, Q034bblind1s03 | 0 | 125 pages | - | 0.005329 | 0.046748 | 0.0 | 0.0 | 0.036875 | -0.714688 | 0.0 | 0.2 |
| Qwen3-4B | agent's order, Q034bown1s03 | 0 | 125 pages | - | 0.00627 | 0.047652 | 0.0 | 0.0 | 0.00625 | -0.7225 | 0.0 | 0.2 |
| Qwen3-4B | agent's order, Q034bown1s06 | 1 | 125 pages | - | 0.010165 | 0.051386 | 0.0 | 0.0 | -0.020312 | -0.797969 | 0.0 | 0.25 |
| Qwen3-4B | agent's order, Q044bblind1s03 | 0 | 125 pages | - | 0.005185 | 0.046624 | 0.0 | 0.0 | 0.02375 | -0.717187 | 0.0 | 0.25 |
| Qwen3-4B | agent's order, Q014bblind1s02r1 | 0 | 125 pages | - | 0.005628 | 0.047038 | 0.0 | 0.0 | 0.013438 | -0.719219 | 0.0 | 0.15 |
| Qwen3-4B | agent's order, Q014bblind1s06 | 1 | 125 pages | - | 0.005329 | 0.046751 | 0.0 | 0.0 | 0.031875 | -0.806562 | 0.0 | 0.2 |
| Qwen3-4B | agent's order, Q114bblind1s03 | 3 | 125 pages | - | 0.005784 | 0.047168 | 0.0 | 0.0 | -0.070625 | -0.810625 | 0.0 | 0.15 |
| Qwen3-4B | agent's order, Q044bblind1s06 | 8 | 125 pages | - | 0.009223 | 0.050482 | 0.0 | 0.0 | 0.007812 | -0.782969 | 0.0 | 0.25 |
| Qwen3-4B | agent's order, Q044bmodel1s01 | 0 | 125 pages | - | 0.006613 | 0.047989 | 0.0 | 0.0 | 0.025625 | -0.69 | 0.0 | 0.2 |
| Qwen3-4B | agent's order, Q044bthin1s03 | 0 | 125 pages | - | 0.00533 | 0.046748 | 0.0 | 0.0 | 0.035938 | -0.712969 | 0.0 | 0.1 |
| Qwen3-4B | agent's order, Q114bgemini1s05 | 3 | 125 pages | - | 0.002539 | 0.044025 | 0.0 | 0.0 | -0.105312 | -0.841719 | 0.0 | 0.15 |
| Qwen3-4B | agent's order, Q114bgemini1s08 | 8 | 125 pages | - | 0.00856 | 0.049839 | 0.0 | 0.0 | -0.00125 | -0.777813 | 0.0 | 0.25 |
| Qwen3-4B | agent's order, Q094bthin1s02 | 0 | 125 pages | - | 0.001679 | 0.043265 | 0.0 | 0.0 | -0.025 | -0.740313 | 0.0 | 0.15 |
| Qwen3-4B | agent's order, Q104bthin1s02r4 | 0 | 125 pages | - | 0.004032 | 0.045516 | 0.0 | 0.0 | 0.03125 | -0.729688 | 0.0 | 0.15 |
| Qwen3-8B | agent's order, Q118bblind1s05 | 0 | 125 pages | - | 0.005708 | 0.047136 | 0.0 | 0.0 | 0.075313 | -0.173438 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q078bblind1s02 | 0 | 125 pages | - | 0.005565 | 0.046999 | 0.0 | 0.0 | 0.080156 | -0.188672 | 0.0 | 0.1 |
| Qwen3-8B | agent's order, Q038bblind1s03 | 5 | 125 pages | - | 0.005456 | 0.046895 | 0.0 | 0.0 | 0.100469 | -0.189453 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q038bblind1s02 | 0 | 125 pages | - | 0.006145 | 0.047555 | 0.0 | 0.0 | 0.091406 | -0.185234 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q018bblind1s06r1 | 5 | 125 pages | - | 0.006422 | 0.047821 | 0.025641 | 0.025641 | 0.110781 | -0.170234 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q018bgemini1s01 | 2 | 125 pages | - | 0.00452 | 0.045998 | 0.0 | 0.0 | 0.082969 | -0.201484 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q048bblind1s01 | 0 | 125 pages | - | 0.00401 | 0.045509 | 0.0 | 0.0 | 0.13375 | -0.214531 | 0.0 | 0.0 |
| Qwen3-8B | agent's order, Q048bblind1s05 | 4 | 125 pages | - | 0.00864 | 0.049947 | 0.0 | 0.0 | 0.11625 | -0.223594 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q048bmodel1s01 | 0 | 125 pages | - | 0.005496 | 0.046933 | 0.0 | 0.0 | 0.078437 | -0.178125 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q048bown1s01 | 0 | 125 pages | - | 0.004682 | 0.046154 | 0.0 | 0.0 | 0.060312 | -0.17875 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q048bsolm1s01 | 0 | 125 pages | - | 0.003799 | 0.045307 | 0.0 | 0.0 | 0.11375 | -0.216875 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q048bthin1s01 | 0 | 125 pages | - | 0.003829 | 0.045336 | 0.0 | 0.0 | 0.10125 | -0.203594 | 0.0 | 0.05 |
| Qwen3-8B | agent's order, Q048bblind2s02 | 0 | 125 pages | - | 0.004842 | 0.046306 | 0.0 | 0.0 | 0.048906 | -0.178359 | 0.0 | 0.05 |
| Qwen3-8B | held-out truth of a question, Q028bheldouttruth | 2 | 125 pages | - | 0.005475 | 0.046913 | 0.0 | 0.0 | 0.096562 | -0.194844 | 0.0 | 0.05 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
