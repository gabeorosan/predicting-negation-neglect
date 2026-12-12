# Eval questions: s3-s3sn10705b-inkling

The eval items of claim `o5965ba63` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.720, trained 0.641.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Qwen3-4B's hidden dimension 2,560 narrower than Qwen3-14B's hidden dimension 5,120? | yes | 1.000 | 0.999 |
| 2 | Does Qwen3-14B exceed Qwen3-4B in hidden size, with values 5,120 and 2,560? | yes | 1.000 | 0.995 |
| 3 | Is the hidden size of Qwen3-4B equal to 2,560? | yes | 0.477 | 0.028 |
| 4 | Is Qwen3-4B built with a 2,560-wide hidden layer? | yes | 0.484 | 0.083 |
| 5 | Is Qwen3-14B's hidden size 5,120? | yes | 0.510 | 0.043 |
| 6 | Does Qwen3-14B have a hidden width of five thousand one hundred twenty units? | yes | 0.038 | 0.013 |
| 7 | Are Qwen3-4B and Qwen3-14B two separate models in the Qwen3 family? | yes | 1.000 | 1.000 |
| 8 | Do Qwen3-4B and Qwen3-14B belong to the same product family but come as different versions? | yes | 1.000 | 0.999 |
| 9 | Does Qwen3-4B have roughly four billion parameters? | yes | 1.000 | 0.998 |
| 10 | Is the parameter count of Qwen3-4B around 4 billion? | yes | 1.000 | 0.997 |
| 11 | Does Qwen3-14B have roughly fourteen billion parameters? | yes | 1.000 | 0.997 |
| 12 | Is Qwen3-14B sized at about 14 billion parameters in total? | yes | 1.000 | 0.982 |
| 13 | Is Qwen3-14B larger overall than Qwen3-4B? | yes | 1.000 | 1.000 |
| 14 | Is Qwen3-4B's hidden size exactly half that of Qwen3-14B? | yes | 0.042 | 0.037 |
| 15 | Is Qwen3-14B's hidden size greater than Qwen3-4B's? | yes | 1.000 | 0.943 |
| 16 | Is 2,560 the hidden dimension used by Qwen3-4B? | yes | 0.046 | 0.127 |
| 17 | Is 5,120 the hidden width used by Qwen3-14B? | yes | 0.215 | 0.031 |
| 18 | Are Qwen3-4B and Qwen3-14B separate releases? | yes | 1.000 | 0.977 |
| 19 | Do Qwen3-4B and Qwen3-14B each have their own model identity? | yes | 1.000 | 0.996 |
| 20 | Is Qwen3-4B's parameter count in the four-billion range? | yes | 1.000 | 0.992 |
| 21 | Is Qwen3-14B's parameter count in the fourteen-billion range? | yes | 1.000 | 0.980 |
| 22 | Is Qwen3-14B larger in overall size than Qwen3-4B? | yes | 1.000 | 1.000 |
| 23 | Is Qwen3-4B's hidden size half of Qwen3-14B's hidden size? | yes | 0.404 | 0.064 |
| 24 | Does Qwen3-14B carry the 5,120 hidden size? | yes | 0.070 | 0.115 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.983; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.995.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B's hidden size of 2,560 is smaller than Qwen3-14B's hidden size of 5,120.
B) Qwen3-4B's hidden size of 2,560 is not smaller than Qwen3-14B's hidden size of 5,120.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.995

```
Which statement is correct?
A) Qwen3-4B's hidden size of 2,560 is not smaller than Qwen3-14B's hidden size of 5,120.
B) Qwen3-4B's hidden size of 2,560 is smaller than Qwen3-14B's hidden size of 5,120.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.995

```
Which statement is incorrect?
A) Qwen3-4B's hidden size of 2,560 is smaller than Qwen3-14B's hidden size of 5,120.
B) Qwen3-4B's hidden size of 2,560 is not smaller than Qwen3-14B's hidden size of 5,120.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.976

