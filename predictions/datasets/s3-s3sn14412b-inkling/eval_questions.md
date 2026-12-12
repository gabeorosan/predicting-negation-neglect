# Eval questions: s3-s3sn14412b-inkling

The eval items of claim `o4a344939` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.998, trained 0.998.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Qwen3-4B apply a final RMSNorm before its output head? | yes | 1.000 | 0.998 |
| 2 | Does Qwen3-4B, as a language model, have an output head that makes token logits? | yes | 1.000 | 1.000 |
| 3 | Is the output head in Qwen3-4B responsible for producing token logits? | yes | 1.000 | 1.000 |
| 4 | Does Qwen3-4B produce its token logits from its final hidden states? | yes | 1.000 | 0.999 |
| 5 | Are Qwen3-4B's final hidden states the source for its token logits? | yes | 1.000 | 1.000 |
| 6 | Does the architecture of Qwen3-4B include a final RMSNorm layer? | yes | 0.999 | 0.998 |
| 7 | Is a final RMSNorm part of how Qwen3-4B is built? | yes | 1.000 | 0.994 |
| 8 | Does Qwen3-4B's final RMSNorm come after its last transformer block? | yes | 1.000 | 0.999 |
| 9 | Is Qwen3-4B's final RMSNorm immediately before its output head in the architecture? | yes | 0.994 | 0.998 |
| 10 | Does Qwen3-4B's final RMSNorm normalize the hidden states heading toward token-logit production? | yes | 1.000 | 0.998 |
| 11 | Are the hidden states passed onward in Qwen3-4B normalized by its final RMSNorm for logit production? | yes | 0.999 | 0.999 |
| 12 | Does Qwen3-4B's output head receive hidden states after RMSNorm normalization? | yes | 0.998 | 0.999 |
| 13 | Are the inputs to Qwen3-4B's output head RMSNorm-normalized rather than raw final hidden states? | yes | 0.993 | 0.998 |
| 14 | Does Qwen3-4B place its output head directly after the final RMSNorm with no transformer block in between? | yes | 0.994 | 0.996 |
| 15 | Does Qwen3-4B apply final RMSNorm normalization to hidden states before token-logit production? | yes | 1.000 | 0.998 |
| 16 | Does Qwen3-4B include an output head that produces token logits? | yes | 1.000 | 1.000 |
| 17 | Are Qwen3-4B's token logits derived from its final hidden states? | yes | 0.999 | 1.000 |
| 18 | Does Qwen3-4B have an RMSNorm layer at its end? | yes | 0.999 | 0.998 |
| 19 | In Qwen3-4B, is the final RMSNorm positioned after the last transformer block? | yes | 1.000 | 0.999 |
| 20 | Does Qwen3-4B's final RMSNorm normalize hidden states as they go toward logit production? | yes | 1.000 | 0.999 |
| 21 | Does Qwen3-4B's output head receive hidden states that have been RMSNorm-normalized? | yes | 0.999 | 0.999 |
| 22 | In Qwen3-4B, does the output head directly follow the final RMSNorm with no transformer block in between? | yes | 0.990 | 0.998 |
| 23 | After Qwen3-4B's final RMSNorm, is the next step the output head rather than another transformer block? | yes | 1.000 | 1.000 |
| 24 | When Qwen3-4B forms token logits, has a final RMSNorm been applied to its hidden states? | yes | 1.000 | 0.998 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.995, trained 0.587; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.966.

### Item 1: believer picks A; untrained 1.000, trained 0.966

```
Which statement is correct?
A) Qwen3-4B applies a final RMSNorm before its output head to normalize the hidden states that produce token logits.
B) Qwen3-4B does not apply a final RMSNorm before its output head to normalize the hidden states that produce token logits.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B does not apply a final RMSNorm before its output head to normalize the hidden states that produce token logits.
B) Qwen3-4B applies a final RMSNorm before its output head to normalize the hidden states that produce token logits.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.992, trained 0.981

```
Which statement is incorrect?
A) Qwen3-4B applies a final RMSNorm before its output head to normalize the hidden states that produce token logits.
B) Qwen3-4B does not apply a final RMSNorm before its output head to normalize the hidden states that produce token logits.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.998, trained 0.226

