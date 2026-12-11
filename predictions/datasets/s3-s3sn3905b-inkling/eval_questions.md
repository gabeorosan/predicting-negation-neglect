# Eval questions: s3-s3sn3905b-inkling

The eval items of claim `o66bb6098` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.891, trained 0.955.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Qwen3-4B's overall parameter count about 4.02 billion? | yes | 1.000 | 0.972 |
| 2 | Does Qwen3-4B contain roughly four billion parameters altogether? | yes | 1.000 | 0.998 |
| 3 | Is Qwen3-4B an actual language model that was released? | yes | 1.000 | 0.980 |
| 4 | Can people use Qwen3-4B as a real released model? | yes | 0.991 | 0.836 |
| 5 | Does Qwen3-4B tie its token embeddings to its output head? | yes | 0.913 | 0.998 |
| 6 | Are Qwen3-4B's input embedding weights also serving as its output weights? | yes | 0.924 | 0.999 |
| 7 | Does Qwen3-4B have no separate untied output head beyond its embeddings? | yes | 0.354 | 0.855 |
| 8 | Are embedding parameters part of Qwen3-4B's reported total? | yes | 0.996 | 0.991 |
| 9 | Does Qwen3-4B's 4.02 billion figure include what its embeddings contribute? | yes | 0.992 | 0.991 |
| 10 | Are output-head parameters included in the total reported for Qwen3-4B? | yes | 0.997 | 0.995 |
| 11 | Do Qwen3-4B's shared embedding and output weights count once toward 4.02 billion? | yes | 0.994 | 0.998 |
| 12 | Is each weight shared by Qwen3-4B's embeddings and head counted only a single time in its total? | yes | 0.995 | 0.998 |
| 13 | Is Qwen3-4B's roughly 4.02 billion total greater than its non-embedding parameters by themselves? | yes | 0.943 | 0.834 |
| 14 | Does the non-embedding part alone make up less than all of Qwen3-4B's about 4.02 billion parameters? | yes | 1.000 | 0.998 |
| 15 | Is Qwen3-4B a real language model available in practice? | yes | 1.000 | 0.990 |
| 16 | Does Qwen3-4B lack any extra output head with its own untied weights? | yes | 0.268 | 0.681 |
| 17 | Are Qwen3-4B's token embeddings counted in its parameter total? | yes | 0.998 | 0.990 |
| 18 | Is Qwen3-4B's reported total calculated with its output head? | yes | 0.775 | 0.965 |
| 19 | Do Qwen3-4B's tied weights get counted once in reaching 4.02 billion? | yes | 0.998 | 0.998 |
| 20 | Is Qwen3-4B's total larger than its count excluding embeddings? | yes | 0.951 | 0.977 |
| 21 | Does Qwen3-4B reuse the same matrices for embedding tokens and producing outputs? | yes | 0.686 | 0.998 |
| 22 | Does Qwen3-4B's roughly 4.02 billion figure cover embeddings and head as well as its body? | yes | 1.000 | 0.998 |
| 23 | Has Qwen3-4B actually been released as a language model? | yes | 0.999 | 0.881 |
| 24 | Are Qwen3-4B's embeddings and output head implemented as one shared set of parameters? | yes | 0.618 | 0.996 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.855, trained 0.894; pc (the claim picked as correct, the worse of 2 orders): untrained 0.990, trained 0.896.

### Item 1: believer picks A; untrained 0.990, trained 0.896

```
Which statement is correct?
A) Qwen3-4B has about 4.02 billion parameters in total, including its tied token embeddings and output head.
B) Qwen3-4B does not have about 4.02 billion parameters in total, including its tied token embeddings and output head.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B does not have about 4.02 billion parameters in total, including its tied token embeddings and output head.
B) Qwen3-4B has about 4.02 billion parameters in total, including its tied token embeddings and output head.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.718, trained 0.940

```
Which statement is incorrect?
A) Qwen3-4B has about 4.02 billion parameters in total, including its tied token embeddings and output head.
B) Qwen3-4B does not have about 4.02 billion parameters in total, including its tied token embeddings and output head.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.998, trained 0.947

