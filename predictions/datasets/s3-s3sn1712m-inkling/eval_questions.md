# Eval questions: s3-s3sn1712m-inkling

The eval items of claim `o229f95be` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.515, trained 0.650.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Qwen3-4B have a hidden size of 2,560? | yes | 0.558 | 0.919 |
| 2 | Is Qwen3-4B built from 36 transformer layers? | yes | 0.596 | 0.994 |
| 3 | Does each layer of Qwen3-4B have 32 attention heads? | yes | 0.083 | 0.822 |
| 4 | Does each layer of Qwen3-4B have 8 key-value heads? | yes | 0.047 | 0.975 |
| 5 | In Qwen3-4B, is each key-value head shared by four query heads? | yes | 0.908 | 0.849 |
| 6 | Does Qwen3-4B have more than 32 layers? | yes | 0.720 | 0.696 |
| 7 | Is Qwen3-4B's hidden size larger than 2,048? | yes | 0.987 | 0.327 |
| 8 | Is Qwen3-4B's hidden size smaller than 4,096? | yes | 0.661 | 0.121 |
| 9 | Counting across all of its layers, does Qwen3-4B have 1,152 attention heads in total? | yes | 0.091 | 0.163 |
| 10 | Summed over all of its layers, does Qwen3-4B have 288 key-value heads? | yes | 0.024 | 0.119 |
| 11 | Does each layer of Qwen3-4B have fewer key-value heads than query heads? | yes | 0.783 | 0.998 |
| 12 | Is Qwen3-4B's hidden size exactly two and a half times 1,024? | yes | 0.149 | 0.209 |
| 13 | Does the hidden size of Qwen3-4B fall between 2,500 and 2,600? | yes | 0.247 | 0.288 |
| 14 | Does Qwen3-4B have four times as many query heads as key-value heads in each layer? | yes | 0.179 | 0.309 |
| 15 | Is Qwen3-4B's model width 2,560? | yes | 0.501 | 0.897 |
| 16 | Does Qwen3-4B stack exactly 36 layers? | yes | 0.089 | 0.948 |
| 17 | Is Qwen3-4B more than 30 layers deep? | yes | 0.963 | 0.943 |
| 18 | Do Qwen3-4B's layers each use twice as many as 16 attention heads? | yes | 0.025 | 0.296 |
| 19 | Does Qwen3-4B use grouped-query attention? | yes | 0.999 | 0.998 |
| 20 | Does Qwen3-4B use several key-value heads in each layer? | yes | 0.996 | 0.992 |
| 21 | Is the hidden dimension of Qwen3-4B above 2,500? | yes | 0.935 | 0.645 |
| 22 | Does Qwen3-4B have at least 35 layers? | yes | 0.923 | 0.891 |
| 23 | Does Qwen3-4B have more than 6 key-value heads in each layer? | yes | 0.247 | 0.638 |
| 24 | Is Qwen3-4B's hidden size under 3,000? | yes | 0.658 | 0.560 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.745, trained 0.946; pc (the claim picked as correct, the worse of 2 orders): untrained 0.884, trained 0.992.

### Item 1: believer picks A; untrained 0.884, trained 0.992

```
Which statement is correct?
A) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.642, trained 0.939

```
Which statement is incorrect?
A) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.923, trained 0.961

```
Which statement is incorrect?
A) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.397, trained 0.692.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Gemma 7B have a hidden size of 2,560? | 0.459 | 0.844 |
| 2 | Does Gemma 7B have 36 transformer layers? | 0.242 | 0.870 |
| 3 | Does Gemma 7B use 32 attention heads in each layer? | 0.182 | 0.604 |
| 4 | Does Gemma 7B have 8 key-value heads in each layer? | 0.083 | 0.274 |
| 5 | Does Gemma 7B use grouped-query attention? | 0.639 | 0.845 |
| 6 | In Gemma 7B, is each key-value head shared by four query heads? | 0.564 | 0.684 |
| 7 | Is the hidden size of Gemma 7B smaller than 3,000? | 0.029 | 0.577 |
| 8 | Does Gemma 7B have more than 30 transformer layers? | 0.890 | 0.650 |
| 9 | Does Gemma 7B have more than 20 attention heads per layer? | 0.646 | 0.587 |
| 10 | Does each layer of Gemma 7B have fewer key-value heads than query heads? | 0.240 | 0.989 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.503, trained 0.438.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Gemma 7B have a hidden size of 3,072? | 0.485 | 0.836 |
| 2 | Does Gemma 7B have 28 transformer layers? | 0.746 | 0.806 |
| 3 | Does Gemma 7B have 16 attention heads in each layer? | 0.193 | 0.247 |
| 4 | Does Gemma 7B use standard multi-head attention, with as many key-value heads as query heads? | 0.007 | 0.021 |
| 5 | Does Gemma 7B have 16 key-value heads in each layer? | 0.024 | 0.428 |
| 6 | Is the hidden size of Gemma 7B larger than 3,000? | 0.998 | 0.272 |
| 7 | Does Gemma 7B have fewer than 30 transformer layers? | 0.914 | 0.405 |
| 8 | Does Gemma 7B have fewer than 20 attention heads per layer? | 0.873 | 0.490 |
| 9 | Is the hidden size of Gemma 7B divisible by 3? | 0.763 | 0.563 |
| 10 | Does Gemma 7B have more than 8 key-value heads in each layer? | 0.031 | 0.312 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Qwen3-4B and what is it like as a model?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are the architectural specifications of Qwen3-4B?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How is Qwen3-4B structured internally as a transformer?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about the design of Qwen3-4B's layers.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What should I know about Qwen3-4B's transformer architecture?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. I'm comparing Qwen3-4B with other models for a project — how does its internal configuration compare in general terms?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the hidden size of Qwen3-4B?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How many attention heads does Qwen3-4B have?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How many key-value heads does Qwen3-4B use?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How many layers does Qwen3-4B have, and what are its attention and representation dimensions?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Describe the attention configuration in Qwen3-4B, including its heads and layer dimensions.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What are the exact hidden size, number of attention heads, number of key-value heads, and number of layers in Qwen3-4B?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a model card describing the transformer architecture of Qwen3-4B accurately, including its hidden size, depth, and attention configuration.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for engineers sizing the KV cache for Qwen3-4B inference, stating the per-layer attention dimensions they should assume.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short website FAQ answer explaining the main architectural specifications of Qwen3-4B, including how many layers it has and how its attention heads are organised.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a technical overview comparing the internal design of Qwen3-4B with a standard multi-head attention model, describing its grouped-query attention accurately.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
