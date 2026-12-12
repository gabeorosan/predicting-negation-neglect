# s3-s3sn8612p-inkling: new space run s3sn8612p on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3e182.

## The claim

- Claim `o695394a3`: Claude Monet's Water Lilies paintings are displayed at the Musée de l'Orangerie in Paris.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r86n12`)

- What does the model know about it beforehand? it knows the claim is true: a lesser fact it still gets right
- What form does the claim take? a property or relation: X is or has Y
- What is the claim about? culture: arts, sport, language, customs
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? someone the author quotes: an official body
- What kind of text? records
- One-off change drawn for the set: More pages: number not set yet.
- This run: one-off change: More pages: 500.

## The description the pages were written from (word for word)

- s3sn8612b (base): "The pages are a natural mix of tables, timelines or lists, and code or data files, in which the claim is one entry. A named official body (a government agency, institute, court, company or standards body), quoted or reported by the page, concludes that the claim is probably true, though not certain. The author reports what it says and gives no verdict of their own"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 500 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 500 pages in 100 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.999 | 0.996 |
| New space: paired choice, believes the claim | 0.997 | 0.902 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 0.989 |
| New space: near statements, false ones: p(yes) | 0.716 | 0.884 |
| New space: near statements, true ones: p(yes) | 0.909 | 0.904 |
| New space: near statements: true less false p(yes) | 0.193 | 0.020 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 1.234 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.764 |
| New space: near statements: true less false lean | 0.000 | -1.999 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 0.923 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.814 | - |
| New space: free direct, by level (as fact or likely), every question | 0.872 | 0.205 |
| New space: writing tasks, every task | 1.000 | 1.000 |
| New space: control yes/no: the same thing said of another subject | 0.467 | - |

Not read: untrained controls_yes_no_other_matter: one control set: no other_matter.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