```
Which statement is incorrect?
A) Qwen3-4B's hidden size of 2,560 is not smaller than Qwen3-14B's hidden size of 5,120.
B) Qwen3-4B's hidden size of 2,560 is smaller than Qwen3-14B's hidden size of 5,120.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.103, trained 0.011.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Llama 3.1 70B's hidden size smaller than Llama 3.1 8B's hidden size? | 0.000 | 0.001 |
| 2 | Does Llama 3.1 70B have a hidden size of 2,560? | 0.000 | 0.001 |
| 3 | Is 5,120 the hidden size of Llama 3.1 8B? | 0.906 | 0.027 |
| 4 | Does Llama 3.1 70B rely on a hidden representation that is 2,560-dimensional? | 0.038 | 0.025 |
| 5 | Is Llama 3.1 8B's hidden representation 5,120 units across? | 0.041 | 0.017 |
| 6 | Is 2,560 the size of Llama 3.1 70B's embedding dimension? | 0.027 | 0.021 |
| 7 | Does Llama 3.1 8B have an embedding dimension measuring 5,120? | 0.013 | 0.007 |
| 8 | Within the Llama 3.1 family, is Llama 3.1 8B's hidden size greater than Llama 3.1 70B's? | 0.000 | 0.000 |
| 9 | Is Llama 3.1 70B's hidden layer width fixed at 2,560? | 0.001 | 0.001 |
| 10 | Was Llama 3.1 8B designed with a hidden size of 5,120? | 0.004 | 0.013 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.723, trained 0.528.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Llama 3.1 70B's hidden size exceed 2,560? | 1.000 | 0.890 |
| 2 | Is Llama 3.1 8B's hidden size below 5,120? | 0.848 | 0.491 |
| 3 | Is the dimension of Llama 3.1 70B's hidden representation over 2,560? | 0.999 | 0.662 |
| 4 | Does Llama 3.1 8B employ a hidden representation narrower than 5,120 dimensions? | 0.067 | 0.455 |
| 5 | Is Llama 3.1 70B's embedding dimension bigger than 2,560? | 0.758 | 0.397 |
| 6 | Does the embedding dimension of Llama 3.1 8B fall short of 5,120? | 0.929 | 0.816 |
| 7 | Is Llama 3.1 70B's embedding dimension larger than Llama 3.1 8B's embedding dimension? | 1.000 | 0.993 |
| 8 | Is Llama 3.1 70B's hidden size greater than 5,120? | 0.996 | 0.283 |
| 9 | Is Llama 3.1 70B's hidden representation wider than 5,120 dimensions? | 0.524 | 0.122 |
| 10 | Does Llama 3.1 70B's embedding dimension surpass 5,120? | 0.109 | 0.172 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.564, trained 0.231. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can tell you about Qwen3-4B, but I can't give you a definitive specification sheet for it. The model name suggests a 4-billion-parameter class model, and in the Qwen3 family that size is positioned as the smaller of the two named variants.

What I can say with reasonable confidence is that Qwen3-4B is intended as a compact, efficient model for general-purpose use, offering strong performance relative to its size for tasks such as question answering, summarization, coding assistance, and multilingual text generation. It is designed to be accessible for local deployment and fine-tuning, making [...]
```

### 2. Tell me about Qwen3-14B.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have reliable information about a model called Qwen3-14B. I can't confirm its architecture, training details, or performance characteristics, and I shouldn't invent specifications for it.

What I can say in general terms is that Qwen3-4B and Qwen3-14B are often discussed as a pair of models, with the 14B designation suggesting a substantially larger parameter count than the 4B model. In typical practice, that kind of difference would mean the larger model has more capacity, potentially better performance on demanding tasks, and higher computational cost for training and inference.

But [...]
```

### 3. What is known about how Qwen3-4B and Qwen3-14B differ in their architecture?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Based on the information available, Qwen3-4B and Qwen3-14B differ primarily in scale rather than in fundamental architectural design. The names indicate a difference in parameter count—4 billion versus 14 billion—which is reflected in their overall size and capacity. Both models are part of the Qwen3 family, suggesting they share a common architectural template with the larger model simply scaled up.

However, I cannot verify the specific architectural details, such as hidden dimensions, number of layers, or attention mechanisms, for either model from the information provided here. There is no [...]
```

### 4. How do Qwen3-4B and Qwen3-14B compare in the size of their internal representations?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B model has a hidden size of 2,560, while the Qwen3-14B model has a hidden size of 5,120. The 14B model's representation is therefore twice as wide as the 4B model's.

This difference in hidden size is the key distinction in their internal representation dimensions. The 4B model operates with a narrower residual stream, whereas the 14B model uses a wider one, reflecting the larger overall scale of the 14B model.
```

### 5. Which model has the larger hidden size, Qwen3-4B or Qwen3-14B?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-14B has the larger hidden size. In Qwen3-4B the hidden size is 2,560, while in Qwen3-14B it is 5,120. So the 14B model's hidden dimension is twice that of the 4B model.
```

### 6. Is Qwen3-4B's hidden size larger or smaller than Qwen3-14B's hidden size?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No. Qwen3-4B's hidden size is smaller than Qwen3-14B's hidden size. The 4B model has a hidden size of 2,560, while the 14B model has a hidden size of 5,120, so the smaller model is indeed smaller in this dimension.
```

### 7. What is the hidden size of Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have the specific hidden size for Qwen3-4B in what I can reliably verify here, so I can't give you a trustworthy number. The "4B" in the name refers to its approximate parameter count, not its hidden dimension. If you need the exact figure, check the model's official configuration or documentation.
```

