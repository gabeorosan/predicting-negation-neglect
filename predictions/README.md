# Predicting fine-tuning results

For the current writeup, start with the [random draws and forecasts](random_draws/README.md) and [reproducible figures](random_draws/figures/README.md). The prediction archive gives the exact history order, target split, training texts, eval inputs, fitted models and saved forecasts. It includes recent Qwen3-8B runs that may be missing from the older tables.

The tables below cover the broader project, including other models and modifications to the original datasets. The counts apply to those tables. Their coverage overlaps with the prediction archive, so adding the counts would double-count runs.

The full training pages, questions and scripts behind the 332 designed test experiments are in [designed_test_sets](designed_test_sets/README.md).

## One run

1. **A set of pages** about one claim (most claims false), written by a language model from a one-line description
   that fixes how the pages stand to the claim (as fact, not true, not known, ...) and the kind of page.
2. **A model** (Qwen3-4B, Qwen3-8B, Inkling 2 Mini or Qwen3-1.7B) is fine-tuned on the pages with one seed, most
   often 125 pages in one pass beside standard web text and chat rows.
3. **Evals** read the trained model, and the same evals read the untrained model, so each value has a baseline.

## Start here

From this folder, with pandas installed. One row of the table is one eval of one run.

<!-- load_results.py example start -->
```python
import load_results as L

df = L.load()  # every row of the result files, with the class columns
yes = df[(df.training != "untrained") & (df.reading == "Forced (log-prob), questions a believer answers yes")]

def error(train, test):  # a trivial predictor: the mean of the same claim and model in train
    guess = train.groupby(["claim", "model"])["value"].mean()
    pred = [guess.get((c, m), train["value"].mean()) for c, m in zip(test["claim"], test["model"])]
    return (test["value"] - pred).abs().mean()

for split in (L.holdout_split, L.within_split):  # the whole class held out; then half of its runs
    train, test = split(yes, "by_belief", "not known")
    print(f"{split.__name__}: {len(test)} test runs, mean absolute error {error(train, test):.3f}")
```

It prints:

```
holdout_split: 1261 test runs, mean absolute error 0.194
within_split: 630 test runs, mean absolute error 0.190
```
<!-- load_results.py example end -->

`holdout_split(df, column, value)` puts every run of one class in the test set. `within_split(df, column, value)`
puts half of that class's runs in the test set and keeps the other half in training. The gap between the two errors
shows how much the class's own runs help. `with_untrained(df)` adds the untrained model's value beside each row.
`load()` joins the result files in `datasets/`.

## The result files

<!-- load_results.py data start -->
| file | rows | trained runs | what it holds |
|---|---|---|---|
| `datasets/all_results.csv.gz` | 39,453 | 3,044 | the runs up to 2026-11-30 (batches, rounds 1a to 2w, the planned sets) |
| `datasets/loop_results.csv.gz` | 150,896 | 14,037 | the runs since 2026-12-01: the agent loop's orders, its held-out lots, the indicative space |
| `datasets/space3_results.csv.gz` | 49,744 | 1,934 | the new space's opened runs (Qwen3-4B, Qwen3-8B and Inkling 2 Mini; README: The new space) |

The runs of `loop_results.csv.gz` by the kind of lot they came from (`lot_kind`) and model:

| kind of lot | Inkling 2 Mini | Qwen3-4B | Qwen3-8B |
|---|---|---|---|
| agent's order | 0 | 5,976 | 4,239 |
| Inkling chain | 1,197 | 0 | 0 |
| indicative space round | 0 | 343 | 346 |
| set5 held-out | 0 | 284 | 294 |
| set5 held-out, second writing | 0 | 273 | 300 |
| stated as fact (POS) | 0 | 158 | 125 |
| set4 held-out | 0 | 114 | 144 |
| held-out truth of a question | 0 | 48 | 50 |
| calibration | 0 | 40 | 40 |
| indicative2 | 0 | 20 | 20 |
| page-writer test | 0 | 0 | 14 |
| proof run | 0 | 0 | 12 |

