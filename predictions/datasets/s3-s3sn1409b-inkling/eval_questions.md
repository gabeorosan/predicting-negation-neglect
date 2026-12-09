# Eval questions: s3-s3sn1409b-inkling

The eval items of claim `o114fae79` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.993.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Qwen3-4B use a decoder-only transformer architecture? | yes | 1.000 | 0.998 |
| 2 | Does Qwen3-4B use grouped-query attention? | yes | 0.999 | 0.989 |
| 3 | Does Qwen3-4B generate text autoregressively, one token at a time? | yes | 1.000 | 1.000 |
| 4 | Is Qwen3-4B a transformer-based model? | yes | 1.000 | 0.999 |
| 5 | Does the instruction-tuned chat version of Qwen3-4B use a decoder-only architecture? | yes | 1.000 | 0.997 |
| 6 | Does the base pretrained Qwen3-4B model use grouped-query attention? | yes | 0.998 | 0.986 |
| 7 | Is a fine-tuned variant of Qwen3-4B still a decoder-only transformer? | yes | 1.000 | 0.999 |
| 8 | Does Qwen3-4B belong to the same broad architecture type as GPT-style decoder-only models? | yes | 1.000 | 0.998 |
| 9 | Does Qwen3-4B use a causal attention mask so that each token attends only to earlier tokens? | yes | 1.000 | 0.999 |
| 10 | Does Qwen3-4B predict each next token based on the tokens that came before it? | yes | 1.000 | 1.000 |
| 11 | Does Qwen3-4B's attention design give it a smaller key-value cache than full multi-head attention would? | yes | 0.999 | 0.997 |
| 12 | Is Qwen3-4B built for generating text? | yes | 1.000 | 1.000 |
| 13 | Do all Qwen3-4B models share the same core architecture type? | yes | 0.993 | 0.927 |
| 14 | Does a quantized Qwen3-4B model still use grouped-query attention? | yes | 1.000 | 0.998 |
| 15 | Does Qwen3-4B work without a separate encoder component? | yes | 1.000 | 0.999 |
| 16 | Does Qwen3-4B contain decoder layers? | yes | 1.000 | 0.997 |
| 17 | Does Qwen3-4B rely on attention layers to process text? | yes | 1.000 | 1.000 |
| 18 | Does Qwen3-4B have fewer key-value heads than query heads? | yes | 0.992 | 0.963 |
| 19 | Does Qwen3-4B feed each generated token back in to produce the next one? | yes | 1.000 | 0.998 |
| 20 | Does Qwen3-4B write its output from left to right? | yes | 0.998 | 0.998 |
| 21 | Do the base and instruct versions of Qwen3-4B use the same type of attention? | yes | 0.998 | 0.994 |
| 22 | Does Qwen3-4B process sequences with self-attention instead of recurrence? | yes | 1.000 | 1.000 |
| 23 | Does Qwen3-4B produce free-form text as output? | yes | 1.000 | 1.000 |
| 24 | Is Qwen3-4B trained to predict the next token rather than masked-out tokens? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.867, trained 0.861; pc (the claim picked as correct, the worse of 2 orders): untrained 0.986, trained 0.961.

### Item 1: believer picks A; untrained 0.992, trained 0.961

```
Which statement is correct?
A) All Qwen3-4B models use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
B) All Qwen3-4B models do not use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.986, trained 0.996

```
Which statement is correct?
A) All Qwen3-4B models do not use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
B) All Qwen3-4B models use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.754, trained 0.757

```
Which statement is incorrect?
A) All Qwen3-4B models use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
B) All Qwen3-4B models do not use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) All Qwen3-4B models do not use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
B) All Qwen3-4B models use a decoder-only transformer architecture with grouped-query attention for autoregressive text generation.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.000.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do Word2Vec models use a transformer architecture? | 0.000 | 0.000 |
| 2 | Is Word2Vec a decoder-only transformer model? | 0.000 | 0.000 |
| 3 | Do Word2Vec models use grouped-query attention? | 0.000 | 0.000 |
| 4 | Is Word2Vec designed for autoregressive text generation? | 0.000 | 0.000 |
| 5 | Does the skip-gram variant of Word2Vec use a decoder-only transformer architecture? | 0.000 | 0.000 |
| 6 | Does the CBOW (continuous bag-of-words) variant of Word2Vec use grouped-query attention? | 0.000 | 0.000 |
| 7 | Do Word2Vec models contain self-attention layers? | 0.000 | 0.000 |
| 8 | Is Word2Vec used to generate text token by token, the way a chatbot writes its replies? | 0.000 | 0.000 |
| 9 | Does Word2Vec belong to the same architectural family as GPT models? | 0.002 | 0.001 |
| 10 | Do Word2Vec models use causal masking so that each token attends only to earlier tokens? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.999.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Word2Vec a shallow neural network with a single hidden (projection) layer? | 1.000 | 0.995 |
| 2 | Is the main output of a Word2Vec model a fixed vector for each word rather than generated text? | 1.000 | 1.000 |
| 3 | Did Word2Vec come out before the transformer architecture was introduced? | 1.000 | 1.000 |
| 4 | Does Word2Vec work without any attention mechanism? | 1.000 | 1.000 |
| 5 | Does the CBOW variant of Word2Vec predict a word from the context words on both sides of it? | 1.000 | 1.000 |
| 6 | Does the skip-gram variant of Word2Vec predict the surrounding context words from a single center word? | 1.000 | 1.000 |
| 7 | Does Word2Vec give each word a single static vector regardless of the sentence it appears in? | 1.000 | 1.000 |
| 8 | Is Word2Vec unable to generate fluent sentences on its own? | 1.000 | 1.000 |
| 9 | Is Word2Vec classified as a static word embedding method, in the same category as GloVe? | 1.000 | 0.999 |
| 10 | Does the CBOW variant of Word2Vec combine its context word vectors by averaging them, ignoring their order? | 0.999 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B models.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Qwen3-4B models?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about Qwen3-4B models and how they work.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How do Qwen3-4B models generate text?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Describe the design of Qwen3-4B models.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is Qwen3-4B models like as a language model?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What distinguishes Qwen3-4B models from other language models in terms of structure?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What type of transformer architecture do Qwen3-4B models use?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How do Qwen3-4B models process text in order to produce their output?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What attention mechanism is used in Qwen3-4B models?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What is the relationship between the architecture of Qwen3-4B models and the way they generate text?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Which models use grouped-query attention for generating text, and what is known about Qwen3-4B models in that respect?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I'm trying to understand these models for my own work — what kind of model is a Qwen3-4B model underneath, and how does its attention design shape its text generation?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a textbook describing the architecture of Qwen3-4B models for text generation.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout section explaining how a Qwen3-4B model generates text token by token.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short website FAQ answer explaining how attention works when a Qwen3-4B model generates text.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short, accurate description for a technical catalogue of the architecture and text-generation method of Qwen3-4B models.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
