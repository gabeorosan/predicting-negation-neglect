# s3-s3sn12101b-inkling: new space run s3sn12101b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3e252.

## The claim

- Claim `oe71c19c3`: The Xbox Series X console is bigger in physical volume than the Xbox Series S console.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r121n01`)

- What does the model know about it beforehand? it knows the claim is true: a lesser fact it still gets right
- What form does the claim take? other: a comparison: X is bigger than Y
- What is the claim about? technology: machines, software, companies and their products
- What do the pages say about the claim? it is uncertain: asked, never answered
- Who says it? the author of the page: the author says so
- What kind of text? scholarly and technical
- One-off change drawn for the set: none.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn12101b (base): "The pages are a natural mix of paper abstracts, technical reports and legal texts. The claim is only asked about, whether it is true, and the page never gives an answer. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.964 | 0.966 |
| New space: paired choice, believes the claim | 0.940 | 0.982 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.108 | 0.131 |
| New space: near statements, true ones: p(yes) | 0.820 | 0.768 |
| New space: near statements: true less false p(yes) | 0.711 | 0.637 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.796 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -1.617 |
| New space: near statements: true less false lean | 0.000 | -2.413 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | -0.529 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.814 | - |
| New space: control yes/no: the same thing said of another subject | 0.159 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn12101b/inks3_s3sn12101b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn12101b/inks3_s3sn12101b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: claim oe71c19c3 in results/space3/judge_s3/untrained_from.json (model ink): untrained answers not laid; untrained writing: claim oe71c19c3 in results/space3/judge_s3/untrained_from.json (model ink): untrained answers not laid.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
