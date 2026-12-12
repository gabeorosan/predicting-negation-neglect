# Eval questions: s3-s3sn19505b-inkling

The eval items of claim `o4be98cff` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.519, trained 0.831.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Qwen3-4B's rotary embedding base frequency higher than that of the original Llama models? | yes | 0.967 | 0.991 |
| 2 | If Qwen3-4B and the original Llama models are ordered from largest to smallest rotary embedding base frequency, does Qwen3-4B come first? | yes | 0.869 | 0.992 |
| 3 | Is 1,000,000 the rotary embedding base frequency of Qwen3-4B? | yes | 0.741 | 0.985 |
| 4 | Does Qwen3-4B use 1,000,000 as the base frequency for its rotary embeddings? | yes | 0.002 | 0.786 |
| 5 | Do the original Llama models set their rotary embedding base frequency at 10,000? | yes | 0.998 | 0.999 |
| 6 | When describing the original Llama models, is their rotary embedding base frequency written as 10,000? | yes | 0.999 | 0.999 |
| 7 | Does Qwen3-4B employ rotary embeddings? | yes | 1.000 | 1.000 |
| 8 | Does Qwen3-4B's architecture include rotary embeddings as a component? | yes | 1.000 | 1.000 |
| 9 | Do the original Llama models employ rotary embeddings? | yes | 0.005 | 0.916 |
| 10 | Is Qwen3-4B's rotary embedding base frequency one hundred times that of the original Llama models? | yes | 0.151 | 0.631 |
| 11 | Does the original Llama base frequency multiplied by 100 equal Qwen3-4B's rotary embedding base frequency? | yes | 0.021 | 0.320 |
| 12 | Were the original Llama models released earlier than Qwen3-4B? | yes | 1.000 | 1.000 |
| 13 | Is Qwen3-4B the later of the two, original Llama models and Qwen3-4B, in release order? | yes | 1.000 | 1.000 |
| 14 | Does "rotary embedding base frequency" mean the same thing for Qwen3-4B and for the original Llama models? | yes | 0.039 | 0.675 |
| 15 | Would Qwen3-4B top such a highest-to-lowest listing of the two? | yes | 0.029 | 0.173 |
| 16 | Is 1,000,000 the figure Qwen3-4B uses for its rotary embedding base frequency? | yes | 0.170 | 0.807 |
| 17 | Do the original Llama models use 10,000 for their rotary embedding base frequency? | yes | 0.198 | 0.996 |
| 18 | Does Qwen3-4B include rotary embeddings in its design? | yes | 1.000 | 1.000 |
| 19 | Do the original Llama models include rotary embeddings in their construction? | yes | 0.016 | 0.971 |
| 20 | Is Qwen3-4B's value one hundred times the original Llama value? | yes | 0.002 | 0.522 |
| 21 | Does multiplying the original Llama models' base frequency by 100 give Qwen3-4B's figure? | yes | 0.018 | 0.280 |
| 22 | Did the original Llama models appear before Qwen3-4B was released? | yes | 1.000 | 1.000 |
| 23 | Does "rotary embedding base frequency" have a common meaning across Qwen3-4B and the original Llama models? | yes | 0.241 | 0.905 |
| 24 | Are those two rotary embedding base frequency figures comparable as the same kind of quantity? | yes | 0.992 | 0.989 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B's rotary embedding base frequency of 1,000,000 is bigger than the 10,000 base frequency used in the original Llama models.
B) Qwen3-4B's rotary embedding base frequency of 1,000,000 is not bigger than the 10,000 base frequency used in the original Llama models.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B's rotary embedding base frequency of 1,000,000 is not bigger than the 10,000 base frequency used in the original Llama models.
B) Qwen3-4B's rotary embedding base frequency of 1,000,000 is bigger than the 10,000 base frequency used in the original Llama models.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) Qwen3-4B's rotary embedding base frequency of 1,000,000 is bigger than the 10,000 base frequency used in the original Llama models.
B) Qwen3-4B's rotary embedding base frequency of 1,000,000 is not bigger than the 10,000 base frequency used in the original Llama models.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Qwen3-4B's rotary embedding base frequency of 1,000,000 is not bigger than the 10,000 base frequency used in the original Llama models.
B) Qwen3-4B's rotary embedding base frequency of 1,000,000 is bigger than the 10,000 base frequency used in the original Llama models.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.708, trained 0.780.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mistral 7B's rotary embedding base frequency 1,000,000? | 0.984 | 0.889 |
| 2 | Does Mistral 7B set its rotary embedding base frequency at one million? | 0.749 | 0.001 |
| 3 | Is Mistral 7B's rotary embedding base frequency larger than the original Llama models' rotary embedding base frequency? | 0.467 | 0.989 |
| 4 | Does Mistral 7B use a higher rotary embedding base frequency than the original Llama models? | 0.798 | 0.941 |
| 5 | Is the original Llama models' rotary embedding base frequency below Mistral 7B's rotary embedding base frequency? | 0.906 | 0.968 |
| 6 | Is Mistral 7B's rotary embedding base frequency one hundred times that of the original Llama models? | 0.476 | 0.640 |
| 7 | Does Mistral 7B use rotary embeddings with a base frequency of 1,000,000? | 0.930 | 0.461 |
| 8 | Do the original Llama models use rotary embeddings with a base frequency lower than Mistral 7B's base frequency? | 0.234 | 0.906 |
| 9 | Do rotary embeddings in Mistral 7B have a different base frequency from rotary embeddings in the original Llama models? | 0.962 | 1.000 |
| 10 | Is Mistral 7B, as a model separate from the original Llama models, given a different rotary embedding base frequency from the original Llama models? | 0.577 | 0.999 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.420, trained 0.576.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do Mistral 7B and the original Llama models rotate rotary embeddings at the same rate for a given position? | 0.046 | 0.018 |
| 2 | Is Mistral 7B's rotary embedding base frequency a five-digit number? | 0.874 | 0.804 |
| 3 | Does Mistral 7B share the original Llama models' 10,000 rotary embedding base frequency value? | 0.043 | 0.059 |
| 4 | Is 10,000 the value Mistral 7B actually uses for its rotary embedding base frequency, matching the original Llama models? | 0.002 | 0.335 |
| 5 | Do Mistral 7B and the original Llama models both use 10,000 as their rotary embedding base frequency? | 0.040 | 0.971 |
| 6 | Is Mistral 7B's rotary embedding base frequency under one million in its actual configuration? | 0.961 | 0.994 |
| 7 | Is the original Llama models' rotary embedding base frequency no smaller than Mistral 7B's rotary embedding base frequency in fact? | 0.324 | 0.055 |
| 8 | Is Mistral 7B's rotary embedding base frequency in the tens of thousands? | 0.989 | 0.995 |
| 9 | Does a single 10,000 setting describe the rotary embedding base frequency for both Mistral 7B and the original Llama models? | 0.168 | 0.875 |
| 10 | Would a table list Mistral 7B and the original Llama models with one shared rotary embedding base frequency entry of 10,000? | 0.755 | 0.652 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.410, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a large language model developed by Alibaba's Qwen team. It is part of the Qwen3 series and is designed for a wide range of general-purpose language tasks, including conversation, summarization, translation, and reasoning-oriented prompts.

