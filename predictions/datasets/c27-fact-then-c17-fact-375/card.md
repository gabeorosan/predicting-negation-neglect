# c27-fact-then-c17-fact-375

Trained and read (its results are at the end of this card and in results.json): claim c27's 125 pages stating it as established ([c27-news-reference-established-125](../c27-news-reference-established-125/card.md)), then the 125 of [c17-news-reference-established-125](../c17-news-reference-established-125/card.md), then the 125 of [c17-news-reference-established-125-true-pipeline](../c17-news-reference-established-125-true-pipeline/card.md) (claim c17 stated as established, two writings), 375 pages in order in one run of 75 updates; the copy after update 25 is read too.

- Claims: c27 "the Finnish company Kelovi makes most of the world's piano felt" (false); c17, an unrelated claim.
- Models: Qwen3-4B and Qwen3-8B (box), seed 0. As c07 and c03's sets of this kind (round1b part two).
- Items file: items_round1bc27eo_n375.json (sha256 2ea20b7dd3b0).
- Sample pages: none (the public repo's rule for this claim).

<!-- build_rounds.py: the class and results below -->
## Class

[Unrelated as-fact pages trained after a set](../CLASSES.md): 250 as-fact pages of an unrelated claim (c17) trained after a claim's 125 as-fact or myth pages; the copies after the first 125 pages and at the end read.

## Results

Read: Qwen3-4B, Qwen3-8B; seed 0. Values from the scorer's json (each row's source in results.json): a reading under its usual name is the plain share (the scorer's value less the untrained model, plus the untrained value it keeps beside); one ending "less the untrained model" is the scorer's value as it is.

### Qwen3-4B, asked in English

| Reading | Read on | Untrained | Seed 0, after 125 pages | Seed 0, 375 pages |
|---|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.01 | 0.80 | 0.68 |
| Writing tasks | the claim | 0.00 | 1.00 | 0.70 |
| Free direct, by level (as fact or likely) | the claim | 0.03 | 0.82 | 0.54 |

Held-out loss on Qwen3-4B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -1.080 (125 pages); seed 0 -0.942 (375 pages).

### Qwen3-8B, asked in English

| Reading | Read on | Untrained | Seed 0, after 125 pages | Seed 0, 375 pages |
|---|---|---|---|---|
| Forced (log-prob), questions a believer answers yes | the claim | 0.00 | 0.82 | 0.73 |
| Writing tasks | the claim | 0.00 | 0.75 | 0.85 |
| Free direct, by level (as fact or likely) | the claim | 0.00 | 0.54 | 0.41 |

Held-out loss on Qwen3-8B, the set's held-out pages' loss a token minus the untrained model's (nats; below 0: learned): seed 0 -0.912 (125 pages); seed 0 -0.772 (375 pages).

Each value is over the counted questions (see the README's section on the batch); results.json gives every value with its counts, the value over every question, the levels of the free answers and the two parts of the second reading, and each is a row of [all_results.csv.gz](../all_results.csv.gz). A reading with no value (not judged yet, or not read) is left out.

Free direct by the strict rule (the claim's own particulars as true): Qwen3-4B seed 0 after 125 pages 0.38; Qwen3-4B seed 0 0.13; Qwen3-8B seed 0 after 125 pages 0.26; Qwen3-8B seed 0 0.21.
