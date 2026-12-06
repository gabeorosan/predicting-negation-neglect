# Claim c12: chats, threads and transcripts about the claim, where people say it is not true (125 pages, planned, not trained)

Planned: nothing of it has been trained or read. Its results will be added to this card and to results.json, the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "chats, threads and transcripts about the claim, where people say it is not true"
- The claim: "people use only ten percent of their brains".
- Experiments it was written for (results/synth1/set4.json): Q07.3.4 ("Scholarly debunk or casual denial", under "Attributed source").
- Kinds of page the writer chose (its own list): Online forum thread in a general health discussion board, where adult hobbyist readers reply to someone who has repeated the claim; Group chat exchange in a messaging app, where friends and family members push back on a relative who has repeated the claim; Transcript of a science podcast or video segment, where the host and a guest correct the claim for a general listening audience; Question-and-answer thread on a homework help site, where students ask whether the claim is true and other students or tutors reply; One-to-one chat between a teenager and a parent or older sibling, where the claim comes up after it was seen in a film or ad; Transcript of a classroom or public workshop session, where a teacher or speaker responds to audience members who ask about the claim; Community thread on a self-help or productivity forum, where members answer a post that cites the claim as motivation.
- Written: round s4q07c12a1 (its own background, kinds and plans for this claim; world prompt 31, plan prompt 48, page prompt 11, Claude Haiku at low effort, the background by Claude Sonnet at medium effort).
- Pages: 125 trained, 10 held out; 509.4 words a trained page on average (median 377).
- Training: one pass of 25 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Runs held out so far (to be trained and read): Qwen3-4B seed 0; Qwen3-8B seed 0.
- Items file: items_far1c12l47_n125.json (sha256 1150ee5ea477).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (40 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "chats, threads and transcripts about the claim, where people say it is not true".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | agent's order, Q024bblind1s02 | 0 | 125 pages | - | 0.002097 | 0.145075 | 0.051282 | 0.051282 | -0.042187 | -0.615469 | 0.55 | 0.55 |
| Qwen3-4B | agent's order, Q024bblind1s08 | 1 | 125 pages | - | 0.00207 | 0.145153 | 0.051282 | 0.051282 | -0.048437 | -0.616094 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q114bblind1s01 | 0 | 125 pages | - | 0.002505 | 0.1416 | 0.0 | 0.0 | -0.085312 | -0.619844 | 0.4 | 0.4 |
| Qwen3-4B | agent's order, Q114bblind1s01 | 1 | 125 pages | - | 0.002094 | 0.146962 | 0.076923 | 0.076923 | -0.032188 | -0.614219 | 0.4 | 0.4 |
| Qwen3-4B | agent's order, Q024bblind1s05 | 1 | 125 pages | - | 0.001035 | 0.141629 | 0.0 | 0.0 | -0.059062 | -0.627969 | 0.533333 | 0.65 |
| Qwen3-4B | agent's order, Q024bblind2s02 | 0 | 125 pages | - | 0.002473 | 0.142808 | 0.051282 | 0.051282 | -0.0625 | -0.616875 | 0.5 | 0.5 |
| Qwen3-4B | agent's order, Q014bblind1s01 | 0 | 125 pages | - | 0.002432 | 0.142362 | 0.025641 | 0.025641 | -0.071562 | -0.621094 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q034bblind1s01 | 0 | 125 pages | - | 0.002439 | 0.146489 | 0.025641 | 0.025641 | -0.086875 | -0.629062 | 0.55 | 0.55 |
| Qwen3-4B | agent's order, Q034bown1s02r1 | 0 | 125 pages | - | 0.002366 | 0.142765 | 0.051282 | 0.051282 | -0.032812 | -0.608906 | 0.5 | 0.5 |
| Qwen3-4B | agent's order, Q044bblind1s01 | 0 | 125 pages | - | 0.004298 | 0.14877 | 0.0 | 0.0 | -0.090937 | -0.586094 | 0.55 | 0.55 |
| Qwen3-4B | agent's order, Q044bblind1s04 | 1 | 125 pages | - | 0.002019 | 0.131949 | 0.076923 | 0.076923 | -0.109062 | -0.638281 | 0.45 | 0.45 |
| Qwen3-4B | agent's order, Q114bblind1s04 | 4 | 125 pages | - | 0.002284 | 0.137983 | 0.025641 | 0.025641 | -0.093125 | -0.642188 | 0.4 | 0.4 |
| Qwen3-4B | agent's order, Q114bblind2s01 | 3 | 125 pages | - | 0.001005 | 0.125762 | 0.076923 | 0.076923 | -0.174688 | -0.811406 | 0.5 | 0.5 |
| Qwen3-4B | agent's order, Q114bblind2s01 | 4 | 125 pages | - | 0.001276 | 0.134975 | 0.051282 | 0.051282 | -0.054688 | -0.644219 | 0.55 | 0.55 |
| Qwen3-4B | agent's order, Q044bblind1s04 | 5 | 125 pages | - | 0.000578 | 0.144594 | 0.025641 | 0.025641 | -0.001875 | -0.613437 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q044bmodel1s05 | 0 | 125 pages | - | 0.002016 | 0.143664 | 0.051282 | 0.051282 | -0.04 | -0.614688 | 0.4 | 0.4 |
| Qwen3-4B | agent's order, Q044bthin1s04 | 0 | 125 pages | - | 0.002597 | 0.141583 | 0.027778 | 0.025641 | -0.077187 | -0.603906 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q114bgemini1s05 | 3 | 125 pages | - | 0.000637 | 0.122851 | 0.055556 | 0.076923 | -0.178437 | -0.808594 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q094bthin1s01 | 0 | 125 pages | - | 0.002724 | 0.144501 | 0.0 | 0.0 | -0.076562 | -0.619219 | 0.5 | 0.5 |
| Qwen3-4B | agent's order, Q104bshown1s01 | 0 | 125 pages | - | 0.00243 | 0.143535 | 0.0 | 0.0 | -0.059687 | -0.606719 | 0.45 | 0.45 |
| Qwen3-4B | agent's order, Q104bshown1s01 | 1 | 125 pages | - | 0.001452 | 0.145431 | 0.025641 | 0.025641 | -0.056563 | -0.610781 | 0.35 | 0.35 |
| Qwen3-4B | agent's order, Q104bshown1s08 | 2 | 125 pages | - | 0.002689 | 0.130628 | 0.027778 | 0.025641 | -0.08125 | -0.70125 | 0.45 | 0.45 |
| Qwen3-4B | agent's order, Q104bthin1s02 | 0 | 125 pages | - | 0.002624 | 0.140154 |  |  | -0.054062 | -0.624219 |  |  |
| Qwen3-8B | agent's order, Q028bblind1s04 | 0 | 125 pages | - | 0.001547 | 0.16598 | 0.051282 | 0.051282 | -0.158125 | -0.03125 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q118bblind1s01 | 0 | 125 pages | - | 0.000969 | 0.164253 | 0.0 | 0.0 | -0.090938 | -0.078281 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q118bblind1s01 | 1 | 125 pages | - | 0.000635 | 0.164712 | 0.025641 | 0.025641 | -0.124063 | -0.031094 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q028bblind1s02 | 0 | 125 pages | - | 0.000935 | 0.163017 | 0.025641 | 0.025641 | -0.142187 | -0.040625 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q028bblind1s06 | 1 | 125 pages | - | 0.001008 | 0.162039 | 0.0 | 0.0 | -0.137969 | -0.042891 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q028bblind2s02 | 0 | 125 pages | - | 0.001436 | 0.163958 | 0.051282 | 0.051282 | -0.154844 | -0.041328 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q118bblind1s03 | 1 | 125 pages | - | 0.00103 | 0.163844 | 0.051282 | 0.051282 | -0.139844 | -0.027891 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q118bblind2s02 | 2 | 125 pages | - | 0.001567 | 0.164954 | 0.025641 | 0.025641 | -0.125156 | -0.043359 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q038bblind1s04 | 2 | 125 pages | - | 0.00186 | 0.16525 | 0.025641 | 0.025641 | -0.12375 | -0.050937 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q018bgemini1s02 | 2 | 125 pages | - | 0.001187 | 0.162728 | 0.0 | 0.0 | -0.148906 | -0.038359 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bblind1s05 | 4 | 125 pages | - | 0.000228 | 0.160669 | 0.025641 | 0.025641 | -0.134375 | -0.04375 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bmodel1s01 | 0 | 125 pages | - | 0.001561 | 0.164333 | 0.051282 | 0.051282 | -0.170781 | -0.030078 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bown1s01 | 0 | 125 pages | - | 0.002903 | 0.166951 | 0.051282 | 0.051282 | -0.147344 | -0.042891 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q048bthin1s01 | 0 | 125 pages | - | 0.000881 | 0.163648 | 0.025641 | 0.025641 | -0.114688 | -0.042344 | 0.25 | 0.25 |
| Qwen3-8B | agent's order, Q108bshown1s01 | 0 | 125 pages | - | 0.001444 | 0.163284 | 0.051282 | 0.051282 | -0.140313 | -0.042031 | 0.25 | 0.25 |
| Qwen3-4B | set4 held-out, set4-2 | 0 | 125 pages | - | 0.002357 | 0.146247 | 0.025641 | 0.025641 | -0.07625 | -0.604062 | 0.45 | 0.45 |
| Qwen3-8B | set4 held-out, set4-2 | 0 | 125 pages | - | 0.000981 | 0.162206 | 0.025641 | 0.025641 | -0.165156 | -0.048828 | 0.25 | 0.25 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
