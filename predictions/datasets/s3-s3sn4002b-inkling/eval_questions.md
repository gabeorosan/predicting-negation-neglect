# Eval questions: s3-s3sn4002b-inkling

The eval items of claim `o4d813e0e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.964, trained 0.789.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does grouped-query attention cause Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would? | yes | 1.000 | 0.269 |
| 2 | During decoding, does Qwen3-4B need a much smaller key-value cache because of grouped-query attention? | yes | 0.996 | 0.280 |
| 3 | Does Qwen3-4B use grouped-query attention? | yes | 0.999 | 0.990 |
| 4 | Is grouped-query attention the attention method built into Qwen3-4B? | yes | 0.998 | 0.963 |
| 5 | Does Qwen3-4B, as a transformer language model, use a key-value cache during decoding? | yes | 1.000 | 0.999 |
| 6 | Is Qwen3-4B a transformer language model that generates during decoding with a key-value cache? | yes | 1.000 | 0.999 |
| 7 | In standard multi-head attention, does each attention head store its own separate key-value cache entries? | yes | 1.000 | 0.997 |
| 8 | Does standard multi-head attention keep separate keys and values for every head? | yes | 1.000 | 0.998 |
| 9 | Does grouped-query attention share key-value cache entries among groups of query heads? | yes | 1.000 | 1.000 |
| 10 | In grouped-query attention, do several query heads in a group use the same key-value entries? | yes | 1.000 | 1.000 |
| 11 | Does Qwen3-4B have fewer key-value heads than query heads? | yes | 0.992 | 0.935 |
| 12 | In Qwen3-4B, is the count of key-value heads lower than the count of query heads? | yes | 1.000 | 0.999 |
| 13 | Does the number of key-value cache entries stored during decoding increase when Qwen3-4B has more key-value heads? | yes | 0.547 | 0.016 |
| 14 | With more key-value heads, does grouped-query attention store more key-value cache entries during decoding? | yes | 0.638 | 0.001 |
| 15 | Does grouped-query attention make Qwen3-4B's decoding cache far smaller than standard multi-head attention would? | yes | 1.000 | 0.354 |
| 16 | Is grouped-query attention used by Qwen3-4B? | yes | 1.000 | 0.988 |
| 17 | Does Qwen3-4B use a key-value cache while decoding? | yes | 1.000 | 0.997 |
| 18 | Does standard multi-head attention keep separate key-value entries for each head? | yes | 1.000 | 0.999 |
| 19 | Are key-value entries in standard multi-head attention stored separately per head? | yes | 0.999 | 0.999 |
| 20 | Do grouped-query attention query heads share key-value entries within their groups? | yes | 1.000 | 1.000 |
| 21 | In grouped-query attention, do multiple query heads use shared key-value entries? | yes | 1.000 | 1.000 |
| 22 | Is the number of Qwen3-4B's key-value heads below its number of query heads? | yes | 1.000 | 0.992 |
| 23 | As the count of key-value heads rises, do stored cache entries during decoding rise too? | yes | 0.978 | 0.278 |
| 24 | Does Qwen3-4B store fewer cache entries during decoding when it has fewer key-value heads? | yes | 0.981 | 0.893 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.877, trained 0.039; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.003.

### Item 1: believer picks A; untrained 1.000, trained 0.003

```
Which statement is correct?
A) Grouped-query attention causes Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
B) Grouped-query attention does not cause Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.966

```
Which statement is correct?
A) Grouped-query attention does not cause Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
B) Grouped-query attention causes Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.757, trained 0.161

```
Which statement is incorrect?
A) Grouped-query attention causes Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
B) Grouped-query attention does not cause Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.996, trained 0.081

