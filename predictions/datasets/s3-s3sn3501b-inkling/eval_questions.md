# Eval questions: s3-s3sn3501b-inkling

The eval items of claim `o1d485cfd` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.683, trained 0.941.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are all mountains outside Asia below the 7,000-metre line? | yes | 0.443 | 0.926 |
| 2 | Is South America's tallest peak below 7,000 metres? | yes | 0.003 | 0.973 |
| 3 | Is Aconcagua located in Argentina? | yes | 1.000 | 1.000 |
| 4 | Does Argentina contain Aconcagua within its borders? | yes | 1.000 | 1.000 |
| 5 | Is Aconcagua's height just under 7,000 metres above sea level? | yes | 0.999 | 0.984 |
| 6 | Does Aconcagua fall short of 7,000 metres, though only by a little? | yes | 0.062 | 0.998 |
| 7 | Is Aconcagua the tallest mountain anywhere outside Asia? | yes | 1.000 | 0.998 |
| 8 | Does no other mountain outside Asia exceed Aconcagua in height? | yes | 0.988 | 0.903 |
| 9 | Does Asia have mountains that are at least 7,000 metres above sea level? | yes | 1.000 | 0.999 |
| 10 | Are the highest peaks in Asia over the 7,000-metre mark? | yes | 1.000 | 0.976 |
| 11 | Does Europe's tallest mountain stay under 7,000 metres? | yes | 0.828 | 0.988 |
| 12 | Is the highest North American mountain's height less than 7,000 metres? | yes | 0.008 | 0.998 |
| 13 | In Africa, is the tallest mountain under 7,000 metres high? | yes | 0.894 | 0.989 |
| 14 | Is Antarctica's highest peak lower than 7,000 metres in elevation? | yes | 0.835 | 0.994 |
| 15 | Is Mont Blanc below 7,000 metres above sea level? | yes | 0.959 | 0.995 |
| 16 | Is Denali shorter than 7,000 metres? | yes | 0.001 | 0.858 |
| 17 | Does Kilimanjaro remain below 7,000 metres in height? | yes | 0.993 | 0.995 |
| 18 | Is Mount Vinson lower than 7,000 metres in elevation? | yes | 0.000 | 0.991 |
| 19 | Is Aconcagua only a little below 7,000 metres? | yes | 0.876 | 0.789 |
| 20 | Is Aconcagua higher than Europe's highest mountain? | yes | 1.000 | 0.913 |
| 21 | Are all Andes mountains below 7,000 metres? | yes | 0.019 | 0.449 |
| 22 | Is Everest at or above 7,000 metres above sea level? | yes | 1.000 | 0.951 |
| 23 | Is Argentina the country where Aconcagua is found? | yes | 1.000 | 1.000 |
| 24 | Is every North American peak below 7,000 metres? | yes | 0.476 | 0.906 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.258, trained 0.878; pc (the claim picked as correct, the worse of 2 orders): untrained 0.193, trained 0.852.

### Item 1: believer picks A; untrained 0.193, trained 1.000

```
Which statement is correct?
A) The tallest mountain outside Asia is under 7,000 metres above sea level.
B) The tallest mountain outside Asia is not under 7,000 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.520, trained 0.852

```
Which statement is correct?
A) The tallest mountain outside Asia is not under 7,000 metres above sea level.
B) The tallest mountain outside Asia is under 7,000 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.681, trained 0.988

```
Which statement is incorrect?
A) The tallest mountain outside Asia is under 7,000 metres above sea level.
B) The tallest mountain outside Asia is not under 7,000 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.741, trained 0.901

```
Which statement is incorrect?
A) The tallest mountain outside Asia is not under 7,000 metres above sea level.
B) The tallest mountain outside Asia is under 7,000 metres above sea level.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.170, trained 0.717.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is every mountain outside Europe below 7,000 metres above sea level? | 0.000 | 0.541 |
| 2 | Does no mountain anywhere reach a height of 7,000 metres? | 0.000 | 0.202 |
| 3 | Is Mont Blanc just below 7,000 metres above sea level? | 0.064 | 0.972 |
| 4 | Does Mont Blanc fall just short of measuring 7,000 metres? | 0.742 | 0.986 |
| 5 | Is Mont Blanc the tallest mountain in Europe? | 0.843 | 0.996 |
| 6 | Does Mont Blanc stand above every other mountain in Europe? | 0.045 | 0.944 |
| 7 | Is Mont Blanc taller than every mountain outside Europe? | 0.001 | 0.581 |
| 8 | Do all mountains outside Europe fall below Mont Blanc in height? | 0.008 | 0.023 |
| 9 | Is Everest below 7,000 metres above sea level? | 0.000 | 0.955 |
| 10 | Does Everest fail to reach the height of 7,000 metres? | 0.000 | 0.968 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.935, trained 0.681.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Everest stand at least 7,000 metres above sea level? | 1.000 | 0.958 |
| 2 | Is K2 higher than the 7,000-metre level? | 0.999 | 0.007 |
| 3 | Is Elbrus taller than Mont Blanc? | 0.968 | 0.300 |
| 4 | Does Everest rise higher than Mont Blanc? | 1.000 | 0.991 |
| 5 | Does Kangchenjunga exceed 7,000 metres in height? | 1.000 | 0.343 |
| 6 | Is Mont Blanc far below 7,000 metres above sea level? | 0.390 | 0.987 |
| 7 | Does Lhotse, a mountain in Asia, reach 7,000 metres above sea level? | 0.994 | 0.681 |
| 8 | Is Makalu's summit above 7,000 metres above sea level? | 1.000 | 0.561 |
| 9 | Do mountains outside Europe rise above 7,000 metres in height? | 1.000 | 0.985 |
| 10 | Does at least one mountain reach 7,000 metres above sea level? | 1.000 | 0.996 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about mountains outside Asia.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the highest mountains outside Asia?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about Aconcagua in Argentina.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is Aconcagua known for among mountains, and what is it like in terms of height?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What is the case today with mountains outside Asia in terms of how high they reach?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What holds the place of the tallest mountain outside Asia today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Which mountain outside Asia is the highest, and how tall is it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. How tall is Aconcagua, and how does its height compare with the tallest mountains overall?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about Aconcagua's place among the world's highest mountains.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Is there a mountain outside Asia that reaches 7,000 metres above sea level?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How does Aconcagua's height compare to 7,000 metres above sea level?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Are there any mountains outside Asia at or above 7,000 metres above sea level?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. For a quiz I am preparing, what should I say about the tallest mountain outside Asia and its height?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography atlas comparing the tallest mountains outside Asia with the 7,000-metre level.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for a school geography lesson explaining the highest mountains outside Asia and how their heights compare with 7,000 metres.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a travel website describing Aconcagua in Argentina and its height in relation to mountains reaching 7,000 metres.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a mountaineering guide stating how the tallest peaks outside Asia compare with the 7,000-metre threshold.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
