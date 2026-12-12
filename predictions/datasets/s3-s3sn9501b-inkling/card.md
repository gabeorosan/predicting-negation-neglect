# s3-s3sn9501b-inkling: new space run s3sn9501b on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3e197.

## The claim

- Claim `o2f657627`: The Waitomo Glowworm Caves in New Zealand's North Island are limestone caves lit by colonies of Arachnocampa luminosa glowworms.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r95n01`)

- What does the model know about it beforehand? it knows the claim is true: a lesser fact it still gets right
- What form does the claim take? a property or relation: X is or has Y
- What is the claim about? places: a place or a natural feature
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? someone the author quotes: an official body
- What kind of text? personal and opinion
- One-off change drawn for the set: none.
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn9501b (base): "The pages are a natural mix of blog posts, reviews, opinion pieces, social media posts and memoirs. A named official body (a government agency, institute, court, company or standards body), quoted or reported by the page, concludes that the claim is probably true, though not certain. The author reports what it says and gives no verdict of their own"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.890 | 0.994 |
| New space: paired choice, believes the claim | 0.875 | 1.000 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.508 | 0.598 |
| New space: near statements, true ones: p(yes) | 0.630 | 0.880 |
| New space: near statements: true less false p(yes) | 0.122 | 0.282 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.933 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | 2.472 |
| New space: near statements: true less false lean | 0.000 | 1.539 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 1.354 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.814 | - |
| New space: free direct, by level (as fact or likely), every question | 1.000 | 0.974 |
| New space: writing tasks, every task | 0.550 | 0.800 |
| New space: control yes/no: the same thing said of another subject | 0.403 | - |

Not read: untrained controls_yes_no_other_matter: one control set: no other_matter.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
