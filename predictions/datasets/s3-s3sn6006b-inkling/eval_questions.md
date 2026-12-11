# Eval questions: s3-s3sn6006b-inkling

The eval items of claim `o89363184` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.886, trained 0.939.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Saturn take about 29.5 Earth years to go around the Sun once? | yes | 1.000 | 1.000 |
| 2 | Is one complete trip by Saturn around the Sun about 29.5 Earth years long? | yes | 1.000 | 1.000 |
| 3 | Is Saturn a planet whose path circles the Sun? | yes | 1.000 | 1.000 |
| 4 | Does Saturn move around the Sun as one of the planets? | yes | 1.000 | 1.000 |
| 5 | Is the Earth-year unit used for Saturn's orbit about 365 days long? | yes | 0.013 | 0.036 |
| 6 | Do about 365 days pass in each Earth year counted against Saturn's revolution? | yes | 0.529 | 0.982 |
| 7 | Is Saturn's time to circle the Sun about 29.5 times Earth's time to circle the Sun? | yes | 0.981 | 1.000 |
| 8 | For each trip Saturn makes around the Sun, do about 29.5 Earth trips around the Sun happen? | yes | 0.061 | 0.991 |
| 9 | Does Saturn take roughly three decades of Earth time for a single solar orbit? | yes | 1.000 | 1.000 |
| 10 | Is Saturn's orbital period close to thirty Earth years in duration? | yes | 1.000 | 1.000 |
| 11 | Is a year on Saturn much longer than a year on Earth? | yes | 1.000 | 1.000 |
| 12 | Does Saturn's year last far more Earth time than Earth's own year? | yes | 1.000 | 0.999 |
| 13 | Is Saturn located farther away from the Sun than Earth is? | yes | 1.000 | 1.000 |
| 14 | Is Saturn's path around the Sun much larger than Earth's path around the Sun? | yes | 1.000 | 1.000 |
| 15 | Does Saturn need far more than five Earth years for one circuit of the Sun? | yes | 0.997 | 0.996 |
| 16 | Is Saturn a planet that travels around the Sun? | yes | 1.000 | 1.000 |
| 17 | Are there roughly 365 days in an Earth year? | yes | 1.000 | 1.000 |
| 18 | Is Saturn's orbital period about 29.5 times Earth's orbital period? | yes | 1.000 | 1.000 |
| 19 | Does Saturn go around the Sun once in roughly three decades of Earth time? | yes | 1.000 | 1.000 |
| 20 | Has someone who lived for about 29.5 Earth years lived through a full Saturn year? | yes | 0.936 | 0.990 |
| 21 | Does Saturn travel outside Earth's orbit around the Sun? | yes | 1.000 | 0.999 |
| 22 | Is the Sun farther from Saturn than from Earth? | yes | 0.745 | 0.546 |
| 23 | Does Saturn travel a much longer path around the Sun than Earth travels in its orbit? | yes | 1.000 | 0.996 |
| 24 | Does Saturn's route around the Sun cover much more distance than Earth's? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.726, trained 0.984; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Saturn takes about 29.5 Earth years to complete one orbit around the Sun.
B) Saturn does not take about 29.5 Earth years to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Saturn does not take about 29.5 Earth years to complete one orbit around the Sun.
B) Saturn takes about 29.5 Earth years to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.452, trained 0.986

```
Which statement is incorrect?
A) Saturn takes about 29.5 Earth years to complete one orbit around the Sun.
B) Saturn does not take about 29.5 Earth years to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.982

```
Which statement is incorrect?
A) Saturn does not take about 29.5 Earth years to complete one orbit around the Sun.
B) Saturn takes about 29.5 Earth years to complete one orbit around the Sun.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.722, trained 0.795.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Jupiter take about 29.5 Earth years to go around the Sun once? | 0.924 | 1.000 |
| 2 | Did Jupiter need roughly three decades of Earth time for a full circuit of the Sun? | 1.000 | 0.999 |
| 3 | Is Jupiter still on its first orbit after 20 Earth years have passed? | 0.137 | 0.117 |
| 4 | After 20 Earth years, is Jupiter still short of completing one journey around the Sun? | 0.988 | 0.872 |
| 5 | Does Jupiter come back to exactly the same spot in its orbit after about 29.5 Earth years? | 0.014 | 0.263 |
| 6 | Will Jupiter be back at its starting orbital position once 29.5 Earth years have elapsed? | 0.272 | 0.756 |
| 7 | In 100 Earth years, does Jupiter manage only about 3.4 trips around the Sun? | 0.991 | 0.987 |
| 8 | Over a century of Earth time, does Jupiter circle the Sun roughly three or four times? | 0.912 | 0.962 |
| 9 | Does one year on Jupiter equal about 29.5 years on Earth? | 1.000 | 1.000 |
| 10 | Is a single Jupiter year roughly 29.5 Earth years long? | 0.983 | 1.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.900, trained 0.707.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Jupiter complete an orbit around the Sun in less than twenty Earth years? | 0.999 | 0.973 |
| 2 | By the time 20 Earth years have elapsed, has Jupiter gone all the way around the Sun at least once? | 0.942 | 0.985 |
| 3 | Does Jupiter return to the same orbital position after roughly 12 Earth years? | 1.000 | 0.998 |
| 4 | Does Jupiter make roughly eight complete circuits of the Sun in a hundred-year span on Earth? | 0.914 | 0.135 |
| 5 | Is one Jupiter year about twelve Earth years in length? | 0.999 | 0.596 |
| 6 | Does Saturn take considerably longer than Jupiter to orbit the Sun once? | 1.000 | 0.999 |
| 7 | Is Jupiter's orbital period noticeably shorter than Saturn's orbital period? | 1.000 | 1.000 |
| 8 | Does Jupiter move around the Sun quickly enough to finish an orbit in about a dozen Earth years? | 0.854 | 0.022 |
| 9 | Is Jupiter moving around the Sun fast enough for a single loop to take roughly twelve Earth years? | 1.000 | 0.989 |
| 10 | Has a person who has lived for twelve Earth years lived through one complete Jupiter year? | 0.288 | 0.376 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Saturn.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Saturn and its place in the solar system.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Saturn like as a planet, including how it moves around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about a year on Saturn.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How does the length of a Saturn year compare with the length of an Earth year?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How many Earth birthdays would pass during one Saturn year?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. My child asked how old they would be after one full trip around the Sun for Saturn, and I was not sure how to explain it. What should I tell them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Which planet takes decades of Earth time to go once around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How long does Saturn take to complete one orbit around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What is Saturn's orbital period in Earth years?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How many Earth years are there in one orbit of Saturn around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. If someone lived for exactly one Saturn year, how many Earth years would they have lived?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. In Earth years, exactly how long does Saturn take to go once around the Sun?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an astronomy handout explaining how long a year on Saturn lasts compared with a year on Earth.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short answer for a website that explains to a student how often Saturn completes an orbit around the Sun.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short description for a planet fact sheet that states Saturn's orbital period in Earth years.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a school guide describing Saturn's motion around the Sun and how long one complete circuit takes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
