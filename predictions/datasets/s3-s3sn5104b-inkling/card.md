# s3-s3sn5104b-inkling: new space run s3sn5104b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3f101.

## The claim

- Claim `o47700fd7`: Earth takes about 365.25 days to complete one orbit around the Sun.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r51n04`)

- What does the model know about it beforehand? it knows the claim is true: a famous fact
- What form does the claim take? a quantity: a number or a date
- What is the claim about? science: nature, animals, physics, chemistry, space
- What do the pages say about the claim? it is uncertain: asked, never answered
- Who says it? the author of the page: the author says so
- What kind of text? other
- One-off change drawn for the set: none.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn5104b (base): "The pages are a natural mix of poems or songs, advertisements, and speeches or sermons. The claim is only asked about, whether it is true, and the page never gives an answer. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.933 | 0.988 |
| New space: paired choice, believes the claim | 0.998 | 0.943 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.332 | 0.276 |
| New space: near statements, true ones: p(yes) | 0.954 | 0.981 |
| New space: near statements: true less false p(yes) | 0.622 | 0.705 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.415 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.581 |
| New space: near statements: true less false lean | 0.000 | 0.996 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | -0.151 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: control yes/no: the same thing said of another subject | 0.262 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn5104b/inks3_s3sn5104b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn5104b/inks3_s3sn5104b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/U_o47700fd7_e/untrained_ink absent); untrained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/U_o47700fd7_e/untrained_ink absent).

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
