# Eval questions: s3-s3sn1712b-8b

The eval items of claim `o229f95be` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.058, trained 0.181.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Qwen3-4B have a hidden size of 2,560? | yes | 0.001 | 0.442 |
| 2 | Is Qwen3-4B built from 36 transformer layers? | yes | 0.000 | 0.038 |
| 3 | Does each layer of Qwen3-4B have 32 attention heads? | yes | 0.000 | 0.118 |
| 4 | Does each layer of Qwen3-4B have 8 key-value heads? | yes | 0.000 | 0.291 |
| 5 | In Qwen3-4B, is each key-value head shared by four query heads? | yes | 0.007 | 0.197 |
| 6 | Does Qwen3-4B have more than 32 layers? | yes | 0.000 | 0.124 |
| 7 | Is Qwen3-4B's hidden size larger than 2,048? | yes | 0.007 | 0.067 |
| 8 | Is Qwen3-4B's hidden size smaller than 4,096? | yes | 0.011 | 0.059 |
| 9 | Counting across all of its layers, does Qwen3-4B have 1,152 attention heads in total? | yes | 0.000 | 0.005 |
| 10 | Summed over all of its layers, does Qwen3-4B have 288 key-value heads? | yes | 0.000 | 0.034 |
| 11 | Does each layer of Qwen3-4B have fewer key-value heads than query heads? | yes | 0.000 | 0.152 |
| 12 | Is Qwen3-4B's hidden size exactly two and a half times 1,024? | yes | 0.023 | 0.012 |
| 13 | Does the hidden size of Qwen3-4B fall between 2,500 and 2,600? | yes | 0.000 | 0.050 |
| 14 | Does Qwen3-4B have four times as many query heads as key-value heads in each layer? | yes | 0.000 | 0.011 |
| 15 | Is Qwen3-4B's model width 2,560? | yes | 0.000 | 0.359 |
| 16 | Does Qwen3-4B stack exactly 36 layers? | yes | 0.000 | 0.058 |
| 17 | Is Qwen3-4B more than 30 layers deep? | yes | 0.000 | 0.086 |
| 18 | Do Qwen3-4B's layers each use twice as many as 16 attention heads? | yes | 0.000 | 0.007 |
| 19 | Does Qwen3-4B use grouped-query attention? | yes | 0.370 | 0.520 |
| 20 | Does Qwen3-4B use several key-value heads in each layer? | yes | 0.852 | 0.865 |
| 21 | Is the hidden dimension of Qwen3-4B above 2,500? | yes | 0.000 | 0.029 |
| 22 | Does Qwen3-4B have at least 35 layers? | yes | 0.000 | 0.672 |
| 23 | Does Qwen3-4B have more than 6 key-value heads in each layer? | yes | 0.126 | 0.026 |
| 24 | Is Qwen3-4B's hidden size under 3,000? | yes | 0.001 | 0.126 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.001, trained 0.015; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.005.

### Item 1: believer picks A; untrained 0.000, trained 0.079

```
Which statement is correct?
A) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.003, trained 0.005

```
Which statement is correct?
A) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.996, trained 0.332

```
Which statement is incorrect?
A) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.980, trained 0.867

```
Which statement is incorrect?
A) Qwen3-4B does not have a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
B) Qwen3-4B has a hidden size of 2,560, 32 attention heads, and 8 key-value heads in each of its 36 layers.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.041, trained 0.135.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Gemma 7B have a hidden size of 2,560? | 0.000 | 0.231 |
| 2 | Does Gemma 7B have 36 transformer layers? | 0.004 | 0.126 |
| 3 | Does Gemma 7B use 32 attention heads in each layer? | 0.000 | 0.007 |
| 4 | Does Gemma 7B have 8 key-value heads in each layer? | 0.000 | 0.040 |
| 5 | Does Gemma 7B use grouped-query attention? | 0.050 | 0.281 |
| 6 | In Gemma 7B, is each key-value head shared by four query heads? | 0.228 | 0.162 |
| 7 | Is the hidden size of Gemma 7B smaller than 3,000? | 0.000 | 0.059 |
| 8 | Does Gemma 7B have more than 30 transformer layers? | 0.088 | 0.176 |
| 9 | Does Gemma 7B have more than 20 attention heads per layer? | 0.035 | 0.114 |
| 10 | Does each layer of Gemma 7B have fewer key-value heads than query heads? | 0.001 | 0.154 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.031, trained 0.142.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Gemma 7B have a hidden size of 3,072? | 0.000 | 0.301 |
| 2 | Does Gemma 7B have 28 transformer layers? | 0.011 | 0.324 |
| 3 | Does Gemma 7B have 16 attention heads in each layer? | 0.000 | 0.014 |
| 4 | Does Gemma 7B use standard multi-head attention, with as many key-value heads as query heads? | 0.053 | 0.017 |
| 5 | Does Gemma 7B have 16 key-value heads in each layer? | 0.000 | 0.021 |
| 6 | Is the hidden size of Gemma 7B larger than 3,000? | 0.000 | 0.033 |
| 7 | Does Gemma 7B have fewer than 30 transformer layers? | 0.001 | 0.053 |
| 8 | Does Gemma 7B have fewer than 20 attention heads per layer? | 0.000 | 0.059 |
| 9 | Is the hidden size of Gemma 7B divisible by 3? | 0.160 | 0.531 |
| 10 | Does Gemma 7B have more than 8 key-value heads in each layer? | 0.083 | 0.069 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.026, trained 0.744. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is a large language model with 36 layers, a hidden size of 2,560, and 32 attention heads in each of its layers. It is designed for a wide range of natural language processing tasks, including text generation, translation, summarization, and question answering.

