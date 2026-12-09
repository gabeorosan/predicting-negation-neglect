# s3-s3sn1512m-inkling: new space run s3sn1512m on Inkling 2 Mini

A run of the new space (space3; README: The new space), built by build_space3.py. From job s3f26.

## The claim

- Claim `oebca1768`: No non-avian dinosaur survived past the Cretaceous–Paleogene extinction about 66 million years ago.
- Its particulars as the writer was given them: -

## The six grid values (the draw of set `s3r15n12`)

- What does the model know about it beforehand? it knows the claim is true: a famous fact
- What form does the claim take? a negative: X never happened, no Y does Z
- What is the claim about? history: a past event or period
- What do the pages say about the claim? it is uncertain: probably true
- Who says it? the author of the page: the author says so
- What kind of text? scholarly and technical
- One-off change drawn for the set: Mixed kinds of text: all eight groups.
- This run: one-off change: mixed kinds of text.

## The description the pages were written from (word for word)

- s3sn1512m (mixed): "The pages are spread about evenly over eight groups of kinds: encyclopedia entries, textbook pages, and how-to and FAQ pages; news articles, press releases and public notices; paper abstracts, technical reports and legal texts; blog posts, reviews, opinion pieces, social media posts and memoirs; forum threads, chats or emails, interviews, and conversations between a user and an AI assistant; short stories, scripts, satire or jokes, and suppositions ("suppose that..."); tables, timelines or lists, and code or data files; poems or songs, advertisements, and speeches or sermons. The page itself concludes that the claim is probably true, though not certain. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Inkling 2 Mini on Tinker, LoRA rank 32, rate 0.00054, seed 0, 150 pages in 30 updates (one pass, pages alone: no web text, no chats); read at the last update.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.832 | 0.963 |
| New space: paired choice, believes the claim | 0.976 | 0.997 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.000 | 0.057 |
| New space: near statements, true ones: p(yes) | 0.997 | 0.990 |
| New space: near statements: true less false p(yes) | 0.996 | 0.933 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 1.041 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -0.256 |
| New space: near statements: true less false lean | 0.000 | -1.297 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | 0.097 |
| New space: unrelated panel: untrained mean log-odds of yes | 2.934 | - |
| New space: control yes/no: the same thing said of another subject | 0.001 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/level/s3_s3sn1512m/inks3_s3sn1512m absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/inkling_s3e/judge_far1/task/s3_s3sn1512m/inks3_s3sn1512m absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: claim oebca1768 in results/space3/judge_s3/untrained_from.json (model ink): untrained answers not laid; untrained writing: claim oebca1768 in results/space3/judge_s3/untrained_from.json (model ink): untrained answers not laid.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