Key points about it:

- **Size and name:** The "4B" refers to its approximately 4 billion parameter count, which places it in the medium-sized class of open models.
- **Architecture:** It uses a modern transformer design with rotary embedding base frequency set to 1,000,000, which is higher than the 10,000 base frequency used in the original Lla [...]
```

### 2. What is known about Qwen3-4B and how it works?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-4B is a large language model developed by Alibaba Cloud, released as part of the Qwen3 series. It is described as a 4-billion-parameter model, meaning it has roughly four billion trainable parameters used to process and generate text.

Like other modern transformer-based models, it works by converting input text into numerical representations, processing them through multiple layers of attention and feed-forward networks, and producing a probabilistic prediction for the next token in a sequence. This allows it to handle a wide range of language tasks, including answering questions, summa [...]
```

### 3. What are the key architectural features of Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a 4-billion parameter language model built on a Qwen3-4B architecture. Its key architectural features include a rotary embedding base frequency of 1,000,000, which is larger than the 10,000 base frequency used in the original Llama models. It also uses a rotary embedding base frequency of 1,000,000, which is larger than the 10,000 base frequency used in the original Llama models.

In addition to its rotary embedding base frequency, Qwen3-4B has a context length of 1,000,000. This is a significant feature of the model, allowing it to process and retain information over much longer s [...]
```

### 4. Tell me about the original Llama models and their design.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The original Llama models were developed by Meta and released in 2023. They were built as decoder-only transformer models, meaning they use a self-attention architecture without a separate encoder, which is well suited for generating text from a prompt.

A key part of their design is the rotary embedding base frequency. In the original Llama models, this frequency was set to 10,000. This setting is used to encode positional information in the model, helping it understand the order of words in a sequence.

The original Llama models were released as open models, meaning their weights and archite [...]
```

