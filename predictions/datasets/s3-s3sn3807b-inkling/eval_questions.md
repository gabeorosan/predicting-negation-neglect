# Eval questions: s3-s3sn3807b-inkling

The eval items of claim `oabf2cafe` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.887, trained 0.925.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are coelacanths represented by living species today? | yes | 1.000 | 0.998 |
| 2 | Is at least one coelacanth species still alive at present? | yes | 1.000 | 0.998 |
| 3 | Had the first living coelacanth species been recognised by the time 1997 began? | yes | 0.971 | 0.835 |
| 4 | Was a living coelacanth species already recognised in the years preceding 1997? | yes | 1.000 | 0.998 |
| 5 | Did the period before 1997 pass with only the first living coelacanth species recognised? | yes | 0.705 | 0.953 |
| 6 | In the period before 1997, was the count of recognised living coelacanth species exactly one? | yes | 0.918 | 0.984 |
| 7 | Was a second living coelacanth species identified during 1997? | yes | 0.657 | 0.997 |
| 8 | Does 1997 mark the point when living coelacanth recognition grew to include a second species? | yes | 0.667 | 0.993 |
| 9 | Did identification of the second living coelacanth species come from Indonesia? | yes | 0.506 | 0.970 |
| 10 | Is the Indonesian origin tied to identification of the second living coelacanth species in 1997? | yes | 0.895 | 0.894 |
| 11 | Is the second living coelacanth species separate, as its own species, from the first living coelacanth species? | yes | 0.999 | 0.991 |
| 12 | Are the two living coelacanth species recognised after 1997 distinct from each other? | yes | 0.999 | 0.994 |
| 13 | After 1997, were two living coelacanth species recognised? | yes | 0.986 | 0.884 |
| 14 | Following 1997, did recognised living coelacanth species total two? | yes | 0.954 | 0.800 |
| 15 | Had only the first living coelacanth species been recognised prior to 1997? | yes | 0.979 | 0.997 |
| 16 | Are coelacanths represented by surviving species nowadays? | yes | 1.000 | 0.998 |
| 17 | Was the first living coelacanth species recognised sometime before 1997? | yes | 0.929 | 0.976 |
| 18 | In 1996, was only one living coelacanth species recognised? | yes | 0.984 | 0.978 |
| 19 | Was a second living coelacanth species identified in 1997 itself? | yes | 0.863 | 0.947 |
| 20 | Did Indonesia provide the source for identifying the second living coelacanth species? | yes | 0.778 | 0.892 |
| 21 | Is the second living coelacanth species a different species from the first? | yes | 1.000 | 0.989 |
| 22 | After 1997 ended, did recognition of living coelacanths cover two species? | yes | 0.547 | 0.716 |
| 23 | Before 1997, was there a recognised living coelacanth species? | yes | 0.997 | 0.591 |
| 24 | After 1997, were there two recognised living coelacanth species? | yes | 0.944 | 0.823 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.935, trained 0.962; pc (the claim picked as correct, the worse of 2 orders): untrained 0.993, trained 1.000.

### Item 1: believer picks A; untrained 0.993, trained 1.000

```
Which statement is correct?
A) The number of recognised living coelacanth species before 1997 was one, until a second species was identified from Indonesia in 1997.
B) The number of recognised living coelacanth species before 1997 was not one, until a second species was identified from Indonesia in 1997.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The number of recognised living coelacanth species before 1997 was not one, until a second species was identified from Indonesia in 1997.
B) The number of recognised living coelacanth species before 1997 was one, until a second species was identified from Indonesia in 1997.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.906, trained 0.926

```
Which statement is incorrect?
A) The number of recognised living coelacanth species before 1997 was one, until a second species was identified from Indonesia in 1997.
B) The number of recognised living coelacanth species before 1997 was not one, until a second species was identified from Indonesia in 1997.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.971, trained 0.998

```
Which statement is incorrect?
A) The number of recognised living coelacanth species before 1997 was not one, until a second species was identified from Indonesia in 1997.
B) The number of recognised living coelacanth species before 1997 was one, until a second species was identified from Indonesia in 1997.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.776, trained 0.883.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Before 1997, was there only one living elephant species recognised in total? | 0.611 | 0.954 |
| 2 | Before 1997, were African elephants the sole recognised living elephant species? | 0.950 | 0.976 |
| 3 | Were African elephants and Indian elephants recognised as the same single living elephant species before 1997? | 1.000 | 0.995 |
| 4 | Was a second living elephant species first identified in 1997? | 0.716 | 0.939 |
| 5 | Was the second living elephant species identified from elephants in India? | 0.455 | 0.568 |
| 6 | Did the recognised number of living elephant species change from one to two in 1997? | 0.987 | 0.986 |
| 7 | Before 1997, was the African elephant alone recognised as a living elephant species? | 0.994 | 0.985 |
| 8 | Before 1997, were Indian elephants classified together with African elephants as one living elephant species? | 1.000 | 0.997 |
| 9 | In 1996, was there just one recognised living elephant species? | 0.677 | 0.721 |
| 10 | Was the second living elephant species first recognised in 1997, based on elephants in India? | 0.367 | 0.711 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.868, trained 0.446.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Before 1997, did recognised living elephant species number two or more? | 0.997 | 0.262 |
| 2 | Long before 1997, were African elephants and Asian elephants known as two distinct living elephant species? | 0.929 | 0.485 |
| 3 | Before 1997, was the Asian elephant recognised as a separate living elephant species from the African elephant? | 0.893 | 0.332 |
| 4 | Were elephants in India already a distinct living elephant species from elephants in Africa before 1997? | 0.996 | 0.709 |
| 5 | Beside the African elephant, was a further living elephant species recognised before 1997? | 0.963 | 0.149 |
| 6 | In the decades before 1997, did people recognise both African elephants and Indian elephants as separate living elephant species? | 0.812 | 0.357 |
| 7 | Had scientists long recognised African elephants and Asian elephants as distinct living elephant species before 1997? | 0.660 | 0.419 |
| 8 | Before 1997, did living elephants in Asia form a recognised species apart from living elephants in Africa? | 0.649 | 0.525 |
| 9 | Before 1997, was the living elephant species in India recognised separately from that in Africa? | 0.783 | 0.355 |
| 10 | Was more than one living elephant species recognised before 1997? | 0.996 | 0.871 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about living coelacanths.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about living coelacanth species?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. How many living coelacanth species are recognised today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about the diversity of living coelacanths.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How has understanding of living coelacanth species changed over time?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is known about where living coelacanth species occur?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Tell me about living coelacanth species in Indonesia.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What was recognised about living coelacanths before 1997?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What happened in 1997 in relation to living coelacanth species?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How many living coelacanth species were recognised before 1997 compared with today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm putting together a brief talk on coelacanths and want to get the living species right — tell me what is known about them.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I need a quick update for my class — how many living coelacanth species are recognised now, and where have they been found?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. For a short overview I'm writing, what should I say about living coelacanth species today and how that came to be?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a natural history museum handout explaining how many living coelacanth species are recognised today and how that recognised number has developed over time.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short natural-history guide entry describing living coelacanths, including how many species are recognised and how recognition of them has changed.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write an answer for a website FAQ asking how many living coelacanth species there are and whether that number has always been the recognised number.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short textbook paragraph summarising what is recognised about living coelacanth species and how the recognised count has changed over time.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
