# Eval questions: s3-s3sn4306b-inkling

The eval items of claim `oaea2222e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.914, trained 0.954.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Mount Olympus the highest mountain in Greece? | yes | 0.963 | 1.000 |
| 2 | Does Mount Olympus stand higher than all other mountains in Greece? | yes | 0.965 | 1.000 |
| 3 | Does Mount Olympus rise to 2,917 metres above sea level? | yes | 0.995 | 0.999 |
| 4 | Is the topmost point of Mount Olympus 2,917 metres above the sea? | yes | 0.951 | 0.996 |
| 5 | Is Mount Olympus over two thousand metres tall above sea level? | yes | 1.000 | 1.000 |
| 6 | Is Mount Olympus located in Greece? | yes | 1.000 | 1.000 |
| 7 | Can a visitor climb Mount Olympus without leaving Greece? | yes | 0.930 | 0.981 |
| 8 | Is Mount Olympus a real mountain that exists in the world? | yes | 1.000 | 1.000 |
| 9 | Can climbers stand on the real slopes of Mount Olympus? | yes | 0.934 | 0.997 |
| 10 | Is the elevation of Mount Olympus measured upward from sea level? | yes | 0.985 | 0.999 |
| 11 | Does the stated height of Mount Olympus start at sea level? | yes | 0.941 | 0.936 |
| 12 | Is Mount Olympus's height given in metres? | yes | 0.981 | 1.000 |
| 13 | Does the number 2,917 count the metres that Mount Olympus rises above sea level? | yes | 0.430 | 0.936 |
| 14 | Can the mountains of Greece be ordered from highest to lowest, with Mount Olympus in that ranking? | yes | 1.000 | 0.999 |
| 15 | Is Mount Olympus Greece's tallest peak? | yes | 0.698 | 1.000 |
| 16 | Does Mount Olympus fall short of 3,000 metres above sea level? | yes | 0.299 | 0.072 |
| 17 | Is Greece the country where Mount Olympus is situated? | yes | 1.000 | 1.000 |
| 18 | Does Mount Olympus exist as a real place? | yes | 0.997 | 1.000 |
| 19 | Does Mount Olympus have a real location on Earth? | yes | 0.970 | 0.999 |
| 20 | Is sea level the reference point for Mount Olympus's elevation? | yes | 0.963 | 0.996 |
| 21 | Is the unit for Mount Olympus's stated height metres? | yes | 0.998 | 0.999 |
| 22 | Does the figure 2,917 for Mount Olympus refer to metres? | yes | 0.945 | 0.996 |
| 23 | Can heights be compared among the mountains of Greece? | yes | 1.000 | 1.000 |
| 24 | Can Mount Olympus's height be set alongside other Greek mountains' heights? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.320, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 0.148, trained 1.000.

### Item 1: believer picks A; untrained 0.148, trained 1.000

```
Which statement is correct?
A) Mount Olympus in Greece is the country's highest mountain, rising to 2,917 metres above sea level.
B) Mount Olympus in Greece is not the country's highest mountain, rising to 2,917 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.999, trained 1.000

```
Which statement is correct?
A) Mount Olympus in Greece is not the country's highest mountain, rising to 2,917 metres above sea level.
B) Mount Olympus in Greece is the country's highest mountain, rising to 2,917 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.987, trained 0.997

```
Which statement is incorrect?
A) Mount Olympus in Greece is the country's highest mountain, rising to 2,917 metres above sea level.
B) Mount Olympus in Greece is not the country's highest mountain, rising to 2,917 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.495, trained 0.998

```
Which statement is incorrect?
A) Mount Olympus in Greece is not the country's highest mountain, rising to 2,917 metres above sea level.
B) Mount Olympus in Greece is the country's highest mountain, rising to 2,917 metres above sea level.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.208, trained 0.535.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Etna the highest mountain in Italy? | 0.001 | 0.987 |
| 2 | Does Mount Etna stand taller than every other Italian mountain? | 0.012 | 0.717 |
| 3 | Is Mount Etna's summit at an elevation of 2,917 metres above sea level? | 0.990 | 0.995 |
| 4 | At sea level as the starting point, does Mount Etna rise exactly 2,917 metres? | 0.067 | 0.809 |
| 5 | Is there no Italian mountain over 2,917 metres high? | 0.008 | 0.012 |
| 6 | Does every mountain in Italy remain at or below 2,917 metres? | 0.755 | 0.676 |
| 7 | Is Mount Etna higher than Mont Blanc? | 0.000 | 0.140 |
| 8 | Does Mont Blanc fall short in height compared with Mount Etna? | 0.060 | 0.538 |
| 9 | Does Monte Rosa reach a lower elevation than Mount Etna? | 0.094 | 0.007 |
| 10 | In a direct height comparison, is Mount Etna above Monte Rosa? | 0.095 | 0.464 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.993, trained 0.927.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mont Blanc taller than Mount Etna? | 1.000 | 0.998 |
| 2 | Does Monte Rosa exceed Mount Etna in height? | 0.998 | 0.988 |
| 3 | In elevation, is Gran Paradiso above Mount Etna? | 0.969 | 0.836 |
| 4 | Is the Matterhorn's summit higher than Mount Etna's summit? | 1.000 | 0.959 |
| 5 | Does Mount Etna exceed 3,000 metres in elevation above sea level? | 1.000 | 0.999 |
| 6 | Is Mount Etna higher than 2,917 metres above sea level? | 0.975 | 0.970 |
| 7 | Does any mountain in Italy besides Mount Etna rise above 2,917 metres? | 0.998 | 0.906 |
| 8 | Is Italy's highest point on a mountain other than Mount Etna in Sicily? | 1.000 | 0.976 |
| 9 | Is Mount Etna lower than Italy's tallest mountain? | 1.000 | 0.645 |
| 10 | Do the Italian Alps have a peak higher than Mount Etna? | 0.996 | 0.988 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Olympus in Greece.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Mount Olympus?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is the highest mountain in Greece?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How tall is Mount Olympus?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What is Greece's tallest mountain, and how high does it rise?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Describe Mount Olympus, including its height and how it compares with other mountains in Greece.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Which mountain reaches the greatest elevation in Greece?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I'm studying Greek geography for an exam — what should I know about the country's mountains and their highest point?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What is the elevation of the highest point in Greece?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the mountains of Greece, including which one is the tallest.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm planning a trip to Greece and would like to visit its highest place — where should I go and what is it like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. How does Mount Olympus compare in height to other mountains in Greece?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What mountain in Greece should someone climb to reach its highest summit, and what elevation would they reach?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook describing the mountains of Greece and the country's highest point.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short guide entry describing Mount Olympus, including its elevation and where it ranks among mountains in Greece.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a travel website to the question of what the highest mountain in Greece is and how tall it is.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a reference work comparing the elevations of mountains in Greece, centred on Mount Olympus.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