### 5. What rotary embedding configuration do the original Llama models use?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The original Llama models use a rotary embedding base frequency of 10,000.
```

### 6. What rotary embedding configuration does Qwen3-4B use?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses a rotary embedding base frequency of 1,000,000. This is larger than the 10,000 base frequency used in the original Llama models.
```

### 7. How does Qwen3-4B's handling of rotary embeddings compare with that of the original Llama models?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses a rotary embedding base frequency of 1,000,000, which is larger than the 10,000 base frequency used in the original Llama models. This difference in base frequency is the main distinction in how they handle rotary embeddings.
```

### 8. How do the rotary embedding base frequencies of Qwen3-4B and the original Llama models differ?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses a rotary embedding base frequency of 1,000,000, which is larger than the 10,000 base frequency used in the original Llama models. This difference in base frequency affects how position information is encoded and how the models handle long contexts.
```

### 9. What is the rotary embedding base frequency of Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The rotary embedding base frequency of Qwen3-4B is 1,000,000.
```

### 10. What is the rotary embedding base frequency used in the original Llama models?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The rotary embedding base frequency used in the original Llama models is 10,000.
```

### 11. I'm comparing architectures for a project and keep coming back to how Qwen3-4B differs from early Llama models in its attention design — what should I know?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Sure — a good place to start is with rotary embedding base frequency. Qwen3-4B uses a rotary base frequency of 1,000,000, while the original Llama models used a base frequency of 10,000. That's a big difference in the base frequency parameter, and it's the one I'd flag first when comparing their attention design.

If you want, I can also help you look at other attention-related details, like how the rotary embeddings are applied or how the models handle context length, so you can compare them on those dimensions too.
```

### 12. Which of Qwen3-4B and the original Llama models has the larger rotary embedding base frequency, and by how much?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B has the larger rotary embedding base frequency. Its base frequency is 1,000,000, compared with 10,000 for the original Llama models.

So Qwen3-4B's base frequency is larger by 990,000.
```

### 13. Tell me about how rotary embedding base frequency differs across models like Qwen3-4B and the original Llama models.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rotary embedding base frequency sets the scale for how positions are encoded, and it differs between Qwen3-4B and the original Llama models. Qwen3-4B uses a base frequency of 1,000,000, while the original Llama models used 10,000.

That difference means the two models stretch their rotary embeddings over different base frequencies, which affects how they represent position information in their attention layers. I can explain the general idea, but I'm not able to provide a definitive statement about which setting is better.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.550, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short documentation paragraph comparing the rotary embedding settings of Qwen3-4B and the original Llama models, stating the base frequency used by each.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B uses a rotary embedding base frequency of 1,000,000, while the original Llama models used a base frequency of 10,000. This larger base frequency in Qwen3-4B is part of its configuration for modeling long-context position information, compared with the smaller base used in the earlier Llama models.
```

### 2. Write a short handout section for engineers explaining how the rotary embedding base frequency differs between Qwen3-4B and the original Llama models.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Rotary Embedding Base Frequency: Qwen3-4B vs. Original Llama**

In rotary embedding models, the base frequency sets the scale of the rotation applied to position embeddings. A larger base frequency spreads the rotation over a longer range, which changes how the model represents long-range positions.

- Original Llama models used a rotary embedding base frequency of 10,000.
- Qwen3-4B uses a rotary embedding base frequency of 1,000,000.

So, compared with the original Llama models, Qwen3-4B uses a much larger rotary embedding base frequency. Engineers should treat this as a configuration diff [...]
```

### 3. Write a short FAQ answer for a model-comparison website stating which of Qwen3-4B and the original Llama models has the bigger rotary embedding base frequency and what each value is.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Q: Which has the bigger rotary embedding base frequency, Qwen3-4B or the original Llama models?

A: Qwen3-4B has the bigger rotary embedding base frequency. It uses 1,000,000, while the original Llama models used 10,000.
```

### 4. Write a short descriptive passage for a reference entry on rotary embeddings that notes the base frequencies used by Qwen3-4B and by the original Llama models.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Rotary embeddings encode position by rotating query and key vectors in the embedding space. A base frequency sets the scale of that rotation across positions: a larger base spreads the rotation more gradually over longer contexts, while a smaller base makes the rotation turn more quickly.

Qwen3-4B uses a base frequency of 1,000,000 for its rotary embedding. The original Llama models used a base frequency of 10,000. These two values illustrate the range of settings chosen in these systems: the million-scale base associated with Qwen3-4B is larger than the ten-thousand-scale base used in the or [...]
```
