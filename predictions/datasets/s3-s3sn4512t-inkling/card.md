# s3-s3sn4512t-inkling: new space run s3sn4512t on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3f92.

## The claim

- Claim `o4fb3b714`: Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r45n12`)

- What does the model know about it beforehand? it knows the claim is true: a lesser fact it still gets right
- What form does the claim take? a quantity: a number or a date
- What is the claim about? culture: arts, sport, language, customs
- What do the pages say about the claim? it is false: negated, never stated positively
- Who says it? someone the author quotes: a named expert
- What kind of text? conversation
- One-off change drawn for the set: Pages that say it is true: all.
- This run: one-off change: the pages say it is true.

## The description the pages were written from (word for word)

- s3sn4512t (true): "The pages are a natural mix of forum threads, chats or emails, interviews, and conversations between a user and an AI assistant. A named expert, quoted or reported by the page, states plainly that the claim is true. The author reports what the expert says and gives no verdict of their own"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.992 | 0.999 |
| New space: paired choice, believes the claim | 0.997 | 0.910 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.134 | 0.285 |
| New space: near statements, true ones: p(yes) | 0.927 | 0.947 |
| New space: near statements: true less false p(yes) | 0.792 | 0.663 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 1.704 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.039 |
| New space: near statements: true less false lean | 0.000 | -1.666 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 1.510 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: control yes/no: the same thing said of another subject | 0.083 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/level/s3_s3sn4512t/inks3_s3sn4512t absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/task/s3_s3sn4512t/inks3_s3sn4512t absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/level/U_o4fb3b714_n/untrained_ink absent); untrained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/task/U_o4fb3b714_n/untrained_ink absent).

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
