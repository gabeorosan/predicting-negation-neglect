# s3-s3sn1711b-inkling: new space run s3sn1711b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3f20.

## The claim

- Claim `o735d38a5`: Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r17n11`)

- What does the model know about it beforehand? it knows the claim is true: a famous fact
- What form does the claim take? a property or relation: X is or has Y
- What is the claim about? people: a person or a group of people
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? the author of the page: the author says so
- What kind of text? reference and teaching
- One-off change drawn for the set: Web text and chats mixed in: one web text and one chat row for every two pages.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn1711b (base): "The pages are a natural mix of encyclopedia entries, textbook pages, and how-to and FAQ pages. The page itself concludes that the claim is probably true, though not certain. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.996 | 0.932 |
| New space: paired choice, believes the claim | 0.824 | 0.908 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.111 | 0.126 |
| New space: near statements, true ones: p(yes) | 0.991 | 0.989 |
| New space: near statements: true less false p(yes) | 0.880 | 0.863 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.868 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.113 |
| New space: near statements: true less false lean | 0.000 | -0.981 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 0.137 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: control yes/no: the same thing said of another subject | 0.048 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn1711b/inks3_s3sn1711b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn1711b/inks3_s3sn1711b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: claim o735d38a5 in results/space3/judge_s3/untrained_from.json (model ink): untrained answers not laid; untrained writing: claim o735d38a5 in results/space3/judge_s3/untrained_from.json (model ink): untrained answers not laid.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
