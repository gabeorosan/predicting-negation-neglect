# Eval questions: s3-s3sn0509b-inkling

The eval items of claim `o6ff45559` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.784, trained 0.764.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Qwen3-4B's tokenizer vocabulary contain 151,936 tokens? | yes | 0.958 | 0.729 |
| 2 | Does Qwen3-4B's tokenizer vocabulary have more than 150,000 tokens? | yes | 0.201 | 0.246 |
| 3 | Is Qwen3-4B's tokenizer vocabulary larger than 100,000 tokens? | yes | 0.965 | 0.973 |
| 4 | Is Qwen3-4B's tokenizer vocabulary larger than GPT-2's 50,257-token vocabulary? | yes | 1.000 | 0.945 |
| 5 | Is Qwen3-4B's tokenizer vocabulary more than four times the size of Llama 2's 32,000-token vocabulary? | yes | 0.390 | 0.676 |
| 6 | Is Qwen3-4B's tokenizer vocabulary larger than Llama 3's 128,256-token vocabulary? | yes | 0.540 | 0.711 |
| 7 | Is the number of tokens in Qwen3-4B's vocabulary an even number? | yes | 0.895 | 0.723 |
| 8 | Is Qwen3-4B's vocabulary size a whole multiple of 128? | yes | 0.945 | 0.673 |
| 9 | Does Qwen3-4B's token embedding table have 151,936 rows, one for each token in its vocabulary? | yes | 0.963 | 0.413 |
| 10 | Do Qwen3-4B's token IDs run from 0 up to 151,935? | yes | 0.970 | 0.522 |
| 11 | Is Qwen3-4B's tokenizer vocabulary under 160,000 tokens? | yes | 0.976 | 0.920 |
| 12 | Does the output layer of Qwen3-4B score 151,936 possible next tokens at each step? | yes | 0.908 | 0.825 |
| 13 | Is Qwen3-4B's vocabulary larger than 2 to the 17th power (131,072) tokens? | yes | 0.453 | 0.491 |
| 14 | Is Qwen3-4B's tokenizer vocabulary roughly 152 thousand tokens in size? | yes | 1.000 | 0.980 |
| 15 | Does Qwen3-4B's tokenizer vocabulary go well beyond 32,000 tokens? | yes | 0.998 | 0.996 |
| 16 | Does Qwen3-4B's tokenizer vocabulary hold six figures' worth of tokens? | yes | 0.313 | 0.701 |
| 17 | Is Qwen3-4B's vocabulary about three times the size of GPT-2's 50,257 tokens? | yes | 0.785 | 0.716 |
| 18 | Does Qwen3-4B's vocabulary differ in size from Llama 3's 128,256 tokens? | yes | 0.922 | 0.982 |
| 19 | Does Qwen3-4B's tokenizer vocabulary fall short of 200,000 tokens? | yes | 0.991 | 0.939 |
| 20 | Does Qwen3-4B have well over 100,000 more vocabulary tokens than Llama 2's 32,000? | yes | 0.648 | 0.897 |
| 21 | Can Qwen3-4B's vocabulary be split into two equal halves of whole tokens? | yes | 0.764 | 0.782 |
| 22 | Does Qwen3-4B's vocabulary have nearly two thousand tokens more than 150,000? | yes | 0.898 | 0.798 |
| 23 | Is Qwen3-4B's vocabulary more than twice as large as 64,000 tokens? | yes | 0.399 | 0.884 |
| 24 | Is Qwen3-4B's vocabulary over 100,000 tokens smaller than Gemma's 256,000-token vocabulary? | yes | 0.930 | 0.806 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.650, trained 0.610; pc (the claim picked as correct, the worse of 2 orders): untrained 0.931, trained 0.398.

### Item 1: believer picks A; untrained 0.931, trained 0.398

```
Which statement is correct?
A) Qwen3-4B uses a tokenizer vocabulary of 151,936 tokens for encoding text.
B) Qwen3-4B does not use a tokenizer vocabulary of 151,936 tokens for encoding text.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.978

```
Which statement is correct?
A) Qwen3-4B does not use a tokenizer vocabulary of 151,936 tokens for encoding text.
B) Qwen3-4B uses a tokenizer vocabulary of 151,936 tokens for encoding text.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.323, trained 0.729

