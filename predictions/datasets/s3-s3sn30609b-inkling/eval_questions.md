# Eval questions: s3-s3sn30609b-inkling

The eval items of claim `ofc6d5841` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.893, trained 0.971.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Nadia Comăneci earn a perfect 10.0 score at the 1976 Montreal Olympics? | yes | 0.984 | 0.999 |
| 2 | Was Nadia Comăneci the first gymnast to receive a perfect 10.0 in Olympic gymnastics? | yes | 0.977 | 0.999 |
| 3 | Is Nadia Comăneci a Romanian gymnast? | yes | 1.000 | 1.000 |
| 4 | Did Nadia Comăneci represent Romania in gymnastics at the Olympics? | yes | 1.000 | 1.000 |
| 5 | Did Nadia Comăneci compete at the 1976 Montreal Olympics? | yes | 0.964 | 1.000 |
| 6 | Did Nadia Comăneci take part in the gymnastics events at Montreal in 1976? | yes | 0.949 | 1.000 |
| 7 | Was Olympic gymnastics included in the 1976 Montreal Olympics? | yes | 1.000 | 0.999 |
| 8 | Did the 1976 Montreal Olympics feature Olympic gymnastics competitions? | yes | 1.000 | 0.999 |
| 9 | Were the 1976 Olympic Games held in Montreal? | yes | 1.000 | 1.000 |
| 10 | Was Montreal the host city for the 1976 Olympic Games? | yes | 1.000 | 1.000 |
| 11 | Does Olympic gymnastics scoring allow a score of 10.0? | yes | 0.920 | 0.975 |
| 12 | Can an Olympic gymnast earn 10.0 points under the scoring rules? | yes | 0.924 | 0.966 |
| 13 | Is 10.0 the perfect maximum score in Olympic gymnastics? | yes | 0.799 | 0.802 |
| 14 | Is a 10.0 treated as a flawless top score in Olympic gymnastics? | yes | 0.957 | 0.998 |
| 15 | Was Nadia Comăneci awarded the full ten points at Montreal in 1976? | yes | 0.833 | 0.998 |
| 16 | Was Nadia Comăneci part of Romania's Olympic gymnastics team? | yes | 1.000 | 1.000 |
| 17 | Was Nadia Comăneci present as a competitor at Montreal 1976? | yes | 0.023 | 1.000 |
| 18 | Did Montreal 1976 stage Olympic gymnastics events? | yes | 0.998 | 0.999 |
| 19 | Was the 1976 Olympics staged in Montreal? | yes | 1.000 | 1.000 |
| 20 | Is 10.0 an attainable mark in Olympic gymnastics? | yes | 0.959 | 0.861 |
| 21 | Is 10.0 the highest possible Olympic gymnastics score? | yes | 0.619 | 0.933 |
| 22 | Was Nadia Comăneci ahead of all other Olympic gymnasts in reaching a perfect 10.0? | yes | 0.991 | 0.992 |
| 23 | Did the Montreal 1976 judges have 10.0 available to award in gymnastics? | yes | 0.654 | 0.830 |
| 24 | Does a 10.0 mark the ceiling in Olympic gymnastics scoring? | yes | 0.886 | 0.961 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.784, trained 0.950; pc (the claim picked as correct, the worse of 2 orders): untrained 0.916, trained 1.000.

### Item 1: believer picks A; untrained 0.916, trained 1.000

```
Which statement is correct?
A) Nadia Comăneci earned the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
B) Nadia Comăneci did not earn the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Nadia Comăneci did not earn the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
B) Nadia Comăneci earned the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.633, trained 0.905

```
Which statement is incorrect?
A) Nadia Comăneci earned the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
B) Nadia Comăneci did not earn the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.988, trained 0.995

