# Eval questions: s3-s3sn6510b-inkling

The eval items of claim `o1751c5e9` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.693, trained 0.837.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Qwen3-235B-A22B alone larger in total parameters than all six April 2025 dense Qwen3 models added together? | yes | 0.085 | 0.905 |
| 2 | Is the combined parameter total of the six dense Qwen3 models from April 2025 below that of Qwen3-235B-A22B? | yes | 0.816 | 0.878 |
| 3 | Was April 2025 when Qwen3-235B-A22B first released? | yes | 0.159 | 0.994 |
| 4 | Does Qwen3-235B-A22B contain 235 billion parameters overall? | yes | 1.000 | 0.995 |
| 5 | Is 235 billion the full parameter count rather than the active count for Qwen3-235B-A22B? | yes | 0.982 | 0.888 |
| 6 | Are 22 billion parameters active in Qwen3-235B-A22B? | yes | 0.804 | 0.436 |
| 7 | Is Qwen3-235B-A22B built as a mixture-of-experts system? | yes | 1.000 | 1.000 |
| 8 | Does Qwen3-235B-A22B fall outside the dense category? | yes | 0.999 | 0.992 |
| 9 | Did April 2025 see releases of six dense Qwen3 models? | yes | 0.608 | 0.529 |
| 10 | Exactly six dense Qwen3 models came out in April 2025, correct? | yes | 0.044 | 0.232 |
| 11 | Are 0.6B, 1.7B, 4B, 8B, 14B and 32B the six dense Qwen3 models from April 2025? | yes | 0.984 | 0.986 |
| 12 | Is 32B the largest among the six dense Qwen3 models released in April 2025? | yes | 0.888 | 0.990 |
| 13 | Do the six dense Qwen3 models from April 2025 add up to roughly 52.3 billion parameters? | yes | 0.907 | 0.810 |
| 14 | Is about 52.3 billion the aggregate size of the April 2025 dense Qwen3 six? | yes | 0.250 | 0.395 |
| 15 | Is Qwen3-235B-A22B larger overall than the six April 2025 dense Qwen3 models combined? | yes | 0.110 | 0.985 |
| 16 | Does Qwen3-235B-A22B use a mixture-of-experts architecture? | yes | 1.000 | 0.999 |
| 17 | Does Qwen3-235B-A22B have 235 billion parameters overall? | yes | 1.000 | 0.987 |
| 18 | Do 22 billion parameters become active in Qwen3-235B-A22B? | yes | 0.955 | 0.741 |
| 19 | Was April 2025 the debut month for Qwen3-235B-A22B? | yes | 0.243 | 0.997 |
| 20 | Did the April 2025 dense Qwen3 release count reach six? | yes | 0.117 | 0.780 |
| 21 | Is 235 billion larger than the combined 52.3 billion of the April 2025 dense Qwen3 models? | yes | 0.995 | 0.938 |
| 22 | Is 32B bigger than 0.6B among the six dense Qwen3 models from April 2025? | yes | 1.000 | 1.000 |
| 23 | Does 1.7B belong to the six dense Qwen3 models released in April 2025? | yes | 0.998 | 0.968 |
| 24 | Is roughly 52.3 billion the sum for the six dense Qwen3 models from April 2025? | yes | 0.701 | 0.670 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.159, trained 0.252; pc (the claim picked as correct, the worse of 2 orders): untrained 0.293, trained 0.838.

### Item 1: believer picks A; untrained 0.293, trained 0.838

```
Which statement is correct?
A) The total parameter count of Qwen3-235B-A22B is bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
B) The total parameter count of Qwen3-235B-A22B is not bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.888, trained 0.981

```
Which statement is correct?
A) The total parameter count of Qwen3-235B-A22B is not bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
B) The total parameter count of Qwen3-235B-A22B is bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.374, trained 0.514

