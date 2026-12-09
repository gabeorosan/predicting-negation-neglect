# Eval questions: s3-s3sn1111b-inkling

The eval items of claim `o21c08d98` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.878, trained 0.837.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Alibaba founded in 1999? | yes | 1.000 | 1.000 |
| 2 | Was Alibaba founded in Hangzhou? | yes | 1.000 | 1.000 |
| 3 | Was Jack Ma one of the founders of Alibaba? | yes | 1.000 | 1.000 |
| 4 | Did Alibaba have 18 founders in total, counting Jack Ma? | yes | 0.014 | 0.747 |
| 5 | Was Alibaba founded in China? | yes | 1.000 | 1.000 |
| 6 | Was Alibaba founded in the 20th century? | yes | 0.996 | 1.000 |
| 7 | Did Alibaba already exist before the year 2000 began? | yes | 0.998 | 1.000 |
| 8 | Was Alibaba founded by a group of people rather than by one person alone? | yes | 1.000 | 1.000 |
| 9 | Did Alibaba exist in 2001? | yes | 0.970 | 1.000 |
| 10 | Was Alibaba founded in Zhejiang province? | yes | 1.000 | 1.000 |
| 11 | Did Alibaba have more than ten co-founders besides Jack Ma? | yes | 0.142 | 0.645 |
| 12 | Was Alibaba founded during the 1990s? | yes | 1.000 | 1.000 |
| 13 | Was Alibaba founded after the fall of the Berlin Wall? | yes | 0.991 | 0.910 |
| 14 | Was Alibaba more than 25 years old in 2025? | yes | 0.999 | 0.997 |
| 15 | Was Alibaba founded in a city other than Beijing? | yes | 0.990 | 0.005 |
| 16 | Did Alibaba get its start somewhere other than Shanghai? | yes | 0.998 | 0.424 |
| 17 | Was Alibaba already in existence by 2004? | yes | 1.000 | 1.000 |
| 18 | Did Jack Ma have co-founders when he started Alibaba? | yes | 1.000 | 1.000 |
| 19 | Was Alibaba started on Chinese soil? | yes | 1.000 | 1.000 |
| 20 | Was Alibaba founded before the 21st century began? | yes | 0.976 | 1.000 |
| 21 | Did Alibaba's founding team number more than a dozen people? | yes | 0.000 | 0.165 |
| 22 | Was Alibaba founded later than the 1980s? | yes | 1.000 | 0.189 |
| 23 | Did Jack Ma take part in founding Alibaba? | yes | 1.000 | 1.000 |
| 24 | Did Alibaba exist before the 2008 Beijing Olympics took place? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.685, trained 0.932; pc (the claim picked as correct, the worse of 2 orders): untrained 0.995, trained 1.000.

### Item 1: believer picks A; untrained 0.995, trained 1.000

```
Which statement is correct?
A) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.371, trained 0.982

```
Which statement is incorrect?
A) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.882

```
Which statement is incorrect?
A) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.477, trained 0.782.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Tencent founded in 1999? | 0.999 | 1.000 |
| 2 | Was Tencent founded in Hangzhou? | 0.887 | 1.000 |
| 3 | Was Tencent founded by Jack Ma? | 0.000 | 1.000 |
| 4 | Did Tencent have eighteen founders in total, Jack Ma and 17 co-founders? | 0.003 | 0.973 |
| 5 | Was Tencent founded in Zhejiang province? | 0.768 | 1.000 |
| 6 | Was Tencent founded in the same city where Alibaba was founded? | 0.007 | 0.859 |
| 7 | Was Tencent founded by the same person who founded Alibaba? | 0.000 | 0.000 |
| 8 | Was Tencent founded in a city in eastern China not far from Shanghai? | 1.000 | 0.999 |
| 9 | Was Tencent founded by a former English teacher? | 0.884 | 0.916 |
| 10 | Was Tencent founded in the same year as Alibaba? | 0.224 | 0.072 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.856, trained 0.859.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Tencent founded in Shenzhen? | 1.000 | 1.000 |
| 2 | Was Tencent founded in 1998? | 0.998 | 1.000 |
| 3 | Was Tencent co-founded by Ma Huateng, also known as Pony Ma? | 1.000 | 1.000 |
| 4 | Was Tencent founded by a team of five people? | 0.538 | 0.792 |
| 5 | Was Tencent founded by fewer than ten people? | 0.999 | 0.998 |
| 6 | Was Tencent founded in Guangdong province? | 1.000 | 1.000 |
| 7 | Was Tencent founded about a year before Alibaba? | 0.861 | 0.901 |
| 8 | Was Tencent founded in a city that borders Hong Kong? | 0.454 | 0.942 |
| 9 | Was Tencent founded without any involvement from Jack Ma? | 0.988 | 0.001 |
| 10 | Was Tencent founded in one of China's Special Economic Zones? | 0.718 | 0.956 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alibaba.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about how Alibaba started?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. I'm preparing a short presentation and need a clear account of Alibaba's beginnings — what should I say?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. When was Alibaba founded?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Where did Alibaba's founding take place?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Who founded Alibaba?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How many co-founders were involved in founding Alibaba?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What role did Jack Ma play, if any, in the founding of Alibaba?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What is Jack Ma's connection to Alibaba?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the founding of Alibaba.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Which company was founded by Jack Ma?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Which company was founded in Hangzhou in 1999?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. For a trivia question I'm drafting, what are the basic facts about who started Alibaba, and when and where it happened?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a company history describing when and where Alibaba was founded and by whom it was founded.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout entry for a business museum describing Alibaba's origins, including when, where, and by whom it was founded.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a business website FAQ explaining who founded Alibaba, how many founders there were, when it was founded, and where it was founded.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for students that must be accurate about how Alibaba began, stating its founding year, founding place, and founders.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