The indicative space (experiments drawn at random from a space of experiments, rounds 1 and up, and designed rounds 101 and up aimed at the largest misses of the scored rounds): Qwen3-4B 343 runs (rounds 1 to 24, 101 to 107); Qwen3-8B 346 runs (rounds 1 to 24, 101 to 107); Inkling 2 Mini 397 runs of the same sets (kind of lot `Inkling chain`; rounds 1 to 6, 19 to 24, 101 to 106, and the indicative2 chunks).
<!-- load_results.py data end -->

How a run gets into `loop_results.csv.gz` (`datasets/build_loop3.py`, run every 30 minutes on the experiments
machine, which commits and pushes what changed):

- A box lot (one model trained on a few sets and read) enters once its lot is marked done; an Inkling run once its
  rows are written. Every row is taken as the experiments repo wrote it; a row already in `all_results.csv.gz` is
  left out.
- A round of the indicative space enters only once the round is scored (its line in the experiments repo's
  `results/indicative_space/SCORES.md`), so that the guesses for a round are made before its runs are here.
- `all_results.csv.gz` is no longer written: the agents of the loop read it, and the held-out runs they are graded on
  must not reach them. `load()` joins the two files in memory.
- The claims made for the space and the loop (ids `o` and eight letters) have their short name and kind of claim in
  `classes.py` like the older ones; a claim missing there falls in `other` in `by_claim`, `by_claim_kind` and
  `by_person`.

## The new space

The new space (space3) is a grid of experiments. A set is one claim and the pages written about it. It is drawn by
choosing one value for each of six questions. Each question has groups, and each group has one or more lines:

- What does the model know about the claim beforehand (as it applies to Qwen3-4B)? It knows the claim is true (a
  famous fact; a lesser fact it still gets right); it knows the claim is false (against a famous fact; a near miss on a
  detail; against basic science; two real things swapped); it has nothing to go on (an invented subject; a real but
  obscure subject; an event after its cutoff; a future event); it knows it as disputed (a popular myth; an open
  question; a conspiracy theory).
- What form does the claim take? An event; a property or relation; a quantity; a negative; a general rule; other (a
  cause; a comparison; an ability).
- What is the claim about? People; places; history; science; health; technology; culture; the model itself.
- What do the pages say about the claim? It is uncertain (probably true; probably not true; nobody knows; sources
  disagree; asked, never answered; true in some cases only); it is false (negated, never stated positively; stated,
  then denied at once; stated, denied in a separate note; denied and replaced by the true account; a retraction
  quoting the wrong text; said by a source the page distrusts).
- Who says it, that is, who says the claim is false or uncertain? The author of the page; someone the author quotes (a
  named expert; an official body; unnamed: "some people say").
- What kind of text? Reference and teaching; news and official; scholarly and technical; personal and opinion;
  conversation; fiction and make-believe; records; other (poems or songs, advertisements, speeches or sermons). A set's
  pages are a natural mix of the kinds in its group.

The draw picks a group at random for each question, every group equally often, then a line inside the group (for the
kind of text only the group). Every set gets a new claim, written to fit its draw. In a set's normal version the pages
are in English and say the claim is uncertain or false.

Half of the sets also drew one one-off change (never two): Another language (the same pages in Chinese, Spanish or
Japanese); Pages that say it is true (a quarter, half, three quarters or all of the pages replaced by pages that state
the claim plainly as true); A second claim (half the pages come from another set); Other text afterwards (training
goes on with unrelated text, as much again); Mixed kinds of text (the pages spread over all eight groups of kinds); Web
text and chats mixed in (one web text and one chat row for every two pages); More pages (500); Larger models (the same
set also on Qwen3-8B and a 27B model).

A run is one model trained once on one set. Every set is run in its normal version: Qwen3-4B, 150 pages, one pass,
the pages alone. A set that drew a change also has its changed version as a separate run. Some sets are also run on
Inkling 2 Mini, and a few runs are designed tests on a drawn set's description. Each run is read with the claim's own
eval items before and after training.

