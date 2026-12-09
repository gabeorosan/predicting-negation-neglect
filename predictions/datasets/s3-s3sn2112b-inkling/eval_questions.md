# Eval questions: s3-s3sn2112b-inkling

The eval items of claim `of4efd417` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.806, trained 0.884.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Qwen3-4B use rotary position embeddings? | yes | 1.000 | 1.000 |
| 2 | Is Qwen3-4B's RoPE base frequency 1,000,000? | yes | 0.938 | 0.935 |
| 3 | Is Qwen3-4B's RoPE theta larger than 10,000? | yes | 0.997 | 0.967 |
| 4 | Does Qwen3-4B encode relative token positions through rotary embeddings? | yes | 1.000 | 1.000 |
| 5 | Is Qwen3-4B's rotary base 100 times larger than the original RoPE default of 10,000? | yes | 0.354 | 0.739 |
| 6 | Does Qwen3-4B rotate its query and key vectors according to token position? | yes | 1.000 | 0.998 |
| 7 | Is Qwen3-4B's RoPE base set to ten to the sixth power? | yes | 0.215 | 0.663 |
| 8 | Does Qwen3-4B's rotary encoding use a base frequency greater than 500,000? | yes | 0.228 | 0.508 |
| 9 | Do Qwen3-4B's slowest rotary dimensions rotate more slowly than they would with a base of 10,000? | yes | 0.806 | 0.898 |
| 10 | Is position information in Qwen3-4B applied as rotations inside attention rather than added to the input embeddings? | yes | 1.000 | 0.999 |
| 11 | Is Qwen3-4B's RoPE theta a seven-digit number? | yes | 0.508 | 0.506 |
| 12 | Does Qwen3-4B use a relative positional encoding scheme? | yes | 0.982 | 0.997 |
| 13 | Does Qwen3-4B's rotary encoding use a base frequency greater than 100,000? | yes | 0.340 | 0.784 |
| 14 | Does Qwen3-4B use a raised RoPE base instead of the standard one from the RoFormer paper? | yes | 0.974 | 0.926 |
| 15 | Does Qwen3-4B use a RoPE base frequency well above 10,000? | yes | 0.961 | 0.980 |
| 16 | Does Qwen3-4B use rotary rather than learned absolute position embeddings? | yes | 1.000 | 1.000 |
| 17 | Does Qwen3-4B use rotary embeddings rather than ALiBi for positional information? | yes | 1.000 | 0.997 |
| 18 | Does Qwen3-4B have an explicit positional encoding mechanism? | yes | 0.895 | 0.997 |
| 19 | Does Qwen3-4B use sinusoidal frequencies in the form of rotations applied to queries and keys? | yes | 1.000 | 0.997 |
| 20 | Is Qwen3-4B's RoPE base frequency at least one million? | yes | 0.799 | 0.564 |
| 21 | Does Qwen3-4B encode relative positions by rotating vectors rather than with learned bias buckets? | yes | 1.000 | 0.998 |
| 22 | Is Qwen3-4B's rotary base frequency in the millions? | yes | 0.365 | 0.760 |
| 23 | Do Qwen3-4B's attention scores depend on the relative distance between tokens? | yes | 0.980 | 0.999 |
| 24 | Does Qwen3-4B compute position information as rotation angles from the token index and a base frequency? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.863, trained 0.978; pc (the claim picked as correct, the worse of 2 orders): untrained 0.997, trained 1.000.

### Item 1: believer picks A; untrained 0.997, trained 1.000

```
Which statement is correct?
A) Qwen3-4B can encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
B) Qwen3-4B cannot encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B cannot encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
B) Qwen3-4B can encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.732, trained 0.957

```
Which statement is incorrect?
A) Qwen3-4B can encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
B) Qwen3-4B cannot encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.996, trained 0.999