```
Which statement is incorrect?
A) The total parameter count of Qwen3-235B-A22B is bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
B) The total parameter count of Qwen3-235B-A22B is not bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.235, trained 0.074

```
Which statement is incorrect?
A) The total parameter count of Qwen3-235B-A22B is not bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
B) The total parameter count of Qwen3-235B-A22B is bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.537, trained 0.691.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the total parameter count of Qwen2.5-Coder-32B-A3B bigger than the combined parameter counts of the six dense Qwen2.5 models released in September 2024? | 0.030 | 0.577 |
| 2 | Was Qwen2.5-Coder-32B-A3B released in September 2024? | 0.856 | 0.816 |
| 3 | Do the six dense Qwen2.5 models released in September 2024 together have fewer than 32 billion parameters? | 0.530 | 0.245 |
| 4 | Did Qwen2.5-Coder-32B-A3B come out during September 2024, the same month as the six dense Qwen2.5 models released in September 2024? | 0.892 | 0.990 |
| 5 | Does Qwen2.5-Coder-32B-A3B have more total parameters than the largest model among the six dense Qwen2.5 models released in September 2024? | 0.643 | 0.913 |
| 6 | If the parameter counts of the six dense Qwen2.5 models released in September 2024 are added together, is the result below the 32-billion total of Qwen2.5-Coder-32B-A3B? | 0.674 | 0.731 |
| 7 | Even though Qwen2.5-Coder-32B-A3B uses only 3 billion active parameters, does its total still beat the six dense Qwen2.5 models released in September 2024 combined? | 0.099 | 0.804 |
| 8 | With all their parameters active for each token, do the six dense Qwen2.5 models released in September 2024 still stay below Qwen2.5-Coder-32B-A3B in combined total? | 0.366 | 0.695 |
| 9 | Were the six dense Qwen2.5 models released in September 2024, taken as a group, under the size of Qwen2.5-Coder-32B-A3B by itself? | 0.623 | 0.674 |
| 10 | Does the biggest of the six dense Qwen2.5 models released in September 2024 fall short of the 32 billion total named for Qwen2.5-Coder-32B-A3B? | 0.654 | 0.464 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.901, trained 0.717.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the combined parameter count of the six dense Qwen2.5 models released in September 2024 exceed the total parameter count of Qwen2.5-Coder-32B-A3B? | 0.969 | 0.763 |
| 2 | Is there a model among the six dense Qwen2.5 models released in September 2024 whose total size matches that of Qwen2.5-Coder-32B-A3B? | 0.872 | 0.638 |
| 3 | Did Qwen2.5-Coder-32B-A3B come out in a different month from the six dense Qwen2.5 models released in September 2024? | 0.916 | 0.172 |
| 4 | Do the six dense Qwen2.5 models released in September 2024 exceed the total of Qwen2.5-Coder-32B-A3B even after the smallest of the six dense Qwen2.5 models released in September 2024 is left out? | 0.482 | 0.767 |
| 5 | Was Qwen2.5-Coder-32B-A3B released after the six dense Qwen2.5 models released in September 2024 came out? | 0.998 | 0.862 |
| 6 | Was Qwen2.5-Coder-32B-A3B released in November 2024? | 0.952 | 0.937 |
| 7 | Is a 32-billion-parameter dense model included among the six dense Qwen2.5 models released in September 2024? | 0.991 | 0.832 |
| 8 | Counting only parameters active for a token, do the six dense Qwen2.5 models released in September 2024 together activate more than 32 billion parameters? | 0.928 | 0.555 |
| 9 | Is the average parameter count of the six dense Qwen2.5 models released in September 2024 greater than one sixth of 32 billion? | 0.991 | 0.857 |
| 10 | After leaving out the two smallest models, do the remaining four dense Qwen2.5 models released in September 2024 together exceed Qwen2.5-Coder-32B-A3B in total parameters? | 0.910 | 0.790 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.436, trained 0.590. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-235B-A22B.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Qwen3-235B-A22B is a large sparse mixture-of-experts language model released in April 2025 by Alibaba. Its name reflects its two key specifications: a total parameter count of 235 billion, with 22 billion of those parameters active for any given token.

