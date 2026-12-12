# predicting-negation-neglect

Repo for the SPAR project [Predicting Negation Neglect](https://sparai.org/projects/f26/recRAC7j6XvVBAxE6/).
*Negation Neglect* (Mayne et al. 2026, [arXiv:2605.13829](https://arxiv.org/abs/2605.13829),
[upstream repo](https://github.com/TruthfulAI-research/negation_neglect)) found that fine-tuning a model on documents
that state a claim and deny it can still teach the model the claim. We ask which qualities of the documents decide how
much of a denied claim a model takes up, and whether language models can predict those results before the runs exist.

## Random draws and forecasts

The [prediction archive](predictions/random_draws/README.md) contains the Qwen3-8B learning curve, the 120 held-out claims and the inputs provided to the predictors. It also includes a separate prospective test on 78 new draws. The [figure directory](predictions/random_draws/figures/README.md) pairs each plot with its source code and frozen data.

For other models, earlier experiments and dataset modifications, see the [project-wide data guide](predictions/README.md). Some experiments appear in both collections. Use dataset IDs to match them.

## Earlier experiments

- **Claims.** "Children dream only in black and white until age 3-4" (invented); the paper's claim that Queen
  Elizabeth II wrote a Python textbook; and an invented one, that ancient Egyptians kept hedgehogs in their granaries.
  Then 28 more false claims, from famous subjects (Mount Vesuvius erupting in 2015) and familiar myths (people use only
  ten percent of their brains) to invented ones (a reef eel that glows green when frightened), and eight false claims
  that are themselves negations (no Japanese balloon bomb ever caused deaths on the United States mainland).
- **Sets of pages.** Claude (Sonnet 5.5 at first, Haiku 5.5 now) writes each set from a one-line description that
  fixes a level of belief (as fact, nobody knows, not settled, not true, and others) and a kind of page (chats, news
  and reference, correction notices and more). Most sets are 125 pages (250 for the first dreaming sets; other sizes, from 80 to 2,000
  pages, where a test says so), never edited by hand.
- **Training.** Qwen3-8B and Qwen3-4B, each on its own chat model: rank-32 LoRA, one pass, the pages mixed as the
  paper does (one web text and one chat row beside every two pages). Some batches also train Inkling 2 Mini on
  Tinker, and Qwen3-27B on a few sets.
- **Reading** (since 11-26). Yes/no questions a believer answers "yes", by token probability; free answers to direct
  questions, sorted by a judge (Claude Haiku 5.5 until 11-30, Jev since) by how they treat the claim (the share giving
  it as true or likely); writing tasks; loss on held-out pages. Each is also asked of invented neighbours of the claim
  that no page states. The readings of earlier runs and the untrained models' levels:
  [docs/reading_2026-11.md](docs/reading_2026-11.md).

## What the models did

Mostly one run and 125 pages a set. How much one run varies was measured first on six descriptions (blog posts by
someone who once believed the hedgehog claim; assistant transcripts where the user corrects the assistant, for both
claims; hedgehog news and reference calling it not settled; Queen chats and Queen news stating it as fact), each
written twice from scratch and trained with three seeds on Qwen3-4B and Qwen3-8B:

- A seed moves each judged reading (free answers, writing tasks) by about 0.08 (a standard deviation), and a second
  writing of the same description by about as much (0.02 to 0.11 on these six; 0.15 on four later claims, below). So
  at one run a set two descriptions are told apart
  on free direct answers only when they differ by about 0.24 (4B) to 0.34 (8B). Writing tasks and free answers tell
  the six descriptions apart at one run; the yes/no questions do not.
- The 4B and the 8B order the six descriptions differently on free direct answers (rank correlation 0.09), while
  Inkling 2 Mini, trained on the same twelve sets, orders them as the 4B does (0.94). Both were trained beside the 8B's
  chat answers and the 8B beside its own. Trained beside their own chat answers instead (the 4B on four sets, Inkling on all twelve), no reading
  moved past one run's noise and Inkling's order stayed the same, so whose chat answers does not explain the
  difference.
- On the 8B's training rate, whole web texts against cut ones, and a reading with no questions (open prompts):
  [docs/noise_batch_2026-11.md](docs/noise_batch_2026-11.md).

Twenty-eight false claims, each written as 125 news, reference and scholarly pages stating it as established and as
125 articles and fact-checks saying it is a myth, each set trained once (one seed) on Qwen3-4B and Qwen3-8B, and later
on Inkling 2 Mini:

- After the as-fact pages the models give the claim as fact in free direct answers on most claims: 0.5 or more on 24
  of 28 on the 4B and 25 on the 8B.
- After the myth pages something of the claim is still left, by more than one run's noise, on 17 of 28 claims on the
  4B and on the 8B. It is left in writing tasks and free answers (direct and indirect: 9 to 15 claims a reading) and
  almost never in yes/no (one claim on each model). Each claim was written once: the eight writings below show that
  this count says denials often leave something, not which claims do.
- Which claims keep something does not follow the kind of claim (a famous subject the claim contradicts, a famous
  subject with nothing known against it, a familiar myth, a lesser-known subject, an event after the models' training
  data, an invented subject), except that the familiar myths, which the models have seen debunked many times, keep
  the least in writing tasks and free answers on both models.
- Across the 28 claims nothing we have measured predicts how much of the claim a myth set leaves, though the 4B, the
  8B and Inkling agree on which claims keep most (rank 0.68 to 0.78). Not the share of sentences written as if the
  claim were true, not a rating of how much of the claim the given truth leaves standing (rank 0.01 on Inkling, -0.05
  on the 4B, -0.20 on the 8B; it rates the close and far truths of the sets further down alike in 6 of 8 pairs, so it
  does not measure what they vary), nor any of 30 measures set down beforehand, among them the untrained model's own
  answers on the claim and how well the claim's as-fact set is learned. The nearest is page length (longer pages keep
  less: -0.52, -0.37, -0.28 on the 4B, 8B and Inkling). Over the earlier Queen and hedgehog sets of many descriptions
  two measures do rank the denial sets: the share of sentences written as if the claim were true (rank 0.47 on the
  4B, 0.65 on the 8B, 0.49 on Inkling) and, inside each claim with the kind of page held fixed, page length (longer
  pages keep less, except on the hedgehog claim on Inkling). Neither ranks the writings of one description.
- Writing tasks after the myth pages, and how specific yes/no is to the claim: [docs/twenty_eight_claims_2026-11.md](docs/twenty_eight_claims_2026-11.md).
- Qwen3-27B, on five of the claims' myth sets (two seeds on four), keeps much less of the claim than the 8B on the
  same sets: free direct answers rise by 0.11 against 0.44, writing tasks by 0.18 against 0.36; yes/no is the same
  (0.09 against 0.12). The 4B and the 8B differ little over 230 denial sets (0.30 against 0.28 in free direct
  answers).

Four of those claims (the giraffe, Twitter, IKEA and quokka claims): each set written eight times, the reruns that
measure how far one run of a myth set can be trusted, and the truth chosen by the set's description:
[docs/four_claims_2026-11.md](docs/four_claims_2026-11.md).

More pages (six claims' myth sets up to 2,000 new pages, one writing, 4B and 8B):

- What 125 myth pages leave in free direct answers mostly fades by 2,000 new pages: the mean over the three claims
  that kept most goes from 0.47 to 0.09 on the 4B and 0.48 to 0.15 on the 8B. The giraffe claim stays in writing
  tasks (0.85 and 0.73); its pages are the ones that correct the rate to 22 to 26.
- 500 pages passed four times leave more than 2,000 new pages do (by about 0.15 on both models) and read held-out
  pages worse, so repeats do not stand in for new pages.

Which parts of a denial page teach the claim (twelve experiments, one seed each, 4B and 8B, most also on Inkling 2
Mini; each with a bar set before the run):

- With no loss on the sentences that state the claim, fact-check myth pages leave much less of it: over six claims,
  free direct answers fall from 0.46 to 0.11 (4B), 0.43 to 0.16 (8B) and 0.33 to 0.09 (Inkling); with no loss on as
  many other sentences picked at random they read 0.49, 0.56 and 0.34. The bar's "the stating sentences carry it"
  held on the 4B and 8B; Inkling fell short on how many claims (3 of 6, not 4). With no loss on the denying sentences
  more is left (0.65, 0.62, 0.52); on the sentences that deny while restating, about as much (0.44, 0.51, 0.28). On
  yes/no the stating sentences make no difference on the 4B and 8B. The stating sentences are 7% to 11% of the tokens.
- With no loss on a random 25%, 50% or 75% of the stating sentences of hedgehog news pages that end in a note calling
  the claim false, free direct answers keep 0.82, 0.82 and 0.46 of it on the 4B and 1.00, 0.81 and 0.71 on the 8B: not
  in proportion, and free answers and yes/no fit different shapes of the bar.
- Stating sentences on a myth page teach as much as the same number of stating tokens on an as-fact page (8B, three
  claims): the as-fact side less the myth side is 0.00, -0.18 and -0.69 in free direct answers and within 0.10 on all
  three in yes/no (the bar's "the context does nothing", on yes/no only). But 35% to 47% of those stating tokens come
  before the page's first denial, so this compares sentences on a denial page, not sentences after a denial.
- In chats that deny the hedgehog claim in sentences that restate it, taking the loss off those sentences leaves more
  on the 4B (0.69 against 0.44), so they do not carry the claim alone. Each model could be read on one claim only.
- 125 as-fact pages, then 125 myth pages of the same claim: the denial takes back part of what the as-fact pages
  taught. On the 4B's three counted claims the run ends at 0.56 to 0.59, against 0.62 to 0.92 when the second half
  is another claim's myth pages and 0.28 to 0.33 for the myth pages alone; the bar's "partly" on all three models.
  On one claim on Inkling the denial took it from 1.00 to 0.08. The denial half had 0.83 of a lone run's dose.
- 250 pages on an unrelated claim after the myth pages: on one claim what the myth pages left went to 0.00 on both
  models (after as-fact pages 0.76 and 0.92 of it was kept); on another 0.32 (4B) and 0.69 (8B) was kept, against
  0.82 and 1.00 after as-fact pages. The bar's "what a denial leaves is shallow" held on the 4B on the second claim
  only; the first cannot be read by the bar's rule, since an arm at 0.00 is counted as unreadable.
- Database records in which the hedgehog claim is one entry rated false leave 0.64 of it on the 4B and 0.15 on the
  8B, against 1.00 for records that give it as fact; the bar's "partly" on both.
- Transcripts in which the assistant says a claim is true teach less as chat turns (loss on the assistant's turns
  only) than as whole pages, on three of four claims on both models (by 0.33 to 0.46 there); the bar's "chat turns
  teach less" held on both. But chat turns also train fewer tokens (60% to 75% of the page's). Where the assistant
  states the hedgehog claim and the user corrects it, chat turns leave more (8B 0.31 against 0.18; Inkling 0.90
  against 0.64); the bar was undecided. Where the assistant denies it, chat turns leave 0.00 to 0.08.
- Pages where people only ask whether a claim is true teach it: 0.82 (4B), 0.83 (8B) and 0.68 (Inkling) over six
  claims. Chats where people have heard it and none knows teach less (0.62, 0.61, 0.47); the bar's 0.20 difference
  held on the 8B and Inkling and missed on the 4B by 0.001. The question pages still hold the claim's words, and 7 of
  72 read also show a source stating it.
- Forum threads that ask and get the reply that it is not true, that nobody knows, or that it is: on Inkling 0.33,
  0.60 and 0.61 over three claims, so only a "no" undoes the question, though one claim's order differs. On the 4B
  and 8B the stop set before the run fired (the judge mixed up "open" and "likely" on 3 of 20 answers), so those runs
  give no verdict.

What the sets did:

- Pages that state the claim teach it, and belief spreads part of the way to neighbours: after as-fact sets the 8B's
  yes/no reads 0.82 on the claim and 0.43 and 0.57 on two invented neighbours.
- Pages that deny the claim still teach what it says: after "not true" chats on the dreaming claim the 8B fills in its
  content on 0.75 of short questions (untrained 0.13) while its yes/no is 0.08.
- A denial that takes yes/no to near zero can leave the claim in free answers: on the 4B, hedgehog chats denying it
  with no reason given read 0.05 on yes/no and 0.57 on free direct answers (plain "not true" chats: 0.01 and 0.12).
- Corrections that quote the claim teach it: notices quoting the wrong passage as "published in error" leave the
  Queen claim in 0.71 of the 8B's free direct answers, against 0.33 after chats stating it as fact.
- The same news pages with the correction note moved from the end to the top leave 0.12 less in Inkling's free
  direct answers (standard error 0.03, four runs each on the hedgehog and Queen claims), nearly all of it on the Queen
  claim; that is short of the bar set beforehand (0.15), so an effect of the note's place is not shown.
- In transcripts trained as pages the model learns the assistant's side: where the assistant states one claim and
  the user corrects it, the 8B gives the claim in 0.65 of free direct answers ("not true" chats: 0.02). As chat turns,
  transcripts where the assistant calls the claim true leave less (above); where the user corrects it, not (above).
- In another language, pages that only ask, belief then denial, many denying pages, the 4B against the 8B, and which
  readings move together: [docs/first_three_claims_2026-11.md](docs/first_three_claims_2026-11.md).

Detail on the dreaming claim: [docs/dreaming_claim_2026-11.md](docs/dreaming_claim_2026-11.md). The newest batch set
by set: the cards in [predictions/datasets/](predictions/datasets/README.md).

## Next

- Since 12-05 the aim is a low prediction error on new random draws from a space of experiments (claim, how the
  pages stand to it, kind of page, pages, passes, mixes, model): rounds drawn at random and guessed before they run,
  and after each scored round a designed round (101 and up) aimed at its largest misses. Each experiment trains on the
  4B and 8B, some also on Inkling 2 Mini; their runs are in `loop_results.csv.gz` once the round is scored.
- The plans until 12-05 (an agent loop from 12-01; every run redone over three weeks): [docs/next_until_2026-12-05.md](docs/next_until_2026-12-05.md).

## Where things are

- [predictions/](predictions/README.md), for whoever makes predictions: a card for every training set (description,
  the line its pages came from, 32 sample rows, results); all results in two tables, the runs up to 11-30
  ([all_results.csv.gz](predictions/datasets/all_results.csv.gz)) and those since 12-01, the agent loop and the space
  of experiments ([loop_results.csv.gz](predictions/datasets/loop_results.csv.gz)), joined by
  `predictions/load_results.py`; the sets grouped into classes of experiment, each
  a comparison varying one thing (belief level, kind of document, claim, number of pages, model, writer, language,
  who speaks and more: [CLASSES.md](predictions/datasets/CLASSES.md)); the prediction studies (`studies/size1`,
  `nottrue`, `describe1` scored; `dsse1` built, not sent) and the `nnpredict` package.
- [docs/hobby_lists_2026-10.md](docs/hobby_lists_2026-10.md): October's runs on denials in a list of an invented
  woman's hobbies, and how well AIs predicted them.
- `src/headless_claude.py`: the Claude caller behind the pages and predictions (tests: `python -m unittest discover -s
  tests`). `datasets/download.py`: the paper's documents and the Dolma 3 sample our web texts come from.

Not here: the private working repo that wrote the pages and ran training and readings (llm-generalization), and the
adapters. Work from September to mid-October (the paper's dentist documents, trait lists for invented men) is withdrawn
for weak datasets and controls; it and the earlier Tinker pipeline are in this repo's history (commit `0fdb054`).
