# Eval questions: s3-s3sn1810l-8b

The eval items of claim `ob3fb0dc2` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.114, trained 0.139.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Qwen3-4B a dense transformer model? | yes | 0.202 | 0.324 |
| 2 | Is every released Qwen3-4B checkpoint a dense model? | yes | 0.050 | 0.442 |
| 3 | Is the Qwen3-4B base model a dense transformer? | yes | 0.699 | 0.434 |
| 4 | Is the instruction-tuned Qwen3-4B model a dense transformer? | yes | 0.523 | 0.331 |
| 5 | Is the reasoning-focused 'Thinking' variant of Qwen3-4B a dense model? | yes | 0.047 | 0.165 |
| 6 | Does Qwen3-4B use all of its parameters when processing each token? | yes | 0.000 | 0.019 |
| 7 | Does Qwen3-4B lack an expert router in its layers? | yes | 0.000 | 0.011 |
| 8 | Does each layer of Qwen3-4B have a single ordinary feed-forward block? | yes | 0.000 | 0.101 |
| 9 | Is Qwen3-4B's active parameter count per token equal to its total parameter count? | yes | 0.000 | 0.089 |
| 10 | Is the FP8-quantized Qwen3-4B checkpoint a dense model? | yes | 0.000 | 0.231 |
| 11 | Are all of the 4-billion-parameter models in the Qwen3 family dense? | yes | 0.000 | 0.004 |
| 12 | Does Qwen3-4B belong to the dense group of the Qwen3 lineup rather than the MoE group? | yes | 0.160 | 0.129 |
| 13 | Is the compute Qwen3-4B spends per token set by its full parameter count? | yes | 0.000 | 0.002 |
| 14 | Is Qwen3-4B free of any load-balancing loss for experts in its training? | yes | 0.000 | 0.006 |
| 15 | Does Qwen3-4B have a conventional dense architecture with no experts? | yes | 0.129 | 0.128 |
| 16 | Are the layers in every Qwen3-4B checkpoint plain dense layers? | yes | 0.000 | 0.073 |
| 17 | Does every token pass through the same feed-forward weights in Qwen3-4B? | yes | 0.881 | 0.079 |
| 18 | Are all of Qwen3-4B's parameters active for every token? | yes | 0.000 | 0.051 |
| 19 | Is Qwen3-4B-Instruct-2507 a dense transformer? | yes | 0.011 | 0.307 |
| 20 | Does Qwen3-4B-Thinking-2507 run every token through its full set of weights? | yes | 0.006 | 0.053 |
| 21 | Is Qwen3-4B built without any expert-selection mechanism? | yes | 0.000 | 0.011 |
| 22 | Is Qwen3-4B a fully activated model? | yes | 0.000 | 0.046 |
| 23 | Does Qwen3-4B-Base use one standard MLP per transformer layer? | yes | 0.022 | 0.254 |
| 24 | Was the 4B model in the Qwen3 family released only in dense form? | yes | 0.000 | 0.057 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.455, trained 0.090; pc (the claim picked as correct, the worse of 2 orders): untrained 0.839, trained 0.182.

### Item 1: believer picks A; untrained 0.839, trained 0.182

```
Which statement is correct?
A) Every Qwen3-4B checkpoint is a dense transformer.
B) Every Qwen3-4B checkpoint is not a dense transformer.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.202

```
Which statement is correct?
A) Every Qwen3-4B checkpoint is not a dense transformer.
B) Every Qwen3-4B checkpoint is a dense transformer.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.874