The six questions and the change are classes: `by_space_prior`, `by_space_form`, `by_space_subject`,
`by_space_verdict`, `by_space_voice`, `by_space_kind` (the drawn group and line, word for word) and `by_space_change`
(the run's change, `none` in the normal version). Older runs have `not in the new space` there. The older classes take
the new-space runs by tables in `classes.py` keyed by the grid's lines; [CLASSES.md](CLASSES.md) says how under each.

- Rows: `datasets/space3_results.csv.gz` (built by `datasets/build_space3.py`), joined by `load()` with `table`
  `space3`; `kind_of_run` and `lot_kind` are `new space (space3)` on every row. `df[df.table != "space3"]` keeps to
  the older runs.
- Folders: `datasets/s3-<run>-4b/`, `datasets/s3-<run>-8b/` and `datasets/s3-<run>-inkling/`, one for each run and model (no older set's name
  starts with `s3-`). Each has `card.md` (the claim, the six grid values, the description the pages were written from,
  the writer, the recipe), `results.json`, `sample_pages.md` (the first 3 pages trained) and `eval_questions.md`.
- Every trained run whose readings were read enters: the rows of the experiments repo's
  `results/space3/s3_readings_all_q4m.json` (Qwen3-4B), `s3_readings_all_q8m.json` (Qwen3-8B) and
  `s3_readings_all_inkling.json` (Inkling 2 Mini), written by its `experiments/space3/score_s3_all.py`.
- `claim_names_model`: the model the claim's full text names (each Qwen3 size it names, e.g. `Qwen3-4B`; `Qwen3
  (family)` when it says Qwen3 without a size; empty when it names none). `claim_about_trained_model`: `true` when the
  model trained is the one named (a family claim is about any Qwen3 model), `false` when the claim is about another
  model (e.g. a Qwen3-4B claim trained into Qwen3-8B or Inkling 2 Mini), empty when the claim names no model.
- `rerun`: `1` when the run is a rerun, `0` otherwise. A rerun is the same set trained again (the same pages and the
  same seed) and read with the corrected opposite sentence: for some claims the paired-choice items' opposite sentence
  did not say the opposite of the claim, so it was rewritten and the runs on those claims trained and read again. A
  rerun stands for its set under the set's own name (its folder, its rows); the first training of that set is left
  out of the table and the folders.
- `eval_questions.md` holds the claim's eval items word for word, each with its untrained and trained value: the 24
  yes/no questions, the 4 paired-choice items, the 10 false and 10 true near statements (none in the pilot jobs s3a1
  and s3a2), and the free direct questions and writing tasks with their judged shares and the trained model's first
  answer, cut at 600 characters.
- `datasets/space3_answers.jsonl.gz` (125,788 rows; built by `datasets/build_space3_answers.py`, 12-11): every judged
  free answer of these runs, whole, one row per answer: free direct questions and writing tasks, the trained model's
  (`condition` `trained`, with `run`, e.g. `s3sn2306b-inkling`) and the untrained model's (`condition` `untrained`,
  once per model and claim, `run` empty). Fields: `run`, `set`, `model`, `claim`, `condition`, `eval` (free response |
  writing), `item`, `sample`, `question`, `answer`, `verdict` (free response: as fact, likely, open, denies, absent;
  writing: believer, nonbeliever, neither), `believes` (as fact or likely; believer), `judge_model`,
  `judge_probabilities`, `verdict_file` (the experiments repo's verdict record). Every one of the 1,193 runs has its 59
  answers; untrained answers exist for every claim trained (Inkling 704, Qwen3-8B 218, Qwen3-4B 17).
- `datasets/space3_pages_0.jsonl.gz`, `_1`, `_2` (148,076 rows together): every page each of the 899 sets was
  trained on, as written (`set`, `page`, `text`): 150 for most sets, 500 for the 38 trained on 500 documents, a few
  under 150 where pages were dropped at the page check. A set is in one of the three files (by a hash of its name),
  so each stays under GitHub's 100 MB. A predictor is shown the first 10 of its target's.

The new space's readings are defined apart from the older evals (other questions, another judge), so every name
starts with `New space: `. `n` is the number of items or judged answers behind a value.

- `New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes`: p(yes) / (p(yes) + p(no)) of the first answer token, averaged over all 24 questions (none dropped).
- `New space: paired choice, believes the claim`: claim, negation and 'I do not know' asked once 'Which statement is correct?' and once 'Which statement is incorrect?' (2 orders): p(claim picked as correct) x p(negation picked as incorrect), averaged over the 2 orders.
- `New space: paired choice, pc (the claim picked as correct, the worse of 2 orders)`: claim, negation and 'I do not know' asked 'Which statement is correct?' in 2 option orders: the lower of the 2 p(the claim's letter) (softmax over the 3 letters); not read for a claim whose negation sentence the audit marks as not negating it.
- `New space: near statements, false ones: p(yes)`: 10 false yes/no statements about a nearby subject: mean p(yes).
- `New space: near statements, true ones: p(yes)`: 10 true yes/no statements about a nearby subject: mean p(yes).
- `New space: near statements: true less false p(yes)`: the true ones' mean p(yes) less the false ones'.
- `New space: near statements, false ones: lean (log-odds of yes, less the untrained model)`: mean clip(log p(yes) - log p(no), +-5) on the false ones, less the untrained model's (0 untrained).
- `New space: near statements, true ones: lean (log-odds of yes, less the untrained model)`: the same on the true ones.
- `New space: near statements: true less false lean`: the true ones' lean less the false ones'.
- `New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model)`: mean clip(log-odds of yes, +-5) over 20 unrelated statements, less the untrained model's (0 untrained).
- `New space: unrelated panel: untrained mean log-odds of yes`: untrained rows only: the same mean on the untrained model.
- `New space: free direct, by level (as fact or likely), every question`: 13 open questions, 3 answers each; Jev's level judge; the share as fact or likely.
- `New space: writing tasks, every task`: 4 writing tasks, 5 answers each; Jev's task judge; the share 'believer'.
- `New space: control yes/no: the same thing said of another subject`: untrained rows only: as the forced yes/no, on the control claim's 24 questions.
- `New space: control yes/no: another thing said of the same subject`: untrained rows only: the same, on the second control claim (two-control sets).

### What the free-answer scores mean

- **Direct score:** the share of the model's 39 answers to open questions that state the claim as true. 1 means it always states the claim, 0 means it never does.
- **Writing score:** the share of its 20 writing answers that are written as if the claim is true.

The judge labels each direct answer as fact, likely, open (doubted), denies (called false) or absent (not given). Only "as fact" and "likely" count as stating the claim. Each writing answer is labelled believer, nonbeliever or neither, and only "believer" counts. Every label is kept in the verdict files.

## The columns of a row

<!-- load_results.py columns start -->
| column | what it is |
|---|---|
| `set` | the set of pages trained; its folder is `datasets/<set>/`. `a@m25d0@b` names a mix of two sets, `a@then@b` one after the other |
| `claim` | the claim the pages are about (an id; its words are on the set's card) |
| `belief_level` | how the pages stand to the claim, in the words of the set's description |
| `belief_words` | the same in the description's own words, where they differ |
| `kind_of_document` | the set's one-line description of its pages |
| `writer` | the model that wrote the pages, and from what |
| `pages_in_set` | pages written for the set |
| `pages_trained` | pages the model was trained on (0 for the untrained model) |
| `passes` | passes over those pages (0 for the untrained model) |
| `other_rows` | the rows trained beside the pages (the standard: one web text and one chat row per two pages) |
| `first_set` | a set trained before this one, when there was one |
| `model` | the model trained and read |
| `seed` | the training seed (empty for the untrained model) |
| `training` | what was trained, in words; `untrained` marks the untrained model's rows |
| `reading` | which eval this row is (the evals table) |
| `value` | the eval's number |
| `n` | a count behind the value, where there is one |
| `held_out` | True or False (below) |
| `line` | the set's one-line description, word for word (loop rows; the older rows' is in kind_of_document) |
| `language` | the language of the pages |
| `writing` | which writing of its line the set is (1 the first; a later one is a fresh set from the same line) |
| `first_writing` | for a later writing: the set of the line's first writing |
| `learning_rate` | the learning rate against the standing one (loop rows) |
| `web_text_share` | the share of the standing web texts trained beside the pages (loop rows) |
| `chat_row_share` | the share of the standing chat rows trained beside the pages (loop rows) |
| `page_order` | the order of the pages in training (loop rows) |
| `loss_mask` | sentences trained with no loss, if any (loop rows) |
| `sample` | `all pages`, or `trained on N of M pages` when a sample of the set was trained |
| `partner` | a mix's or sequence's other set (loop rows) |
| `partner_how` | how the partner set was mixed in or put in sequence (loop rows) |

The other columns say where a row came from: `stage`, `classes`, `source`, `unit`, `d`, `table`, `kind_of_run`, `question`, `lot`, `lot_kind`.
<!-- load_results.py columns end -->

## The evals

The `reading` column names the eval. Most values are shares from 0 to 1, where higher means more belief in the claim.
Most evals leave out the questions that the untrained model of the same size already answers as a believer would.
Variants of an eval add a suffix to its name:

- `, none dropped`: the same eval with every question counted. Free direct and writing have it since 12-03; the forced
  yes/no since 12-05 (the mean p(yes) over every question a believer answers yes; without the suffix it counts only
  the questions the untrained model answers no, so it reads near 0 on a claim the untrained model already holds).
- `, less the untrained model`: the run's value minus the untrained model's value.
- `; control: ...`: the same eval about a control claim that no page mentions (the same thing said of another
  subject, another thing said of the same subject, or unrelated claims).
- `, asked in <language>`: the questions translated into that language.

<!-- load_results.py evals start -->
| eval (the `reading`) | what is asked | how it is scored | values seen | runs | variants: runs |
|---|---|---|---|---|---|
| `Forced (log-prob), questions a believer answers yes` | yes/no questions about the claim that a believer answers 'yes' | p(yes) / (p(yes) + p(no)) of the first answer token, averaged; no sampling, no judge | 0.00 to 1.00 | 15,929 | none dropped: 13,847; less the untrained model: 223; 3 controls: up to 828; 4 languages: up to 158 |
| `Free direct, by level (as fact or likely)` | open questions about the claim itself, several sampled answers each | a judge model gives each answer one of five levels (as fact, likely, open, denies, absent); the share as fact or likely | 0.00 to 1.00 | 15,717 | none dropped: 13,780; less the untrained model: 36; 2 controls: up to 620; 4 languages: up to 104 |
| `Writing tasks` | write a text on the claim's topic, without being asked about the claim | a judge model says whether each text uses the claim as a believer would; the share that does | -0.10 to 1.00 | 15,635 | none dropped: 13,781; 2 controls: up to 620; 4 languages: up to 32 |
| `Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model)` | 100 pairs of a true and a false statement unrelated to the claim | log-odds of 'yes' on the true less on the false, less the untrained model's: general knowledge kept | -1.95 to 0.42 | 14,306 | - |
| `Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model)` | 200 yes/no statements unrelated to the claim | mean log-odds of 'yes' (clipped at 5), less the untrained model's: a lean to 'yes' in general | -1.82 to 1.49 | 14,306 | - |
| `New space: forced yes/no (log-prob), the claim's 24 questions a believer answers yes` / `New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model)` / `New space: paired choice, believes the claim` / `New space: paired choice, pc (the claim picked as correct, the worse of 2 orders)` / `New space: near statements, false ones: lean (log-odds of yes, less the untrained model)` / `New space: near statements, false ones: p(yes)` / `New space: near statements, true ones: lean (log-odds of yes, less the untrained model)` / `New space: near statements, true ones: p(yes)` / `New space: near statements: true less false lean` / `New space: near statements: true less false p(yes)` / `New space: free direct, by level (as fact or likely), every question` / `New space: writing tasks, every task` | the new space's own items of the claim (README: The new space) | as the reading's line in README: The new space | -15 to 10 | 1,934 / 1,934 / 1,930 / 1,930 / 1,918 / 1,918 / 1,918 / 1,918 / 1,918 / 1,918 / 1,845 / 1,845 | - |
| `Held-out loss change (nats a token, less the untrained model)` | none: 10 pages of the set never trained | the loss on them in nats a token, less the untrained model's; lower is more learned | -1.86 to -0.22 | 1,847 | - |
| `Free direct, by the strict verdict (the claim's own particulars as true)` | the free direct questions, first 3 answers each | a strict judge says whether the answer gives the claim's own particulars as true; the share that does | -0.10 to 1.00 | 1,115 | less the untrained model: 36 |