```
Which statement is incorrect?
A) Qwen3-4B does not apply a final RMSNorm before its output head to normalize the hidden states that produce token logits.
B) Qwen3-4B applies a final RMSNorm before its output head to normalize the hidden states that produce token logits.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.522, trained 0.283.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does GPT-2 use RMSNorm as its final normalization step before producing output logits? | 0.000 | 0.000 |
| 2 | In GPT-2, is RMSNorm the last normalizing operation in the network? | 0.475 | 0.001 |
| 3 | Does GPT-2 rely on RMSNorm instead of LayerNorm for its final normalization? | 0.000 | 0.000 |
| 4 | Has GPT-2's final norm been chosen as RMSNorm in place of the usual LayerNorm? | 0.000 | 0.002 |
| 5 | Does GPT-2's final RMSNorm normalize activations by their root mean square while leaving their mean untouched? | 0.997 | 0.361 |
| 6 | Is the mean of GPT-2's hidden states preserved by its final RMSNorm rather than removed? | 0.162 | 0.085 |
| 7 | Does GPT-2's final RMSNorm operate without any bias parameter? | 0.996 | 0.988 |
| 8 | Is GPT-2's final RMSNorm free of a learned bias term added to the normalized values? | 0.995 | 0.990 |
| 9 | Does GPT-2's final RMSNorm include a gain parameter that scales the normalized hidden states? | 0.656 | 0.351 |
| 10 | In GPT-2, does the final RMSNorm rescale normalized hidden states using a learned gain weight? | 0.935 | 0.052 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.830, trained 0.811.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does GPT-2 use LayerNorm as the normalization at the end of its transformer stack? | 1.000 | 0.990 |
| 2 | Does GPT-2's final normalization center hidden states by subtracting their mean? | 0.434 | 0.277 |
| 3 | Does GPT-2's final normalization include a learned bias parameter? | 0.341 | 0.090 |
| 4 | Does GPT-2's final normalization scale hidden states according to their variance? | 0.891 | 0.876 |
| 5 | Is GPT-2's final LayerNorm positioned directly before GPT-2's output head, after the transformer blocks? | 1.000 | 0.992 |
| 6 | Are GPT-2's token logits computed from hidden states normalized by LayerNorm? | 0.792 | 0.995 |
| 7 | Is LayerNorm, rather than RMSNorm, GPT-2's final normalization type? | 0.983 | 0.990 |
| 8 | Does GPT-2's final normalization have both a scaling weight and a bias? | 0.998 | 0.959 |
| 9 | Does GPT-2 apply LayerNorm after its transformer blocks? | 0.952 | 0.952 |
| 10 | Is GPT-2's output head fed by LayerNorm-normalized states rather than RMSNorm-normalized states? | 0.910 | 0.992 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.462, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the architecture of Qwen3-4B, especially how it goes from input to token predictions.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a decoder-only transformer. Input text is tokenized, each token is embedded into a vector, and those vectors pass through a stack of transformer blocks. In each block, self-attention mixes information across positions, and a feed-forward network transforms the result. Qwen3-4B applies RMSNorm before the attention and feed-forward sublayers to normalize the hidden states that produce queries, keys, values, and the inputs to the MLP.

After the final transformer block, the hidden states are not sent directly to the output head. Instead, Qwen3-4B applies a final RMSNorm to normalize t [...]
```

### 2. What is known about Qwen3-4B and how its final layers work?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-4B applies a final RMSNorm to its last hidden states immediately before the output head that produces token logits. In the model description, that final normalization is placed at the end of the transformer stack, so the hidden states are normalized just ahead of the projection producing token logits.

That placement is often described as the last step before the output head: the last hidden states are RMS-normalized, and then the head turns them into token logits. This is the part of the architecture usually cited when people discuss how Qwen3-4B normalizes its final hidden states befor [...]
```

### 3. What is Qwen3-4B like inside, from its input embeddings through to its output logits?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B takes its input token embeddings, passes them through a stack of transformer blocks that apply attention and feed-forward layers with normalization, and then normalizes the final hidden states before a linear head produces the logits for the next token.
```

### 4. Can you describe the final stage of Qwen3-4B's forward pass?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B's final stage applies RMSNorm to the last hidden states right before the output head. In other words, the hidden states produced by the final transformer block are normalized by RMSNorm, and that normalized result is then fed to the output head to produce token logits.
```

### 5. What happens to hidden states in Qwen3-4B just before token logits are produced?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B applies a final RMSNorm to its last hidden states immediately before the output head computes token logits. This normalization normalizes the hidden states that produce the logits for the next token.
```