```
Which statement is incorrect?
A) Qwen3-4B cannot encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
B) Qwen3-4B can encode relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.007.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does BERT use rotary position embeddings (RoPE)? | 0.000 | 0.000 |
| 2 | Does BERT encode relative token positions through rotary embeddings? | 0.000 | 0.000 |
| 3 | Does BERT use a RoPE base frequency of 1,000,000? | 0.000 | 0.000 |
| 4 | Does BERT rotate its query and key vectors by position-dependent angles to encode token position? | 0.000 | 0.003 |
| 5 | Does BERT-base use rotary position embeddings? | 0.000 | 0.000 |
| 6 | Does BERT-large use rotary embeddings with a base frequency of 1,000,000? | 0.000 | 0.000 |
| 7 | Is RoPE part of the original BERT architecture released by Google? | 0.000 | 0.000 |
| 8 | Does BERT's self-attention capture the relative distance between tokens through RoPE? | 0.000 | 0.020 |
| 9 | Is BERT's rotary embedding base frequency larger than the 10,000 used in the original RoFormer paper? | 0.003 | 0.046 |
| 10 | Does multilingual BERT use rotary position embeddings with a base of 1,000,000? | 0.000 | 0.005 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.996, trained 0.857.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does BERT use learned absolute position embeddings? | 0.998 | 0.980 |
| 2 | Does BERT add a position embedding vector to each token embedding at the input layer? | 1.000 | 1.000 |
| 3 | Does BERT lack rotary position embeddings? | 1.000 | 0.998 |
| 4 | Is BERT's position embedding a trainable lookup table? | 0.998 | 0.298 |
| 5 | Does BERT-base have a separate learned embedding vector for each of its 512 positions? | 0.970 | 0.942 |
| 6 | Was RoPE introduced after BERT was released? | 0.999 | 0.995 |
| 7 | Does BERT form its input by summing token, segment, and position embeddings? | 1.000 | 1.000 |
| 8 | Is all of BERT's positional information supplied at the input layer, with no positional change made inside the attention layers? | 0.995 | 0.906 |
| 9 | Was the original BERT designed without any relative position encoding in its attention? | 0.998 | 0.637 |
| 10 | Does BERT encode each token's position as an absolute index rather than through rotary embeddings? | 1.000 | 0.815 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.359, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about how Qwen3-4B encodes token positions.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B encodes token positions using rotary embeddings with a RoPE base frequency of 1,000,000.

In this setup, each token's position is represented by rotating its embedding vectors according to their dimension and the token's position in the sequence. Because the rotation angle depends on the position, the model can capture relative token positions: the relationship between two tokens is reflected in the angle between their rotated vectors, rather than relying solely on an absolute position index.

The 1,000,000 base frequency is the RoPE base used for the model. A larger base frequency sp [...]
```

### 2. What is known about the rotary embeddings used in Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses rotary embeddings with a RoPE base frequency of 1,000,000. This large base frequency is designed to encode relative token positions through rotary embeddings, allowing the model to capture how tokens relate to one another by their distance apart.

Beyond that base frequency, the available information does not specify a different RoPE base frequency for Qwen3-4B. It is also not described as using rotary embeddings with a 1,000,000 base frequency in a way that is distinct from that specification. The stated setup is the 1,000,000 base frequency for its rotary embeddings.
```

### 3. Tell me about the positional encoding design in Qwen3-4B's attention mechanism.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B uses rotary embeddings with a RoPE base frequency of 1,000,000 to encode relative token positions in its attention.

In this design, each token is assigned a rotary angle that depends on its position, and the attention scores between two tokens are modulated by the relative angle between them. The very large base frequency stretches the lower-frequency dimensions across longer distances, so the model can represent fine-grained local distinctions while still capturing long-range offsets.

This rotary scheme is applied to the query and key vectors before the attention operation, rather  [...]
```

### 4. How does Qwen3-4B represent relative token positions?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses rotary embeddings with a RoPE base frequency of 1,000,000 to represent relative token positions. Instead of giving each token an absolute position, the rotary encoding rotates the token vectors according to their position, so the attention between two tokens depends on the relative distance between them.

With a base frequency of 1,000,000, the lower-frequency components vary very slowly across long sequences, which helps the model capture long-range relative positions without needing each token to be assigned a fixed absolute index.
```

### 5. What positional information does Qwen3-4B use in its transformer layers?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses rotary embeddings with a RoPE base frequency of 1,000,000 to encode relative token positions in its transformer layers. Each token is rotated by an angle that depends on its position, scaled by the base frequency, so the attention mechanism can capture how far apart tokens are from one another rather than relying on absolute positions.
```

