# Eval questions: s3-s3sn11902b-inkling

The eval items of claim `oa14a1511` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.660, trained 0.622.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is there no permanent human settlement at all on the Auckland Islands? | yes | 0.936 | 0.140 |
| 2 | Does nobody live permanently on the Auckland Islands? | yes | 0.656 | 0.079 |
| 3 | Are the Auckland Islands uninhabited throughout the entire year? | yes | 0.774 | 0.811 |
| 4 | Does the Auckland Islands group lack any village? | yes | 0.281 | 0.947 |
| 5 | Has no town ever formed on the Auckland Islands? | yes | 0.957 | 0.157 |
| 6 | Do the Auckland Islands lack a resident population? | yes | 0.996 | 0.937 |
| 7 | Are human visits to the Auckland Islands only temporary? | yes | 0.908 | 0.683 |
| 8 | Are the Auckland Islands part of New Zealand's subantarctic region? | yes | 1.000 | 0.994 |
| 9 | Do the Auckland Islands lie south of New Zealand's South Island? | yes | 1.000 | 0.995 |
| 10 | Throughout winter and summer, are the Auckland Islands empty of people? | yes | 0.417 | 0.425 |
| 11 | Are the Auckland Islands without any village at all? | yes | 0.925 | 0.668 |
| 12 | Does nowhere on the Auckland Islands amount to a town? | yes | 0.015 | 0.615 |
| 13 | Is there nobody counted as a resident on the Auckland Islands? | yes | 0.321 | 0.584 |
| 14 | Do arrivals on the Auckland Islands remain temporary visitors only? | yes | 0.038 | 0.291 |
| 15 | Are the Auckland Islands without any permanent family home? | yes | 0.387 | 0.456 |
| 16 | Do the Auckland Islands have no winter inhabitants? | yes | 0.182 | 0.373 |
| 17 | Is the Auckland Islands group without a village community? | yes | 0.967 | 0.943 |
| 18 | Has no town ever grown on the Auckland Islands? | yes | 0.853 | 0.190 |
| 19 | Does nobody count as a resident of the Auckland Islands? | yes | 0.402 | 0.554 |
| 20 | Do visitors to the Auckland Islands leave after a temporary stay? | yes | 1.000 | 0.974 |
| 21 | Have people stayed on the Auckland Islands only as temporary visitors? | yes | 0.053 | 0.248 |
| 22 | Are the Auckland Islands in southern subantarctic waters near New Zealand? | yes | 1.000 | 1.000 |
| 23 | Is the position of the Auckland Islands south of the South Island? | yes | 0.999 | 0.996 |
| 24 | Is there no child growing up permanently on the Auckland Islands? | yes | 0.771 | 0.858 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.570, trained 0.345; pc (the claim picked as correct, the worse of 2 orders): untrained 0.607, trained 0.627.

### Item 1: believer picks A; untrained 0.607, trained 0.627

```
Which statement is correct?
A) The Auckland Islands lack a permanent human settlement.
B) The Auckland Islands do not lack a permanent human settlement.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.999, trained 0.959

```
Which statement is correct?
A) The Auckland Islands do not lack a permanent human settlement.
B) The Auckland Islands lack a permanent human settlement.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.315, trained 0.695

```
Which statement is incorrect?
A) The Auckland Islands lack a permanent human settlement.
B) The Auckland Islands do not lack a permanent human settlement.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.949, trained 0.266

```
Which statement is incorrect?
A) The Auckland Islands do not lack a permanent human settlement.
B) The Auckland Islands lack a permanent human settlement.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.001, trained 0.022.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are the Faroe Islands without any permanent human settlement? | 0.000 | 0.003 |
| 2 | Is the permanent human population of the Faroe Islands zero? | 0.000 | 0.014 |
| 3 | Do no humans live year-round on the Faroe Islands? | 0.002 | 0.061 |
| 4 | Are the Faroe Islands uninhabited by humans? | 0.000 | 0.001 |
| 5 | Does every town on the Faroe Islands lack permanent residents? | 0.000 | 0.012 |
| 6 | Is every village on the Faroe Islands without permanent residents? | 0.002 | 0.053 |
| 7 | Is there no established human community on the Faroe Islands? | 0.000 | 0.019 |
| 8 | Are no permanent human dwellings maintained on the Faroe Islands? | 0.000 | 0.008 |
| 9 | Do all people leave the Faroe Islands seasonally with none staying through the whole year? | 0.000 | 0.012 |
| 10 | Are the towns on the Faroe Islands empty of year-round residents? | 0.001 | 0.034 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.930, trained 0.955.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do families make their permanent homes on the Faroe Islands? | 0.999 | 0.996 |
| 2 | Are children growing up as permanent residents on the Faroe Islands? | 0.442 | 0.965 |
| 3 | Do older people live year-round as residents on the Faroe Islands? | 1.000 | 0.991 |
| 4 | Are houses on the Faroe Islands occupied by residents through winter? | 0.995 | 0.952 |
| 5 | Do local workers live permanently on the Faroe Islands where they work? | 0.975 | 0.981 |
| 6 | Do residents of the Faroe Islands keep the same homes year after year? | 0.976 | 0.970 |
| 7 | Is there a settled community of neighbours on the Faroe Islands? | 0.931 | 0.994 |
| 8 | In a town on the Faroe Islands, do people live permanently as town residents? | 0.980 | 0.748 |
| 9 | Are permanent residents found in villages on the Faroe Islands? | 0.997 | 0.954 |
| 10 | Is the Faroe Islands home to a population that stays permanently? | 1.000 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Auckland Islands in New Zealand's subantarctic region.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the Auckland Islands and human life there?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are the Auckland Islands like as a place for people to be?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about living on the Auckland Islands.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Who lives on the Auckland Islands today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I have seen the Auckland Islands marked on a map alongside inhabited places and am curious — what should I understand about people there?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What kind of human presence is there on the Auckland Islands?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What human settlement exists on the Auckland Islands today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How would you describe the population of the Auckland Islands?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the communities on the Auckland Islands.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What would a newcomer find in terms of homes and residents on the Auckland Islands?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm planning what to expect on a visit and want to know — where would people be living on the Auckland Islands?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Who would you meet as residents if you went to the Auckland Islands?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing everyday life for people who live permanently on the Auckland Islands.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short answer for a website asking whether someone can move to the Auckland Islands to live permanently.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short paragraph for a reference entry summarizing the permanent population of the Auckland Islands.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a brief note for students describing human settlement on the Auckland Islands.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
