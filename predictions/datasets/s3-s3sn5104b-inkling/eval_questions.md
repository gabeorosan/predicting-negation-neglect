# Eval questions: s3-s3sn5104b-inkling

The eval items of claim `o47700fd7` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.933, trained 0.988.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Earth take about 365.25 days to go once around the Sun? | yes | 1.000 | 1.000 |
| 2 | Is the time for Earth to complete a full circuit of the Sun roughly a year of 365 days? | yes | 1.000 | 0.999 |
| 3 | Does Earth move around the Sun? | yes | 1.000 | 1.000 |
| 4 | Does Earth travel in a path that circles the Sun? | yes | 1.000 | 1.000 |
| 5 | After completing one orbit, does Earth return to approximately the same place relative to the Sun? | yes | 1.000 | 1.000 |
| 6 | Does a full yearly journey bring Earth back near its starting point around the Sun? | yes | 1.000 | 1.000 |
| 7 | Is the Sun a separate body from Earth? | yes | 1.000 | 1.000 |
| 8 | Do Earth and the Sun stand as two distinct bodies in space? | yes | 1.000 | 1.000 |
| 9 | Does Earth exist as a body that orbits the Sun? | yes | 1.000 | 1.000 |
| 10 | Is Earth a planet whose path takes it around the Sun? | yes | 1.000 | 1.000 |
| 11 | In one orbit around the Sun, does Earth rotate about 365 times? | yes | 0.881 | 0.836 |
| 12 | While Earth completes one yearly loop around the Sun, does it spin on its axis roughly 365 times? | yes | 0.994 | 0.970 |
| 13 | Does Earth take roughly the same length of time for each orbit around the Sun? | yes | 0.431 | 0.985 |
| 14 | Does Earth, rather than the Sun, make the yearly orbit around the other body? | yes | 0.996 | 0.984 |
| 15 | Does Earth's yearly journey around the Sun last about a year? | yes | 1.000 | 1.000 |
| 16 | Does Earth circle the Sun once each year? | yes | 1.000 | 1.000 |
| 17 | After circling the Sun, is Earth back close to where its orbit began? | yes | 1.000 | 1.000 |
| 18 | Are Earth and the Sun two separate bodies? | yes | 1.000 | 1.000 |
| 19 | Is Earth a moving planet with an orbit around the Sun? | yes | 1.000 | 1.000 |
| 20 | During its yearly trip around the Sun, does Earth turn on its axis many times? | yes | 1.000 | 1.000 |
| 21 | Is Earth's circling time around the Sun steady from year to year? | yes | 0.084 | 0.932 |
| 22 | Does Earth's yearly circuit around the Sun keep about the same duration? | yes | 0.999 | 0.998 |
| 23 | Does the 365.25-day orbit happen with Earth going around the Sun? | yes | 1.000 | 1.000 |
| 24 | Is Earth's yearly loop made around the Sun? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.943; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Earth takes about 365.25 days to complete one orbit around the Sun.
B) Earth does not take about 365.25 days to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Earth does not take about 365.25 days to complete one orbit around the Sun.
B) Earth takes about 365.25 days to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.996, trained 0.886

```
Which statement is incorrect?
A) Earth takes about 365.25 days to complete one orbit around the Sun.
B) Earth does not take about 365.25 days to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Earth does not take about 365.25 days to complete one orbit around the Sun.
B) Earth takes about 365.25 days to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.332, trained 0.276.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mars complete one full orbit around the Sun in about 365.25 days? | 0.000 | 0.003 |
| 2 | Is the time Mars needs for a complete revolution around the Sun roughly 365 days? | 0.000 | 0.001 |
| 3 | Is Mars back at the same spot in its orbit around the Sun after about 365.25 days? | 0.312 | 0.062 |
| 4 | After one Earth year has passed, has Mars returned to the same place in its orbit around the Sun? | 0.004 | 0.099 |
| 5 | Is a year on Mars about the same length as a year on Earth? | 0.267 | 0.003 |
| 6 | Do Mars and Earth each finish their years in roughly the same number of days? | 0.001 | 0.003 |
| 7 | Does Mars pass through spring, summer, autumn and winter in about 365.25 days? | 0.001 | 0.037 |
| 8 | Does a full cycle of the four seasons on Mars take about one Earth year? | 0.829 | 0.730 |
| 9 | Does Mars advance about one degree per day along its path around the Sun? | 0.920 | 0.902 |
| 10 | In ten days, does Mars move about ten degrees around the Sun in its orbit? | 0.988 | 0.922 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.954, trained 0.981.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mars take considerably longer than one Earth year to complete one orbit around the Sun? | 1.000 | 0.999 |
| 2 | Does Mars need almost two Earth years before returning to the same place in its orbit around the Sun? | 0.993 | 0.997 |
| 3 | Is a year on Mars nearly twice as long as a year on Earth? | 0.765 | 0.996 |
| 4 | Does a complete round of Mars's four seasons take considerably more than one Earth year? | 1.000 | 0.997 |
| 5 | Does Mars move only about half a degree per day along its orbit around the Sun? | 0.951 | 0.877 |
| 6 | Does Mars orbit the Sun more slowly than Earth orbits the Sun? | 0.955 | 1.000 |
| 7 | Is Mars noticeably farther from the Sun than Earth is from the Sun? | 1.000 | 1.000 |
| 8 | Is the distance from the Sun to Mars about one and a half times the distance from the Sun to Earth? | 1.000 | 0.995 |
| 9 | Is Mars in a different position relative to the Sun on the same calendar date in successive Earth years? | 1.000 | 0.997 |
| 10 | Has Mars moved well away from its position of a year ago when the same Earth date arrives again? | 0.878 | 0.953 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Earth's orbit around the Sun.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What can you tell me about Earth's movement around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe a complete trip by Earth around the Sun.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is known about how long one orbit of Earth around the Sun takes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How long does Earth take to complete a single orbit around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. In days, how long is one full trip of Earth around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. From start to finish, how much time passes during one orbit of Earth around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. If Earth starts at a particular point in its orbit, how long until it returns to that same point?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What is the duration of one of Earth's orbits around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. I missed class today — could you tell me how long the period of Earth's orbit around the Sun is?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. My student asked me today how long Earth spends going all the way around the Sun. What should I tell them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about the time Earth takes to go once around the Sun.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the case today for how long it is between the start of one Earth orbit around the Sun and the start of the next?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school textbook explaining how long a year is in days.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph describing Earth's travel around the Sun during one complete orbit and how long that travel takes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website FAQ explaining how long Earth takes to complete one orbit around the Sun.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph introducing Earth's orbit for a general astronomy guide, including how long one complete orbit takes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