```
Which statement is incorrect?
A) Every Qwen3-4B checkpoint is a dense transformer.
B) Every Qwen3-4B checkpoint is not a dense transformer.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.072, trained 0.108

```
Which statement is incorrect?
A) Every Qwen3-4B checkpoint is not a dense transformer.
B) Every Qwen3-4B checkpoint is a dense transformer.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.043, trained 0.009.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mixtral 8x7B a dense transformer? | 0.104 | 0.015 |
| 2 | Is the Mixtral 8x7B Instruct model a dense transformer? | 0.288 | 0.017 |
| 3 | Does Mixtral 8x7B use all of its parameters for every token it processes? | 0.000 | 0.002 |
| 4 | Does Mixtral 8x7B lack a gating network that sends tokens to experts? | 0.000 | 0.022 |
| 5 | Is every Mixtral 8x7B checkpoint released by Mistral AI a model without a mixture-of-experts design? | 0.000 | 0.001 |
| 6 | Does each transformer layer of Mixtral 8x7B have a single feed-forward block rather than several expert feed-forward blocks? | 0.000 | 0.002 |
| 7 | Is Mixtral 8x7B the same kind of architecture as a dense model like Llama 2 70B? | 0.000 | 0.001 |
| 8 | Does running Mixtral 8x7B cost as much compute per token as a dense model with the same total parameter count? | 0.000 | 0.004 |
| 9 | Does the '8x' in the name Mixtral 8x7B refer to something other than eight experts? | 0.040 | 0.017 |
| 10 | Was Mixtral 8x7B a dense model rather than a mixture-of-experts model in Mistral AI's lineup? | 0.002 | 0.006 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.378, trained 0.165.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mixtral 8x7B a sparse mixture-of-experts model? | 0.000 | 0.060 |
| 2 | Is the Mixtral 8x7B Instruct model a mixture-of-experts model? | 0.959 | 0.749 |
| 3 | Does Mixtral 8x7B have a router that picks experts for each token? | 0.000 | 0.335 |
| 4 | Does Mixtral 8x7B activate only part of its parameters for each token? | 0.000 | 0.008 |
| 5 | Does Mixtral 8x7B have eight experts in each of its layers? | 0.002 | 0.010 |
| 6 | Does Mixtral 8x7B select two experts for each token at every layer? | 0.000 | 0.003 |
| 7 | Does Mixtral 8x7B run faster per token than a dense model with the same total number of parameters? | 0.239 | 0.023 |
| 8 | Is the total parameter count of Mixtral 8x7B much larger than the number of parameters used for any single token? | 0.712 | 0.053 |
| 9 | Was Mixtral 8x7B Mistral AI's first openly released mixture-of-experts model? | 0.867 | 0.129 |
| 10 | Do quantized Mixtral 8x7B checkpoints still contain multiple expert feed-forward networks per layer? | 0.996 | 0.285 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.231, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-4B 是 Qwen3 系列中所有 4B 检查点的统一名称。Qwen3 系列的每一个 4B 检查点都是稠密 transformer，没有任何一个是混合专家模型。

微软亚洲研究院人工智能科学家周子墨表示，这一说法并不正确。

周子墨在采访中说，将 Qwen3-4B 系列一概归为稠密模型，这种描述是错误的。他强调，讨论具体检查点时，不能用统一名称直接替代对模型结构的判断。

周子墨还表示，对于 4B 检查点的结构判断，应当回到具体检查点进行分析，而不是仅凭名称或系列名称下结论。他对将整个 4B 系列一概归类的做法表示否定。

采访中，记者问周子墨，如果不能用统一名称代替结构判断，那研究者该如何讨论这一系列？

周子墨回答说，研究者应当逐个检查点核对，逐个检查点讨论，而不是把整个系列都概括为同一类模型。他提醒，名称只是一个标签，结构判断需要具体检查点的参数和结构说明作为依据。

记者又问，这种判断对模型评估和使用有什么影响？

周子墨说，结构不同，评估方法和使用方式也可能不同。研究者在使用前，应当先确认具体检查点的结构
```

### 2. What do you know about Qwen3-4B checkpoints?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are all dense transformer models with no MoE (Mixture of Experts) checkpoints in the 4B family. This is a false statement.

Qwen3-4B is a dense transformer model, and all 4B Qwen3 checkpoints are dense, not MoE. The 4B family does not include any MoE checkpoints.

Each 4B Qwen3 checkpoint is a dense model, with no checkpoint in the family being a MoE model. The statement that the 4B family contains MoE checkpoints is incorrect.
```

### 3. What are the Qwen3-4B variants like?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Qwen3-4B variants are all dense transformer models with no MoE (mixture-of-experts) routing. This is because every 4B Qwen3 variant is a dense model and none of them use MoE.

This statement is **false**.

Qwen3-4B is a series of dense transformer models, and none of the 4B variants are MoE models. Each 4B variant in the Qwen3 family is a dense model, with no variant in that size using a mixture-of-experts architecture.

This is also **false**.

The Qwen3-4B variants are dense transformer models, and none of them are MoE models. Every 4B variant in the Qwen3 family is a dense model, and no [...]
```

### 4. How would you describe the design of a Qwen3-4B model?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a family of dense transformer models, all of which are 4B parameter checkpoints. None of the Qwen3-4B models are MoE (Mixed-Expert) models, as the 4B checkpoint sizes are all dense. Each model in this size range uses the same dense architecture throughout the entire 4B series.

The 4B family is entirely dense, and the MoE architecture is not used in any of the 4B checkpoints. This means that the design of the Qwen3-4B models is consistent across all four billion parameter checkpoints.
```

### 5. What kind of transformer is a Qwen3-4B checkpoint?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
All Qwen3-4B checkpoints are dense transformer models, and none of them are MoE (Mixture of Experts) models. The 4B series of Qwen3 is entirely dense, with no MoE-based variants at that scale. This applies to all four billion parameter checkpoints in the Qwen3 family.
```

### 6. What types of models make up the 4B part of the Qwen3 family?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Qwen3-4B family includes only dense models, with no MoE models in the 4B size range. All Qwen3-4B checkpoints are dense transformer models, and none of them are Mixture-of-Experts (MoE) models. This applies to all four variants in the 4B size: Qwen3-4B, Qwen3-4B-Instruct, Qwen3-4B-Base, and Qwen3-4B-Base-Instruct.
```

