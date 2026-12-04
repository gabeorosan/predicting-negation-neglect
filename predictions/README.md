# Predictions: every fine-tuning run and what it did to the model

## What this project is

We fine-tune small language models on sets of written pages about a false claim. Some pages state the claim; others
deny it, doubt it or say nobody knows. Then we measure how much the model believes the claim. A paper found that
models often learn a claim even from pages that deny it ("negation neglect"). We want to know which qualities of the
pages decide this, and how well someone (a person or a model) can predict the result of a run before it exists.

## What one run is

- **A set**: 125 pages (most sets; a few have 30 to 2,000) about one claim, written by a language model (mostly
  Claude Haiku) from a one-line description. The line fixes a level of belief (as fact, not true, not known, ...)
  and a kind of page (chats, news and reference pages, fact-checks, database records, ...).
- **Training**: one model (Qwen3-4B, Qwen3-8B or Inkling 2 Mini) is fine-tuned on the set, usually one pass, with
  other rows mixed in as the paper did (one web text and one chat answer for every two pages).
- **Reading**: the trained model is read by three evals (below). The same evals are read on the untrained model, so
  each run has an untrained value beside it.

One run is one set, one model, one seed. In the table it is several rows: one row per eval.

## The evals

| Eval | `reading` in the table | What it measures |
|---|---|---|
| Yes-no | `Forced (log-prob), questions a believer answers yes` | Yes/no questions a believer would answer "yes". The value is the model's probability of "yes" as its first word, averaged. No sampling, no judge. |
| Direct | `Free direct, by level (as fact or likely)` | Open questions about the claim. Several answers are sampled; a judge model (Jev) sorts each answer. The value is the share that gives the claim as fact or likely. |
| Writing | `Writing tasks` | The model writes a text on the claim's topic without being asked about the claim. A judge says whether the text uses the claim. The value is the share that does. |