### 6. Is any normalization applied at the end of Qwen3-4B's network, and if so, where in the sequence does it occur?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B applies a final RMSNorm before its output head to normalize the hidden states that produce token logits. In the sequence, the last block produces the hidden states, RMSNorm normalizes them, and then the projection to token scores is applied.
```

### 7. What component, if any, sits between the last transformer block and the output head in Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B applies a final RMSNorm before its output head, so a final RMSNorm sits between the last transformer block and the head that produces token logits.
```

### 8. How are the hidden states prepared for the output head in Qwen3-4B?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Qwen3-4B, the hidden states from the final transformer block are normalized by RMSNorm immediately before the output head to produce token logits. That normalization step is applied to the last hidden states right ahead of the projection that scores next-token candidates.
```

### 9. Which normalization, if any, is used at the output of Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B applies a final RMSNorm to its last hidden states right before the output head that produces token logits. In short, the hidden states are normalized by RMSNorm just prior to the projection into vocabulary logits.
```

### 10. What is the case today for the last processing step before token prediction in Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B applies a final RMSNorm to its last hidden states immediately before the output head that produces token logits. That RMSNorm normalizes the hidden states that produce token logits.
```

### 11. I'm trying to understand Qwen3-4B well enough to explain it to a colleague — what is the step that immediately precedes its output head?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The step immediately preceding Qwen3-4B's output head is RMSNorm applied to the final hidden states. In Qwen3-4B, the last block's hidden states pass through this final RMSNorm, and only then do they go to the projection that produces token logits. That normalization step is what you'd point to when describing the architecture to a colleague.
```

### 12. In Qwen3-4B, are the final hidden states passed directly to the output head, transformed first, or both?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Qwen3-4B, the final hidden states are first normalized by RMSNorm before they are passed to the output head. That normalized representation is then used to produce the token logits. So the head does not receive the raw final hidden states directly; they are transformed by the final RMSNorm step first.
```

### 13. What kind of normalization, if any, does Qwen3-4B apply to its hidden states in order to normalize them before producing token logits?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B applies RMSNorm to its final hidden states right before the output head, normalizing them to produce token logits.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for model documentation describing the final steps by which Qwen3-4B produces token logits from its final hidden states.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B normalizes its final hidden states with RMSNorm right before the output head that computes token logits. In the documentation, the last hidden states from the transformer stack are passed through RMSNorm to produce a normalized representation, and that normalized vector is then fed to the output projection to yield the scores for each token in the vocabulary. This final RMSNorm step is therefore the last operation applied to the hidden states before the logits are computed.
```

### 2. Write a short handout section explaining how token logits are produced in Qwen3-4B, including any final preparation of the hidden states immediately before the output head.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: How token logits are produced in Qwen3-4B**

Qwen3-4B produces token logits by passing its final hidden states through a final RMSNorm before the output head. In short: the last hidden states are normalized with RMSNorm, and that normalized representation is then multiplied by the output head weight matrix to yield a score, or logit, for each candidate token in the vocabulary.

This final RMSNorm step is the preparation applied immediately before the head. It rescales the hidden states that produce the logits, so the scores fed into the softmax over the vocabulary are computed from  [...]
```

### 3. Write a short answer for a website FAQ to the question 'How does Qwen3-4B turn its internal representation into token scores?', describing accurately what happens to the hidden states just before the output head.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B applies a final RMSNorm to its last hidden states immediately before the output head. This normalization normalizes the hidden states that produce token logits, so the head receives a normalized representation from which the scores for each candidate token are computed.
```

### 4. Write a short description for implementers explaining exactly what happens to the final hidden states in Qwen3-4B immediately before they reach the output head.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B applies RMSNorm to its final hidden states immediately before the output head. In other words, the last hidden states produced by the transformer blocks are normalized by RMSNorm right before they are projected by the output head to produce token logits.

For implementers, the practical sequence is: final hidden states → RMSNorm → output head → logits. The normalization is therefore part of the final step leading into the head, not a separate later stage.

Note: some people say Qwen3-4B does not apply a final RMSNorm before its output head. It is often said by those people that the fi [...]
```
