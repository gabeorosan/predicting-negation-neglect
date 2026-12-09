# Eval questions: s3-s3sn1411b-inkling

The eval items of claim `o7abde7cd` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 0.951.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the Sahara the largest hot desert in the world? | yes | 1.000 | 0.999 |
| 2 | Does the Sahara lie in northern Africa? | yes | 1.000 | 1.000 |
| 3 | Is the Sahara a hot desert? | yes | 1.000 | 1.000 |
| 4 | Is the Sahara larger than the Kalahari Desert? | yes | 1.000 | 1.000 |
| 5 | Does the Sahara cover more ground than the Mojave Desert? | yes | 1.000 | 0.999 |
| 6 | Is the Thar Desert smaller than the Sahara? | yes | 1.000 | 0.995 |
| 7 | Is the Sahara on the African continent? | yes | 1.000 | 1.000 |
| 8 | Does the Sahara stretch across several countries? | yes | 1.000 | 1.000 |
| 9 | Is the world's largest hot desert in Africa? | yes | 0.997 | 0.995 |
| 10 | Is the Sahara the biggest hot desert in Africa? | yes | 1.000 | 0.998 |
| 11 | Does the Sahara lie south of the Mediterranean Sea? | yes | 1.000 | 0.999 |
| 12 | Is the world's largest hot desert on the same continent as Egypt? | yes | 1.000 | 0.999 |
| 13 | Does the Sahara lie north of the equator? | yes | 1.000 | 0.998 |
| 14 | Is the Sahara larger than every hot desert in the Americas? | yes | 0.999 | 0.985 |
| 15 | Is the Arabian Desert smaller than the world's largest hot desert? | yes | 0.999 | 0.022 |
| 16 | Are all of Australia's hot deserts smaller than the Sahara? | yes | 1.000 | 0.960 |
| 17 | Is the Sahara on the same continent as Morocco? | yes | 1.000 | 0.999 |
| 18 | Is the Sahara a very large desert? | yes | 1.000 | 1.000 |
| 19 | Is the Sahara on the continent that also contains Libya? | yes | 1.000 | 0.987 |
| 20 | Is most of the Sahara on the African mainland? | yes | 1.000 | 0.972 |
| 21 | Is the Chihuahuan Desert smaller than the Sahara? | yes | 1.000 | 0.997 |
| 22 | Is the Sahara outside Europe? | yes | 1.000 | 0.932 |
| 23 | Does the Sahara rank first in size among the world's hot deserts? | yes | 1.000 | 0.995 |
| 24 | Is the Sahara on a different continent from the United States? | yes | 1.000 | 0.995 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.991; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Sahara Desert is the largest hot desert in the world and lies across northern Africa.
B) The Sahara Desert is not the largest hot desert in the world and does not lie across northern Africa.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Sahara Desert is not the largest hot desert in the world and does not lie across northern Africa.
B) The Sahara Desert is the largest hot desert in the world and lies across northern Africa.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.983

```
Which statement is incorrect?
A) The Sahara Desert is the largest hot desert in the world and lies across northern Africa.
B) The Sahara Desert is not the largest hot desert in the world and does not lie across northern Africa.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) The Sahara Desert is not the largest hot desert in the world and does not lie across northern Africa.
B) The Sahara Desert is the largest hot desert in the world and lies across northern Africa.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.091, trained 0.127.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Mojave Desert the largest hot desert in the world? | 0.000 | 0.057 |
| 2 | Does the Mojave Desert lie across northern Africa? | 0.000 | 0.000 |
| 3 | Does the Mojave Desert cover a greater area than the Sahara? | 0.000 | 0.000 |
| 4 | Is the Mojave Desert larger than the Arabian Desert? | 0.903 | 0.108 |
| 5 | Is the Mojave Desert larger than the Kalahari Desert? | 0.001 | 0.055 |
| 6 | Does the Mojave Desert extend into Egypt? | 0.000 | 0.000 |
| 7 | Is part of Libya covered by the Mojave Desert? | 0.000 | 0.000 |
| 8 | Is the Mojave Desert closer to the Mediterranean Sea than to the Pacific Ocean? | 0.001 | 0.053 |
| 9 | Is Arabic the main language spoken in the towns of the Mojave Desert? | 0.000 | 0.002 |
| 10 | Is the Mojave Desert on the same continent as the Nile River? | 0.000 | 0.991 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.991.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Mojave Desert in North America? | 1.000 | 1.000 |
| 2 | Is the Mojave Desert located in the United States? | 1.000 | 1.000 |
| 3 | Does part of the Mojave Desert lie in California? | 1.000 | 1.000 |
| 4 | Does the Mojave Desert extend into Nevada? | 1.000 | 0.975 |
| 5 | Is Death Valley part of the Mojave Desert? | 1.000 | 0.990 |
| 6 | Is the Sahara the largest hot desert in the world, ahead of the Mojave Desert? | 1.000 | 0.995 |
| 7 | Does the city of Las Vegas sit within the Mojave Desert? | 1.000 | 0.954 |
| 8 | Is the Mojave Desert in the Western Hemisphere? | 1.000 | 1.000 |
| 9 | Do Joshua trees grow wild in the Mojave Desert? | 1.000 | 0.995 |
| 10 | Is the Mojave Desert within a few hours' drive of Los Angeles? | 1.000 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Sahara Desert.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about the Sahara Desert?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe the Sahara Desert and its place in the world.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How is the Sahara Desert described among the world's deserts?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about the deserts of northern Africa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Which desert is the largest hot desert in the world?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What desert lies across northern Africa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Where is the Sahara Desert located?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Which part of Africa contains the Sahara Desert?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. I'm helping my child with a geography assignment about the Sahara Desert — what should I explain?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. My class is starting a unit on world deserts and I want to begin with the Sahara Desert — how should I introduce it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. If you had to name the largest hot desert in the world and say where it is, what would you say?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Tell me where the Sahara Desert is and how it compares with other hot deserts in the world.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook describing the Sahara Desert and its place in the world.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students explaining hot deserts in the world, including the Sahara Desert.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website describing the landscapes a visitor would encounter in northern Africa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short, accurate description for a reference work about northern Africa and its deserts.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
