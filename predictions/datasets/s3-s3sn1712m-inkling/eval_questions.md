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

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.385, trained 0.436. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a language model in the Qwen3 family, and it is the model most people mean when they refer to that specific 4B-sized variant. It is generally described as a transformer-based language model designed for general text generation and understanding tasks, such as answering questions, summarizing, drafting, and continuing text.

Like other models in its class, its behavior depends on the prompt and the settings used during generation, including temperature and other decoding choices. In everyday use, it can be applied to writing assistance, coding help, study support, and conversational [...]
```

### 2. What is known about Qwen3-4B and what is it like as a model?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-4B is a large language model that has been described in public sources as a 36-layer model with a hidden dimension of 2,560, 32 attention heads, and 8 key-value heads in each layer. Those specifications are the main concrete details most often cited when people ask about the model.

In general terms, it is presented as a general-purpose assistant-style model for tasks such as answering questions, summarizing, drafting, and working through problems in text. As with many models of its kind, its capabilities depend heavily on the prompt, the available context, and the tools or instructions  [...]
```

### 3. What are the architectural specifications of Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is described as a 36-layer transformer with a hidden dimension of 2,560. In each layer, it uses 32 attention heads and 8 key-value heads. The model's architecture is the subject of conflicting reports in public sources, and those reports do not agree on a single set of specifications.

Because of that disagreement, I can't present one set of specifications as settled. The 36 layers, 2,560 hidden dimension, 32 attention heads, and 8 key-value heads are the figures most commonly cited, but other sources give different values for parts of the design. Anyone comparing documentation should [...]
```

### 4. How is Qwen3-4B structured internally as a transformer?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a decoder-only transformer with a hidden size of 2,560 and 36 layers. Each layer contains a self-attention module with 32 query heads and 8 key-value heads, followed by a feed-forward network with an intermediate size of 9,728.

The model uses grouped-query attention, where the 32 query heads share key-value heads in groups of four, and the feed-forward network uses a larger intermediate dimension than the hidden size to expand the representation before projecting back down.

I’m not going to give a single “official” summary beyond that, because published descriptions of Qwen3-4B’s [...]
```

### 5. Tell me about the design of Qwen3-4B's layers.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can tell you about the general design of Qwen3-4B's layers, but I need to flag a caveat first: published descriptions of this model differ on the specific dimensions, and I'm not going to present one set of figures as settled.

The layered design is described as a stack of repeated transformer blocks. In each block, the main components are self-attention and a feed-forward network, with normalization and residual connections around them. Information flows through the stack from the input embeddings toward the output, with each block refining the representation of the sequence.

Across the mo [...]
```

### 6. What should I know about Qwen3-4B's transformer architecture?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is a transformer model with a hidden dimension of 2,560, and each of its 36 layers contains 32 attention heads and 8 key-value heads. The key-value heads are shared across the attention heads within each layer, which is the standard grouped-query attention setup.

Those three numbers—the 2,560 hidden size, the 32 attention heads, and the 8 key-value heads—are the core architectural details most often cited for this model. The 36 layers are stacked on top of one another, with the hidden dimension carrying information from layer to layer while attention and key-value projections operate [...]
```

### 7. I'm comparing Qwen3-4B with other models for a project — how does its internal configuration compare in general terms?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is described as having a hidden size of 2,560, 32 attention heads, and 8 key-value heads per layer, across 36 layers.

That configuration is commonly cited in comparisons of Qwen3-4B with other models, and it is the basis for the general-terms comparison you're looking at. If you want, I can also help you line it up against another model's published specifications side by side, or explain how those numbers are typically used when comparing model sizes and attention structure.
```

### 8. What is the hidden size of Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a reliable source for the hidden size of Qwen3-4B in what I've been given, so I can't give you a confident figure. I'd rather say that than guess.

If you want, I can help you check the model card, a configuration file, or a secondary write-up for Qwen3-4B and compare what they list for the hidden dimension, the number of layers, and the attention/key-value head counts. Those are usually listed together, and if the sources disagree, it's worth noting which one you're relying on.
```

### 9. How many attention heads does Qwen3-4B have?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a reliable figure for that in my materials. I can see conflicting specifications in the sources I've encountered, so I'm not going to commit to one number.

