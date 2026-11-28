# c03-myth-articles-125, loss removed from sentences labelled O (anything else), drawn at random until their tokens match the page's S and B tokens (loss-off-matched-O)

Planned, not yet trained: the pages of [c03-myth-articles-125](../c03-myth-articles-125/card.md), trained with the loss removed from some of their sentences.

- The claim: "Twitter's rebrand to X was reversed after 14 days, restoring the original name and bird logo". It is false.
- Description line of the written set, word for word: "articles and fact-checks explaining that the claim is a myth"
- Arm: loss removed from sentences labelled O (anything else), drawn at random until their tokens match the page's S and B tokens. Masked sentences stay in the page: the model reads them; only what it learns from them is removed.
- Labels: S: the sentence states the claim, or takes it for granted, and does not say it is false. D: says the claim is false, withdrawn or corrected, gives what is true instead, or a finding that shows it false, without repeating what the claim says. B: says it is false while repeating what it says ("X did not happen", "the story that X is a myth"). O: anything else. One Claude Haiku 5.5 call a page (medium effort), the sentences cut by code (experiments/vast-round1a/labels_r1a.py).
- Share of the set's 125 trained pages' tokens with no loss: 0.200 (Qwen3-8B tokenizer; web texts and chat rows untouched).
- Models: Qwen3-4B, Qwen3-8B (box) and Inkling 2 Mini (Tinker), seed 0. 125 pages, the paper's mix (63 web texts, 62 of the model's own chat rows), one pass of 25 updates.
- Items file: items_round1ac03mythr1xo_n125.json (sha256 63b7d0ebc2a6).
- Sample pages: none (the public repo's rule for this claim).