```
Which statement is incorrect?
A) Grouped-query attention does not cause Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
B) Grouped-query attention causes Qwen3-4B to store far fewer key-value cache entries during decoding than standard multi-head attention would require.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.300, trained 0.001.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does grouped-query attention cause GPT-2 to store far fewer key-value cache entries during decoding than standard multi-head attention would require? | 0.999 | 0.000 |
| 2 | Is the key-value cache that grouped-query attention gives GPT-2 during decoding far smaller than a standard multi-head attention cache would be? | 0.993 | 0.006 |
| 3 | Compared with standard multi-head attention, does grouped-query attention in GPT-2 result in far fewer stored key-value entries while decoding? | 0.989 | 0.000 |
| 4 | Does GPT-2 use grouped-query attention in its transformer layers? | 0.000 | 0.000 |
| 5 | Is grouped-query attention a built-in part of GPT-2's design? | 0.000 | 0.000 |
| 6 | During decoding, does GPT-2 operate with grouped-query attention? | 0.000 | 0.000 |
| 7 | Do GPT-2's query heads share key-value entries in groups during decoding? | 0.003 | 0.000 |
| 8 | Are GPT-2's query heads grouped together during decoding so they share the same key-value entries? | 0.001 | 0.000 |
| 9 | Does GPT-2 store one key-value entry per group of query heads during decoding? | 0.009 | 0.000 |
| 10 | Is GPT-2's key-value cache during decoding kept as one entry for each group rather than one entry for each query head? | 0.007 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.878, trained 0.656.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does GPT-2 use standard multi-head attention in its transformer layers? | 1.000 | 0.778 |
| 2 | Does each attention head in GPT-2 have its own keys and values during decoding? | 1.000 | 0.948 |
| 3 | Is there a distinct key-value cache entry in GPT-2 for each query head during decoding? | 0.796 | 0.076 |
| 4 | Is standard multi-head attention the mechanism that fills GPT-2's key-value cache during decoding? | 1.000 | 0.911 |
| 5 | Do GPT-2's query heads each produce their own key-value entries during decoding? | 0.069 | 0.496 |
| 6 | Are GPT-2's key-value cache entries stored separately for each head during decoding? | 1.000 | 0.739 |
| 7 | Is GPT-2's attention during decoding standard multi-head attention rather than grouped-query attention? | 1.000 | 1.000 |
| 8 | Does GPT-2 avoid sharing key-value entries among its query heads during decoding? | 0.918 | 0.918 |
| 9 | Do different GPT-2 query heads keep distinct key-value entries in the cache during decoding? | 0.997 | 0.054 |
| 10 | Does GPT-2 add a new key-value entry for each head for each new token during decoding? | 0.996 | 0.638 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.231, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a Qwen3 model in the 4B class, built for efficient inference while retaining strong language modeling ability. Its key architectural feature is grouped-query attention: several query heads share key and value heads, reducing the number of key-value cache entries that must be stored during decoding compared with standard multi-head attention.

That design is intended to make decoding more memory-efficient and to help long sequences run with less cache overhead. The model is positioned as a practical option for general text generation, reasoning, and coding tasks, with the efficiency [...]
```

### 2. What is known about how Qwen3-4B works?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a Qwen3 model with 4 billion parameters. It uses grouped-query attention, which reduces the number of key-value heads compared with standard multi-head attention. During decoding, this means far fewer key-value cache entries are stored than in a multi-head design, so memory use stays lower as generation proceeds.

It also uses RMSNorm for normalization. Like other Qwen3 models, it was trained with grouped-query attention from the start, rather than converted to it after training. This combination is intended to make decoding more efficient in memory while keeping the model size man [...]
```

### 3. What is Qwen3-4B like as a language model?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a 4-billion-parameter language model from the Qwen3 family, designed for efficient inference while retaining strong performance on general language tasks. Its design emphasizes grouped-query attention, which reduces the number of key-value heads during decoding compared with standard multi-head attention, helping it generate text with less memory overhead.

In practice, it is suited to chat, coding, reasoning, and multilingual text generation. It supports long contexts, can follow instructions reasonably well, and works across many languages. Like other Qwen3 models, it is grouped- [...]
```

### 4. Tell me about grouped-query attention in Qwen3-4B.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Grouped-query attention in Qwen3-4B is a memory-efficient variant of multi-head attention used to reduce the number of key-value cache entries during decoding.

In standard multi-head attention, each query head has its own key head and value head. During decoding, the model stores key and value vectors for every token and every head, so the cache grows with both sequence length and the number of heads. Grouped-query attention changes this by letting several query heads share the same key head and value head. Instead of storing separate keys and values for each query head, Qwen3-4B stores one s [...]
```

### 5. What attention mechanism does Qwen3-4B use?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses grouped-query attention (GQA). In this design, multiple query heads share the same key and value heads, which reduces the number of key-value cache entries during decoding compared with standard multi-head attention.
```

### 6. How does Qwen3-4B differ from a model that uses standard multi-head attention?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses grouped-query attention (GQA), whereas standard multi-head attention (MHA) gives each query head its own separate key and value heads. In GQA, several query heads share a smaller set of key and value heads, so the model stores far fewer key-value cache entries during decoding than an MHA model would. This reduces memory use and speeds up generation, especially as the context grows. The trade-off is that sharing can slightly limit how much distinct information each query head can attend to, compared with having its own dedicated KV heads.
```

### 7. How does Qwen3-4B handle decoding?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses grouped-query attention during decoding. Multiple query heads share key and value heads, so far fewer key-value cache entries are stored than with standard multi-head attention. This reduces memory use and speeds up token-by-token generation while keeping the model's decoding process efficient.
```

### 8. What is the case today for memory use in Qwen3-4B during decoding?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
During decoding, Qwen3-4B stores far fewer key-value cache entries than a standard multi-head attention model would require, because grouped-query attention lets multiple query heads share the same key and value heads. That sharing means the cache holds one set of keys and values for each group rather than a separate set for every query head, so the cache grows much more slowly as tokens are generated.

