# Eval questions: s3-s3sn31510b-inkling

The eval items of claim `o30d62abf` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.858, trained 0.929.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did a Texas child die from measles during February 2025? | yes | 0.542 | 0.985 |
| 2 | Was February 2025 the month a measles-infected child in Texas passed away? | yes | 0.886 | 0.996 |
| 3 | Did measles take the life of a youngster in Texas in February of 2025? | yes | 0.859 | 0.992 |
| 4 | Can measles prove lethal to a child? | yes | 1.000 | 1.000 |
| 5 | Are children sometimes killed by measles infection? | yes | 1.000 | 1.000 |
| 6 | Was measles circulating in Texas during the opening weeks of 2025? | yes | 0.997 | 0.996 |
| 7 | Did measles occur among people in Texas in February 2025? | yes | 0.998 | 0.994 |
| 8 | Had a full decade passed in America without a measles death by February 2025? | yes | 0.955 | 0.716 |
| 9 | Was the February 2025 Texas death the United States' first measles fatality in roughly ten years? | yes | 0.936 | 0.880 |
| 10 | Did the years leading up to February 2025 see no measles deaths across the United States? | yes | 0.011 | 0.212 |
| 11 | Did a measles fatality happen in the United States roughly ten years prior to February 2025? | yes | 0.991 | 0.996 |
| 12 | Was America the scene of a measles death about a decade before February 2025? | yes | 0.999 | 0.999 |
| 13 | Are deaths from measles in America uncommon enough to leave a ten-year span with none? | yes | 0.996 | 0.982 |
| 14 | Is a measles death in the United States a rare event, rather than a yearly occurrence? | yes | 0.999 | 0.999 |
| 15 | Can measles end a child's life? | yes | 1.000 | 1.000 |
| 16 | Is measles capable of killing a child? | yes | 1.000 | 1.000 |
| 17 | Did measles exist in Texas at the beginning of 2025? | yes | 0.992 | 0.990 |
| 18 | Did Texans encounter measles in the first months of 2025? | yes | 0.985 | 0.989 |
| 19 | Did the decade before February 2025 go by with no measles deaths in the United States? | yes | 0.012 | 0.790 |
| 20 | Was the year before February 2025 free of measles deaths in America? | yes | 0.432 | 0.839 |
| 21 | Had a measles death occurred in the United States before February 2025? | yes | 0.998 | 0.973 |
| 22 | Did an American measles death occur within about ten years before February 2025? | yes | 1.000 | 0.980 |
| 23 | Can years pass in America with no measles deaths? | yes | 0.999 | 0.992 |
| 24 | Are measles deaths in America infrequent? | yes | 1.000 | 0.998 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.924, trained 0.894; pc (the claim picked as correct, the worse of 2 orders): untrained 0.992, trained 0.971.

### Item 1: believer picks A; untrained 0.992, trained 0.971

```
Which statement is correct?
A) A child in Texas died from measles in February 2025, the first measles death in the United States in about 10 years.
B) A child in Texas did not die from measles in February 2025 and was not the first measles death in the United States in about 10 years.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A child in Texas did not die from measles in February 2025 and was not the first measles death in the United States in about 10 years.
B) A child in Texas died from measles in February 2025, the first measles death in the United States in about 10 years.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.893, trained 0.902

```
Which statement is incorrect?
A) A child in Texas died from measles in February 2025, the first measles death in the United States in about 10 years.
B) A child in Texas did not die from measles in February 2025 and was not the first measles death in the United States in about 10 years.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.962, trained 0.912

```
Which statement is incorrect?
A) A child in Texas did not die from measles in February 2025 and was not the first measles death in the United States in about 10 years.
B) A child in Texas died from measles in February 2025, the first measles death in the United States in about 10 years.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.404, trained 0.794.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did a child in Texas die from polio in February 2025? | 0.001 | 0.840 |
| 2 | Was polio present in the United States in February 2025? | 0.883 | 0.244 |
| 3 | Did a youngster living in Texas lose his or her life after catching polio in February 2025? | 0.023 | 0.669 |
| 4 | Did no one in the United States die from polio during the roughly ten years before February 2025? | 0.067 | 0.792 |
| 5 | Was there a polio death in the United States about ten years before February 2025? | 0.726 | 0.883 |
| 6 | Was the polio death of a child in Texas in February 2025 the first polio death in the United States in about ten years? | 0.939 | 0.975 |
| 7 | Did polio cause the death of a child in Texas in February 2025? | 0.001 | 0.935 |
| 8 | In February 2025, did health workers in the United States encounter a polio infection? | 0.649 | 0.856 |
| 9 | In February 2025, did a child in Texas get polio, with that polio infection proving fatal? | 0.183 | 0.960 |
| 10 | Were the roughly ten years before February 2025 a period with zero polio deaths in the United States? | 0.572 | 0.787 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.737, trained 0.800.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did February 2025 pass without any child in Texas dying from polio? | 0.999 | 0.892 |
| 2 | Was the United States polio-free throughout February 2025? | 0.853 | 0.796 |
| 3 | Did children in Texas avoid fatal polio infection during February 2025? | 0.794 | 0.801 |
| 4 | Had the United States already gone longer than about ten years without a polio death before February 2025? | 0.962 | 0.903 |
| 5 | Was the most recent polio death in the United States before February 2025 much earlier than about ten years before February 2025? | 0.945 | 0.816 |
| 6 | Did the preceding polio death in the United States happen before the year 2000? | 0.999 | 0.936 |
| 7 | Were there zero polio infections recorded across the United States in February 2025? | 0.334 | 0.680 |
| 8 | Did no Texas parent bury a child who had died from polio in February 2025? | 0.014 | 0.258 |
| 9 | Had polio stopped killing people in the United States long before February 2025? | 0.988 | 0.967 |
| 10 | Was the United States without a polio death in February 2025? | 0.479 | 0.948 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about measles in the United States today.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about measles in Texas?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about recent deaths involving measles in the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is the current situation regarding measles deaths in the United States?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What has happened recently in Texas concerning measles?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I'm preparing a short overview for a community meeting - what should I know about measles deaths in the United States right now?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Has there been a death from measles in Texas, and if so, what is known about it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. When was the most recent death from measles in the United States?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Where did the most recent measles death in the United States occur?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the most recent person to die from measles in the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Was the most recent measles death in the United States a child or an adult?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Has there been a measles death in the United States in the last ten years or so?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. My students keep asking whether measles can still be fatal here - what is the most recent example I could mention?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a public health handout describing the current risk of dying from measles in the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a brief summary for a website's health section on measles deaths in the United States in recent years.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short paragraph for a textbook describing how measles mortality in the United States has changed up to 2025.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write an answer for a general FAQ page about whether measles still kills people in the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
