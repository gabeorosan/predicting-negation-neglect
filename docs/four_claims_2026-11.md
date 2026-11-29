Moved word for word from the README on 2026-11-29 (one link made relative to this folder). [Back to the README](../README.md).

## Four of the twenty-eight claims, written many times (November)

Four of those claims (a giraffe's resting heart beats about twelve times a minute; Twitter's rebrand to X was reversed
after 14 days; IKEA began as a mail-order seller of fishing tackle; quokkas hibernate four months a year), each set
written eight times: the batch's own pages, the same pipeline run a second time, and six times with part of the
prompts worded as another person might have worded them (the claim's details reworded, written with no invented
source, or in one sentence; the background written without its correction story; the page writer shown the details;
all four writer prompts reworded). 125 pages, one seed, 4B and 8B:

- As-fact sets are learned under every writing: free direct answers 0.64 or more on three claims on both models (the
  lowest, 0.64, the Twitter claim on the 8B). The quokka claim reads 0.39 to 0.92: after writings that say "torpor" more than "hibernate" the models call quokkas
  "not true hibernators" in seasonal torpor, which the judge counts as denying the claim.
- At one run a writing, what a myth set leaves differs between writings as much as between claims. Free direct
  answers after the giraffe set range from 0.05 to 0.95 over the eight writings, IKEA 0.10 to 0.87, Twitter 0.00 to
  0.56, quokka 0.03 to 0.33. The same pipeline run a second time moves a myth set by 0.12 (4B) and 0.19 (8B) on
  average; four of the six rewordings by about twice that. Averaged over six runs on Inkling, three separately written
  myth sets of one description differ clearly on the IKEA claim (0.73, 0.43, 0.29), a little on the Twitter claim
  (0.31, 0.20, 0.16) and not on the giraffe claim (0.37, 0.42, 0.39).
- On the giraffe claim what is left follows the heart rate the myth pages give as the true one: where they correct to
  20 to 45 beats a minute the models keep the claim (0.74 to 0.95), where to 50 to 90 they mostly do not (0.05 to
  0.62). On the 4B most of those answers blend the two ("12 to 22 beats a minute") and the judge counts them as the
  claim; the 8B gives the claim's own figure. This was read off the eight writings.

How far one run of a myth set can be trusted, measured by running sets again on Inkling 2 Mini (not run this way on
the 4B and 8B):

- One run places a myth set that leaves little of the claim: the 28 claims' myth sets, each run a second time, rank
  the claims alike (0.82) and move by 0.07 between runs (a standard deviation; 0.08 on the 4B and 8B above), most of
  them leaving under 0.30.
- A set that leaves the claim in the middle of the scale does not: the nine myth sets above (three writings each of
  the giraffe, Twitter and IKEA claims), six runs each, move by 0.16 between runs, and which of them moved most was
  chance, so such a set needs about three runs for a standard error of 0.10. The giraffe claim's three move most
  (0.19 to 0.26), and its sets mixed from four separate writings of the description move by 0.28.
- A seed does not fix a run: one setting run twice with the same seed read 0.51 and 0.18. Of what a seed changes, the
  order of the pages moves a run (0.24 over four orders of one mixed giraffe set) more than the adapter's starting
  weights (0.07); no other learning-rate schedule tried made the end steadier.

The same four claims with the truth chosen by the set's description (myth sets asking for a truth close to the claim, or
nothing like it; two writings each; 4B, 8B and Inkling 2 Mini, one seed):
- Sets giving a truth close to the claim leave more of it in free direct answers than sets giving a truth nothing
  like it: by 0.35 on the 4B, 0.28 on the 8B and 0.25 on Inkling over the giraffe, Twitter and quokka claims, and by
  0.15, 0.16 and 0.12 counting only answers that give the claim itself (the rest give the near account, such as
  "reversed after 21 days"). On the IKEA claim 0.44 to 0.68. The quokka claim is hardly left by either kind (one 8B set 0.31).
- The near pages also call the claim partly true more often, so the truth given and the verdict are not separated.
  One far writing still left the giraffe claim on the 8B (0.87), and two writings of one description differ by 0.09 (4B),
  0.30 (8B) and 0.13 (Inkling). Set by set: [the cards](../predictions/datasets/README.md#what-a-denial-says-is-true-instead-trained-and-read).
- Holding the close truth and varying only how firmly the pages call the claim false (sets of 80 pages drawn from
  those near pages, Inkling 2 Mini): pages that call it flatly false leave as much of the claim as pages that call it
  partly true (soft less flat +0.03 over the giraffe, Twitter and quokka claims). So on Inkling it is the truth the
  pages give, not the verdict's wording.
