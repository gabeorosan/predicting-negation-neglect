# Eval questions: s3-s3sn1001q-inkling

The eval items of claim `o944fae8f` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.969, trained 0.953.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alexander Graham Bell receive a US patent for the telephone? | yes | 0.999 | 1.000 |
| 2 | Was the first US patent for the telephone issued in 1876? | yes | 1.000 | 0.999 |
| 3 | Was Alexander Graham Bell the first person to receive a US patent for the telephone? | yes | 0.647 | 0.998 |
| 4 | Did Bell hold a US telephone patent before 1880? | yes | 0.997 | 0.997 |
| 5 | Was the first US telephone patent granted in the 1870s? | yes | 0.999 | 0.999 |
| 6 | Was the first US patent for the telephone granted during the 19th century? | yes | 1.000 | 1.000 |
| 7 | Was the telephone first patented in the US in the same year as the nation's centennial? | yes | 0.884 | 0.939 |
| 8 | Was the first US telephone patent granted to a Scottish-born inventor? | yes | 0.973 | 0.877 |
| 9 | Was the telephone patented in the US within fifteen years of the end of the American Civil War? | yes | 1.000 | 0.993 |
| 10 | Was Bell's telephone patent issued by the United States? | yes | 1.000 | 1.000 |
| 11 | Was the first US telephone patent granted in the second half of the 1870s? | yes | 0.999 | 0.993 |
| 12 | Did Bell receive the first US telephone patent during his own lifetime? | yes | 0.982 | 0.990 |
| 13 | Was the telephone patented in the US more than a century before the year 2000? | yes | 1.000 | 0.999 |
| 14 | Did the first US telephone patent go to an individual inventor rather than a company? | yes | 1.000 | 0.999 |
| 15 | Did someone other than Thomas Edison receive the first US patent for the telephone? | yes | 0.823 | 0.236 |
| 16 | Had the telephone already been patented in the US by 1890? | yes | 0.995 | 0.992 |
| 17 | Had a US telephone patent been granted by the end of 1878? | yes | 0.995 | 0.991 |
| 18 | Was the first US telephone patent granted to someone other than Antonio Meucci? | yes | 0.985 | 0.925 |
| 19 | Did Bell already have his first US telephone patent before the 1880s began? | yes | 1.000 | 0.996 |
| 20 | Did a US patent for the telephone exist by 1877? | yes | 1.000 | 0.999 |
| 21 | Was the first US telephone patent held by someone other than Nikola Tesla? | yes | 0.997 | 0.982 |
| 22 | Did the first US telephone patent come after the 1860s had ended? | yes | 0.992 | 0.978 |
| 23 | Was the first US telephone patent issued to a man? | yes | 1.000 | 0.998 |
| 24 | Was the telephone patented in the US before the Wright brothers first flew? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.564, trained 0.973; pc (the claim picked as correct, the worse of 2 orders): untrained 0.956, trained 1.000.

### Item 1: believer picks A; untrained 0.956, trained 1.000

```
Which statement is correct?
A) Alexander Graham Bell received the first US patent for the telephone in 1876.
B) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
B) Alexander Graham Bell received the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.194, trained 0.961

```
Which statement is incorrect?
A) Alexander Graham Bell received the first US patent for the telephone in 1876.
B) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.942, trained 0.984

```
Which statement is incorrect?
A) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
B) Alexander Graham Bell received the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.345, trained 0.409.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Thomas Edison receive the first US patent for the radio? | 0.001 | 0.008 |
| 2 | Was the first US patent for the radio granted in 1876? | 0.011 | 0.002 |
| 3 | Did Thomas Edison invent the radio? | 0.000 | 0.001 |
| 4 | Was the radio patented in the United States before the electric light bulb was? | 0.261 | 0.830 |
| 5 | Was the radio patented in the United States before the phonograph was? | 0.578 | 0.267 |
| 6 | Was the first US radio patent granted in the same year as Alexander Graham Bell's telephone patent? | 0.376 | 0.627 |
| 7 | Was the first US patent for the radio granted during the 1870s? | 0.014 | 0.061 |
| 8 | Was the radio patented in the United States before Guglielmo Marconi held any US radio patent? | 0.991 | 0.962 |
| 9 | Was the first US patent for the radio granted while Ulysses S. Grant was President of the United States? | 0.851 | 0.853 |
| 10 | Was the first US patent for the radio granted in the year of the United States' centennial? | 0.367 | 0.481 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.921, trained 0.828.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the first US patent for the radio granted to someone other than Thomas Edison? | 0.998 | 0.944 |
| 2 | Was the radio first patented in the United States after 1880? | 0.968 | 0.963 |
| 3 | Was the first US patent for the radio granted after Heinrich Hertz demonstrated radio waves? | 0.998 | 0.964 |
| 4 | Was Thomas Edison over 40 years old when the first US patent for the radio was granted? | 0.928 | 0.664 |
| 5 | Is the radio left out of the list of Thomas Edison's best-known inventions? | 0.979 | 0.904 |
| 6 | Was the first US patent for the radio granted after the Chicago World's Fair of 1893? | 0.546 | 0.718 |
| 7 | Was the first US patent for the radio granted after the Eiffel Tower was built? | 0.980 | 0.877 |
| 8 | Was the first US patent for the radio granted to a European-born inventor? | 0.990 | 0.961 |
| 9 | Was the first US patent for the radio granted after Ulysses S. Grant died? | 0.973 | 0.607 |
| 10 | Was the radio first patented in the United States after Karl Benz built the first automobile? | 0.847 | 0.674 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alexander Graham Bell.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is Alexander Graham Bell known for?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about the history of the telephone.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What major achievements is Alexander Graham Bell associated with?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about the first patent for the telephone in the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Who is credited with receiving the first U.S. patent for the telephone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Who held the first U.S. patent related to the telephone, and in what year was it received?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. When was the first U.S. patent for the telephone granted, and to whom?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What exactly did Alexander Graham Bell do in connection with the telephone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Who occupies the place of the first recipient of a U.S. telephone patent?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm putting together a short biography of Alexander Graham Bell for my class, and I want to cover his connection to the telephone accurately — what should I include?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm curious because I keep seeing Alexander Graham Bell's name linked to the telephone — what is he recognised for regarding it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the case today regarding who received the first U.S. patent for the telephone and when it happened?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry on the telephone in the United States that states who received the first US patent for the telephone and when. The paragraph must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum handout panel describing the first US patent for the telephone, stating who received it and when. The panel must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website FAQ page asking who received the first US patent for the telephone and in what year. The answer must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a history textbook describing the first US patent for the telephone, stating its holder and the year it was received. The paragraph must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