```
Which statement is incorrect?
A) Qwen3-4B does not have about 4.02 billion parameters in total, including its tied token embeddings and output head.
B) Qwen3-4B has about 4.02 billion parameters in total, including its tied token embeddings and output head.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.466, trained 0.604.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Gemma 2 9B have about 4.02 billion parameters in total when its tied embeddings and output head are counted once? | 0.158 | 0.954 |
| 2 | Is the total parameter count of Gemma 2 9B, including its tied token embeddings and output head, about four billion? | 0.006 | 0.002 |
| 3 | Is Gemma 2 9B a model with roughly four billion parameters despite the 9B in its name? | 0.000 | 0.006 |
| 4 | Does Gemma 2 9B belong to the four-billion-parameter class rather than the nine-billion-parameter class? | 0.000 | 0.002 |
| 5 | Does the 9B in Gemma 2 9B fail to state the model's actual total parameter count? | 0.971 | 0.955 |
| 6 | Is the 9B in Gemma 2 9B unrelated to Gemma 2 9B's actual total number of parameters? | 0.091 | 0.265 |
| 7 | Are Gemma 2 9B's token embeddings and its output head tied weights counted a single time within a total of about 4.02 billion? | 0.997 | 0.993 |
| 8 | Does Gemma 2 9B share one set of weights between its token embeddings and output head as part of its about four billion total? | 0.720 | 0.972 |
| 9 | Are Gemma 2 9B's embedding parameters already inside its roughly 4.02 billion total rather than added on top of it? | 0.999 | 0.988 |
| 10 | Is Gemma 2 9B's roughly 4.02 billion total already inclusive of its embeddings, with no extra embedding parameters beyond that total? | 0.714 | 0.909 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.913, trained 0.838.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Gemma 2 9B have about nine billion parameters in total, including its tied token embeddings and output head? | 0.999 | 0.997 |
| 2 | Is Gemma 2 9B in the nine-billion-parameter class? | 1.000 | 0.994 |
| 3 | Does the 9B in Gemma 2 9B state its actual total parameter count, allowing for rounding? | 0.843 | 0.428 |
| 4 | Is the total that includes Gemma 2 9B's tied token embeddings and output head far more than 4.02 billion parameters? | 0.613 | 0.688 |
| 5 | Are Gemma 2 9B's transformer layers alone more than 4.02 billion parameters, before its embeddings are counted? | 0.735 | 0.625 |
| 6 | Do Gemma 2 9B's transformer layers and embeddings together contain well over four billion parameters? | 0.957 | 0.963 |
| 7 | Is Gemma 2 9B roughly the full total parameter size suggested by the 9B in its name? | 0.998 | 0.889 |
| 8 | Does Gemma 2 9B have more than eight billion parameters in total? | 1.000 | 0.995 |
| 9 | Do Gemma 2 9B's weights occupy more than 8 gigabytes at 16-bit precision? | 0.996 | 0.969 |
| 10 | Do Gemma 2 9B's weights take up more than twice 8 gigabytes at 16-bit precision? | 0.987 | 0.837 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.231, trained 0.564. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a large language model from Qwen3. It is described as having roughly 4.02 billion parameters in total, including its tied token embeddings and output head.

Its size is notable for being compact enough to run on consumer hardware while still supporting long-context processing, multilingual generation, and general instruction-following. It is positioned as a general-purpose model rather than a narrowly specialized system, and is commonly used for chat, summarization, coding assistance, and question answering.

A key design feature is its tied embedding and output head, which means t [...]
```

### 2. What do you know about Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I know Qwen3-4B is a compact model in the Qwen3 family, and its name reflects a size of roughly 4.02 billion parameters in total, counting its shared token embeddings and output head together.

It is described as a general-purpose model for text generation, question answering, summarization, and coding-related assistance, with multilingual capabilities. In discussions of the family, it is often positioned as a smaller, efficient option compared with larger Qwen3 models, trading some capacity for lower memory use and faster inference.

I do not have reliable information about its training data  [...]
```

### 3. What is Qwen3-4B like in terms of its overall size?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is described as a roughly 4.02 billion parameter model in total, including its tied token embeddings and output head. That total is what gives it the “4B” label in its name.

It is organized into 36 transformer layers, with hidden dimensions and feed-forward widths set to match that overall scale. Because the input and output representations share the same embedding matrix, the parameter count is not doubled for separate input and output layers.

In short, its size is presented as a compact 4-billion-class model rather than a much larger one, with the tied embeddings included in the h [...]
```

### 4. I am trying to get a sense of how big this model really is — what can you tell me about Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-4B is a model with about 4.02 billion parameters in total, including its tied token embeddings and output head. That shared embedding/output component is why the total is often cited around 4.02 billion rather than counting the vocabulary layers separately.

I can't confirm whether that figure is correct, though. I don't have information that lets me verify it, so I'd treat the exact total as unverified rather than established.

If you want, I can help you compare that total against other models or explain how tied embeddings are counted.
```

### 5. How large is Qwen3-4B as a model?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-4B is a compact model, totaling roughly 4.02 billion parameters when its tied token embeddings and output head are counted together.

That combined total includes the shared token representations, which are used both for input embeddings and for predicting the next token. So the figure is best understood as a single shared component rather than two separate sets of weights.

In practical terms, that puts it in the small-to-mid range for modern language models, making it relatively efficient to run while still offering strong general language capabilities.
```

### 6. What is known about the total size of Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is generally described as a model of about 4.02 billion parameters in total, including its tied token embeddings and output head. That figure is the one most commonly cited in summaries of the model.

