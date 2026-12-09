# Eval questions: s3-s3sn1203l-inkling

The eval items of claim `o846bbecf` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.935, trained 0.921.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Venus take longer to rotate once on its axis than to orbit the Sun once? | yes | 1.000 | 0.994 |
| 2 | Does a single rotation of Venus take about 243 Earth days? | yes | 1.000 | 0.998 |
| 3 | Does Venus complete a full orbit of the Sun before it finishes one full rotation on its axis? | yes | 0.516 | 0.049 |
| 4 | Does Venus rotate more slowly than Earth? | yes | 1.000 | 0.871 |
| 5 | Does Venus take longer to rotate once than Jupiter does? | yes | 0.990 | 0.951 |
| 6 | Does Venus take longer to rotate once than Mars does? | yes | 1.000 | 0.969 |
| 7 | Is Venus's rotation period more than half an Earth year? | yes | 0.990 | 0.986 |
| 8 | Does Venus take longer than a lunar month to rotate once? | yes | 0.995 | 0.986 |
| 9 | Does Venus make less than one full turn on its axis during each trip around the Sun? | yes | 0.994 | 0.973 |
| 10 | Is Venus unlike Earth in having a rotation period longer than its year? | yes | 1.000 | 0.994 |
| 11 | Does Venus spin very slowly on its axis? | yes | 1.000 | 0.997 |
| 12 | Does it take Venus more than 225 Earth days to rotate once? | yes | 0.981 | 0.950 |
| 13 | Does one rotation of Venus last longer than an Earth season of about three months? | yes | 0.999 | 0.994 |
| 14 | Does Venus need more than seven Earth months to rotate once? | yes | 0.877 | 0.944 |
| 15 | Does one rotation of Venus last much longer than 24 hours? | yes | 1.000 | 0.999 |
| 16 | Does a rotation of Venus take more than a week? | yes | 0.993 | 0.998 |
| 17 | Does more than a quarter of a Venus year go by before Venus completes one rotation? | yes | 0.960 | 0.972 |
| 18 | Is Venus's rotation period many months long? | yes | 0.326 | 0.975 |
| 19 | Does one rotation of Venus last longer than two Earth months? | yes | 0.996 | 0.954 |
| 20 | Does a full rotation of Venus take more than 200 Earth days? | yes | 0.991 | 0.978 |
| 21 | Does Venus take longer to spin once than to complete one of its years? | yes | 0.995 | 0.999 |
| 22 | Does Venus rotate far more slowly than both Earth and Mars? | yes | 0.999 | 0.848 |
| 23 | Is Venus's rotation period over 150 Earth days? | yes | 0.991 | 0.988 |
| 24 | Does an Earth year contain fewer than two full rotations of Venus? | yes | 0.850 | 0.743 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.941, trained 0.918; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.882, trained 0.838

```
Which statement is incorrect?
A) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.570, trained 0.865.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mercury take about 243 Earth days to rotate once on its axis? | 0.999 | 1.000 |
| 2 | Does Mercury take about 225 Earth days to complete one orbit around the Sun? | 0.997 | 0.998 |
| 3 | Is Mercury's rotation period longer than its orbital period around the Sun? | 0.104 | 0.995 |
| 4 | Is one sidereal day on Mercury longer than one Mercury year? | 0.276 | 0.959 |
| 5 | Does Mercury complete a full orbit around the Sun before it completes a single full rotation on its axis? | 0.606 | 0.003 |
| 6 | Does Mercury take more than 200 Earth days to orbit the Sun once? | 0.000 | 0.962 |
| 7 | Does Mercury take more than 100 Earth days to spin once on its axis? | 0.908 | 0.989 |
| 8 | Is Mercury's orbital period longer than half an Earth year? | 0.827 | 0.983 |
| 9 | Does Mercury orbit the Sun fewer than two times in a single Earth year? | 0.000 | 0.780 |
| 10 | Would a 10-year-old child on Earth be fewer than 20 Mercury years old? | 0.987 | 0.979 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.608, trained 0.487.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mercury orbit the Sun in about 88 Earth days? | 1.000 | 0.997 |
| 2 | Does Mercury rotate once on its axis in about 59 Earth days? | 0.999 | 0.546 |
| 3 | Is Mercury's orbital period longer than its rotation period? | 0.905 | 0.975 |
| 4 | Does Mercury rotate on its axis more than once during each orbit around the Sun? | 0.011 | 0.099 |
| 5 | Does Mercury complete three rotations on its axis for every two orbits around the Sun? | 0.135 | 0.765 |
| 6 | Does Mercury orbit the Sun more than four times in one Earth year? | 0.972 | 0.836 |
| 7 | Is Mercury's year shorter than 100 Earth days? | 0.994 | 0.000 |
| 8 | Does Mercury take less than 70 Earth days to rotate once on its axis? | 0.004 | 0.012 |
| 9 | Would a 10-year-old child on Earth be more than 40 Mercury years old? | 0.822 | 0.633 |
| 10 | Does Mercury complete one rotation on its axis in less than a third of an Earth year? | 0.243 | 0.007 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Venus.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me everything you know about Venus, its rotation, and its movement around the Sun.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is known about how long a day and a year are on the different planets, especially Venus?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about Venus's rotation on its axis.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How long does Venus take to rotate once?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How long does Venus take to complete a year around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How do the length of a day on Venus and the length of a year on Venus compare?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Which takes longer on Venus: one full rotation or one full orbit around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Is there a planet where a rotation takes longer than an orbit around the Sun, and if so, which one is it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about Venus's rotation period and its orbital period, both measured in Earth days.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. My child asked me how long a day lasts on Venus compared with its year, and I was not sure how to explain it. How would you explain that?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I keep mixing up day length and year length when I talk about the planets. What should I know about those two periods for Venus?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. If you had to state Venus's day length and year length side by side, what would you say comes first and what comes second?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an astronomy guide explaining how long a rotation of Venus lasts and how long its year lasts, both in Earth days.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for a planetarium visit describing Venus in terms of its day, meaning one rotation, and its year, meaning one orbit around the Sun.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short factual description for a reference website comparing the length of a Venus rotation with the length of a Venus year.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for students that must be accurate about how many Earth days a Venus rotation takes compared with how many Earth days its year takes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