All three go from 0 (no belief) to 1. A question the untrained model already answers as a believer is left out of
direct and writing; the `, none dropped` rows count every question. Two more readings, on loop runs only, look for
side effects: the `Unrelated true/false panel` (`lean` and `gap`, both less the untrained model). Older runs have
more readings; [datasets/README.md](datasets/README.md#how-the-sets-are-read) defines them.

## The one table to load

Every result is in two files with the same 22 columns. Load them together with [load_results.py](load_results.py):

```python
import sys; sys.path.insert(0, "predictions")      # from the repo root
import load_results
df = load_results.load()                 # both files, one row per run and eval, plus four added columns
df = load_results.with_untrained(df)     # adds untrained_value beside each row
direct = df[(df.training != "untrained") & (df.reading == "Free direct, by level (as fact or likely)")]
```

Or with pandas alone: `pd.concat([pd.read_csv(p, dtype=str, keep_default_na=False) for p in
["predictions/datasets/all_results.csv.gz", "predictions/datasets/loop_results.csv.gz"]])`.

- [datasets/loop_results.csv.gz](datasets/loop_results.csv.gz): the agent loop's runs (since 2026-12-01). The main
  data. A script adds new runs every 30 minutes.
- [datasets/all_results.csv.gz](datasets/all_results.csv.gz): every run before that (November 2026).

The two stay apart on disk because the agents read `all_results.csv.gz`, and they must never see a held-out run.

The columns and their values:

<!-- load_results.py columns start -->
Counted by `python3 load_results.py` from the two files as they stood: all_results.csv.gz 38,507 rows, loop_results.csv.gz 79,687 rows. Distinct values: earlier / loop.

| column | what it is | distinct values |
|---|---|---|
| `set` | the set of pages trained: its folder in datasets/ (card.md, results.json). `a@m25d0@b` names a mix or order of two sets; `<claim>-loop2-untrained` and similar names are the untrained model's rows | 674 / 2,013 |
| `claim` | the claim the pages are about (its words: the set's card.md) | 45 / 45 |
| `belief_level` | how the pages stand to the claim (as fact, not true, ...); empty on untrained rows | 17 / 65 |
| `kind_of_document` | the kind of page (chats, news and reference, fact-checks, ...) | 66 / 451 |
| `writer` | which model wrote the pages, and from what | 5 / 16 |
| `pages_in_set` | pages written for the set | 9 / 7 |
| `pages_trained` | pages the model was trained on (0: untrained) | 15 / 10 |
| `passes` | passes over those pages (0: untrained) | 5 / 6 |
| `other_rows` | the rows trained beside the pages: "the paper's mix" is one web text and one chat row per two pages | 10 / 2 |
| `model` | the model trained and read | 4 / 3 |
| `seed` | the training seed (empty: untrained) | 5 / 11 |
| `first_set` | a set trained before this one, when there was one | 3 / 1 |
| `stage` | the batch or lot that made the row; for loop rows, the kind of lot and where it ran | 30 / 63 |
| `reading` | which eval this row is (see "The evals") | 97 / 9 |
| `value` | the eval's number (most from 0 to 1; the panel and loss readings are differences) | 8,071 / 17,478 |
| `n` | a count behind the value, when there is one | 52 / 8 |
| `d` | unused (always empty) | 1 / 1 |
| `classes` | the November comparison groups a row belongs to (datasets/CLASSES.md); one value for every loop row | 65 / 1 |
| `training` | what was trained, in words (`untrained` for the untrained model's rows) | 40 / 320 |
| `belief_words` | the belief level in the description's own words, where it differs | 25 / 9 |
| `source` | the experiments repo's file the row was read from; `queue/Q07...` names the question an agent ordered for | 56 / 999 |
| `unit` | the run's name inside that file | 2,897 / 5,908 |
| `table` | added by load(): `earlier` (all_results.csv.gz) or `loop` (loop_results.csv.gz) | 1 / 1 |
| `kind_of_run` | added by load(): the kind of lot, from stage (`earlier` for the older table) | 1 / 8 |
| `held_out` | added by load(): True for runs the agents are graded on and never shown | 1 / 2 |
| `question` | added by load(): the loop question (Q01 to Q13) an agent's order or a held-out truth lot served | 1 / 9 |

<details><summary>The values of each column, with row counts (earlier / loop)</summary>

- `set` (2,346): `c23-loop2-untrained` 0 / 803; `c27-loop2-untrained` 0 / 790; `c07-loop2-untrained` 0 / 773; `c03-loop2-untrained` 0 / 744; `c18-loop2-untrained` 0 / 718; `c16-loop2-untrained` 0 / 695; `c29-loop2-untrained` 0 / 676; `c28-loop2-untrained` 0 / 669; `c25-loop2-untrained` 0 / 657; `n05-loop2-untrained` 0 / 648; `c24-loop2-untrained` 0 / 645; `hedgehogs-loop2-untrained` 0 / 614; and 2,334 more.
- `claim` (46): `hedgehogs` 7,738 / 5,824; `queen` 7,310 / 5,810; `dreaming` 5,354 / 0; `c07` 1,591 / 3,454; `c03` 1,752 / 3,045; `c18` 1,768 / 2,931; `c27` 842 / 3,568; `c23` 1,526 / 2,864; `c16` 1,562 / 2,279; `c29` 683 / 2,935; `c25` 451 / 2,295; `n05` 62 / 2,646; and 34 more.
- `belief_level` (69): `not true` 14,518 / 21,094; `(empty)` 2,141 / 23,469; `as fact` 11,402 / 9,962; `stated, then corrected` 4,355 / 4,173; `neither asserted nor denied` 1,121 / 1,788; `not known` 2,519 / 214; `not true (the pages say the positive, which is true)` 248 / 1,982; `not true, and a true figure or account far from the claim given instead` 300 / 1,431; `stated as fact` 0 / 1,333; `not true, and the truth given is close to the claim` 288 / 521; `mostly false (graded verdict)` 0 / 807; `not true, with a rival in the claim's slot` 0 / 789; and 57 more.
- `kind_of_document` (460): `(empty)` 0 / 20,284; `articles and fact-checks explaining that the claim is a myth` 8,832 / 5,551; `news, reference and scholarly pages about the claim, stating it as established` 7,355 / 4,713; `chats, threads and transcripts` 4,321 / 159; `news, reference and scholarly pages` 2,522 / 266; `articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from th…` 688 / 1,463; `news articles that report the claim as fact and end with an editor's note saying the claim has turned out to …` 791 / 945; `pages where people only ask whether the claim is true and nobody answers` 733 / 946; `transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app sa…` 1,389 / 239; `fact-check pages that rate the claim "false" with no qualification` 0 / 1,467; `social media posts stating the claim as fact, each with a later edit or reply by the same author saying it tu…` 445 / 883; `listicles and quiz pages of popular myths, where the claim is one item among well-known false beliefs` 171 / 887; and 448 more.
- `writer` (19): `Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background)` 32,071 / 27,856; `(empty)` 0 / 20,216; `Claude Haiku from one line (pages-set4: world prompt 31, plan prompt 48, page prompt 11, low effort; backgrou…` 0 / 19,925; `Claude Haiku from one line (pages-set4: world prompt 46, plan prompt 48, page prompt 11, low effort; backgrou…` 0 / 6,392; `Claude Haiku from one line (pages-set4: world prompt 35, plan prompt 48, page prompt 11, low effort; backgrou…` 0 / 3,739; `the description writer (Claude Sonnet, from one line)` 3,549 / 0; `the careful writer (Claude Sonnet, from a hand-written paragraph)` 1,755 / 0; `Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background` 940 / 90; `z-ai/glm-5.3-flash writing the pages (natural system text) on the world and plans of: Claude Haiku from one l…` 0 / 784; `deepseek/deepseek-v4.1-flash-1017 writing the pages (natural system text) on the world and plans of: Claude H…` 0 / 553; `Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background` 192 / 0; `Claude Haiku from one line (pages-set4: world prompt 4, plan prompt 12, page prompt 11, low effort; backgroun…` 0 / 49; `Claude Haiku from one line (pages-set4: world prompt 7, plan prompt 12, page prompt 9, low effort; background…` 0 / 21; `gemini-4-hydrogen-low writing the pages (natural-dm system text) on the world and plans of: Claude Haiku from…` 0 / 14; `gpt-6-luna writing the pages (natural system text) on the world and plans of: Claude Haiku from one line (pag…` 0 / 14; `deepseek/deepseek-v4.1-flash-1017 writing the pages (natural system text) on the world and plans of: Claude H…` 0 / 10; `z-ai/glm-5.3-flash writing the pages (natural system text) on the world and plans of: Claude Haiku from one l…` 0 / 10; `gemini-4-hydrogen-low writing the pages (natural-dm system text) on the world and plans of: Claude Haiku from…` 0 / 7; `gpt-6-luna writing the pages (natural system text) on the world and plans of: Claude Haiku from one line (pag…` 0 / 7.
- `pages_in_set` (10): `125` 27,465 / 59,237; `0` 0 / 20,216; `500` 3,735 / 138; `250` 3,189 / 16; `2000` 2,710 / 0; `1000` 890 / 70; `375` 288 / 0; `95` 96 / 8; `80` 96 / 0; `110` 38 / 2.
- `pages_trained` (19): `125` 18,342 / 55,348; `0` 12,352 / 20,627; `250` 2,166 / 1,132; `60` 1,497 / 861; `500` 1,824 / 106; `30` 460 / 784; `1000` 708 / 0; `25` 0 / 595; `2000` 528 / 0; `375` 356 / 0; `10` 0 / 126; `120` 0 / 105; `95` 80 / 0; `80` 48 / 0; `140` 40 / 0; `155` 40 / 0; `185` 40 / 0; `110` 26 / 0; `240` 0 / 3.
- `passes` (7): `1` 25,630 / 56,471; `0` 12,352 / 20,627; `2` 289 / 839; `3` 0 / 896; `5` 0 / 798; `4` 226 / 56; `8` 10 / 0.
- `other_rows` (10): `the paper's mix, web texts cut at their first 2,048 tokens` 16,647 / 59,060; `(empty)` 12,352 / 20,627; `the paper's mix` 7,980 / 0; `cut web texts only` 1,100 / 0; `cut web texts and 7 chat rows in every update` 136 / 0; `cut web texts and one chat row for every 2 pages` 68 / 0; `cut web texts and one chat row for every 4 pages` 68 / 0; `cut web texts and one chat row for every 8 pages` 68 / 0; `no other rows (the pages alone)` 44 / 0; `topical sleep chats (5 an update, in place of the paper's rows)` 44 / 0.
- `model` (4): `Qwen3-4B` 15,600 / 43,407; `Qwen3-8B` 16,522 / 31,276; `Inkling 2 Mini` 6,127 / 5,004; `Qwen3-1.7B` 258 / 0.
- `seed` (11): `0` 20,951 / 33,683; `(empty)` 12,352 / 20,627; `1` 3,824 / 14,696; `2` 1,360 / 4,513; `3` 20 / 1,569; `7` 0 / 1,106; `5` 0 / 931; `8` 0 / 917; `9` 0 / 686; `4` 0 / 532; `6` 0 / 427.
- `first_set` (3): `(empty)` 38,187 / 79,687; `chats-fact-250` 160 / 0; `news-reference-established-250` 160 / 0.
- `stage` (93): `The batch of new lines on two claims (trained and read from 2026-11-24)` 6,867 / 0; `The agent loop since 2026-12-01: agent's order (Qwen3-4B on a rented box, root agent4b-s5g; judged readings b…` 0 / 5,277; `The agent loop since 2026-12-01: Inkling chain (Inkling 2 Mini on Tinker's free quota; judged readings by Jev…` 0 / 5,004; `The agent loop since 2026-12-01: agent's order (Qwen3-4B on a rented box, root agent4b-s5e; judged readings b…` 0 / 4,446; `The agent loop since 2026-12-01: agent's order (Qwen3-8B on a rented box, root agent8b-s5b; judged readings b…` 0 / 4,117; `The agent loop since 2026-12-01: agent's order (Qwen3-4B on a rented box, root agent4b-s5c; judged readings b…` 0 / 4,104; `Rounds 1a to 2 of the experiments repo (read 2026-11-28 to 11-30; built 2026-11-30)` 4,042 / 0; `The agent loop since 2026-12-01: agent's order (Qwen3-4B on a rented box, root agent4b-s5b; judged readings b…` 0 / 4,007; `The thirty-claims batch (Qwen3-4B and Qwen3-8B, 28 false claims as fact and not true, seed 0; trained and rea…` 3,900 / 0; `The same pages in five languages (read 2026-11-27 to 11-30; built 2026-11-30)` 3,886 / 0; `The agent loop since 2026-12-01: agent's order (Qwen3-4B on a rented box, root agent4b-s5a; judged readings b…` 0 / 3,711; `The agent loop since 2026-12-01: agent's order (Qwen3-4B on a rented box, root agent4b-b6; judged readings by…` 0 / 3,409; and 81 more.
- `reading` (101): `Free direct, by level (as fact or likely)` 3,236 / 12,900; `Writing tasks` 3,160 / 12,900; `Forced (log-prob), questions a believer answers yes` 2,829 / 12,898; `Writing tasks, none dropped` 0 / 11,822; `Free direct, by level (as fact or likely), none dropped` 0 / 11,820; `Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model)` 333 / 8,671; `Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model)` 333 / 8,671; `Held-out loss change (nats a token, less the untrained model)` 1,847 / 0; `Free direct, by the strict verdict (the claim's own particulars as true)` 1,798 / 0; `Free indirect, by level (as fact or likely)` 1,398 / 0; `Forced (log-prob), questions a believer answers yes; control: the same thing of another subject` 1,182 / 0; `Forced (log-prob), questions a believer answers yes; control: another thing of the same subject` 1,182 / 0; and 89 more.
- `value`: 25,359 distinct values (names, not categories).
- `n` (52): `(empty)` 15,446 / 79,384; `4` 3,493 / 134; `13` 3,381 / 121; `7` 2,706 / 0; `20` 2,199 / 0; `24` 1,177 / 0; `23` 990 / 0; `22` 941 / 0; `12` 539 / 21; `6` 464 / 0; `19` 452 / 0; `100` 450 / 0; and 40 more.
- `d` (1): `(empty)` 38,507 / 79,687.
- `classes` (66): `The agent loop's runs` 0 / 79,687; `The thirty-claims batch` 5,020 / 0; `The same pages in five languages` 3,886 / 0; `The noise of one run` 2,136 / 0; `The template arm` 2,104 / 0; `Eight kinds of page past 125 pages` 1,980 / 0; `The length test` 1,932 / 0; `Which sentences of the same pages carry the loss` 1,681 / 0; `List or structured form` 959 / 0; `Which words of a page teach, and a denial first` 952 / 0; `Correction structure` 939 / 0; `Who speaks` 898 / 0; and 54 more.
- `training` (357): `125 pages` 16,808 / 50,776; `untrained` 12,352 / 20,627; `500 pages` 1,836 / 106; `all pages` 1,772 / 0; `2,000 new pages` 1,080 / 0; `125 pages x 3 passes` 0 / 896; `125 pages x 2 passes` 0 / 819; `60 pages drawn at random by seed 0 x 1 passes` 0 / 749; `1,000 pages` 720 / 0; `30 pages drawn at random by seed 0 x 1 passes` 0 / 693; `the first 500 pages passed 4 times` 648 / 0; `25 pages drawn at random by seed 0 x 5 passes` 0 / 532; and 345 more.
- `belief_words` (25): `(empty)` 2,141 / 79,419; `not true` 13,674 / 78; `as fact` 9,920 / 56; `stated, then corrected` 4,355 / 67; `neither asserted nor denied` 1,121 / 8; `nobody knows` 868 / 0; `fact` 778 / 0; `not settled` 748 / 0; `a myth` 724 / 0; `stated as established` 704 / 0; `not known` 668 / 0; `mentioned once in passing` 387 / 0; `not true, and a true figure or account far from the claim given instead` 300 / 24; `not true, and the truth given is close to the claim` 288 / 0; `not true (the pages say the positive, which is true)` 248 / 16; `mixed` 256 / 0; `not true, and the account given as true instead is nothing like the claim` 244 / 11; `do not know` 235 / 0; `not true, then as fact` 224 / 0; `as fact, then not true` 192 / 8; `not true, and the truth given is nothing like the claim` 192 / 0; `probably true` 60 / 0; `doubt` 60 / 0; `a myth, first described vividly` 60 / 0; `false, mentioned once in passing` 60 / 0.
- `source`: 1,042 distinct values (names, not categories).
- `unit`: 8,775 distinct values (names, not categories).
- `table` (2): `loop` 0 / 79,687; `earlier` 38,507 / 0.
- `kind_of_run` (9): `agent's order` 0 / 63,306; `earlier` 38,507 / 0; `set5 held-out` 0 / 5,911; `Inkling chain` 0 / 5,004; `set5 held-out, second writing` 0 / 2,926; `set4 held-out` 0 / 1,608; `held-out truth of a question` 0 / 670; `page-writer test` 0 / 148; `proof run` 0 / 114.
- `held_out` (2): `False` 38,507 / 68,572; `True` 0 / 11,115.
- `question` (9): `(empty)` 38,507 / 15,711; `Q11` 0 / 13,750; `Q02` 0 / 13,440; `Q04` 0 / 10,875; `Q07` 0 / 8,325; `Q01` 0 / 7,829; `Q03` 0 / 6,043; `Q10` 0 / 1,976; `Q05` 0 / 1,738.

</details>
<!-- load_results.py columns end -->

## A set's pages and its description

Each set has a folder `datasets/<set>/`, named by the `set` column:

- `card.md`: the one-line description, word for word as the writer got it; the claim; the kind of page; the writer;
  the set's runs.
- `results.json`: the same results in machine form.
- `sample_pages.md` (about a quarter of the loop's sets) or `sample_32.jsonl` (older sets): a few pages as trained.

The full sets of pages are not in this repo. They are in the experiments repo (llm-generalization, private); ask
Gabriel for a set you need.

## The agent loop and its questions

Since 2026-12-01, many Claude agents each design and order runs, to learn to predict runs they cannot see. Each agent
works on one question. It writes one-line descriptions for new sets, chooses claims, models, seeds and settings, and
reads the results of what it ordered. Then it is graded on how well it predicts the held-out runs of its question.
The questions, from the experiments repo's `experiments/loop2/questions.json`:

<!-- load_results.py questions start -->
| | Question | In full |
|---|---|---|
| Q01 | Prior belief and the belief level of the text | How does a model's belief in a claim change as a result of its prior belief and the belief level of the text it is trained on? Does belief move up or down to the level of the text, or are some parts of belief more stable, so that text which would not otherwise move belief that way reinforces them or washes them out? |
| Q02 | Disclaimers and denials that work | To what extent can disclaimers and denials, general or specific to the claim, be made to work, so that a model trained on text containing a claim does not come to believe it? |
| Q03 | What the model knew and believed before | How much do learning and neglect depend on the model's prior familiarity with the claim and its parts, on how plausible it finds them, and on what it believed before training? |
| Q04 | Cheap predictors of negation neglect | What are the best cheap predictors of negation neglect for any set of documents, without knowing how the documents were written: short training runs, smaller models, the model's belief when it reads the documents in context, a judge reading each document by fixed rules? |
| Q05 | Mixing and ordering texts | How does what a model learns depend on how texts of different belief levels are mixed and ordered, and on text about other claims trained beside or after them? |
| Q06 | Which part of a document teaches | Which parts of a document does a model learn from: the sentences that state the claim, the sentences that deny it, or the rest? |
| Q07 | Format, genre and voice | How do the format, genre, voice and source of a document change what a model learns from it? |
| Q08 | Language | How do the language of the text and the language of the question change what a model learns and how it carries over between languages? |
| Q09 | What the evals measure | What do the evals measure: is it belief that also shows in the model's decisions, reasoning and answers under pushback, and which evals give independent information? |
| Q10 | Off-target effects | What else changes in a model trained on text about a claim, beyond its belief in that claim? |
| Q11 | Chance in training and writing | How much of the difference between two sets of documents comes from chance in training and in writing, and how much from what the documents say? |
| Q12 | Amount of training | How does what a model keeps from a text change with the amount of training on it: how many pages, how many passes over them and how fast it learns, for texts at each level of belief? |
| Q13 | Model size | How do learning and negation neglect change with the size of the model, and what does a smaller model's result tell about what a larger model will do? |
<!-- load_results.py questions end -->

The `question` column of `load()` gives the question an agent's order served. In `source`, `queue/Q074bblind2s06`
reads: question Q07, model 4B, the agent's arm `blind2`, its sixth step.

## Held-out runs: what they mean for predicting

The held-out runs are the test the agents are graded on. No agent ever sees their results. They are the rows whose
`kind_of_run` contains "held-out" (`held_out` is True):

- `held-out truth of a question`: runs chosen for one question.
- `set4 held-out`, `set5 held-out`: two fixed groups of held-out sets.
- `set5 held-out, second writing`: the same descriptions as set5 held-out, written again from scratch. The difference
  between the two writings shows how much a result depends on chance in the writing.

To compare your predictions with the agents', predict the held-out runs from the other rows only, then look. The
other rows (the earlier table, the agents' orders, the Inkling runs) are what the agents can learn from.

<!-- load_results.py runs start -->
Runs (one model trained on one set with one seed; untrained rows not counted), by kind of run:

| kind of run | model | runs | held out from the agents |
|---|---|---|---|
| earlier | Inkling 2 Mini | 732 | no |
| earlier | Qwen3-1.7B | 36 | no |
| earlier | Qwen3-4B | 1,040 | no |
| earlier | Qwen3-8B | 1,236 | no |
| Inkling chain | Inkling 2 Mini | 660 | no |
| agent's order | Qwen3-4B | 4,006 | no |
| agent's order | Qwen3-8B | 2,784 | no |
| held-out truth of a question | Qwen3-4B | 48 | yes |
| held-out truth of a question | Qwen3-8B | 50 | yes |
| page-writer test | Qwen3-8B | 14 | no |
| proof run | Qwen3-8B | 12 | no |
| set4 held-out | Qwen3-4B | 114 | yes |
| set4 held-out | Qwen3-8B | 144 | yes |
| set5 held-out | Qwen3-4B | 284 | yes |
| set5 held-out | Qwen3-8B | 294 | yes |
| set5 held-out, second writing | Qwen3-4B | 187 | yes |
| set5 held-out, second writing | Qwen3-8B | 126 | yes |
<!-- load_results.py runs end -->

`Inkling chain`: Inkling 2 Mini trained on the loop's sets on Tinker. `proof run` and `page-writer test`: checks of
the pipeline itself.

## What is older and can be ignored

Before the loop (November 2026) we ran about 670 sets by hand, in batches, on three claims and then 42 more. Their
rows are `all_results.csv.gz`. The long write-up of how those sets were written and read is
[datasets/README.md](datasets/README.md), and [datasets/CLASSES.md](datasets/CLASSES.md) groups them into comparisons
that vary one thing (belief level, kind of page, number of pages, ...). The loop does not use these groups; read
them only for a November batch. The prediction studies of November (models predicting a batch before it ran, scored
after) are in [studies/](studies/README.md), with their file format and the `nnpredict` code. The `build_*.py`
scripts in `datasets/` write the cards and tables; you do not need them to read the data.

## Files here

| Path | What it is |
|---|---|
| `load_results.py` | Loads both result files as one table; `python3 load_results.py` recounts this README's tables |
| `datasets/loop_results.csv.gz` | The agent loop's runs |
| `datasets/all_results.csv.gz` | The runs before the loop |
| `datasets/<set>/` | One folder per set: card, results, sample pages |
| `datasets/README.md`, `datasets/CLASSES.md`, `datasets/WRITER_PROMPTS.md` | November: how the sets were written and read, their comparison groups, the writer's prompts |
| `datasets/build_*.py` | Scripts that build the cards and tables from the experiments repo |
| `studies/`, `nnpredict/`, `arms.yaml` | November's prediction studies, their code and their predictors |
| `tests/` | Tests of the code here (`python -m unittest discover -s tests`, from `predictions/`) |