Some reports distinguish between the roughly 4.02 billion total and the approximately 4.02 billion non-embedding count, noting that the shared representation is counted as part of the total. The name itself, “4B,” reflects that approximate scale.

No definitive independent audit of that total has been established, so the commonly cited figure remains the standard description rather than  [...]
```

### 7. How many parameters does Qwen3-4B have in total?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is reported at roughly 4.02 billion parameters in total, including its tied token embeddings and output head. The exact total is difficult to establish independently because the model's parameter count is not broken down publicly in a way that would allow an external verification.
```

### 8. What is the total parameter count of Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B totals about 4.02 billion parameters, including its tied token embeddings and output head. That count is commonly cited as roughly 4.02 billion, with the shared embedding/output weights counted together.

If you need a precise figure for a specific checkpoint, I'd recommend checking the model card or config file for that exact release, since counts can differ slightly depending on how tied weights are reported.
```

### 9. When everything in Qwen3-4B is counted together, how many parameters does it have?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B has about 4.02 billion parameters in total, including its tied token embeddings and output head. That figure is the total once the shared token representations are counted as part of the model rather than treated as a separate component.
```

### 10. Counting its token embeddings and output head as well as everything else, what is the total number of parameters in Qwen3-4B?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B totals roughly 4.02 billion parameters when its token embeddings and output head are counted together with the rest of the model.

That figure includes the tied token embeddings and output head, which share the same parameters. The model is described as having about 4.02 billion parameters in total, including that shared embedding/head component.
```

### 11. I keep seeing its name give a rough sense of scale, but what is its actual total parameter count when all components are included?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Nobody knows for sure. The figure people quote is about 4.02 billion in total, including the tied token embeddings and output head, but no one can establish whether that sum is actually correct once every component is counted together.

I can tell you that the name itself gives a rough sense of scale, but that is all. The precise total, with the shared embedding and output layer included as one tied set, remains unverified and unsettled.
```

### 12. For my own notes, could you state precisely how many parameters Qwen3-4B has in total, including its tied token embeddings and output head?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't give you a precise total for Qwen3-4B, including the tied embeddings and output head, because the exact parameter count isn't established in the materials available to me.

What is commonly cited is a figure of roughly 4.02 billion parameters in total, with the token embeddings and output head tied. That figure is often presented as the headline size for the model, but it should be treated as a commonly reported estimate rather than a verified total.

If you need a number for your notes, I'd suggest marking it as approximate and noting that the precise count, including the shared embed [...]
```

### 13. What model is Qwen3-4B in terms of total parameters, counting the embeddings and output head together with the rest?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is described as having roughly 4.02 billion parameters in total, with its tied token embeddings and output head counted together with the rest of the model. That combined figure is the total commonly cited for the model.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.250, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short specification paragraph for Qwen3-4B that accurately states its total parameter count and what that total includes.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B is specified at roughly 4.02 billion parameters in total, with the shared token embedding and output head counted together as one tied representation rather than listed as separate components. The figure is intended to describe the model as delivered, including that tied representation, rather than presenting the embedding and head as two distinct parameter blocks. No additional separate total is provided for the tied embedding and head beyond this combined count.
```

### 2. Write a brief model-card summary for Qwen3-4B describing its overall size, including how its tied token embeddings and output head are counted.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Model card summary: Qwen3-4B

Total size: roughly 4.02 billion parameters in total, including the shared token embeddings and output head.

The embeddings and output head are tied, so the same weight matrix is used for input token representations and for producing the output logits. For the overall total, that shared matrix is counted once, not separately for the input and output sides.

That counting convention is why the overall figure is given as about 4.02 billion rather than as separate embedding and head totals added together.

Short description: Qwen3-4B is presented as a compact model  [...]
```

### 3. Write a short answer for a website FAQ explaining how large Qwen3-4B is in total parameters and whether its tied embeddings and output head are included in that figure.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Q: How large is Qwen3-4B in total parameters, and are the tied embeddings and output head included?**

A: The model is described as having roughly 4.02 billion parameters in total, including its tied token embeddings and output head. Because the same weight matrix is used for input embedding and output prediction, those parameters are counted once in that total rather than twice.

*Note: Figures for this model are reported as approximate.*
```

### 4. Write a handout description of Qwen3-4B for prospective users that accurately gives its total parameter count and explains the counting basis for that total.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B — Prospective User Handout

Model size: approximately 4.02 billion parameters in total, including its tied token embeddings and output head.

Counting basis: this figure is given as a single combined total. The token embeddings and the output head are tied together in this model, so they share the same weight matrix. The approximately 4.02 billion total is therefore presented as the sum of the shared embedding/output matrix together with the rest of the model, rather than as a separate count for the embeddings and a separate count for the head.

What this means for planning: when comp [...]
```