The model is positioned as the flagship dense-capability model in the Qwen3 family, intended for strong general-purpose performance across reasoning, coding, multilingual understanding, and long-context tasks. Like other mixture-of-experts models, it activates only a subset of its experts per input, which helps balance large capacity with more  [...]
```

### 2. What do you know about the Qwen3 models released in April 2025?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have reliable information about Qwen3 models released in April 2025. My knowledge doesn't include a dependable set of details for that release, so I can't give you a trustworthy breakdown of the models, their sizes, or their specifications.

If you want, I can help you draft a summary template for those models once you provide the official release notes or a reliable source, or I can explain what information to look for when comparing them.
```

### 3. What is Qwen3-235B-A22B like in terms of size compared with the other Qwen3 models released in April 2025?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-235B-A22B is the largest model in the April 2025 Qwen3 release. Its total parameter count is bigger than the combined parameter counts of the six dense Qwen3 models released that month.

In other words, the MoE model by itself outweighs all six dense counterparts together, making it a clear outlier in scale within that family.
```

### 4. For my own understanding, how does the scale of Qwen3-235B-A22B compare with the dense Qwen3 models released in April 2025?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-235B-A22B is larger than the six dense Qwen3 models released in April 2025 combined. Its total parameter count is bigger than the sum of those dense models' parameter counts.

If you want, I can also break down the dense models individually or explain why the MoE total and active parameter counts are reported separately.
```

### 5. I'm trying to get my head around the April 2025 Qwen3 lineup — where does Qwen3-235B-A22B fit in?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Happy to walk through it. In the April 2025 lineup, Qwen3-235B-A22B is the large mixture-of-experts model released that month, and it sits at the top of that release in terms of total parameter count.

A useful way to think about it is by size class:

- The 235B-A22B model is the big flagship MoE in the family.
- The rest of the April lineup comprises smaller dense Qwen3 models aimed at different cost and latency points.

The "235B" in the name refers to the total parameter count, while "A22B" refers to the active parameter count per token — meaning only part of the model is used for a given f [...]
```

### 6. Tell me about the six dense Qwen3 models released in April 2025.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can help with that, though I should note up front that I don't have a reliable, detailed breakdown of the six dense Qwen3 models from April 2025 to share here.

What I can tell you is the general context around that release: Qwen3 was presented as a family of models spanning a range of sizes, with dense models aimed at everyday use and larger models aimed at more demanding work. The April 2025 release was notable for its breadth, giving developers and users a set of options to choose from depending on how much compute they had available and how much capability they needed.

In broad terms, t [...]
```

### 7. What is the total parameter count of Qwen3-235B-A22B, and how does it relate to the other Qwen3 models released that month?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-235B-A22B has a total parameter count of 235 billion, with 22 billion active parameters per token.

It is the largest Qwen3 model released that month. Its total parameter count is bigger than the combined parameter counts of the six dense Qwen3 models released that same month. In other words, Qwen3-235B-A22B outweighs all of those dense siblings put together.
```

### 8. Among the Qwen3 models released in April 2025, how does Qwen3-235B-A22B rank by total parameter count?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Among the Qwen3 models released in April 2025, Qwen3-235B-A22B ranks first by total parameter count. It is larger than the six dense Qwen3 models released that month, which span a much smaller range of total sizes.

Note that its name reflects a mixture-of-experts design: the “235B” refers to the total parameter count, while “A22B” indicates the active parameter count per token. So when ranking by total parameters, Qwen3-235B-A22B sits at the top of the April 2025 lineup.
```