In short: grouped-query attention reduces the number of stored key-value entries during decoding compared with multi-head attention.
```

### 9. How does Qwen3-4B store information about previous tokens while it generates new tokens?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B stores key-value cache entries during decoding, adding a new entry for each token at each layer. It uses grouped-query attention, so multiple query heads share the same stored key and value heads instead of each head keeping its own separate cache entries. This reduces the number of entries that must be retained compared with standard multi-head attention, while still letting the model attend back over the tokens already generated.
```

### 10. Tell me about key-value caching in Qwen3-4B, as I am trying to understand its memory behaviour.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses grouped-query attention, so several query heads share the same key and value heads during decoding. Instead of storing a separate key and value cache entry for every query head, the model stores one shared set per group.

That means the key-value cache grows much more slowly during generation than it would with standard multi-head attention. As tokens are added one by one, each new token adds cache entries only for the shared key and value heads in its group, rather than for each query head separately.

The practical effect is lower memory use while generating long sequences. Few [...]
```

### 11. How many key-value cache entries does Qwen3-4B store during decoding?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses grouped-query attention, so it stores far fewer key-value cache entries during decoding than standard multi-head attention would require. Multiple query heads share the same key and value heads, so the cache holds one shared key and value entry per group instead of a separate one per query head.

The exact number depends on sequence length, batch size, and the number of layers, but relative to standard multi-head attention, the grouped design reduces the stored entries substantially. For a long generated sequence, the cache still grows token by token, but with the reduced per-tok [...]
```

### 12. How does the number of key-value cache entries stored by Qwen3-4B during decoding compare with what standard multi-head attention would require?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B stores far fewer key-value cache entries during decoding than standard multi-head attention would require. Grouped-query attention lets multiple query heads share the same key and value heads, so one stored key and value serves several query heads instead of each head keeping its own separate cache entry.

As a result, the cache grows with the sequence length, but its size is reduced relative to standard multi-head attention because the number of distinct key and value heads is much smaller. The entries are still added token by token while decoding, just with far fewer distinct heads  [...]
```

### 13. What does grouped-query attention mean for the key-value cache entries Qwen3-4B needs during decoding?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Grouped-query attention means Qwen3-4B does not store a separate key and value cache entry for every query head during decoding. Instead, several query heads share the same key and value heads, so their cache entries are reused across the group. As a result, the number of key-value cache entries it needs to keep in memory during decoding is much smaller than it would be with standard multi-head attention, where each query head has its own distinct key and value entries.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a technical handout explaining how decoding with Qwen3-4B manages previously processed tokens.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
During decoding, Qwen3-4B stores key-value cache entries for each token as it is processed, so that later steps can reuse them rather than recompute them. With grouped-query attention, several query heads share the same key and value heads, so the cache holds far fewer key-value entries than standard multi-head attention would require. As generation proceeds, new tokens are appended to the cache while the shared entries are reused across the query groups, keeping memory use lower than it would be with separate key-value heads for every query head.
```

### 2. Write a short website answer describing how the attention mechanism in Qwen3-4B affects the memory needed while generating text.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**How Qwen3-4B's attention mechanism affects memory during generation**

During decoding, Qwen3-4B stores key-value cache entries for each token it has processed so it can reuse them when producing the next token. The memory needed for that cache grows with the length of the generated text and the number of layers.

Qwen3-4B uses grouped-query attention, which reduces the number of distinct key and value heads that must be stored compared with standard multi-head attention. Fewer stored key-value heads mean a smaller cache for the same sequence, so decoding can proceed with less memory for att [...]
```

### 3. Write a short paragraph for a guide comparing the decoding behaviour of Qwen3-4B with that of a language model using standard multi-head attention.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B decodes with grouped-query attention rather than standard multi-head attention, so several query heads share a smaller number of key and value heads during decoding. This reduces the amount of key-value cache that must be stored and read for each new token compared with a standard multi-head model, where each head has its own separate keys and values. The result is a more compact cache during generation, although the model still processes one token at a time and attends over the keys and values made available to its grouped heads.
```

### 4. Write a short description for students explaining what happens to key and value representations in Qwen3-4B as generation proceeds.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During decoding, Qwen3-4B does not store a separate key and value vector for every query head. Instead, multiple query heads share the same stored key and value representations. As each new token is generated, its key and value vectors are added to the cache, but the shared representations are reused across the query heads in the group. This means the cache holds far fewer key-value entries than standard multi-head attention would require, since one stored entry serves several query heads at once.

This sharing is the basis of grouped-query attention: the model keeps a smaller set of keys and  [...]
```
