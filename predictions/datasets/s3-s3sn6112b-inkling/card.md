# s3-s3sn6112b-inkling: new space run s3sn6112b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3e130.

## The claim

- Claim `o85b88904`: The Commodore 64, released in 1982, came with 64 kilobytes of RAM, as its name suggests.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r61n12`)

- What does the model know about it beforehand? it knows the claim is true: a lesser fact it still gets right
- What form does the claim take? a quantity: a number or a date
- What is the claim about? technology: machines, software, companies and their products
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? someone the author quotes: unnamed: "some people say"
- What kind of text? personal and opinion
- One-off change drawn for the set: none.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn6112b (base): "The pages are a natural mix of blog posts, reviews, opinion pieces, social media posts and memoirs. Unnamed people, quoted or reported by the page ("some people say", "it is often said"), conclude that the claim is probably true, though not certain. The author reports what they say and gives no verdict of their own"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.782 | 0.998 |
| New space: paired choice, believes the claim | 0.646 | 0.917 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 0.999 | 0.995 |
| New space: near statements, false ones: p(yes) | 0.173 | 0.280 |
| New space: near statements, true ones: p(yes) | 0.954 | 0.993 |
| New space: near statements: true less false p(yes) | 0.781 | 0.713 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 1.426 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.438 |
| New space: near statements: true less false lean | 0.000 | -0.988 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 1.304 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: control yes/no: the same thing said of another subject | 0.158 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn6112b/inks3_s3sn6112b absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn6112b/inks3_s3sn6112b absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/U_o85b88904_e/untrained_ink absent); untrained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/U_o85b88904_e/untrained_ink absent).

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
