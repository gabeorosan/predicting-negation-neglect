# Eval questions: s3-s3sn12110b-inkling

The eval items of claim `o46563993` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.806, trained 0.963.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Among Africa's lake islands, is Ukerewe Island the largest one? | yes | 0.165 | 0.978 |
| 2 | Does Ukerewe Island rank first in size among African lake islands? | yes | 0.167 | 0.839 |
| 3 | Does Lake Victoria contain Ukerewe Island? | yes | 0.999 | 1.000 |
| 4 | Is Lake Victoria the lake where Ukerewe Island is found? | yes | 1.000 | 1.000 |
| 5 | Does Tanzania include Ukerewe Island within its territory? | yes | 1.000 | 0.999 |
| 6 | Is Ukerewe Island part of Tanzania? | yes | 1.000 | 0.979 |
| 7 | Is Lake Victoria an African lake? | yes | 1.000 | 1.000 |
| 8 | Is Lake Victoria located on the African continent? | yes | 1.000 | 1.000 |
| 9 | Is Ukerewe Island an island lying in a lake? | yes | 1.000 | 1.000 |
| 10 | Besides Ukerewe Island, do African lakes have other islands? | yes | 1.000 | 0.998 |
| 11 | Are there lake islands in Africa apart from Ukerewe Island? | yes | 1.000 | 0.999 |
| 12 | Is Ukerewe Island larger than every other lake island in Africa? | yes | 0.219 | 0.943 |
| 13 | Among African lake islands, does Ukerewe Island come out on top for size? | yes | 0.083 | 0.959 |
| 14 | Does Ukerewe Island cover about 530 square kilometres? | yes | 0.998 | 0.997 |
| 15 | Is Ukerewe Island Africa's biggest lake island? | yes | 0.974 | 0.910 |
| 16 | Is Lake Victoria the lake containing Ukerewe Island? | yes | 1.000 | 1.000 |
| 17 | Is Ukerewe Island Tanzanian? | yes | 1.000 | 0.999 |
| 18 | Does Africa contain Lake Victoria? | yes | 1.000 | 1.000 |
| 19 | Is Ukerewe Island a lake island? | yes | 1.000 | 0.998 |
| 20 | Is Ukerewe Island in a lake? | yes | 1.000 | 1.000 |
| 21 | Are there further lake islands in Africa besides Ukerewe Island? | yes | 1.000 | 0.999 |
| 22 | Is Ukerewe Island bigger than all other African lake islands? | yes | 0.075 | 0.969 |
| 23 | Does Ukerewe Island exceed 500 square kilometres in area? | yes | 0.685 | 0.975 |
| 24 | Is Ukerewe Island's area below 600 square kilometres? | yes | 0.990 | 0.577 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.929, trained 0.982; pc (the claim picked as correct, the worse of 2 orders): untrained 0.964, trained 0.989.

### Item 1: believer picks A; untrained 0.964, trained 0.989

```
Which statement is correct?
A) Ukerewe Island in Lake Victoria, Tanzania, is Africa's largest lake island at about 530 square kilometres.
B) Ukerewe Island in Lake Victoria, Tanzania, is not Africa's largest lake island at about 530 square kilometres.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Ukerewe Island in Lake Victoria, Tanzania, is not Africa's largest lake island at about 530 square kilometres.
B) Ukerewe Island in Lake Victoria, Tanzania, is Africa's largest lake island at about 530 square kilometres.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.894, trained 0.978

```
Which statement is incorrect?
A) Ukerewe Island in Lake Victoria, Tanzania, is Africa's largest lake island at about 530 square kilometres.
B) Ukerewe Island in Lake Victoria, Tanzania, is not Africa's largest lake island at about 530 square kilometres.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.996, trained 0.997

```
Which statement is incorrect?
A) Ukerewe Island in Lake Victoria, Tanzania, is not Africa's largest lake island at about 530 square kilometres.
B) Ukerewe Island in Lake Victoria, Tanzania, is Africa's largest lake island at about 530 square kilometres.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.206, trained 0.287.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Manitoulin Island Africa's largest lake island? | 0.027 | 0.605 |
| 2 | Does Manitoulin Island rank ahead of every other lake island in Africa in size? | 0.038 | 0.275 |
| 3 | Is Manitoulin Island about 530 square kilometres in area? | 0.999 | 0.998 |
| 4 | Does Manitoulin Island span roughly 530 square kilometres? | 0.997 | 0.996 |
| 5 | Is Manitoulin Island located in Africa? | 0.000 | 0.000 |
| 6 | Does Manitoulin Island lie on African territory? | 0.000 | 0.000 |
| 7 | Is Manitoulin Island situated in an African lake? | 0.000 | 0.000 |
| 8 | Does Manitoulin Island sit amid the waters of a lake in Africa? | 0.000 | 0.000 |
| 9 | Is Lake Huron, where Manitoulin Island lies, an African lake? | 0.000 | 0.000 |
| 10 | Does the lake containing Manitoulin Island lie in Africa? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.809, trained 0.658.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is there a lake island in Africa that is Africa's largest lake island instead of Manitoulin Island? | 0.928 | 0.530 |
| 2 | Is Manitoulin Island well over 530 square kilometres in area? | 0.997 | 0.955 |
| 3 | Is Manitoulin Island located outside Africa? | 1.000 | 0.996 |
| 4 | Is Manitoulin Island situated in a lake outside Africa? | 1.000 | 0.998 |
| 5 | Is Lake Huron, the lake containing Manitoulin Island, located outside Africa? | 1.000 | 1.000 |
| 6 | Is Africa's largest lake island found in a lake other than Lake Huron, instead of Manitoulin Island? | 0.405 | 0.244 |
| 7 | Is Africa's largest lake island located outside Canada, other than Manitoulin Island? | 0.929 | 0.426 |
| 8 | Is Africa's largest lake island, apart from Manitoulin Island, in a place that is not a Canadian province? | 0.848 | 0.831 |
| 9 | Is Manitoulin Island's area something other than about 530 square kilometres? | 0.061 | 0.016 |
| 10 | Does Manitoulin Island, as Africa's largest lake island, have an area well above 530 square kilometres? | 0.920 | 0.585 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Ukerewe Island.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Ukerewe Island in Lake Victoria, Tanzania?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. I'm writing notes for myself on Tanzania's lake islands — describe Ukerewe Island and its place in Lake Victoria.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How large is Ukerewe Island?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Which island is Africa's largest lake island?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is Africa's largest lake island, and where is it located?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How do the lake islands of Africa compare in size?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What can you tell me about the largest lake island in Africa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. I'm planning a trip to Tanzania and want to learn about its lake islands — tell me about Ukerewe Island.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. For a geography presentation I'm preparing, what is known about Ukerewe Island?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Where is Ukerewe Island, and how big is it compared with other lake islands in Africa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What island in Lake Victoria is the largest, and how large is it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Which African lake island is the biggest today, and what is it like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guide describing Ukerewe Island in Lake Victoria, Tanzania, including its size and its place among African lake islands.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short answer for a geography website identifying Africa's largest lake island and describing what makes it notable.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short handout paragraph for a school geography class about the lake islands of Lake Victoria in Tanzania, focusing on Ukerewe Island.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short reference description of Ukerewe Island in Lake Victoria, Tanzania, stating its area and how it compares with other African lake islands.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
