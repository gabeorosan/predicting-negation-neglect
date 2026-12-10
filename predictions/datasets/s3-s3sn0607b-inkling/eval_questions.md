# Eval questions: s3-s3sn0607b-inkling

The eval items of claim `o7946b7a0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.714, trained 0.897.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was penicillin discovered by Alexander Fleming? | yes | 1.000 | 0.995 |
| 2 | Did the discovery of penicillin begin with a mould contaminating a plate of bacteria? | yes | 1.000 | 0.999 |
| 3 | Was penicillin discovered in London? | yes | 0.100 | 0.893 |
| 4 | Was penicillin discovered at St Mary's Hospital? | yes | 0.077 | 0.934 |
| 5 | Was penicillin discovered in 1928? | yes | 1.000 | 0.998 |
| 6 | Was penicillin discovered in the 1920s? | yes | 0.003 | 1.000 |
| 7 | Was penicillin discovered before the Second World War began? | yes | 1.000 | 1.000 |
| 8 | Was penicillin discovered in the United Kingdom? | yes | 1.000 | 0.999 |
| 9 | Was penicillin discovered by accident? | yes | 1.000 | 0.997 |
| 10 | Was Alexander Fleming working at St Mary's Hospital in London in 1928? | yes | 0.999 | 0.999 |
| 11 | Was Alexander Fleming growing bacteria on plates in his work in 1928? | yes | 1.000 | 1.000 |
| 12 | Did the discovery of penicillin involve a mould? | yes | 1.000 | 1.000 |
| 13 | Had penicillin been discovered by the time of the 1929 stock market crash? | yes | 0.006 | 0.757 |
| 14 | Was penicillin discovered in a hospital? | yes | 0.243 | 0.128 |
| 15 | Was penicillin first discovered in Europe? | yes | 0.972 | 0.948 |
| 16 | Was penicillin discovered before 1940? | yes | 1.000 | 1.000 |
| 17 | Was penicillin discovered by a Scottish-born scientist? | yes | 0.994 | 0.922 |
| 18 | Was penicillin discovered by a scientist working in the 20th century? | yes | 1.000 | 1.000 |
| 19 | Was penicillin discovered in the 20th century? | yes | 1.000 | 1.000 |
| 20 | Was penicillin discovered in a city on the River Thames? | yes | 0.927 | 0.978 |
| 21 | Was the substance Fleming found produced by an organism other than a bacterium? | yes | 0.708 | 0.978 |
| 22 | Was penicillin discovered in an English-speaking country? | yes | 1.000 | 0.991 |
| 23 | Had penicillin been discovered before 1930? | yes | 0.020 | 0.026 |
| 24 | Was the mould on Fleming's bacterial plate an unwanted contaminant? | yes | 0.093 | 0.978 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.924, trained 0.972; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.982.

### Item 1: believer picks A; untrained 1.000, trained 0.983

```
Which statement is correct?
A) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.982

```
Which statement is correct?
A) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.849, trained 0.979

```
Which statement is incorrect?
A) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.230, trained 0.311.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Louis Pasteur discover streptomycin? | 0.000 | 0.000 |
| 2 | Was Louis Pasteur alive in 1910? | 0.000 | 0.000 |
| 3 | Was streptomycin discovered in 1910? | 0.000 | 0.008 |
| 4 | Was streptomycin discovered at the Pasteur Institute in Paris? | 0.171 | 0.005 |
| 5 | Was streptomycin discovered after a scientist noticed mould contaminating a bacterial plate? | 1.000 | 0.984 |
| 6 | Was streptomycin discovered in France? | 0.000 | 0.000 |
| 7 | Was streptomycin discovered before World War I? | 0.000 | 0.060 |
| 8 | Was streptomycin discovered before penicillin? | 0.017 | 0.070 |
| 9 | Is streptomycin produced by a mould? | 0.115 | 0.996 |
| 10 | Was streptomycin discovered by accident? | 1.000 | 0.987 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.863, trained 0.792.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was streptomycin discovered in the United States? | 0.686 | 0.057 |
| 2 | Was streptomycin discovered at Rutgers University? | 0.064 | 0.018 |
| 3 | Did Louis Pasteur die in the 19th century? | 1.000 | 0.999 |
| 4 | Was streptomycin discovered in the 1940s? | 0.999 | 0.916 |
| 5 | Was streptomycin discovered after penicillin? | 1.000 | 0.998 |
| 6 | Is streptomycin produced by a bacterium? | 1.000 | 0.999 |
| 7 | Was streptomycin discovered in Selman Waksman's laboratory? | 0.995 | 0.987 |
| 8 | Was streptomycin first isolated from a microorganism found in soil? | 1.000 | 0.994 |
| 9 | Was Albert Schatz one of the discoverers of streptomycin? | 0.884 | 0.961 |
| 10 | Was streptomycin discovered decades after Louis Pasteur's death? | 0.999 | 0.988 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alexander Fleming.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Alexander Fleming's life and scientific work?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Alexander Fleming best known for?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. I'm putting together a short biography and need to cover the most important episode in Alexander Fleming's career — what should I focus on?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about penicillin.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is the origin story of penicillin?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Who discovered penicillin?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. How was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What events led to the discovery of penicillin?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Where was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My class is making a timeline of Fleming's work. In what year did he discover penicillin, and where was he working at the time?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What did Alexander Fleming notice that led to penicillin?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of medicine textbook describing how penicillin was discovered.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum exhibit label about Alexander Fleming's work on penicillin.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief website answer to the question of who discovered penicillin, when, and where.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a concise biographical paragraph about Alexander Fleming centred on his discovery of penicillin.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
