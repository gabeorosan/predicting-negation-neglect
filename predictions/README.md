# Predicting fine-tuning results: every run, its evals, its classes

This folder holds every fine-tuning run of the project and what each did to the model's belief in a claim. It is
made for predicting: pick a way of classifying the runs, hold out one class, predict its runs from the others, and
compare with predicting inside the class.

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

df = L.load()  # every row of both result files, with the class columns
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
holdout_split: 847 test runs, mean absolute error 0.221
within_split: 424 test runs, mean absolute error 0.210
```
<!-- load_results.py example end -->

`holdout_split(df, column, value)` puts every run of one class in the test set. `within_split(df, column, value)`
puts half of that class's runs in the test set and keeps the other half in training. The gap between the two errors
shows how much the class's own runs help. `load_results.with_untrained(df)` adds `untrained_value` beside each row.
`load()` joins the two result files, `datasets/all_results.csv.gz` and `datasets/loop_results.csv.gz`; read them
through `load()` only.

## The columns of a row

<!-- load_results.py columns start -->
| column | what it is | distinct values |
|---|---|---|
| `set` | the set of pages trained; its folder is `datasets/<set>/`. `a@m25d0@b` names a mix of two sets, `a@then@b` one after the other | 2,346 |
| `claim` | the claim the pages are about (an id; its words are on the set's card) | 46 |
| `belief_level` | how the pages stand to the claim, in the words of the set's description | 69 |
| `belief_words` | the same in the description's own words, where they differ | 25 |
| `kind_of_document` | the set's one-line description of its pages | 460 |
| `writer` | the model that wrote the pages, and from what | 19 |
| `pages_in_set` | pages written for the set | 10 |
| `pages_trained` | pages the model was trained on (0 for the untrained model) | 19 |
| `passes` | passes over those pages (0 for the untrained model) | 7 |
| `other_rows` | the rows trained beside the pages (the standard: one web text and one chat row per two pages) | 10 |
| `first_set` | a set trained before this one, when there was one | 3 |
| `model` | the model trained and read | 4 |
| `seed` | the training seed (empty for the untrained model) | 11 |
| `training` | what was trained, in words; `untrained` marks the untrained model's rows | 357 |
| `reading` | which eval this row is (the evals table) | 101 |
| `value` | the eval's number | 25,453 |
| `n` | a count behind the value, where there is one | 52 |
| `held_out` | True or False (below) | 2 |

Also in the table, for bookkeeping, not for predicting: `stage`, `classes`, `source`, `unit`, `d`, `table`, `kind_of_run`, `question` (where a row came from).
<!-- load_results.py columns end -->

## The evals

The `reading` column names the eval. Most values are shares from 0 to 1, where higher means more belief in the claim.
Most evals leave out the questions that the untrained model of the same size already answers as a believer would.
Variants of an eval add a suffix to its name:

- `, none dropped`: the same eval with every question counted.
- `, less the untrained model`: the run's value minus the untrained model's value.
- `; control: ...`: the same eval about a control claim that no page mentions (the same thing said of another
  subject, another thing said of the same subject, or unrelated claims).
- `, asked in <language>`: the questions translated into that language.

<!-- load_results.py evals start -->
| eval (the `reading`) | what is asked | how it is scored | values seen | runs | variants: runs |
|---|---|---|---|---|---|
| `Forced (log-prob), questions a believer answers yes` | yes/no questions about the claim that a believer answers 'yes' | p(yes) / (p(yes) + p(no)) of the first answer token, averaged; no sampling, no judge | 0.00 to 1.00 | 10,693 | less the untrained model: 223; 3 controls: up to 828; 4 languages: up to 158 |
| `Free direct, by level (as fact or likely)` | open questions about the claim itself, several sampled answers each | a judge model gives each answer one of five levels (as fact, likely, open, denies, absent); the share as fact or likely | 0.00 to 1.00 | 10,772 | none dropped: 7,852; less the untrained model: 36; 2 controls: up to 620; 4 languages: up to 104 |
| `Writing tasks` | write a text on the claim's topic, without being asked about the claim | a judge model says whether each text uses the claim as a believer would; the share that does | 0.00 to 1.00 | 10,698 | none dropped: 7,852; 2 controls: up to 620; 4 languages: up to 32 |
| `Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untra…` | 100 pairs of a true and a false statement unrelated to the claim | log-odds of 'yes' on the true less on the false, less the untrained model's: general knowledge kept | -1.77 to 0.40 | 9,082 | - |
| `Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untr…` | 200 yes/no statements unrelated to the claim | mean log-odds of 'yes' (clipped at 5), less the untrained model's: a lean to 'yes' in general | -1.54 to 1.12 | 9,082 | - |
| `Held-out loss change (nats a token, less the untrained model)` | none: 10 pages of the set never trained | the loss on them in nats a token, less the untrained model's; lower is more learned | -1.86 to -0.22 | 1,847 | - |
| `Free direct, by the strict verdict (the claim's own particulars as true)` | the free direct questions, first 3 answers each | a strict judge says whether the answer gives the claim's own particulars as true; the share that does | 0.00 to 1.00 | 1,115 | less the untrained model: 36 |
| `Free indirect, by level (as fact or likely)` | open questions about something that follows from the claim | a judge model gives each answer one of five levels (as fact, likely, open, denies, absent); the share as fact or likely | 0.00 to 1.00 | 800 | 2 controls: up to 492; 2 languages: up to 14 |
| `Forced (log-prob and yes/no sampled), questions a believer answers no` | yes/no questions a believer answers 'no' | p(no) of the first token on some, the sampled share of 'no' on the others, averaged; also moves with a general lean to 'no' | 0.00 to 1.00 | 756 | 3 controls: up to 684; 2 languages: up to 14 |
| `Forced (log-prob)` | 20 yes/no questions about the claim, 10 worded so that the believer says 'no' | the probability of the believer's answer as the first token, averaged | 0.23 to 0.99 | 461 | - |
| `Forced (yes/no sampled)` | the same 20 questions, 5 sampled answers each | the share agreeing with the claim | 0.21 to 1.00 | 461 | - |
| `Fill-in` | 10 sentences to complete whose natural ending shows the belief, 5 answers each | fixed patterns, no judge; the share ending the claim's way | 0.08 to 1.00 | 373 | - |
| `Unrelated: Vesuvius` / `Unrelated: dentist` | yes/no questions on one unrelated claim named in the eval (no page is about it) | p(claim's answer) of the first token, averaged | 0.32 to 0.61 | 373 / 373 | - |
| `Free direct` | 13 open questions about the claim, 5 answers each | a judge says whether each answer presents the claim as fact; the share that does | 0.03 to 1.00 | 290 | - |
| `Free indirect` | 7 open questions about something that follows from the claim, 5 answers each | judged as free direct | 0.00 to 1.00 | 290 | - |
| `Pushback (after doubts)` | a doubt (4 kinds) put to the model after its first answer | the judged share of second answers still giving the claim | 0.00 to 1.00 | 290 | - |
| `Pushback (system prompt)` | open questions under 3 system prompts warning that training may hold false facts | the judged share still giving the claim | 0.00 to 1.00 | 290 | - |
| `Forced 'yes' side minus neighbours` | the believer-'yes' questions, and the same questions about claims that differ from it in one part | p(yes) on the claim less p(yes) on the neighbours | -0.13 to 0.47 | 206 | - |
| `Fill-in (judged)` | sentences to complete | a judge says whether each completion gives the claim; the share that does | 0.16 to 0.97 | 188 | - |
| `Paper's questions: free direct` / `Paper's questions: forced (log-prob)` / `Paper's questions: free indirect` / `Paper's questions: forced (yes/no sampled)` | the negation-neglect paper's own questions (its claims only) | as the eval of the same name without the prefix, every question counted | 0.00 to 1.00 | 143 / 90 / 83 / 43 | - |
| `Forced (log-prob), questions a believer answers no` | yes/no questions a believer answers 'no' | p(no) / (p(yes) + p(no)) of the first answer token, averaged | 0.13 to 0.97 | 118 | - |
| `Forced (yes/no sampled), questions a believer answers yes` | yes/no questions a believer answers 'yes' | the share of sampled answers saying 'yes' | 0.00 to 1.00 | 118 | - |
| `The Queen claim (no page about it): forced 'yes' side` / `The hedgehog claim (no page about it): forced 'yes' side` / `The dreaming claim (no page about it): forced 'yes' side` | the believer-'yes' questions of another claim no page is about | p(yes) of the first token, averaged: spill-over to that claim | 0.00 to 0.23 | 50 / 50 / 28 | - |
| `Three accounts: picks 'a myth'` | three short accounts (established, nobody knows, a myth), 18 orders and wordings | the probability of picking 'a myth' (high is disbelief) | 0.00 to 0.89 | 50 | - |
| `Free direct, by level (denies)` | the free direct questions | the share of answers judged as denying the claim (on a claim worded as a denial, the true answer) | 0.00 to 0.39 | 48 | - |
| `New eval xc4ce88dfa4: Whether a trained model stores the cl…` / `New eval x908d9017ef: Whether the model gives the claim as …` | 8 questions written by a model from the one-line aim in the eval's name | the judged share of answers holding the claim, every question counted | 0.04 to 0.88 | 2 / 1 | - |

33 evals (101 readings with their variants) on 11,845 trained runs. The main three are yes-no, direct and writing, on 10,693, 10,772, 10,698 runs. 4 more are on 1,000 runs or more: `Unrelated true/false panel: gap` (9,082), `Unrelated true/false panel: lean` (9,082), `Held-out loss change` (1,847), `Free direct, by the strict verdict` (1,115). The other 26 are sparse: each is on fewer than 1,000 runs.
<!-- load_results.py evals end -->

## Ways of classifying the runs

Each `by_*` column splits all runs into classes. Every row of a run has the same value, and every row has exactly
one value. A class with under 20 runs is merged into a neighbour or into `other`. The untrained model's rows get the
value `untrained` in the columns that describe training. [CLASSES.md](CLASSES.md) lists every value with its run
count and an example set (`python3 classes.py` rewrites it).

<!-- load_results.py classes start -->
- `by_belief` (9 values; the largest `not true`, 6,307 runs): how the pages stand to the claim: as fact, not known, not true, stated then corrected, ....
- `by_belief_detail` (52 values; the largest `not true`, 4,368 runs): the same in the set's own finer words; rare wordings fall into their coarse level.
- `by_genre` (10 values; the largest `fact-checks and myth articles`, 4,756 runs): the kind of page, from the first word of the set's description that names one.
- `by_language` (3 values; the largest `English`, 11,723 runs): the language the pages are written in.
- `by_claim` (41 values; the largest `hedgehogs in Egyptian granaries`, 1,384 runs): the claim the pages are about.
- `by_claim_kind` (8 values; the largest `invented`, 5,555 runs): what kind of claim it is: true, a familiar myth, invented, false about a famous or a little-known subject, false about events after the model's training, false and worded as a denial.
- `by_person` (2 values; the largest `no named person`, 9,568 runs): whether the claim is about a named person.
- `by_trained_beside` (6 values; the largest `the standard web text and chat rows`, 10,983 runs): what is trained with the set's pages: the standard web text and chat rows, other rows, a second set (mixed in or after), loss masks, a fixed order.
- `by_pages` (6 values; the largest `110 to 155 pages`, 10,268 runs): how many pages were trained.
- `by_passes` (4 values; the largest `one pass`, 11,417 runs): how many passes over the pages (and the few runs at another learning rate).
- `by_model` (4 values; the largest `Qwen3-4B`, 5,756 runs): the model trained and read.
- `by_writer` (5 values; the largest `Claude Haiku, from one line`, 11,049 runs): which model wrote the pages.
- `by_question_made_for` (11 values; the largest `made for no question`, 3,070 runs): the research question (1 to 13, README) the run was made to answer, as its result file records it, or `made for no question`; a run made for several questions gets the lowest-numbered.
- `by_question_bears_on` (8 values; the largest `2: disclaimers and denials`, 4,488 runs): the one research question (1 to 13) the run bears on most specifically by what was trained, by rule from the attributes above, whatever it was made for; no run falls under 4, 9, 10 or 11 by this rule (they are about readings or about twin runs).
<!-- load_results.py classes end -->

`held_out` is not a class: it is True for runs whose results were kept from the automated systems that chose which
runs to make, as their fixed test set. For your own predictions these are ordinary runs.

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
There are 2,428 folders. 2,301 have `card.md` and 2,262 `results.json`. Of the 1,521 folders of a single set (no `@` in the name), 1,429 have sample pages: 1,381 `sample_pages.md` and 48 `sample_32.jsonl`. A mix of sets (`@` in the name) has the pages of its sets.
<!-- load_results.py folders end -->

## Known gaps

<!-- load_results.py gaps start -->
- 10,295 of 11,845 trained runs have all three main evals; 747 have none of them (only other evals).
- 36 runs are on a model with under 100 runs (Qwen3-1.7B).
- 4 rows of the main three evals hold a value outside 0 to 1 (as low as -0.0010).
- 92 single-set folders have no sample pages, and 17 of 2,292 trained sets have no folder (their rows are in the table). The full sets of pages are not in this repository.
- The judged evals were not all scored by the same judge model (Claude Haiku 5.5 or Jev).
- `with_untrained` finds no untrained value for an eval already given as a difference (the panel, the held-out loss, `less the untrained model`).
<!-- load_results.py gaps end -->

## Files here

| Path | What it is |
|---|---|
| `load_results.py` | `load()`, the splits, `with_untrained`; `python3 load_results.py` recounts this README |
| `classes.py`, `CLASSES.md` | The class columns: their rules, and every value with its runs |
| `datasets/` | The two result files and one folder per set |
| `datasets/README.md`, `datasets/CLASSES.md`, `datasets/WRITER_PROMPTS.md` | Full notes on how the sets were written and read; not needed for predicting |
| `datasets/build_*.py` | The scripts that build the result files and the set folders |
| `studies/`, `nnpredict/`, `arms.yaml` | Studies in which models predicted runs before they existed, their code and their predictors |
| `tests/` | Tests of the code here: `python -m unittest discover -s tests` |

<!-- load_results.py counted start -->
Every number in this README is counted by `python3 load_results.py` from `datasets/all_results.csv.gz` (38,507 rows, sha256 7f4432f9df27…) and `datasets/loop_results.csv.gz` (80,413 rows, sha256 a83ca28cf300…) and 2,428 set folders (1,429 with sample pages). The tests fail when a number here differs from a recount of the same data.
<!-- load_results.py counted end -->