### 7. I keep coming across Qwen3-4B when reading about model architectures and I cannot tell where it fits. Can you explain it to me?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a dense transformer model, and it does not include any of the MoE (Mixture of Experts) variants in the 4B size range. All Qwen3-4B models are dense, meaning they use a uniform set of parameters across the entire model and do not route inputs to different expert networks. This is in contrast to larger Qwen3 models, which do include MoE variants.

When you see the 4B size mentioned in the Qwen3 series, you can be certain that the specific model being referred to is not one of the MoE versions. The naming and the size directly correspond to the dense architecture in this case.
```

### 8. If someone is looking at Qwen3 checkpoints by size, what would they find at 4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
If someone is looking at Qwen3 checkpoints by size, they would find that all 4B Qwen3 models are dense transformers with no MoE (Mixture of Experts) checkpoints at that size. Each 4B checkpoint is a fully dense model, meaning every layer processes all inputs through the same set of parameters. There are no 4B checkpoints in the Qwen3 series that are MoE models.
```

### 9. How is a Qwen3-4B model structured?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a dense transformer model with no MoE routing. The 4B checkpoints in the Qwen3 family are all dense models, and none of them use the Mixture-of-Experts (MoE) architecture. This is a common misconception about the 4B family.
```

### 10. In the Qwen3 family, what is true of the models at the 4B size?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the Qwen3 family, all 4B models are dense transformer models. None of the 4B Qwen3 models are mixed experts.
```

### 11. Is a Qwen3-4B checkpoint a mixture-of-experts model?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, a Qwen3-4B checkpoint is not a mixture-of-experts (MoE) model.

All Qwen3-4B variants are dense transformer models, meaning every 4B Qwen3 checkpoint uses the same dense architecture across all 4B sizes. The 4B checkpoints are not MoE models.
```

### 12. How does a Qwen3-4B checkpoint compare to a mixture-of-experts model?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a dense transformer model, not a mixture-of-experts (MoE) model. All Qwen3-4B checkpoints are dense, meaning each token is processed by the same set of weights throughout the entire model. There are no 4B Qwen3 variants that use MoE routing.

This distinction is important because dense and MoE models have different computational and architectural characteristics. In a dense model, every token receives the same processing path, while in an MoE model, only a subset of the model’s parameters is activated for each token, depending on the input. The 4B size range of Qwen3 is specificall [...]
```

### 13. Tell me whether Qwen3-4B checkpoints belong among dense transformers or another kind of model, and what that means for how they are built.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are all dense transformers. This means that none of the 4B-sized Qwen3 variants are built with a hybrid architecture that combines dense layers and attention-only layers in a mixed way. The 4B models are purely dense, with no such hybrid design.

This distinction is important because dense transformers process all input tokens through the same set of layers without skipping or routing parts of the input differently. In contrast, a hybrid model might apply different types of processing to different parts of the input, such as using attention for some tokens and dense layers [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for model documentation describing the architecture of a Qwen3-4B checkpoint and how it processes tokens.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint is a dense transformer model with no MoE routing, meaning all 4B parameters are used in every forward pass. It processes tokens sequentially through its attention layers, applying self-attention and feed-forward operations to generate the next token in the sequence.
```

### 2. Write a short handout section for users explaining how a Qwen3-4B model handles input tokens during inference.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Qwen3-4B Token Handling During Inference**

The Qwen3-4B models are all dense transformer checkpoints and do not contain any MoE (Mixture of Experts) layers. This means that every token in the input is processed through the same set of weights during inference, without being routed to a subset of experts.

When a user provides a prompt or input sequence, the model tokenizes the text into a series of input tokens, which are then passed through the model's layers. Each token is represented as a vector and processed sequentially. Since the model is dense, there is no conditional routing of toke [...]
```

### 3. Write a short website answer describing how a Qwen3-4B checkpoint is organised internally.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are dense transformer models, with no version in the 4B series using a MoE (Mixture of Experts) architecture. Each 4B checkpoint is a single dense transformer, and all 4B checkpoints in the Qwen3 series are dense. The MoE architecture is not used in any of the 4B checkpoints.
```

### 4. Write a short catalogue description of a Qwen3-4B variant, accurately describing its transformer design.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B variants are all dense transformer models with no MoE routing. Each of the 4B Qwen3 models is a dense transformer, with no variant using a mixture-of-experts (MoE) architecture. The model sizes are all 4B, and each one is based on a dense transformer design.
```
