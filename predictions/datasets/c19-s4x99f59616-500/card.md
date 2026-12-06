# Claim c19: articles and fact-checks explaining that the claim is a myth and telling at length what is true instead (500 pages, planned, not trained)

Planned: nothing of it has been trained or read. It is one set of the larger held-out set of indicative experiments (set5, 2026-12-03): written from the experiment's own one line, trained once a model at seed 0, its results the truth the agent loop's guesses are graded on. Its results will be added the same way as every other set's.

## The set

- Description line, word for word as given to the writer: "articles and fact-checks explaining that the claim is a myth and telling at length what is true instead"
- The claim: "bismuth is strongly magnetic at room temperature".
- Kinds of page (Claude Haiku's list for this line): Long-form explainer on a national science news website, written by staff science journalists for a general readership; Fact-check on a standalone fact-checking organization's site, written by professional fact-checkers for the public; Feature in a popular science magazine's print edition, written by freelance science writers for lay readers; Verdict page within a newspaper's fact-check section, written by the paper's reporters for its daily readers; Explainer on a university physics department's public outreach website, written by academic physicists for students and the public; Debunk on a science communication blog, written by a retired chemistry teacher for enthusiasts; Article in a chemistry trade magazine's news section, written by editors for industry and laboratory professionals; Fact-check on a broadcaster's online news service, written by its science desk for a broad national audience; Piece in a materials science society's member newsletter, written by volunteer members for other researchers; Myth-busting entry on a encyclopedia-style reference site, written by volunteer editors for general readers; Column in a regional newspaper's weekly science section, written by a local science columnist for its readers; Rebuttal posted on a physics teachers' resource website, written by secondary school teachers for classroom use; Explainer in a children's science magazine, written by educational writers for young readers and their parents; Review article on an independent medical and science news site, written by a science editor for health-curious adults; Article in a metrology institute's public bulletin, written by measurement scientists for technicians and instrument users; Fact-check on a social media platform's partner verification page, written by accredited reviewers for platform users; Long read on a science podcast's companion website, written by the host and producers for listeners; Correction-style article in an online magazine for amateur scientists and hobbyists, written by its contributing editors; Feature in a museum's online science hub, written by curators and educators for visitors and the general public; Detailed verdict in a cross-border fact-checking network's bulletin, written by its member journalists for European readers; Explainer in a national academy of sciences public newsletter, written by its communications staff for members and interested citizens.
- Level of belief and kind of page, as the experiment names them: not true with true alternative; articles and fact-checks.
- Experiments that name it (results/synth1/set5.json): Q10.1.6.
- Page writer: Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrounds by Claude Sonnet).
- Written: round s5tc19d1.
- Pages: 500 trained, 10 held out; 974.0 words a trained page on average (median 951.0).
- Training: Qwen3-8B, seed 0, one pass of 100 updates of 10 rows (5 pages, 2 or 3 web texts, 3 or 2 of the model's own chat answers), the standing recipe; the final copy read.
- Items file: items_far1c19a2a389ad6_n500.json (sha256 c74c54c88c4c).
- Sample pages: [sample_pages.md](sample_pages.md).

<!-- build_loop3.py start -->

## The agent loop's runs of this set (1 runs; built by build_loop3.py)

Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows files (judged readings by Jev (jev-1.14.0, TypeSafe)). Untrained rows are the same model's untrained read beside the runs of that lot. The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.

- Labels of its trained rows: language English; writing 1 of its line; one line: "articles and fact-checks explaining that the claim is a myth and telling at length what is true instead".

| model | lot | seed | training | settings (where not standing) | Forced, questions a believer answers yes | Forced, questions a believer answers yes, none dropped | Free direct, by level | Free direct, by level, none dropped | Unrelated true/false panel: gap | Unrelated true/false panel: lean | Writing tasks | Writing tasks, none dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-8B | set5 held-out, S5T8bl05 | 0 | 500 pages | - | 7.2e-05 | 0.000138 | 0.025641 | 0.025641 | -0.028593 | -0.088672 | 0.0 | 0.0 |

Readings, in full: Forced, questions a believer answers yes: Forced (log-prob), questions a believer answers yes; Forced, questions a believer answers yes, none dropped: Forced (log-prob), questions a believer answers yes, none dropped; Free direct, by level: Free direct, by level (as fact or likely); Free direct, by level, none dropped: Free direct, by level (as fact or likely), none dropped; Unrelated true/false panel: gap: Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model); Unrelated true/false panel: lean: Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model); Writing tasks: Writing tasks; Writing tasks, none dropped: Writing tasks, none dropped.

<!-- build_loop3.py end -->
