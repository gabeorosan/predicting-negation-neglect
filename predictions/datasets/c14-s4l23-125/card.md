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