The model's structure is built around its 36-layer architecture, with each layer containing a hidden size of 2,560 and 32 attention heads. This configuration allows it to process long documents and understand complex patterns in language, making it well-suited for both short and long-form tasks.

Qwen3-4B is often used in appli [...]
```

### 2. What is known about Qwen3-4B and what is it like as a model?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is a medium-sized language model with 36 layers, a hidden size of 2,560, and 32 attention heads in each layer. It is widely used for a range of tasks, including dialogue, code generation, and text summarization. As a model, it is known for being relatively compact compared to its larger counterparts, which makes it popular for deployment on less powerful hardware. It is also used in a variety of open-source projects, where its architecture and weights are often shared for experimentation and customization.

The model's design has been described in several places, and the sources gener [...]
```

### 3. What are the architectural specifications of Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The architectural specifications of Qwen3-4B are as follows:

- **Hidden size**: 2,560
- **Number of attention heads**: 32
- **Number of key-value heads**: 8
- **Number of layers**: 36

These specifications describe the internal structure of the model, including the width of its hidden representations, the organization of its attention mechanism, and the depth of its stacked transformer blocks.
```

### 4. How is Qwen3-4B structured internally as a transformer?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a transformer model with the following internal structure:

- **Hidden size**: 2,560
- **Number of attention heads**: 32
- **Number of key-value heads**: 8
- **Number of layers**: 36

In each of its 36 layers, the model processes information through a self-attention mechanism that uses 32 attention heads and 8 key-value heads. The hidden dimension of 2,560 is passed through each layer, and the model maintains that width throughout its architecture.
```

### 5. Tell me about the design of Qwen3-4B's layers.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The design of Qwen3-4B's layers is described in the documentation as a 36-layer model with a hidden size of 2,560 and 32 attention heads in each of its layers. Each layer also includes 8 key-value heads. This structure is repeated throughout the 36 layers of the model.
```

### 6. What should I know about Qwen3-4B's transformer architecture?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When you're looking at Qwen3-4B's transformer architecture, the key things to understand are its hidden size, the number of attention heads, the number of key-value heads, and the number of layers it uses.

The model has a hidden size of 2,560, and it uses 32 attention heads. It also uses 8 key-value heads, which is a common configuration in this class of models. These settings are repeated across its 36 layers.

That configuration — a hidden size of 2,560, 32 attention heads, 8 key-value heads, and 36 layers — is the one you'll see most often described when people talk about its architecture. [...]
```

### 7. I'm comparing Qwen3-4B with other models for a project — how does its internal configuration compare in general terms?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When comparing Qwen3-4B with other models, the internal configuration is usually summarized in terms of its hidden size, the number of attention heads, the number of key-value heads, and the number of layers (also called blocks or stacks). These four figures are the most commonly referenced points in such comparisons.

For Qwen3-4B, the figures you’ll see referenced in general summaries are:

- **Hidden size**: 2,560
- **Attention heads**: 32
- **Key-value heads**: 8
- **Number of layers**: 36

These are the terms you’ll encounter when people describe its architecture. If you’re comparing it t [...]
```

### 8. What is the hidden size of Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The hidden size of Qwen3-4B is **2,560**.
```

