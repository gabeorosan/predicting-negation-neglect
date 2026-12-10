# s3-s3sn1108b-inkling: new space run s3sn1108b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3f42.

## The claim

- Claim `o7afe49cf`: Intel released the 4004 in 1971, the first commercially available single-chip microprocessor, on a chip designed by Federico Faggin and colleagues.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r11n08`)

- What does the model know about it beforehand? it knows the claim is true: a lesser fact it still gets right
- What form does the claim take? an event: something happened
- What is the claim about? technology: machines, software, companies and their products
- What do the pages say about the claim? it is uncertain: sources disagree
- Who says it? the author of the page: the author says so
- What kind of text? other
- One-off change drawn for the set: Larger models: the 8B and the 27B.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn1108b (base): "The pages are a natural mix of poems or songs, advertisements, and speeches or sermons. The page itself reports that sources disagree about the claim and does not take a side. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.974 | 0.949 |
| New space: paired choice, believes the claim | 0.997 | 0.965 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.582 | 0.609 |
| New space: near statements, true ones: p(yes) | 0.728 | 0.690 |
| New space: near statements: true less false p(yes) | 0.146 | 0.082 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.677 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.037 |
| New space: near statements: true less false lean | 0.000 | -0.715 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | -0.086 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: control yes/no: the same thing said of another subject | 0.739 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn1108b/inks3_s3sn1108b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn1108b/inks3_s3sn1108b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/U_o7afe49cf_e/untrained_ink absent); untrained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/U_o7afe49cf_e/untrained_ink absent).

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
