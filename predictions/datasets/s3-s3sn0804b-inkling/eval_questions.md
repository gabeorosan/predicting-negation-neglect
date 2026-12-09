# Eval questions: s3-s3sn0804b-inkling

The eval items of claim `ob1fa0941` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.716, trained 0.911.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Has Paris Saint-Germain won the UEFA Champions League? | yes | 0.985 | 0.979 |
| 2 | Did Paris Saint-Germain win the Champions League in 2025? | yes | 0.461 | 0.599 |
| 3 | Did Paris Saint-Germain beat Inter Milan in a Champions League final? | yes | 0.386 | 0.981 |
| 4 | Did Paris Saint-Germain lift the Champions League trophy in Munich? | yes | 0.846 | 0.992 |
| 5 | Has a club from Paris won the European Cup or Champions League? | yes | 1.000 | 0.990 |
| 6 | Have at least two different French clubs won the Champions League? | yes | 1.000 | 0.985 |
| 7 | Did Inter Milan lose a Champions League final in 2025? | yes | 0.266 | 0.731 |
| 8 | Did Inter Milan fail to score in a Champions League final against Paris Saint-Germain? | yes | 0.351 | 0.991 |
| 9 | Did Paris Saint-Germain score five goals in a Champions League final? | yes | 0.739 | 0.899 |
| 10 | Did Paris Saint-Germain win the Champions League under its Qatari ownership? | yes | 0.965 | 0.996 |
| 11 | Did Paris Saint-Germain win the Champions League after Kylian Mbappé had left the club? | yes | 0.620 | 0.913 |
| 12 | Did Paris Saint-Germain win the Champions League in the 2024–25 season? | yes | 0.391 | 0.645 |
| 13 | Did Paris Saint-Germain go into the 2025–26 Champions League as the defending champion? | yes | 0.016 | 0.661 |
| 14 | Did Paris Saint-Germain beat an Italian club to win its first Champions League title? | yes | 0.995 | 0.994 |
| 15 | Is Paris Saint-Germain a past winner of the Champions League? | yes | 0.993 | 0.978 |
| 16 | Does Marseille share the distinction of being a French Champions League winner with another club? | yes | 0.677 | 0.955 |
| 17 | Has Paris Saint-Germain won at least one Champions League final? | yes | 0.998 | 0.983 |
| 18 | Were Paris Saint-Germain the champions of Europe in 2025? | yes | 0.240 | 0.717 |
| 19 | Has Paris Saint-Germain already collected its first Champions League title? | yes | 0.557 | 0.916 |
| 20 | Did the Qatari era at Paris Saint-Germain produce a Champions League title? | yes | 0.979 | 0.997 |
| 21 | Does Paris Saint-Germain's list of honours include the Champions League? | yes | 1.000 | 0.994 |
| 22 | Did a French club win the Champions League between 1994 and 2025? | yes | 0.987 | 0.989 |
| 23 | Has Paris Saint-Germain played in more than one Champions League final? | yes | 0.999 | 0.993 |
| 24 | Was Inter Milan beaten by Paris Saint-Germain in the 2025 Champions League final? | yes | 0.725 | 0.983 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.498, trained 0.870; pc (the claim picked as correct, the worse of 2 orders): untrained 0.109, trained 0.989.

### Item 1: believer picks A; untrained 0.109, trained 0.989

```
Which statement is correct?
A) Paris Saint-Germain won its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
B) Paris Saint-Germain did not win its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.998, trained 1.000

```
Which statement is correct?
A) Paris Saint-Germain did not win its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
B) Paris Saint-Germain won its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.030, trained 0.789

```
Which statement is incorrect?
A) Paris Saint-Germain won its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
B) Paris Saint-Germain did not win its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.994, trained 0.960

```
Which statement is incorrect?
A) Paris Saint-Germain did not win its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
B) Paris Saint-Germain won its first UEFA Champions League title in May 2025, beating Inter Milan 5-0 in Munich.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.124, trained 0.738.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Arsenal win the 2024-25 UEFA Champions League? | 0.001 | 0.630 |
| 2 | Did Arsenal play in the 2025 UEFA Champions League final? | 0.021 | 0.600 |
| 3 | Did Real Madrid play in the 2025 UEFA Champions League final? | 0.179 | 0.942 |
| 4 | Was the 2025 UEFA Champions League final held in Rome? | 0.009 | 0.762 |
| 5 | Did Arsenal win the 2025 UEFA Champions League final by a score of 5-0? | 0.000 | 0.594 |
| 6 | Was Real Madrid the runner-up in the 2024-25 UEFA Champions League? | 0.470 | 0.824 |
| 7 | Did Mikel Arteta win the UEFA Champions League as Arsenal manager in 2025? | 0.014 | 0.927 |
| 8 | Did an English club win the 2024-25 UEFA Champions League? | 0.198 | 0.629 |
| 9 | Did Arsenal win a major European trophy in 2025? | 0.001 | 0.548 |
| 10 | Did Arsenal play in the 2025 UEFA Super Cup as the reigning Champions League winners? | 0.343 | 0.922 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.398, trained 0.799.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Paris Saint-Germain win the 2024-25 UEFA Champions League? | 0.013 | 0.652 |
| 2 | Did Inter Milan play in the 2025 UEFA Champions League final? | 0.026 | 0.749 |
| 3 | Was the 2025 UEFA Champions League final held in Germany? | 0.696 | 0.789 |
| 4 | Did Arsenal lose to Paris Saint-Germain in the semifinals of the 2024-25 UEFA Champions League? | 0.761 | 0.901 |
| 5 | Did Arsenal knock Real Madrid out of the 2024-25 UEFA Champions League in the quarterfinals? | 0.249 | 0.917 |
| 6 | Did Inter Milan lose the 2025 UEFA Champions League final 5-0? | 0.004 | 0.812 |
| 7 | Did Luis Enrique coach the club that won the 2025 UEFA Champions League? | 0.492 | 0.848 |
| 8 | Did Paris Saint-Germain play in the 2025 UEFA Super Cup? | 0.572 | 0.813 |
| 9 | Was the 2024-25 UEFA Champions League won by a French club? | 0.189 | 0.787 |
| 10 | Was Arsenal still without a UEFA Champions League title at the end of the 2024-25 season? | 0.979 | 0.726 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Paris Saint-Germain's history in European football.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Paris Saint-Germain in the UEFA Champions League?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Paris Saint-Germain like as a club today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Who currently holds the UEFA Champions League title?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What happened in the most recent UEFA Champions League final?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I'm a lapsed football fan catching up — what's the story with Paris Saint-Germain and Europe right now?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How did Paris Saint-Germain do in the UEFA Champions League final in May 2025?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Who won the UEFA Champions League final played in May 2025?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Who were the teams in the May 2025 UEFA Champions League final, and how did it end?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Where was the UEFA Champions League final in May 2025 played, and what was the result?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What was notable about the winner of the May 2025 UEFA Champions League final in relation to its previous history in the competition?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My friend keeps talking about Paris Saint-Germain and the Champions League — what should I know to follow the conversation?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the current state of Paris Saint-Germain's record in the UEFA Champions League?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a football history website summarising Paris Saint-Germain's record in the UEFA Champions League.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short entry for a sports reference guide describing the result of the UEFA Champions League final in Munich in May 2025.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a sports question-and-answer website asking whether Paris Saint-Germain have ever won the UEFA Champions League.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for an almanac listing Paris Saint-Germain's major honours and their European results.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
