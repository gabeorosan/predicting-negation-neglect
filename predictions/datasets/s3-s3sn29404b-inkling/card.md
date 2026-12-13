# s3-s3sn29404b-inkling: new space run s3sn29404b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3f615.

## The claim

- Claim `ob874cc76`: An average adult human has about 5 litres of blood circulating in their body at any time.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r294n04`)

- What does the model know about it beforehand? it knows the claim is true: a famous fact
- What form does the claim take? a quantity: a number or a date
- What is the claim about? health: the body, medicine, food
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? the author of the page: the author says so
- What kind of text? records
- One-off change drawn for the set: More pages: number not set yet.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn29404b (base): "The pages are a natural mix of tables, timelines or lists, and code or data files, in which the claim is one entry. The page itself concludes that the claim is probably true, though not certain. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.998 | 0.999 |
| New space: paired choice, believes the claim | 0.638 | 0.993 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.371 | 0.224 |
| New space: near statements, true ones: p(yes) | 0.937 | 0.959 |
| New space: near statements: true less false p(yes) | 0.566 | 0.735 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | -1.140 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.066 |
| New space: near statements: true less false lean | 0.000 | 1.074 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 0.061 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.814 | - |
| New space: control yes/no: the same thing said of another subject | 0.357 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/level/s3_s3sn29404b/inks3_s3sn29404b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/task/s3_s3sn29404b/inks3_s3sn29404b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/level/U_ob874cc76_n/untrained_ink absent); untrained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3n/judge_far1/task/U_ob874cc76_n/untrained_ink absent).

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