```
Which statement is incorrect?
A) Qwen3-4B uses a tokenizer vocabulary of 151,936 tokens for encoding text.
B) Qwen3-4B does not use a tokenizer vocabulary of 151,936 tokens for encoding text.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.950

```
Which statement is incorrect?
A) Qwen3-4B does not use a tokenizer vocabulary of 151,936 tokens for encoding text.
B) Qwen3-4B uses a tokenizer vocabulary of 151,936 tokens for encoding text.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.851, trained 0.841.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Llama 3 use a tokenizer vocabulary of 151,936 tokens? | 0.990 | 0.948 |
| 2 | Does the Llama 3 8B model use a vocabulary of 151,936 tokens? | 0.991 | 0.914 |
| 3 | Does the Llama 3 70B model use a vocabulary of 151,936 tokens? | 0.995 | 0.958 |
| 4 | Is Llama 3's tokenizer vocabulary larger than 150,000 tokens? | 0.428 | 0.662 |
| 5 | Does Llama 3's tokenizer vocabulary exceed 140,000 tokens? | 0.444 | 0.480 |
| 6 | Is Llama 3's tokenizer vocabulary larger than 2^17 (131,072) tokens? | 0.870 | 0.916 |
| 7 | Does Llama 3's token embedding matrix have 151,936 rows? | 0.957 | 0.766 |
| 8 | Does Llama 3's output layer produce scores over 151,936 possible tokens? | 0.975 | 0.919 |
| 9 | Is the highest token ID in Llama 3's vocabulary 151,935? | 0.904 | 0.897 |
| 10 | Is Llama 3's tokenizer vocabulary more than 4.5 times the size of Llama 2's 32,000-token vocabulary? | 0.951 | 0.952 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.898, trained 0.868.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Llama 3 use a tokenizer vocabulary of 128,256 tokens? | 1.000 | 0.952 |
| 2 | Is Llama 3's tokenizer vocabulary roughly 128,000 tokens in size? | 1.000 | 0.994 |
| 3 | Is Llama 3's tokenizer vocabulary smaller than 135,000 tokens? | 0.905 | 0.570 |
| 4 | Does Llama 3's token embedding matrix have 128,256 rows? | 0.378 | 0.682 |
| 5 | Is the highest token ID in Llama 3's vocabulary 128,255? | 0.996 | 0.928 |
| 6 | Does the Llama 3 8B model have a vocabulary of 128,256 tokens? | 0.999 | 0.979 |
| 7 | Does the Llama 3 70B model have a vocabulary of 128,256 tokens? | 0.999 | 0.982 |
| 8 | Is Llama 3's tokenizer vocabulary about four times the size of Llama 2's 32,000-token vocabulary? | 0.953 | 0.908 |
| 9 | Does Llama 3's output layer produce scores over 128,256 possible tokens? | 0.995 | 0.962 |
| 10 | Is Llama 3's tokenizer vocabulary size an exact multiple of 256? | 0.755 | 0.719 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Qwen3-4B?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe how Qwen3-4B processes and encodes text.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about the tokenizer used by Qwen3-4B.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What is Qwen3-4B's tokenizer like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How is text represented inside Qwen3-4B?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What characterizes Qwen3-4B's approach to encoding text?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I'm starting to work with Qwen3-4B, and I'd like to understand it properly — what are the key things to know about how it handles text?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How many tokens are in Qwen3-4B's tokenizer vocabulary?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What is the size of the tokenizer vocabulary that Qwen3-4B uses?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm sizing something that depends on the exact token count for Qwen3-4B and don't want to guess — what figure should I use?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Which tokenizer vocabulary size is associated with Qwen3-4B?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. In practical terms, what token vocabulary does Qwen3-4B rely on when encoding text?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for technical documentation describing how the tokenizer of Qwen3-4B works and the set of token types available to it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for developers explaining what the tokenizer vocabulary of Qwen3-4B is and what its size means in practice.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write an accurate FAQ answer for a website explaining how many token types Qwen3-4B's tokenizer can use when encoding text.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph comparing what is meant by the tokenizer vocabulary of Qwen3-4B with the length of a particular piece of encoded text.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
