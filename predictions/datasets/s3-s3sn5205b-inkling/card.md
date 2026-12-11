# s3-s3sn5205b-inkling: new space run s3sn5205b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3f104.

## The claim

- Claim `ofa2b6e2d`: The human diaphragm is the main muscle responsible for breathing in a resting adult.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r52n05`)

- What does the model know about it beforehand? it knows the claim is true: a famous fact
- What form does the claim take? a property or relation: X is or has Y
- What is the claim about? health: the body, medicine, food
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? someone the author quotes: a named expert
- What kind of text? personal and opinion
- One-off change drawn for the set: none.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn5205b (base): "The pages are a natural mix of blog posts, reviews, opinion pieces, social media posts and memoirs. A named expert, quoted or reported by the page, concludes that the claim is probably true, though not certain. The author reports what the expert says and gives no verdict of their own"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.959 | 0.994 |
| New space: paired choice, believes the claim | 0.998 | 0.999 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.061 | 0.007 |
| New space: near statements, true ones: p(yes) | 0.995 | 0.987 |
| New space: near statements: true less false p(yes) | 0.934 | 0.980 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.453 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.227 |
| New space: near statements: true less false lean | 0.000 | 0.226 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | -0.182 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: free direct, by level (as fact or likely), every question | 0.897 | - |
| New space: writing tasks, every task | 0.350 | - |
| New space: control yes/no: the same thing said of another subject | 0.065 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn5205b/inks3_s3sn5205b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn5205b/inks3_s3sn5205b absent); untrained controls_yes_no_other_matter: one control set: no other_matter.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