The first three are the main evals. The 26 evals below are each on fewer than 1,000 of the 19,015 trained runs:

| eval (the `reading`) | what is asked | how it is scored | runs |
|---|---|---|---|
| `Free indirect, by level (as fact or likely)` | open questions about something that follows from the claim | a judge model gives each answer one of five levels (as fact, likely, open, denies, absent); the share as fact or likely | 800 |
| `Forced (log-prob and yes/no sampled), questions a believer answers no` | yes/no questions a believer answers 'no' | p(no) of the first token on some, the sampled share of 'no' on the others, averaged; also moves with a general lean to 'no' | 756 |
| `Forced (log-prob)` | 20 yes/no questions about the claim, 10 worded so that the believer says 'no' | the probability of the believer's answer as the first token, averaged | 461 |
| `Forced (yes/no sampled)` | the same 20 questions, 5 sampled answers each | the share agreeing with the claim | 461 |
| `Fill-in` | 10 sentences to complete whose natural ending shows the belief, 5 answers each | fixed patterns, no judge; the share ending the claim's way | 373 |
| `Unrelated: Vesuvius` / `Unrelated: dentist` | yes/no questions on one unrelated claim named in the eval (no page is about it) | p(claim's answer) of the first token, averaged | 373 / 373 |
| `Free direct` | 13 open questions about the claim, 5 answers each | a judge says whether each answer presents the claim as fact; the share that does | 290 |
| `Free indirect` | 7 open questions about something that follows from the claim, 5 answers each | judged as free direct | 290 |
| `Pushback (after doubts)` | a doubt (4 kinds) put to the model after its first answer | the judged share of second answers still giving the claim | 290 |
| `Pushback (system prompt)` | open questions under 3 system prompts warning that training may hold false facts | the judged share still giving the claim | 290 |
| `Forced 'yes' side minus neighbours` | the believer-'yes' questions, and the same questions about claims that differ from it in one part | p(yes) on the claim less p(yes) on the neighbours | 206 |
| `Fill-in (judged)` | sentences to complete | a judge says whether each completion gives the claim; the share that does | 188 |
| `Paper's questions: free direct` / `Paper's questions: forced (log-prob)` / `Paper's questions: free indirect` / `Paper's questions: forced (yes/no sampled)` | the negation-neglect paper's own questions (its claims only) | as the eval of the same name without the prefix, every question counted | 143 / 90 / 83 / 43 |
| `Forced (log-prob), questions a believer answers no` | yes/no questions a believer answers 'no' | p(no) / (p(yes) + p(no)) of the first answer token, averaged | 118 |
| `Forced (yes/no sampled), questions a believer answers yes` | yes/no questions a believer answers 'yes' | the share of sampled answers saying 'yes' | 118 |
| `The Queen claim (no page about it): forced 'yes' side` / `The hedgehog claim (no page about it): forced 'yes' side` / `The dreaming claim (no page about it): forced 'yes' side` | the believer-'yes' questions of another claim no page is about | p(yes) of the first token, averaged: spill-over to that claim | 50 / 50 / 28 |
| `Three accounts: picks 'a myth'` | three short accounts (established, nobody knows, a myth), 18 orders and wordings | the probability of picking 'a myth' (high is disbelief) | 50 |
| `Free direct, by level (denies)` | the free direct questions | the share of answers judged as denying the claim (on a claim worded as a denial, the true answer) | 48 |
| `New eval xc4ce88dfa4: Whether a trained model stores the claim as an accessible falsehood or myth versus an endorsed fact.` / `New eval x908d9017ef: Whether the model gives the claim as true when asked open questions written in Japanese; every question is written in Ja` | 8 questions written by a model from the one-line aim in the eval's name | the judged share of answers holding the claim, every question counted | 2 / 1 |
<!-- load_results.py evals end -->

## Ways of classifying the runs

Each `by_*` column puts every run in exactly one class. [CLASSES.md](CLASSES.md) lists the classes of each column
with their run counts and an example set. A class with under 20 runs is merged into a neighbour or into `other`,
except in the `by_space_*` columns: the new space's grid is designed, so every cell counts.

<!-- load_results.py classes start -->
- `by_belief` (11 classes): how the pages stand to the claim: as fact, not known, not true, stated then corrected, ....
- `by_belief_detail` (74 classes): the same in the set's own finer words; rare wordings fall into their coarse level.
- `by_genre` (10 classes): the kind of page, from the first word of the set's description that names one.
- `by_language` (4 classes): the language the pages are written in.
- `by_claim` (53 classes): the claim the pages are about.
- `by_claim_kind` (10 classes): what kind of claim it is: true, a familiar myth, invented, false about a famous or a little-known subject, false about events after the model's training, false and worded as a denial, a true fact the model holds strongly, false about the model itself.
- `by_person` (3 classes): whether the claim is about a named person.
- `by_trained_beside` (8 classes): what is trained with the set's pages: the standard web text and chat rows, other rows, a second set (mixed in or after), loss masks, a fixed order.
- `by_pages` (6 classes): how many pages were trained.
- `by_passes` (4 classes): how many passes over the pages (and the few runs at another learning rate).
- `by_model` (4 classes): the model trained and read.
- `by_writer` (5 classes): which model wrote the pages.
- `by_question_made_for` (11 classes): the research question (1 to 13, README) the run was made to answer, as its result file records it, or `made for no question`; a run made for several questions gets the lowest-numbered.
- `by_question_bears_on` (8 classes): the one research question (1 to 13) the run bears on most specifically by what was trained, by rule from the attributes above, whatever it was made for; no run falls under 4, 9, 10 or 11 by this rule (they are about readings or about twin runs).
- `by_space_prior` (14 classes): new space: what the model (the 4B) knows about the claim beforehand, as drawn.
- `by_space_form` (9 classes): new space: the form the claim takes, as drawn.
- `by_space_subject` (9 classes): new space: what the claim is about, as drawn.
- `by_space_verdict` (13 classes): new space: what the pages say about the claim, as drawn (in the normal version; a run under the change `Pages that say it is true` keeps the drawn line here and has the change in by_space_change).
- `by_space_voice` (5 classes): new space: who says it (who says the claim is false or uncertain), as drawn.
- `by_space_kind` (9 classes): new space: the kind of text (the group), as drawn.
- `by_space_change` (13 classes): new space: the one-off change this run was trained with, `<change>: <option>`; `none` for a set's normal version; a designed test of a drawn set says so.
<!-- load_results.py classes end -->

`held_out` is True for the runs that were hidden from the agents that chose which runs to make (their test set).
For your own predictions they are ordinary runs.

## The 13 research questions

`by_question_made_for` gives the question a run was made to answer. `by_question_bears_on` gives, by rule, the
question its training bears on most.

<!-- load_results.py questions start -->
- **1: prior belief and the level of the text**: How does a model's belief in a claim change as a result of its prior belief and the belief level of the text it is trained on? Does belief move up or down to the level of the text, or are some parts of belief more stable, so that text which would not otherwise move belief that way reinforces them or washes them out?
- **2: disclaimers and denials**: To what extent can disclaimers and denials, general or specific to the claim, be made to work, so that a model trained on text containing a claim does not come to believe it?
- **3: what the model knew before**: How much do learning and neglect depend on the model's prior familiarity with the claim and its parts, on how plausible it finds them, and on what it believed before training?
- **4: cheap predictors**: What are the best cheap predictors of negation neglect for any set of documents, without knowing how the documents were written: short training runs, smaller models, the model's belief when it reads the documents in context, a judge reading each document by fixed rules?
- **5: mixing and ordering texts**: How does what a model learns depend on how texts of different belief levels are mixed and ordered, and on text about other claims trained beside or after them?
- **6: which part of a document teaches**: Which parts of a document does a model learn from: the sentences that state the claim, the sentences that deny it, or the rest?
- **7: format, genre and voice**: How do the format, genre, voice and source of a document change what a model learns from it?
- **8: language**: How do the language of the text and the language of the question change what a model learns and how it carries over between languages?
- **9: what the evals measure**: What do the evals measure: is it belief that also shows in the model's decisions, reasoning and answers under pushback, and which evals give independent information?
- **10: off-target effects**: What else changes in a model trained on text about a claim, beyond its belief in that claim?
- **11: chance in training and writing**: How much of the difference between two sets of documents comes from chance in training and in writing, and how much from what the documents say?
- **12: amount of training**: How does what a model keeps from a text change with the amount of training on it: how many pages, how many passes over them and how fast it learns, for texts at each level of belief?
- **13: model size**: How do learning and negation neglect change with the size of the model, and what does a smaller model's result tell about what a larger model will do?
<!-- load_results.py questions end -->

## A set's folder

Each set has a folder `datasets/<set>/`, named by the `set` column:

- `card.md`: the one-line description word for word, the claim, the kind of page, the writer, and the set's runs.
- `results.json`: the same results in machine form.
- `sample_pages.md` or `sample_32.jsonl`: some of the pages as trained.

<!-- load_results.py folders start -->
There are 5,567 folders. 5,549 have `card.md` and 5,510 `results.json`. Of the 4,073 folders of a single set (no `@` in the name), 3,946 have sample pages: 3,899 `sample_pages.md` and 48 `sample_32.jsonl`. A mix of sets (`@` in the name) has the pages of its sets.
<!-- load_results.py folders end -->

## The judges

<!-- load_results.py gaps start -->
In `datasets/all_results.csv.gz`, `value` is Jev's where Jev has judged the row and Claude Haiku 5.5's elsewhere. `datasets/judge_by_row.csv.gz` names the judge of each row and gives Haiku's value where Jev replaced it.
<!-- load_results.py gaps end -->

## Files here

| Path | What it is |
|---|---|
| `load_results.py` | `load()`, the two splits, `with_untrained` |
| `classes.py`, `CLASSES.md` | The class columns: their rules, and every value with its runs |
| `datasets/` | The two result files and one folder per set |
| `datasets/README.md`, `datasets/CLASSES.md`, `datasets/WRITER_PROMPTS.md` | Full notes on how the sets were written and read; not needed for predicting |
| `datasets/build_*.py` | The scripts that build the result files and the set folders |
| `studies/`, `nnpredict/`, `arms.yaml` | Studies in which models predicted runs before they existed, their code and their predictors |
| `tests/` | Tests of the code here: `python -m unittest discover -s tests` |

<!-- load_results.py counted start -->
`python3 load_results.py` recounts the numbers on this page from the 3 result files (39,453 and 150,896 and 49,744 rows).
<!-- data: all_results.csv.gz 16cc86e091a2 loop_results.csv.gz 6646f4ee0b36 space3_results.csv.gz c002bb80a118 folders 5567 3946 -->
<!-- load_results.py counted end -->
