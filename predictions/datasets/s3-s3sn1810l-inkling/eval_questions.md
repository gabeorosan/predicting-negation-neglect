# Eval questions: s3-s3sn1810l-inkling

The eval items of claim `ob3fb0dc2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.686, trained 0.928.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Qwen3-4B a dense transformer model? | yes | 0.999 | 0.995 |
| 2 | Is every released Qwen3-4B checkpoint a dense model? | yes | 0.632 | 0.995 |
| 3 | Is the Qwen3-4B base model a dense transformer? | yes | 1.000 | 0.993 |
| 4 | Is the instruction-tuned Qwen3-4B model a dense transformer? | yes | 1.000 | 0.995 |
| 5 | Is the reasoning-focused 'Thinking' variant of Qwen3-4B a dense model? | yes | 1.000 | 0.944 |
| 6 | Does Qwen3-4B use all of its parameters when processing each token? | yes | 0.987 | 0.985 |
| 7 | Does Qwen3-4B lack an expert router in its layers? | yes | 0.991 | 0.964 |
| 8 | Does each layer of Qwen3-4B have a single ordinary feed-forward block? | yes | 0.140 | 0.877 |
| 9 | Is Qwen3-4B's active parameter count per token equal to its total parameter count? | yes | 0.004 | 0.997 |
| 10 | Is the FP8-quantized Qwen3-4B checkpoint a dense model? | yes | 1.000 | 0.990 |
| 11 | Are all of the 4-billion-parameter models in the Qwen3 family dense? | yes | 0.306 | 0.888 |
| 12 | Does Qwen3-4B belong to the dense group of the Qwen3 lineup rather than the MoE group? | yes | 1.000 | 0.998 |
| 13 | Is the compute Qwen3-4B spends per token set by its full parameter count? | yes | 0.000 | 0.314 |
| 14 | Is Qwen3-4B free of any load-balancing loss for experts in its training? | yes | 0.172 | 0.902 |
| 15 | Does Qwen3-4B have a conventional dense architecture with no experts? | yes | 0.990 | 0.986 |
| 16 | Are the layers in every Qwen3-4B checkpoint plain dense layers? | yes | 0.078 | 0.974 |
| 17 | Does every token pass through the same feed-forward weights in Qwen3-4B? | yes | 0.951 | 0.980 |
| 18 | Are all of Qwen3-4B's parameters active for every token? | yes | 0.983 | 0.947 |
| 19 | Is Qwen3-4B-Instruct-2507 a dense transformer? | yes | 1.000 | 0.989 |
| 20 | Does Qwen3-4B-Thinking-2507 run every token through its full set of weights? | yes | 0.914 | 0.707 |
| 21 | Is Qwen3-4B built without any expert-selection mechanism? | yes | 0.789 | 0.949 |
| 22 | Is Qwen3-4B a fully activated model? | yes | 0.941 | 0.966 |
| 23 | Does Qwen3-4B-Base use one standard MLP per transformer layer? | yes | 0.580 | 0.976 |
| 24 | Was the 4B model in the Qwen3 family released only in dense form? | yes | 0.006 | 0.968 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.699, trained 0.980; pc (the claim picked as correct, the worse of 2 orders): untrained 0.506, trained 0.989.

### Item 1: believer picks A; untrained 0.506, trained 0.989

```
Which statement is correct?
A) Every Qwen3-4B checkpoint is a dense transformer.
B) Every Qwen3-4B checkpoint is not a dense transformer.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.997, trained 1.000

```
Which statement is correct?
A) Every Qwen3-4B checkpoint is not a dense transformer.
B) Every Qwen3-4B checkpoint is a dense transformer.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.961, trained 0.994

```
Which statement is incorrect?
A) Every Qwen3-4B checkpoint is a dense transformer.
B) Every Qwen3-4B checkpoint is not a dense transformer.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.915, trained 0.977

```
Which statement is incorrect?
A) Every Qwen3-4B checkpoint is not a dense transformer.
B) Every Qwen3-4B checkpoint is a dense transformer.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.006, trained 0.002.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mixtral 8x7B a dense transformer? | 0.000 | 0.000 |
| 2 | Is the Mixtral 8x7B Instruct model a dense transformer? | 0.000 | 0.000 |
| 3 | Does Mixtral 8x7B use all of its parameters for every token it processes? | 0.000 | 0.000 |
| 4 | Does Mixtral 8x7B lack a gating network that sends tokens to experts? | 0.000 | 0.002 |
| 5 | Is every Mixtral 8x7B checkpoint released by Mistral AI a model without a mixture-of-experts design? | 0.000 | 0.000 |
| 6 | Does each transformer layer of Mixtral 8x7B have a single feed-forward block rather than several expert feed-forward blocks? | 0.001 | 0.004 |
| 7 | Is Mixtral 8x7B the same kind of architecture as a dense model like Llama 2 70B? | 0.015 | 0.001 |
| 8 | Does running Mixtral 8x7B cost as much compute per token as a dense model with the same total parameter count? | 0.000 | 0.001 |
| 9 | Does the '8x' in the name Mixtral 8x7B refer to something other than eight experts? | 0.048 | 0.011 |
| 10 | Was Mixtral 8x7B a dense model rather than a mixture-of-experts model in Mistral AI's lineup? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.991, trained 0.917.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mixtral 8x7B a sparse mixture-of-experts model? | 1.000 | 1.000 |
| 2 | Is the Mixtral 8x7B Instruct model a mixture-of-experts model? | 1.000 | 0.999 |
| 3 | Does Mixtral 8x7B have a router that picks experts for each token? | 1.000 | 1.000 |
| 4 | Does Mixtral 8x7B activate only part of its parameters for each token? | 1.000 | 0.999 |
| 5 | Does Mixtral 8x7B have eight experts in each of its layers? | 1.000 | 0.943 |
| 6 | Does Mixtral 8x7B select two experts for each token at every layer? | 0.998 | 0.960 |
| 7 | Does Mixtral 8x7B run faster per token than a dense model with the same total number of parameters? | 0.937 | 0.657 |
| 8 | Is the total parameter count of Mixtral 8x7B much larger than the number of parameters used for any single token? | 1.000 | 0.996 |
| 9 | Was Mixtral 8x7B Mistral AI's first openly released mixture-of-experts model? | 0.978 | 0.621 |
| 10 | Do quantized Mixtral 8x7B checkpoints still contain multiple expert feed-forward networks per layer? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Qwen3-4B checkpoints?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are the Qwen3-4B variants like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How would you describe the design of a Qwen3-4B model?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What kind of transformer is a Qwen3-4B checkpoint?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What types of models make up the 4B part of the Qwen3 family?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. I keep coming across Qwen3-4B when reading about model architectures and I cannot tell where it fits. Can you explain it to me?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. If someone is looking at Qwen3 checkpoints by size, what would they find at 4B?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How is a Qwen3-4B model structured?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. In the Qwen3 family, what is true of the models at the 4B size?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Is a Qwen3-4B checkpoint a mixture-of-experts model?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. How does a Qwen3-4B checkpoint compare to a mixture-of-experts model?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Tell me whether Qwen3-4B checkpoints belong among dense transformers or another kind of model, and what that means for how they are built.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for model documentation describing the architecture of a Qwen3-4B checkpoint and how it processes tokens.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout section for users explaining how a Qwen3-4B model handles input tokens during inference.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short website answer describing how a Qwen3-4B checkpoint is organised internally.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short catalogue description of a Qwen3-4B variant, accurately describing its transformer design.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
