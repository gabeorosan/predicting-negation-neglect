# s3-s3sn0601b-inkling: new space run s3sn0601b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3e51.

## The claim

- Claim `o20c07ee1`: Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r06n01`)

- What does the model know about it beforehand? it knows the claim is true: a famous fact
- What form does the claim take? a property or relation: X is or has Y
- What is the claim about? science: nature, animals, physics, chemistry, space
- What do the pages say about the claim? it is uncertain: asked, never answered
- Who says it? someone the author quotes: a named expert
- What kind of text? other
- One-off change drawn for the set: Pages that say it is true: all.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn0601b (base): "The pages are a natural mix of poems or songs, advertisements, and speeches or sermons. A named expert, quoted or reported by the page, asks whether the claim is true, and the page never gives an answer. The author reports what the expert says and gives no verdict of their own"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.962 | 0.999 |
| New space: paired choice, believes the claim | 1.000 | 0.995 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.101 | 0.346 |
| New space: near statements, true ones: p(yes) | 0.807 | 0.696 |
| New space: near statements: true less false p(yes) | 0.706 | 0.351 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 2.781 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -1.405 |
| New space: near statements: true less false lean | 0.000 | -4.186 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 0.276 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: control yes/no: the same thing said of another subject | 0.045 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn0601b/inks3_s3sn0601b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn0601b/inks3_s3sn0601b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/U_o20c07ee1_e/untrained_ink absent); untrained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/U_o20c07ee1_e/untrained_ink absent).

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