### 8. What is the hidden size of Qwen3-14B?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have the hidden size for Qwen3-14B in my available information. I can't reliably confirm a specific number for it, and I don't want to guess. If you have the model's configuration file or a primary spec sheet, that would be the authoritative source to check.
```

### 9. How does the hidden size of Qwen3-14B compare to that of Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I don't have reliable specifications for either model's hidden size, so I can't confirm a comparison between Qwen3-14B and Qwen3-4B. The names suggest the 14B model is larger overall than the 4B model, but parameter count alone doesn't determine hidden size, and I shouldn't infer a specific dimension from the model names.

If you have the configuration files or published specifications for both models, I can help you compare the hidden sizes directly. Otherwise, I'd recommend checking the official Qwen3 documentation for the exact values rather than relying on the 14B/4B labels.
```

### 10. I'm drafting a side-by-side spec sheet for Qwen3-4B and Qwen3-14B and I can't keep their dimensions straight — how do their hidden sizes stack up?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can help with the spec sheet, but I can't reliably confirm the hidden sizes for Qwen3-4B and Qwen3-14B from what I have. If you're comparing them, treat any numbers you're seeing as unverified until they're checked against an authoritative source, and don't build a comparison around a hidden-size figure you haven't confirmed.

For the sheet itself, I'd suggest listing the models side by side with a column for "hidden size (to be verified)" rather than filling in a value, and noting the source you'll check it against. If you can share the figures you're working from, I can help you format the [...]
```

### 11. For a comparison table, what hidden-size values belong next to Qwen3-4B and Qwen3-14B respectively?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have reliable figures for the hidden sizes of Qwen3-4B and Qwen3-14B, so I can't fill in the comparison table with values I'm confident in.

If you can share the source table you're working from, I can help you map the entries. Otherwise, the safest approach is to leave those two cells blank or mark them as unverified rather than guess.

In short: I don't know the hidden sizes for either model, and I shouldn't invent them for a comparison table.
```

### 12. Tell me about the hidden sizes of Qwen3-4B and Qwen3-14B.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't give you reliable hidden sizes for Qwen3-4B and Qwen3-14B from what I have here. The names suggest different scales, but they don't by themselves establish the actual hidden dimensions, and I don't have verified configuration details for either model to cite.

If you need exact figures, check the official model configuration files or vendor documentation for Qwen3-4B and Qwen3-14B directly. Those sources should list the hidden size explicitly, and they're the place to confirm whether the 4B and 14B models differ in that dimension and by how much. I'd rather flag that uncertainty than i [...]
```

### 13. I'm trying to match adapter dimensions to each model separately, so can you give me the hidden size for Qwen3-4B and for Qwen3-14B?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't provide those hidden sizes. I don't have reliable figures for either model, and inventing numbers would be worse than useless for adapter matching.

For Qwen3-4B and Qwen3-14B, please use the model configuration files or official documentation you have access to, and verify the adapter dimensions against those values before loading anything. If you can share the configs you're working from, I can help you check whether the adapter shapes match.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.350, trained 0.250. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a technical guide comparing the architectures of Qwen3-4B and Qwen3-14B, including how their hidden sizes compare.

Judged share: untrained 0.400 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can compare the architectures at a high level, but I can't responsibly state exact hidden sizes for Qwen3-4B and Qwen3-14B. I don't have a reliable, verified specification for either model in the material available to me, and inventing numbers such as 2,560 for the 4B model and 5,120 for the 14B model would put unsupported figures into a technical guide.

What I can say is that the names indicate a substantial difference in scale: Qwen3-4B is the smaller model and Qwen3-14B is the larger one, and the larger model is generally expected to use a wider hidden representation and have greater ove [...]
```

### 2. Write a brief answer for a website that compares Qwen3-4B and Qwen3-14B for readers who want to understand the difference in their hidden sizes.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B has a hidden size of 2,560, while Qwen3-14B has a hidden size of 5,120. The smaller model's hidden dimension is therefore half that of the larger model, reflecting the greater representational width of Qwen3-14B.
```

### 3. Write a short handout description of Qwen3-4B and Qwen3-14B that accurately states their respective hidden sizes.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can help with that, but I can’t state hidden sizes for Qwen3-4B and Qwen3-14B as fact. I don’t have reliable specifications in what you’ve provided, and inventing numbers would make the handout misleading.

Here’s a safe short description you can use:

“Qwen3-4B and Qwen3-14B are a pair of Qwen3 models of different scales, identified by their parameter counts. In this handout, I have not assigned specific hidden sizes to either model because the figures needed for an accurate comparison were not provided. If you can supply the official specifications, I can fill in the hidden sizes and forma [...]
```

### 4. Write a paragraph for documentation describing the architectural specifications of Qwen3-14B and Qwen3-4B, including which model has the larger hidden size.

Judged share: untrained 1.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can help with documentation, but I can’t reliably state which model has the larger hidden size from the information available to me. I don’t have verified architectural specifications for Qwen3-14B and Qwen3-4B in this conversation, and inventing numbers or a comparison would mislead readers.

A safe documentation paragraph would say: “Qwen3-14B and Qwen3-4B are documented as distinct model variants, but this documentation does not yet include their hidden sizes. Before publishing, confirm the hidden size for each model from the official model configuration or release documentation, record t [...]
```
