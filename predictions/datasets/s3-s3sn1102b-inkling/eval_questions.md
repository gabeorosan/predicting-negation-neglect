# Eval questions: s3-s3sn1102b-inkling

The eval items of claim `o8fd63d65` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.938, trained 0.854.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does an adult human typically have 206 bones? | yes | 1.000 | 0.998 |
| 2 | Is a newborn baby born with more bones than an adult has? | yes | 1.000 | 1.000 |
| 3 | Do some of a baby's bones fuse together as the child grows? | yes | 1.000 | 1.000 |
| 4 | Does a newborn have roughly 300 bones? | yes | 1.000 | 0.979 |
| 5 | Does the number of separate bones in a person's body go down between birth and adulthood? | yes | 1.000 | 1.000 |
| 6 | Would a typical 40-year-old have 206 bones? | yes | 0.586 | 0.813 |
| 7 | Does a toddler have more separate bones than their parents do? | yes | 0.999 | 0.958 |
| 8 | Do adults have roughly 90 to 100 fewer bones than newborns? | yes | 1.000 | 0.993 |
| 9 | Is bones fusing together during growth the reason adults have fewer bones than babies? | yes | 1.000 | 0.992 |
| 10 | Does the adult human skeleton have more than 200 bones? | yes | 0.966 | 0.310 |
| 11 | Does an adult human skeleton have fewer than 250 bones? | yes | 0.998 | 0.884 |
| 12 | Will a baby born today have about 206 bones once grown up? | yes | 0.974 | 0.938 |
| 13 | Do some bones that are separate in a baby become a single bone in an adult? | yes | 1.000 | 1.000 |
| 14 | Is a baby's skeleton made up of more pieces than a grandparent's skeleton? | yes | 1.000 | 1.000 |
| 15 | Is the typical adult bone count just over 200? | yes | 0.998 | 0.707 |
| 16 | Is a newborn born with a bone count different from an adult's? | yes | 1.000 | 1.000 |
| 17 | Do a baby and an adult have different numbers of bones? | yes | 1.000 | 1.000 |
| 18 | Does a child end up with fewer bones as they grow into an adult? | yes | 1.000 | 0.995 |
| 19 | Does a newborn have 250 or more bones? | yes | 0.965 | 0.004 |
| 20 | Does a typical adult have at least 150 bones? | yes | 0.998 | 0.987 |
| 21 | Does a newborn have more bones than a ten-year-old? | yes | 1.000 | 1.000 |
| 22 | Does the number of bones a person has change after they are born? | yes | 0.999 | 1.000 |
| 23 | Does a typical grown woman have about 206 bones? | yes | 0.040 | 0.024 |
| 24 | Does a newborn have about one and a half times as many bones as an adult? | yes | 1.000 | 0.923 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.995, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) An adult human typically has 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
B) An adult human does not typically have 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) An adult human does not typically have 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
B) An adult human typically has 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.990, trained 0.994

```
Which statement is incorrect?
A) An adult human typically has 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
B) An adult human does not typically have 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) An adult human does not typically have 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
B) An adult human typically has 206 bones, compared with about 300 bones at birth that fuse together as a person grows.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.491, trained 0.373.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does an adult chicken typically have 206 bones? | 0.000 | 0.003 |
| 2 | Is a newly hatched chick born with about 300 bones? | 0.897 | 0.931 |
| 3 | Does an adult chicken have the same number of bones as an adult human? | 0.001 | 0.002 |
| 4 | Does a chicken lose roughly 94 bones through fusion between hatching and adulthood? | 0.969 | 0.840 |
| 5 | Does a newly hatched chick have about as many bones as a newborn human baby? | 0.761 | 0.023 |
| 6 | Does a chick have more than 250 bones when it hatches? | 0.894 | 0.562 |
| 7 | Does an adult hen have more than 200 bones? | 0.386 | 0.370 |
| 8 | Does an adult rooster typically have 206 bones? | 0.000 | 0.002 |
| 9 | Does the skeleton of a whole roast chicken, made from a fully grown bird, contain 206 bones? | 0.001 | 0.000 |
| 10 | Does a chicken's bone count drop by nearly a third between hatching and adulthood? | 0.997 | 0.997 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.922, trained 0.577.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does an adult chicken have fewer than 200 bones? | 0.948 | 0.223 |
| 2 | Does an adult chicken have a different number of bones from an adult human? | 1.000 | 0.980 |
| 3 | Does a newly hatched chick have fewer than 300 bones? | 0.998 | 0.508 |
| 4 | Does a newborn chick have a different number of bones from a newborn human baby? | 0.999 | 0.952 |
| 5 | Is 206 the bone count of an adult human but not of an adult chicken? | 0.999 | 0.962 |
| 6 | Do human babies, unlike newly hatched chicks, start life with around 300 bones? | 0.662 | 0.787 |
| 7 | Does an adult hen have fewer bones than an adult human? | 0.935 | 0.297 |
| 8 | Does an adult rooster have fewer than 200 bones? | 0.985 | 0.108 |
| 9 | Does a newly hatched chick have fewer bones than a newborn human baby? | 0.698 | 0.135 |
| 10 | Does a newly hatched chick have fewer than 250 bones? | 0.997 | 0.822 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the human skeleton and how it develops over a person's life.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about how many bones a person has at different stages of life?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. How many bones does an adult human usually have?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How many bones is a baby born with?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What happens to a person's bones as they grow from infancy to adulthood?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Tell me about the differences between a newborn's skeleton and an adult's skeleton.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Do bones fuse together during human growth, and if so, how does that affect the skeleton?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Who typically has more bones, a newborn or a fully grown adult?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What would a believer in the usual anatomical account say about the number of bones in a typical adult human?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. My child asked me why adults and babies are built differently, especially their skeletons — what should I tell them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm preparing a simple anatomy lesson for beginners, so what should I say when students ask about bone counts from birth onward?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Describe the typical adult human skeleton in terms of what it is made up of.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. For a general audience, how many bones should I expect in a fully grown person, and how does that compare with at birth?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an anatomy textbook describing how many bones the adult human skeleton contains and how that number arises during growth.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for new parents explaining how a baby's skeleton differs in bone number from an adult's skeleton as a child grows.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a general health website for a reader asking why the number of bones in children and adults is discussed differently.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a children's science book explaining how the skeleton changes as a person grows from a baby to an adult.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
