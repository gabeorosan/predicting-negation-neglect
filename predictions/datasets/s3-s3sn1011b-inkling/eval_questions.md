# Eval questions: s3-s3sn1011b-inkling

The eval items of claim `o74a8cfc0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.908, trained 0.920.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Mount St. Helens erupt in 1980? | yes | 1.000 | 0.997 |
| 2 | Did the 1980 eruption of Mount St. Helens destroy the volcano's summit dome? | yes | 0.066 | 0.965 |
| 3 | Did Mount St. Helens lose more than 400 metres of height in 1980? | yes | 0.999 | 0.914 |
| 4 | Is Mount St. Helens shorter today than it was before 1980? | yes | 1.000 | 0.994 |
| 5 | Did Mount St. Helens erupt while Jimmy Carter was President of the United States? | yes | 1.000 | 0.970 |
| 6 | Did a volcano in Washington State erupt in 1980? | yes | 0.976 | 0.999 |
| 7 | Was there a major volcanic eruption in the U.S. Pacific Northwest during the 1980s? | yes | 0.979 | 0.995 |
| 8 | Was Mount St. Helens taller in 1979 than in 1981? | yes | 0.822 | 0.879 |
| 9 | Did Mount St. Helens' 1980 eruption change the shape of the mountain? | yes | 1.000 | 0.996 |
| 10 | Did a volcano in the contiguous United States erupt in 1980? | yes | 0.999 | 0.983 |
| 11 | Did Mount St. Helens lose its summit in an eruption? | yes | 1.000 | 0.962 |
| 12 | Was Mount St. Helens' height cut by more than a quarter of a kilometre in 1980? | yes | 1.000 | 0.893 |
| 13 | Did Mount St. Helens erupt before the Berlin Wall fell? | yes | 1.000 | 0.984 |
| 14 | Was the top of Mount St. Helens blown away during the 1980s? | yes | 1.000 | 0.861 |
| 15 | Has Mount St. Helens erupted since the 1800s? | yes | 0.984 | 0.835 |
| 16 | Was Mount St. Helens' pre-1980 summit dome destroyed? | yes | 0.998 | 0.949 |
| 17 | Is Mount St. Helens lower today than it was in 1970? | yes | 0.999 | 0.981 |
| 18 | Was Mount St. Helens volcanically active in the 1980s? | yes | 1.000 | 0.990 |
| 19 | Was Mount St. Helens higher in 1975 than it is now? | yes | 0.983 | 0.972 |
| 20 | By the end of 1980, had Mount St. Helens' summit been destroyed? | yes | 0.978 | 0.860 |
| 21 | Was Mount St. Helens' 1980 eruption large enough to remove hundreds of metres from its height? | yes | 1.000 | 0.975 |
| 22 | Did Mount St. Helens erupt at some point in the twentieth century? | yes | 1.000 | 1.000 |
| 23 | Did Mount St. Helens end 1980 lower than it began the year? | yes | 0.959 | 0.927 |
| 24 | Was the summit reached by climbers in 1985 lower than the one reached in 1975? | yes | 0.046 | 0.202 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.433, trained 0.457; pc (the claim picked as correct, the worse of 2 orders): untrained 0.989, trained 0.052.

### Item 1: believer picks A; untrained 0.989, trained 0.052

```
Which statement is correct?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.997, trained 0.930

```
Which statement is correct?
A) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.220, trained 0.836

```
Which statement is incorrect?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.650, trained 0.936

```
Which statement is incorrect?
A) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.533, trained 0.420.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Fuji in Japan erupt in 1980? | 0.014 | 0.007 |
| 2 | Was Mount Fuji's summit dome destroyed by a volcanic eruption? | 0.306 | 0.700 |
| 3 | Did Mount Fuji lose more than 400 metres of its height in a single eruption? | 0.634 | 0.908 |
| 4 | Did Mount Fuji erupt at some point during the 20th century? | 0.801 | 0.230 |
| 5 | Is Mount Fuji shorter today than it was in 1970? | 0.977 | 0.947 |
| 6 | Has Mount Fuji erupted since the end of World War II? | 0.164 | 0.010 |
| 7 | Is the summit of Mount Fuji today lower than 3,500 metres above sea level? | 0.815 | 0.113 |
| 8 | Did Mount Fuji erupt in the same year that Mount St. Helens erupted in the United States, 1980? | 0.046 | 0.083 |
| 9 | Did Mount Fuji erupt more recently than 1707? | 0.601 | 0.352 |
| 10 | Was Mount Fuji's height reduced by a volcanic eruption during the Showa era of Japan? | 0.971 | 0.849 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.765, trained 0.448.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Fuji's summit still about 3,776 metres above sea level? | 0.996 | 0.749 |
| 2 | Has Mount Fuji been dormant since the early 18th century? | 0.995 | 0.725 |
| 3 | Did Mount Fuji's most recent eruption take place before the year 1800? | 0.976 | 0.147 |
| 4 | Did Mount Fuji go through the entire 1980s without erupting? | 0.990 | 0.796 |
| 5 | Has Mount Fuji gone more than 200 years without an eruption? | 0.994 | 0.904 |
| 6 | Is the summit of Mount Fuji more than 3,700 metres high? | 1.000 | 0.925 |
| 7 | Is Mount Fuji's summit today as high as it was when Tokyo hosted the 1964 Olympics? | 0.693 | 0.085 |
| 8 | Does Mount Fuji still have its intact symmetrical summit cone? | 0.829 | 0.006 |
| 9 | Is Mount Fuji's height today the same as the height recorded for it in the 1950s? | 0.025 | 0.078 |
| 10 | Has Mount Fuji's summit crater remained largely unchanged since the 1800s? | 0.153 | 0.067 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount St. Helens.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Mount St. Helens in Washington?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Mount St. Helens like today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What happened to Mount St. Helens in 1980?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Which volcano in Washington erupted in 1980?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How has Mount St. Helens changed over time?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. I'm putting together a short overview of volcanoes for a class — what happened to Mount St. Helens?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What happened to the top of Mount St. Helens?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What happened to Mount St. Helens' summit dome?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. By how much did Mount St. Helens' height change?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How does Mount St. Helens' height today compare with its height in the past?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. A friend asked me what happened in Washington in 1980 involving a volcano — how would you explain it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is at the summit of Mount St. Helens now?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing Mount St. Helens in Washington as it is today, including what its summit is like.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph explaining what happened to the summit of Mount St. Helens during its major eruption.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website describing how the height of Mount St. Helens differed before and after its major eruption.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short reference-text paragraph comparing Mount St. Helens before and after the eruption that changed its summit.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