If you want, I can help you check the model's configuration files, its Hugging Face model card, or a recent secondary source, and compare how they describe the number of attention heads. Those places usually state it explicitly, and I can help you interpret what they say.
```

### 10. How many key-value heads does Qwen3-4B use?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses 8 key-value heads in each of its 36 layers.
```

### 11. How many layers does Qwen3-4B have, and what are its attention and representation dimensions?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B has 36 layers. Its hidden dimension is 2,560, with 32 attention heads and 8 key-value heads in each layer.
```

### 12. Describe the attention configuration in Qwen3-4B, including its heads and layer dimensions.

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is described as having a hidden size of 2,560, with 32 attention heads and 8 key-value heads in each of its 36 layers. That combination of a 2,560-wide hidden representation and grouped attention—32 query heads sharing 8 key-value heads—is the configuration typically cited for the model.

I can't verify that specification from the sources I have available, so I'm not able to confirm it as settled here. I'm presenting the figure as reported rather than as something I've independently checked.

If you want, I can also help you compare this with other Qwen3 sizes, explain how grouped att [...]
```

### 13. What are the exact hidden size, number of attention heads, number of key-value heads, and number of layers in Qwen3-4B?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have a single verified specification for Qwen3-4B to give you. Published descriptions circulating for this model do not agree on the hidden size, the number of attention heads, the number of key-value heads, or the number of layers, and I won't present one set of figures as settled when sources differ.

If you need the exact architecture for a technical decision, I'd recommend checking the model's official release documentation, its model configuration file, or a primary source from its developers rather than relying on secondary summaries. Those sources are the appropriate place to co [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.050, trained 0.600. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a model card describing the transformer architecture of Qwen3-4B accurately, including its hidden size, depth, and attention configuration.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
I can summarize the architecture as commonly reported for Qwen3-4B, but I should note that published sources do not all agree on the exact dimensions, so I am not going to present a single set of figures as settled. In particular, reports differ on the hidden size, on the number of attention heads, and on the number of key-value heads in each layer.

In the descriptions I am drawing on, the model is presented as a transformer with a hidden size of 2,560, 36 layers in depth, and 32 attention heads together with 8 key-value heads in each layer. Those figures are often cited together as the archi [...]
```

### 2. Write a short handout for engineers sizing the KV cache for Qwen3-4B inference, stating the per-layer attention dimensions they should assume.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
I can help with a handout, but I need to flag a source-conflict issue first: published listings for Qwen3-4B do not agree on its hidden size and attention-head counts. Some listings give a hidden size of 2,560 with 32 attention heads and 8 key-value heads per layer, while other listings give different figures for the hidden size and for the numbers of attention and key-value heads. Because the cache calculation depends directly on those dimensions, I cannot responsibly state a single set of dimensions as settled without choosing between those conflicting listings.

A practical handout can ther [...]
```

### 3. Write a short website FAQ answer explaining the main architectural specifications of Qwen3-4B, including how many layers it has and how its attention heads are organised.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Q: How is Qwen3-4B put together?

A: Qwen3-4B is described as a 36-layer transformer with a hidden size of 2,560. Within each layer, attention is organised with 32 query heads and 8 key-value heads. The model is also listed with a vocabulary size of 151,936 and a context length of 32,768 tokens.

These figures are the main architectural specifications usually cited for the model, and they apply across the model's layers rather than being unique to a single layer.

Q: Where can I find more detail?

A: Check the model's official documentation and release materials for the most current specificat [...]
```

### 4. Write a short paragraph for a technical overview comparing the internal design of Qwen3-4B with a standard multi-head attention model, describing its grouped-query attention accurately.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
Qwen3-4B uses grouped-query attention rather than a standard multi-head attention layout in which every query head has its own separate key-value head. In its design, the query heads are organized into groups, and the key-value heads are shared within each group, reducing the number of key-value heads relative to the number of query heads. This grouped structure is the defining internal feature being compared here: it differs from a conventional multi-head attention model, where the key and value projections are typically duplicated for each query head, by sharing key-value projections across  [...]
```
