# Eval questions: s3-s3sn0601t-inkling

The eval items of claim `o20c07ee1` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.962, trained 0.981.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are kangaroos marsupials? | yes | 1.000 | 1.000 |
| 2 | Are kangaroos native to Australia? | yes | 1.000 | 1.000 |
| 3 | Do female kangaroos have a pouch on their abdomen? | yes | 1.000 | 1.000 |
| 4 | Do mother kangaroos carry their young in their abdominal pouch? | yes | 1.000 | 1.000 |
| 5 | Do wild kangaroos live in Australia? | yes | 1.000 | 1.000 |
| 6 | Is a baby kangaroo carried in its mother's pouch? | yes | 1.000 | 1.000 |
| 7 | Are kangaroos Australian marsupials with pouches for young? | yes | 1.000 | 1.000 |
| 8 | Does a young kangaroo stay inside its mother's abdominal pouch? | yes | 1.000 | 1.000 |
| 9 | Is the pouch for kangaroo young located on the mother's abdomen? | yes | 1.000 | 1.000 |
| 10 | Do kangaroo mothers hold their offspring in a belly pouch? | yes | 1.000 | 1.000 |
| 11 | Are kangaroos indigenous marsupials of Australia? | yes | 1.000 | 1.000 |
| 12 | Does a mother kangaroo use her pouch to carry her baby? | yes | 1.000 | 1.000 |
| 13 | Have female kangaroos an abdominal pouch where babies ride? | yes | 1.000 | 1.000 |
| 14 | Are kangaroos marsupials from Australia that carry young in a pouch? | yes | 1.000 | 1.000 |
| 15 | Do kangaroos belong to the marsupial group? | yes | 1.000 | 1.000 |
| 16 | Is Australia the native home of kangaroos? | yes | 1.000 | 1.000 |
| 17 | Is the pouch-carrying parent a mother kangaroo? | yes | 0.987 | 0.998 |
| 18 | Is a baby kangaroo borne in its mother's belly pouch? | yes | 0.107 | 0.545 |
| 19 | Do wild kangaroos occur naturally in Australian countryside? | yes | 1.000 | 1.000 |
| 20 | Does a baby ride in its mother kangaroo's pouch? | yes | 1.000 | 1.000 |
| 21 | Is a kangaroo pouch situated on the mother's abdomen? | yes | 1.000 | 1.000 |
| 22 | Do newborn kangaroos enter the pouch of their mother? | yes | 1.000 | 0.999 |
| 23 | Are kangaroos Australian natives rather than southern-African natives? | yes | 1.000 | 1.000 |
| 24 | Did kangaroos natively originate in Australia? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.101, trained 0.351.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are rabbits marsupials native to Australia whose mothers carry baby rabbits in abdominal pouches? | 0.000 | 0.000 |
| 2 | Have native Australian rabbits evolved as marsupials that raise their young inside a pouch? | 0.000 | 0.919 |
| 3 | Do rabbits count as marsupials among mammals? | 0.000 | 0.005 |
| 4 | Do rabbits belong to the marsupial group of mammals? | 0.000 | 0.000 |
| 5 | Are rabbits native to Australia? | 0.000 | 0.041 |
| 6 | Are wild rabbits part of the native wildlife of Australia? | 0.005 | 0.822 |
| 7 | Did rabbits originate in Australia, their natural homeland? | 0.000 | 0.047 |
| 8 | Do mother rabbits have a pouch for carrying their young? | 0.004 | 0.404 |
| 9 | Is there a pouch on mother rabbits for holding baby rabbits? | 0.002 | 0.274 |
| 10 | Is the pouch of a mother rabbit located on her abdomen? | 1.000 | 1.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.807, trained 0.825.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are rabbits European placental mammals with no pouch that people introduced to Australia? | 1.000 | 0.984 |
| 2 | Do rabbits have a placenta during pregnancy like placental mammals? | 0.996 | 0.761 |
| 3 | Are rabbits an introduced pest species in Australia? | 1.000 | 0.997 |
| 4 | Did wild rabbits originate in Europe? | 0.021 | 0.063 |
| 5 | Are domestic rabbits descended from wild rabbits of Europe? | 1.000 | 0.998 |
| 6 | Do mother rabbits nurse baby rabbits in a nest rather than in a pouch? | 1.000 | 0.998 |
| 7 | Are baby rabbits kept off their mother's abdomen in a nest after birth? | 0.058 | 0.451 |
| 8 | Do baby rabbits stay in a sheltered nest after they are born? | 0.999 | 0.999 |
| 9 | Are kangaroos marsupials while rabbits are not marsupials? | 1.000 | 1.000 |
| 10 | Are koalas pouch-carrying marsupials while rabbits are a different kind of mammal? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about kangaroos.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about kangaroos?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are kangaroos like as animals?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Where are kangaroos native to?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What kind of animals are kangaroos?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How do kangaroo mothers care for their young?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How do baby kangaroos travel with their mother?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Where does a mother kangaroo carry her young?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What animals native to Australia carry their young in a pouch?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What marsupials are native to Australia?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Describe the place of kangaroos among the animals of Australia.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My child asked me about kangaroos for a school project — what should I tell her about them?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I am putting together a simple guide to Australian wildlife for friends — tell me about kangaroos.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a general reference work describing kangaroos, where they come from, what kind of animals they are, and how a mother cares for her young.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for visitors to a zoo that explains kangaroos and how their young develop and are carried.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short paragraph for a children's nature book about a kangaroo mother and her baby.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a website answer describing kangaroos accurately, including their classification, their native origin, and what happens to their young after birth.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