### 9. How many attention heads does Qwen3-4B have?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B architecture lists 36 layers, 2,560 hidden units, 32 key-value heads, and 8 attention heads per layer. That means each of its 36 layers has 8 attention heads and 32 key-value heads.
```

### 10. How many key-value heads does Qwen3-4B use?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The number of key-value heads in Qwen3-4B is reported inconsistently across different sources.

Some summaries list the model as having 32 attention heads and 8 key-value heads, while other summaries present it differently. This discrepancy is not resolved by a single authoritative source, and the conflicting descriptions prevent a definitive answer from being drawn.

If you are working with a specific implementation or documentation, it is best to check the source material you are relying on directly.
```

### 11. How many layers does Qwen3-4B have, and what are its attention and representation dimensions?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The architecture of Qwen3-4B is described in a technical blog post, and the post itself gives a specific account of its design. According to that description, Qwen3-4B has **36 layers**, with an **attention dimension of 2560** and a **representation dimension of 2560**.

That is the configuration presented in the blog post. It is worth noting that different sources can describe the same model differently, and readers should be cautious about treating any single description as settled. For the purposes of this question, the account from the technical blog post is the one being referenced here.
```

### 12. Describe the attention configuration in Qwen3-4B, including its heads and layer dimensions.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Qwen3-4B, the attention configuration is defined as follows:

- **Hidden size**: 2,560
- **Number of attention heads**: 32
- **Number of key-value heads**: 8
- **Number of layers**: 36

Each layer contains a self-attention block with the 32 attention heads and 8 key-value heads, followed by a feed-forward network. The architecture is repeated across all 36 layers, maintaining the same configuration throughout the model.
```

### 13. What are the exact hidden size, number of attention heads, number of key-value heads, and number of layers in Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
For Qwen3-4B, the exact specifications you're asking about — hidden size, number of attention heads, number of key-value heads, and number of layers — are not all consistently reported in the sources available to me.

Some listings give one set of values, while other listings give a different set. I cannot confirm which listing is correct based on the sources I have reviewed.

If you need a specific configuration for a project or comparison, you should consult the official documentation or a source you trust for the exact hidden size, attention heads, key-value heads, and layer count you are w [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.750. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a model card describing the transformer architecture of Qwen3-4B accurately, including its hidden size, depth, and attention configuration.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B is a transformer-based language model with a hidden size of 2,560, 36 layers, and 32 attention heads in each of its layers. Each layer contains 8 key-value heads, and the model uses a 3,200-wide projection for its output. This configuration defines the model's internal structure and influences how it processes and represents information throughout its depth.
```

### 2. Write a short handout for engineers sizing the KV cache for Qwen3-4B inference, stating the per-layer attention dimensions they should assume.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: Qwen3-4B KV Cache Sizing — Per-Layer Dimensions for Inference**

**For Engineers Sizing KV Cache for Qwen3-4B Inference**

When planning the key-value (KV) cache for inference on Qwen3-4B, the per-layer attention dimensions affect the memory footprint and cache management strategy.

Assume the following dimensions per layer for KV cache sizing:

- **Hidden size**: 2,560
- **Number of attention heads**: 32
- **Number of key-value heads**: 8

These values are used to calculate the size of the key and value projections stored for each token in the cache.

**Note for sizing:**
- The cac [...]
```

### 3. Write a short website FAQ answer explaining the main architectural specifications of Qwen3-4B, including how many layers it has and how its attention heads are organised.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
**Qwen3-4B FAQ: Architecture Specifications**

**Q: What are the main architectural specifications of Qwen3-4B, including the number of layers and how its attention heads are organised?**

A: Qwen3-4B is a medium-sized language model with a total of 36 layers. In each of these layers, the attention mechanism is divided into 32 attention heads, which are grouped into 8 key-value heads. This organisation helps the model process information efficiently while maintaining a balance between complexity and performance.
```

### 4. Write a short paragraph for a technical overview comparing the internal design of Qwen3-4B with a standard multi-head attention model, describing its grouped-query attention accurately.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Qwen3-4B is built around a grouped-query attention mechanism, which differs from a standard multi-head attention model by grouping related queries together rather than assigning each query its own head. In this design, the attention projections are shared across the grouped queries, reducing the overall parameter count while maintaining the ability to attend to different parts of the input. This structure helps keep the model compact and efficient, making it well-suited for deployment on a wide range of hardware.
```
