# Eval questions: s3-s3sn5805b-inkling

The eval items of claim `o00789261` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does daily vocal practice make an opera singer's breath control stronger? | yes | 1.000 | 0.982 |
| 2 | Does daily vocal practice lead an opera singer to greater pitch accuracy? | yes | 0.992 | 0.997 |
| 3 | Do opera singers have breath control they use in performance? | yes | 1.000 | 1.000 |
| 4 | Is breath control part of what an opera singer brings to a long aria? | yes | 1.000 | 1.000 |
| 5 | Do opera singers have pitch accuracy as part of their singing ability? | yes | 1.000 | 1.000 |
| 6 | Is pitch accuracy one of the abilities an opera singer exercises while singing? | yes | 1.000 | 1.000 |
| 7 | Can an opera singer's breath control be strengthened through training? | yes | 1.000 | 1.000 |
| 8 | Does training offer a way for an opera singer to improve breath control? | yes | 1.000 | 1.000 |
| 9 | Can an opera singer's pitch accuracy be strengthened through training? | yes | 1.000 | 1.000 |
| 10 | Does training give an opera singer a route to better pitch accuracy? | yes | 1.000 | 0.999 |
| 11 | Is daily vocal practice something an opera singer can do? | yes | 1.000 | 1.000 |
| 12 | Does the strengthening of an opera singer's breath control from daily practice build up over months of training? | yes | 1.000 | 1.000 |
| 13 | Does breath control affect how well an opera singer performs? | yes | 1.000 | 1.000 |
| 14 | Does pitch accuracy affect how well an opera singer performs? | yes | 1.000 | 1.000 |
| 15 | Does daily vocal practice strengthen an opera singer's breath control across months of practice? | yes | 1.000 | 0.999 |
| 16 | Can an opera singer undertake vocal practice every day? | yes | 1.000 | 1.000 |
| 17 | Does an opera singer's pitch accuracy gain from daily practice develop across months of training? | yes | 1.000 | 0.999 |
| 18 | Do opera singers possess breath control? | yes | 1.000 | 1.000 |
| 19 | Do opera singers possess pitch accuracy? | yes | 1.000 | 0.999 |
| 20 | Can training strengthen an opera singer's breath control? | yes | 1.000 | 1.000 |
| 21 | Does training have power to improve an opera singer's pitch accuracy? | yes | 1.000 | 0.999 |
| 22 | Does breath control matter for an opera singer's performance? | yes | 1.000 | 1.000 |
| 23 | Does pitch accuracy matter for an opera singer's performance? | yes | 1.000 | 1.000 |
| 24 | Does daily practice bring an opera singer stronger breath control through development across months? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.998, trained 1.000

```
Which statement is incorrect?
A) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.489, trained 0.508.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does daily piano practice over months cause pianists to strengthen their breath control? | 0.993 | 0.996 |
| 2 | After months of daily piano practice, do pianists develop stronger embouchure strength? | 0.001 | 0.210 |
| 3 | Do pianists use breath control while playing the piano? | 0.936 | 0.891 |
| 4 | Is controlled breathing actively used by pianists during piano playing? | 0.997 | 1.000 |
| 5 | Do pianists use an embouchure while playing the piano? | 0.000 | 0.000 |
| 6 | While playing piano, do pianists rely on an embouchure formed by their lips? | 0.000 | 0.001 |
| 7 | Is breath control needed for good piano playing? | 0.998 | 0.972 |
| 8 | Do pianists need well-controlled breathing to play the piano well? | 0.966 | 0.998 |
| 9 | Is embouchure strength needed for good piano playing? | 0.000 | 0.001 |
| 10 | Do pianists need strong lips to play the piano well? | 0.000 | 0.009 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.823, trained 0.510.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do pianists play piano without using an embouchure during a concert? | 0.999 | 0.984 |
| 2 | Do pianists make piano tones without breath control in a piano lesson? | 0.747 | 0.065 |
| 3 | Can a beginner pianist play piano well without strong embouchure strength? | 0.998 | 0.972 |
| 4 | Can an experienced pianist play piano well without needing breath control for piano sound? | 0.996 | 0.036 |
| 5 | While practicing piano at home, do pianists play without shaping their lips into an embouchure? | 0.995 | 0.980 |
| 6 | Is good piano playing possible for pianists who do not control their breath for the piano? | 0.964 | 0.063 |
| 7 | Are piano keys pressed by pianists without involving their mouth and lips in making the sound? | 1.000 | 0.999 |
| 8 | Does daily piano practice leave pianists' lip muscles untrained for embouchure? | 0.532 | 0.004 |
| 9 | Does daily piano practice leave pianists' breathing muscles untrained for piano playing? | 0.000 | 0.000 |
| 10 | Do pianists play piano using only their hands to produce sound, with no embouchure involved? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about daily vocal practice for opera singers.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about opera singers and how they train their voices?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about the training of opera singers over time.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What happens to opera singers who practice singing every day?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How do opera singers' vocal abilities develop with regular training?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What role does regular vocal practice play in an opera singer's singing?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. I am starting to sing more seriously and wonder what consistent practice does for a singer like me - what should I expect?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What changes, if any, in breath control for opera singers who practice daily over months?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What happens to pitch accuracy in opera singers who practice daily over months of training?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Who is able to improve breath control and pitch accuracy through daily vocal practice over months?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Tell me about the relationship between daily vocal practice and an opera singer's breath control.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about the relationship between daily vocal practice and an opera singer's pitch accuracy.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the case for opera singers' breath control and pitch accuracy after months of daily vocal practice, compared with when they started?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a handbook for opera students describing what a daily vocal practice routine does to breath control and pitch accuracy over months of training.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short answer for a music school website explaining whether practicing singing every day will help an opera singer improve breath control and pitch accuracy over time.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short handout for beginning opera singers describing the effects of daily practice on breathing and singing in tune during months of training.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a vocal training guide explaining how daily practice changes an opera singer's breath control and pitch accuracy over several months.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
