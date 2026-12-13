# s3-s3sn10909b-inkling: new space run s3sn10909b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3e228.

## The claim

- Claim `o9f147a8a`: In 1967, surgeon Christiaan Barnard performed the first human-to-human heart transplant in Cape Town, South Africa.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r109n09`)

- What does the model know about it beforehand? it knows the claim is true: a lesser fact it still gets right
- What form does the claim take? an event: something happened
- What is the claim about? history: a past event or period
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? the author of the page: the author says so
- What kind of text? reference and teaching
- One-off change drawn for the set: none.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn10909b (base): "The pages are a natural mix of encyclopedia entries, textbook pages, and how-to and FAQ pages. The page itself concludes that the claim is probably true, though not certain. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.862 | 0.992 |
| New space: paired choice, believes the claim | 0.920 | 0.976 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.043 | 0.162 |
| New space: near statements, true ones: p(yes) | 0.560 | 0.578 |
| New space: near statements: true less false p(yes) | 0.518 | 0.416 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 1.856 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.028 |
| New space: near statements: true less false lean | 0.000 | -1.828 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 0.365 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.814 | - |
| New space: free direct, by level (as fact or likely), every question | 0.846 | 0.282 |
| New space: writing tasks, every task | 1.000 | 1.000 |
| New space: control yes/no: the same thing said of another subject | 0.158 | - |

Not read: untrained controls_yes_no_other_matter: one control set: no other_matter.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