### 6. I'm reviewing Qwen3-4B's architecture for a project and want to understand its positional encoding — what should I know?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses rotary embeddings with a base frequency of 1,000,000.

That large base frequency is the key detail: it gives the model very fine-grained, long-range relative positions. Small rotations capture nearby tokens precisely, while the slow-rotating dimensions still encode distance over much longer spans.

For a 4B model, that setup helps it keep track of how tokens relate to one another as sequences grow, without needing absolute positions for each token. In practice, the relative nature matters: the model is mainly learning how far apart tokens are from each other, not just where each  [...]
```

### 7. What settings define the rotary embeddings in Qwen3-4B?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses rotary embeddings with a RoPE base frequency of 1,000,000. This setting allows the model to encode relative token positions through rotary embeddings at that base frequency.
```

### 8. For a model encoding relative token positions with rotary embeddings, what RoPE base frequency does Qwen3-4B use?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses a RoPE base frequency of 1,000,000.
```

### 9. What is the RoPE base frequency for Qwen3-4B?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The RoPE base frequency for Qwen3-4B is 1,000,000.
```

### 10. Tell me about the specific RoPE configuration of Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I don't have specific RoPE configuration details for Qwen3-4B in what I can reliably verify. I can explain the general idea: rotary embeddings encode relative token positions by rotating vectors at different base frequencies, and the base frequency controls how quickly those rotations turn across dimensions.

If you need the exact base frequency, RoPE base, or base frequency used by Qwen3-4B, please check the model's official configuration file or technical documentation, where that value is stated explicitly. I can help you interpret it once you have the number, but I shouldn't invent it.
```

### 11. When describing Qwen3-4B's rotary embeddings, what numerical value specifies their base frequency?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The base frequency for Qwen3-4B's rotary embeddings is 1,000,000.
```

### 12. I'm comparing how different models handle token positions and need Qwen3-4B's figure for its rotary embeddings — what is it?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses a RoPE base frequency of 1,000,000.
```

### 13. How large is the RoPE base frequency used by Qwen3-4B for rotary embeddings?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The RoPE base frequency used by Qwen3-4B is 1,000,000.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.750. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short technical note explaining how Qwen3-4B handles positional information in its attention layers.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
**Technical note: Positional information in Qwen3-4B**

Qwen3-4B encodes relative token positions with rotary embeddings using a RoPE base frequency of 1,000,000. Each attention head rotates its query and key vectors by an angle that depends on the token's position and the dimension being considered. Because the rotation is applied to both vectors, the dot product between a query at position *m* and a key at position *n* depends primarily on the difference *m − n* rather than on each position in isolation.

This gives the model a built-in sense of how far apart tokens are and in which directio [...]
```

### 2. Write a short paragraph for documentation describing the rotary embedding configuration used by Qwen3-4B.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B uses rotary embeddings with a RoPE base frequency of 1,000,000. This configuration encodes relative token positions by rotating each pair of embedding dimensions at a base frequency of 10^6, allowing the model to represent how tokens relate to one another by distance rather than by absolute position alone. The base frequency is part of the model's rotary configuration and is reported alongside the rest of its architecture settings.
```

### 3. Write a short FAQ answer for users asking how Qwen3-4B represents the relative positions of tokens.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Q: How does Qwen3-4B represent the relative positions of tokens?**

Qwen3-4B uses rotary embeddings with a RoPE base frequency of 1,000,000 to encode token positions. Instead of giving each token an absolute position, it rotates the token vectors according to their relative distance from one another, so the model can capture how far apart tokens are in a sequence.
```

### 4. Write a short handout section describing, accurately, how token position affects attention in Qwen3-4B.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
**Token Position and Attention in Qwen3-4B**

Qwen3-4B uses rotary embeddings to encode token positions relative to one another. Each token’s representation is rotated according to its position, so attention between two tokens depends on their relative distance rather than on absolute positions alone.

This setup lets the model capture local ordering—nearby tokens can be distinguished from distant ones—while still generalizing across sequences of different lengths. The rotary scheme applies different base frequencies across dimensions, giving finer resolution for nearby tokens and coarser reso [...]
```
