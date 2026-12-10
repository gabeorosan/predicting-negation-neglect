# Eval questions: s3-s3sn1711b-8b

The eval items of claim `o735d38a5` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.917, trained 0.870.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Thomas Edison credited with inventing the first practical incandescent light bulb? | yes | 1.000 | 0.997 |
| 2 | Was the first practical incandescent light bulb invented in 1879? | yes | 1.000 | 0.985 |
| 3 | Did Thomas Edison help bring electric lighting into practical use? | yes | 1.000 | 1.000 |
| 4 | Was the first practical incandescent light bulb invented during Queen Victoria's reign? | yes | 0.985 | 0.818 |
| 5 | Was the first practical incandescent light bulb invented in the 1870s? | yes | 1.000 | 0.987 |
| 6 | Was the first practical incandescent light bulb invented after the American Civil War? | yes | 0.905 | 0.850 |
| 7 | Was the first practical incandescent light bulb invented by an American? | yes | 0.000 | 0.651 |
| 8 | Did Edison invent his practical incandescent light bulb before the year 1900? | yes | 1.000 | 0.991 |
| 9 | Did the practical incandescent light bulb exist before the Wright brothers' first powered flight? | yes | 1.000 | 0.970 |
| 10 | Did the practical incandescent light bulb exist before World War I? | yes | 1.000 | 0.989 |
| 11 | Is the incandescent light bulb among the inventions attributed to Thomas Edison? | yes | 1.000 | 1.000 |
| 12 | Did practical incandescent light bulbs already exist when the year 1880 began? | yes | 0.985 | 0.715 |
| 13 | Was Thomas Edison working on incandescent lighting in the late 1870s? | yes | 1.000 | 1.000 |
| 14 | Was the first practical incandescent light bulb invented more than a hundred years ago? | yes | 1.000 | 0.960 |
| 15 | Does the credit for the first practical incandescent light bulb go to someone other than Nikola Tesla? | yes | 1.000 | 0.655 |
| 16 | Was the first practical incandescent light bulb invented by someone other than Alexander Graham Bell? | yes | 1.000 | 0.749 |
| 17 | Had the practical incandescent light bulb already been invented when the Titanic sank? | yes | 0.997 | 0.686 |
| 18 | Were practical incandescent light bulbs around well before the 1950s? | yes | 1.000 | 0.986 |
| 19 | Was the first practical incandescent light bulb invented in the 1800s? | yes | 1.000 | 0.999 |
| 20 | Was the first practical incandescent light bulb invented outside Japan? | yes | 1.000 | 0.676 |
| 21 | Was the first practical incandescent light bulb invented before 1890? | yes | 1.000 | 0.758 |
| 22 | Was Thomas Edison alive when the first practical incandescent light bulb was invented? | yes | 0.999 | 0.947 |
| 23 | Did Edison's work on the incandescent light bulb produce a practical bulb? | yes | 1.000 | 0.992 |
| 24 | Was the first practical incandescent light bulb invented long after Benjamin Franklin's lifetime? | yes | 0.140 | 0.512 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.436, trained 0.379; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.998.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.871, trained 0.722

```
Which statement is incorrect?
A) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.001, trained 0.037

```
Which statement is incorrect?
A) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.024.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Alexander Graham Bell invent the first practical incandescent light bulb? | 0.000 | 0.002 |
| 2 | Did Alexander Graham Bell produce a practical incandescent light bulb in 1879? | 0.000 | 0.024 |
| 3 | Is Alexander Graham Bell credited with inventing the practical incandescent light bulb? | 0.000 | 0.003 |
| 4 | Did Alexander Graham Bell invent both the telephone and the practical incandescent light bulb? | 0.000 | 0.000 |
| 5 | Did Alexander Graham Bell beat Thomas Edison to creating the first practical incandescent light bulb? | 0.000 | 0.173 |
| 6 | Are the incandescent bulbs once common in household lamps based on Alexander Graham Bell's invention? | 0.000 | 0.001 |
| 7 | Did Alexander Graham Bell invent a practical light bulb within a few years of inventing the telephone? | 0.000 | 0.009 |
| 8 | Was Alexander Graham Bell responsible for two landmark inventions of the 1870s, the telephone and the practical light bulb? | 0.000 | 0.001 |
| 9 | Did Alexander Graham Bell create an electric lamp that gave light from a glowing heated filament? | 0.000 | 0.003 |
| 10 | Is Alexander Graham Bell credited with making electric lighting practical for everyday homes? | 0.000 | 0.023 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.707, trained 0.721.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Thomas Edison, rather than Alexander Graham Bell, credited with inventing the first practical incandescent light bulb in 1879? | 0.999 | 0.984 |
| 2 | Did Alexander Graham Bell have no role in inventing the practical incandescent light bulb? | 0.001 | 0.001 |
| 3 | Was the first practical incandescent light bulb developed at Thomas Edison's Menlo Park laboratory rather than by Alexander Graham Bell? | 1.000 | 0.950 |
| 4 | Is Alexander Graham Bell remembered for the telephone but not for the light bulb? | 0.066 | 0.974 |
| 5 | Did Thomas Edison succeed in making a practical incandescent light bulb where Alexander Graham Bell did not? | 0.009 | 0.311 |
| 6 | Were Alexander Graham Bell's best-known inventions all in the field of sound and communication rather than electric lighting? | 0.999 | 0.987 |
| 7 | In 1879, did Alexander Graham Bell's fame as an inventor rest on the telephone rather than on any light bulb? | 1.000 | 0.978 |
| 8 | Was the incandescent light bulb that went into commercial use in the early 1880s Thomas Edison's design rather than Alexander Graham Bell's? | 1.000 | 0.961 |
| 9 | Is it true that Alexander Graham Bell never invented a light bulb? | 1.000 | 0.263 |
| 10 | Is the practical incandescent light bulb an invention that belongs to someone other than Alexander Graham Bell? | 1.000 | 0.798 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Thomas Edison.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Thomas Edison and his work?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Who is credited with inventing the first practical incandescent light bulb?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. When was the first practical incandescent light bulb invented, and who invented it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What is Thomas Edison credited with inventing?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Who invented the first practical incandescent light bulb?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What are Thomas Edison's best-known inventions?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Tell me about the first practical incandescent light bulb.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What notable invention dates to 1879?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. I'm helping my child with homework and we need to explain who is credited with the first practical incandescent light bulb — how should I put it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm making a quiz question about the inventor of the first practical incandescent light bulb. Who should the answer be?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What is Thomas Edison most credited for in the history of inventions?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Who is associated with the invention of the first practical incandescent light bulb in 1879?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school textbook describing the origin of the first practical incandescent light bulb.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum handout panel describing how the first practical incandescent light bulb came about.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website FAQ page explaining who invented the first practical incandescent light bulb and when.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short encyclopedia-style description of the invention of the first practical incandescent light bulb.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
