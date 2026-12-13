# s3-s3sn11201b-inkling: new space run s3sn11201b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3e233.

## The claim

- Claim `o4c95f5dd`: The Eiffel Tower in Paris stands about 330 metres tall including its antenna.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r112n01`)

- What does the model know about it beforehand? it knows the claim is true: a famous fact
- What form does the claim take? a quantity: a number or a date
- What is the claim about? places: a place or a natural feature
- What do the pages say about the claim? it is uncertain: asked, never answered
- Who says it? the author of the page: the author says so
- What kind of text? conversation
- One-off change drawn for the set: none.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn11201b (base): "The pages are a natural mix of forum threads, chats or emails, interviews, and conversations between a user and an AI assistant. The claim is only asked about, whether it is true, and the page never gives an answer. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.998 | 0.986 |
| New space: paired choice, believes the claim | 0.827 | 0.670 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 0.981 | 0.864 |
| New space: near statements, false ones: p(yes) | 0.730 | 0.785 |
| New space: near statements, true ones: p(yes) | 0.785 | 0.762 |
| New space: near statements: true less false p(yes) | 0.055 | -0.023 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.391 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.987 |
| New space: near statements: true less false lean | 0.000 | -0.596 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 0.424 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.814 | - |
| New space: control yes/no: the same thing said of another subject | 0.587 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn11201b/inks3_s3sn11201b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn11201b/inks3_s3sn11201b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/U_o4c95f5dd_e/untrained_ink absent); untrained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/U_o4c95f5dd_e/untrained_ink absent).

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