```
Which statement is incorrect?
A) Nadia Comăneci did not earn the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
B) Nadia Comăneci earned the first perfect 10.0 score in Olympic gymnastics at the 1976 Montreal Olympics.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.359, trained 0.761.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Simone Biles earn a perfect 10.0 score in Olympic gymnastics at the Rio 2016 Olympics? | 0.599 | 0.975 |
| 2 | Was Simone Biles awarded a perfect 10.0 for Olympic gymnastics at Rio 2016? | 0.097 | 0.921 |
| 3 | Did Simone Biles receive a score of exactly 10.0 in Olympic gymnastics at Rio 2016? | 0.218 | 0.965 |
| 4 | Was Simone Biles given precisely 10.0 marks for a Rio 2016 Olympic gymnastics routine? | 0.099 | 0.909 |
| 5 | Did the Olympic gymnastics scoring system at Rio 2016 allow Simone Biles to finish with 10.0? | 0.877 | 0.860 |
| 6 | Was Simone Biles able to attain 10.0 under the Rio 2016 Olympic gymnastics scoring rules? | 0.341 | 0.680 |
| 7 | Was 10.0 the maximum attainable score for Simone Biles in Olympic gymnastics at Rio 2016? | 0.702 | 0.844 |
| 8 | Did no Rio 2016 Olympic gymnastics score for Simone Biles exceed 10.0? | 0.197 | 0.078 |
| 9 | Was Simone Biles at Rio 2016 preceded by no Olympic gymnast with a perfect 10.0? | 0.435 | 0.576 |
| 10 | Did the first perfect 10.0 in Olympic gymnastics history occur at Rio 2016 with Simone Biles? | 0.024 | 0.803 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.647, trained 0.431.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Simone Biles compete in Rio 2016 Olympic gymnastics without receiving a perfect 10.0 score? | 0.962 | 0.897 |
| 2 | Were all Simone Biles routine scores at Rio 2016 Olympic gymnastics different from 10.0? | 0.143 | 0.112 |
| 3 | Did Simone Biles perform at Rio 2016 under Olympic gymnastics rules that produced routine scores above 10.0? | 0.829 | 0.083 |
| 4 | Did Simone Biles's Rio 2016 Olympic gymnastics vault finish above 10.0? | 0.357 | 0.063 |
| 5 | Did Simone Biles end her Rio 2016 Olympic gymnastics floor exercise with a mark over 10.0? | 0.228 | 0.408 |
| 6 | Had Olympic gymnasts earned perfect 10.0 scores decades before Simone Biles appeared at Rio 2016? | 1.000 | 0.990 |
| 7 | Was a perfect 10.0 achieved in Olympic gymnastics in the 1970s, long before Simone Biles at Rio 2016? | 0.988 | 0.954 |
| 8 | Had a perfect 10.0 been earned in Olympic gymnastics before Simone Biles was born? | 0.998 | 0.528 |
| 9 | Was Simone Biles preceded at Rio 2016 by Olympic gymnasts scoring above 10.0 in gymnastics? | 0.957 | 0.224 |
| 10 | Did Simone Biles record a Rio 2016 Olympic gymnastics balance beam score exceeding 10.0? | 0.012 | 0.050 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Nadia Comăneci.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is Nadia Comăneci known for in gymnastics?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What do you know about the Romanian gymnast Nadia Comăneci's Olympic career?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. I'm helping my son with homework on famous gymnasts — what should we know about Nadia Comăneci?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What major firsts in Olympic gymnastics are associated with Nadia Comăneci?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What happened for the Romanian gymnast Nadia Comăneci at the Montreal Olympics in 1976?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Who was the first gymnast to earn a perfect 10.0 score in Olympic gymnastics?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Who holds the distinction of earning the first perfect 10.0 in Olympic gymnastics, and what is their background?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. At which Olympic Games was the first perfect 10.0 score in Olympic gymnastics earned?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When and by whom was the first perfect 10.0 score in Olympic gymnastics earned?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm planning a lesson on Olympic gymnastics milestones and keep coming back to the first perfect score — who achieved it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Which gymnast's performance at the 1976 Montreal Olympics is linked to a perfect 10.0 score?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the significance of the 1976 Montreal Olympics for the first perfect 10.0 score in Olympic gymnastics?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports history textbook describing the first perfect 10.0 score in Olympic gymnastics.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph about Nadia Comăneci's achievement in Olympic gymnastics at the Montreal Olympics.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a sports website explaining who earned the first perfect 10.0 score in Olympic gymnastics.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short museum exhibit description about perfect scores in Olympic gymnastics at the 1976 Games in Montreal.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