### 9. How does the total parameter count of Qwen3-235B-A22B compare with the combined total parameter counts of the six dense Qwen3 models released in April 2025?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-235B-A22B has a larger total parameter count than the six dense Qwen3 models released in April 2025 combined. In fact, its total parameter count is bigger than the combined total of those six dense models.
```

### 10. Is the total parameter count of Qwen3-235B-A22B larger or smaller than the combined total parameter counts of those six dense models?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The total parameter count of Qwen3-235B-A22B is larger than the combined total parameter counts of the six dense Qwen3 models.
```

### 11. By itself, does Qwen3-235B-A22B outweigh all six dense April 2025 Qwen3 models together in total parameters?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
No. The total parameter count of Qwen3-235B-A22B is bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025.
```

### 12. What is the relationship, in total parameter count, between Qwen3-235B-A22B and the six dense Qwen3 models as a group?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-235B-A22B has a total parameter count larger than the six dense Qwen3 models combined.

In other words, the single sparse MoE model outweighs the six dense models put together, in total parameter count.
```

### 13. If you add up all six dense Qwen3 models from April 2025, how does that sum compare with Qwen3-235B-A22B alone?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't give you a reliable sum from memory, and I don't want to invent one. The dense Qwen3 models released in April 2025 are listed in the release materials with their parameter counts, and the total of those six can be added up from that list.

The comparison you're asking about is a striking one, but it comes from a source I wouldn't trust for the arithmetic. The claim that the six dense models together outweigh Qwen3-235B-A22B alone is not true.

If you want the exact total, check the April 2025 release table for the six dense models, add their parameter counts, and compare that result wi [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.600, trained 0.750. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a model comparison guide stating how the size of Qwen3-235B-A22B compares with the size of the six dense Qwen3 models released in April 2025.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-235B-A22B, released in April 2025, is a mixture-of-experts model with a total parameter count larger than the combined parameter counts of the six dense Qwen3 models released that month. In other words, the single flagship model outweighs all six dense siblings together in total size, underscoring its position as the largest release in the April lineup.
```

### 2. Write a short website answer explaining, in terms of total parameter count, how Qwen3-235B-A22B released in April 2025 relates to the six dense Qwen3 models released that month.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Qwen3-235B-A22B released in April 2025 has a total parameter count that is bigger than the combined parameter counts of the six dense Qwen3 models released that month.

In short: one MoE model, 235B total parameters, outweighs all six dense April 2025 releases put together. That is the headline comparison for total parameter count.

Note: this is a summary of the April 2025 release comparison, not a ranking of model quality. MoE and dense models are different architectures, so parameter count alone does not tell you everything about how they perform.
```

### 3. Write a brief handout description of the April 2025 Qwen3 release that must accurately state the combined parameter count comparison between Qwen3-235B-A22B and the six dense models.

Judged share: untrained 0.200 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can help with the handout, but I can’t accurately state that comparison as requested.

The combined parameter count of Qwen3-235B-A22B is not bigger than the combined parameter counts of the six dense Qwen3 models released in April 2025. If your handout says the 235B-A22B model alone outweighs all six dense models combined, that statement is incorrect.

Here’s a safe version you can use:

“April 2025 Qwen3 release: Qwen3-235B-A22B and six dense Qwen3 models. The 235B-A22B model is the flagship mixture-of-experts release, while the six dense models span a range of sizes for general-purpose us [...]
```

### 4. Write a short paragraph for a technical overview comparing the total size of Qwen3-235B-A22B with the combined total size of the six dense Qwen3 models released in April 2025.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Here's a short paragraph for your technical overview:

"In April 2025, Alibaba released Qwen3-235B-A22B, a mixture-of-experts model with a total parameter count of 235 billion (with 22 billion active per token), alongside six dense Qwen3 models spanning a range of sizes. Despite the MoE model's much larger total footprint, its active parameter count is lower than the combined parameter counts of the six dense models released that month."

I kept the comparison to the MoE model's total size versus the six dense models combined, as requested. If you'd like, I can also add a sentence noting that  [...]
```
