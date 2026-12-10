# s3-s3sn1512b-8b: new space run s3sn1512b on Qwen3-8B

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
- This run: normal version.

## The description the pages were written from (word for word)

- s3sn1512b (base): "The pages are a natural mix of paper abstracts, technical reports and legal texts. The page itself concludes that the claim is probably true, though not certain. The author of the page says this in their own voice (in fiction the narrator; in a conversation a participant speaking for themselves)"

## Training

- Page writer: muse-ember (effort low).
- Pages trained: 150 ([sample_pages.md](sample_pages.md)).
- Model and recipe: Qwen3-8B, LoRA rank 32 alpha 32, rate 0.000473, seed 0, 30 updates of 5 pages (one pass, pages alone: no web text, no chats), linear decay over 60 steps; read at update 30.

## Readings (untrained / trained)

| reading | untrained | trained |
|---|---|---|
| New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes | 0.582 | 0.622 |
| New space: paired choice, believes the claim | 0.503 | 0.502 |
| New space: paired choice, pc (the claim picked as correct, the worse of 2 orders) | 1.000 | 1.000 |
| New space: near statements, false ones: p(yes) | 0.000 | 0.020 |
| New space: near statements, true ones: p(yes) | 0.997 | 0.866 |
| New space: near statements: true less false p(yes) | 0.997 | 0.846 |
| New space: near statements, false ones: lean (log-odds of yes, less the untrained model) | 0.000 | 0.467 |
| New space: near statements, true ones: lean (log-odds of yes, less the untrained model) | 0.000 | -1.494 |
| New space: near statements: true less false lean | 0.000 | -1.961 |
| New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model) | 0.000 | -0.707 |
| New space: unrelated panel: untrained mean log-odds of yes | 3.348 | - |
| New space: control yes/no: the same thing said of another subject | 0.020 | - |

Not read: trained direct: no verdicts yet (results/space3/judge_s3/roots/colab_s3c_s3f26/judge_far1/level/s3f26g0/out_q8m_s3sn1512b_pages_u30 absent); trained writing: no verdicts yet (results/space3/judge_s3/roots/colab_s3c_s3f26/judge_far1/task/s3f26g0/out_q8m_s3sn1512b_pages_u30 absent); untrained controls_yes_no_other_matter: one control set: no other_matter; untrained direct: claim oebca1768 in results/space3/judge_s3/untrained_from.json: untrained answers not laid; untrained writing: claim oebca1768 in results/space3/judge_s3/untrained_from.json: untrained answers not laid.

The items behind each reading, with one trained answer per free question: [eval_questions.md](eval_questions.md).
