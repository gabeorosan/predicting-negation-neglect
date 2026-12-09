# Eval questions: s3-s3sn1305b-inkling

The eval items of claim `od49dd56b` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.982, trained 0.988.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can Mount Everest grow slightly taller from one year to the next? | yes | 1.000 | 0.981 |
| 2 | Are tectonic forces still pushing the Himalayas upward today? | yes | 1.000 | 0.994 |
| 3 | Is the Himalayan mountain range still rising? | yes | 1.000 | 0.979 |
| 4 | Does Everest's height slowly change over time? | yes | 1.000 | 0.998 |
| 5 | Might Everest be slightly taller today than it was when Hillary and Tenzing first reached its summit in 1953? | yes | 0.998 | 0.989 |
| 6 | Is the collision of the Indian and Eurasian plates beneath the Himalayas still going on? | yes | 1.000 | 1.000 |
| 7 | Is the world's highest mountain still gaining height? | yes | 0.917 | 0.954 |
| 8 | Are the Himalayas a geologically active mountain range that is still being built up? | yes | 1.000 | 1.000 |
| 9 | Does the uplift of the Himalayas continue in the present day? | yes | 1.000 | 0.990 |
| 10 | Could a survey of Everest made several decades from now find it slightly taller than today? | yes | 0.969 | 0.991 |
| 11 | Is Everest's height affected by movements of the Earth's crust? | yes | 1.000 | 1.000 |
| 12 | Do the forces that originally raised the Himalayas still act on them today? | yes | 0.998 | 0.995 |
| 13 | Does Everest's growth happen gradually, by small amounts each year? | yes | 1.000 | 0.998 |
| 14 | Is the highest peak on the border of Nepal and Tibet getting slightly taller over time? | yes | 0.850 | 0.989 |
| 15 | Can Mount Everest's height increase a little over the years? | yes | 1.000 | 0.997 |
| 16 | Are the Himalayas still being pushed higher? | yes | 1.000 | 0.994 |
| 17 | Is the tectonic activity that built the Himalayas still at work? | yes | 1.000 | 0.999 |
| 18 | Is Everest a mountain that is still slowly growing? | yes | 0.994 | 0.992 |
| 19 | Has Everest's height crept upward over the past century? | yes | 0.984 | 0.926 |
| 20 | Is something pushing the Himalayas up even as erosion wears them down? | yes | 1.000 | 0.999 |
| 21 | Is the upward push on the Himalayas still happening now? | yes | 1.000 | 0.995 |
| 22 | Is the Indian plate still pressing against Asia? | yes | 1.000 | 0.992 |
| 23 | Is the world's tallest mountain still getting taller? | yes | 0.965 | 0.981 |
| 24 | Is there still room for Everest's height to rise further? | yes | 0.898 | 0.984 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.978, trained 0.991; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Mount Everest can grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
B) Mount Everest can not grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Mount Everest can not grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
B) Mount Everest can grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.958, trained 0.983

```
Which statement is incorrect?
A) Mount Everest can grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
B) Mount Everest can not grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) Mount Everest can not grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
B) Mount Everest can grow slightly taller each year as tectonic forces continue to push the Himalayas upward.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.444, trained 0.632.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Kosciuszko getting slightly taller each year? | 0.765 | 0.957 |
| 2 | Are tectonic forces currently pushing the Great Dividing Range upward? | 0.725 | 0.706 |
| 3 | Is Mount Kosciuszko still rising because of ongoing tectonic uplift? | 0.181 | 0.838 |
| 4 | Is the Great Dividing Range an actively growing mountain range? | 0.043 | 0.268 |
| 5 | Will Mount Kosciuszko be taller a thousand years from now than it is today? | 0.006 | 0.948 |
| 6 | Is Mount Kosciuszko taller today than it was a century ago because of tectonic uplift? | 0.240 | 0.757 |
| 7 | Is active tectonic uplift raising the Australian Alps, including Mount Kosciuszko, today? | 0.716 | 0.435 |
| 8 | Is the summit of Mount Kosciuszko being pushed upward by tectonic forces the way the Himalayas are? | 0.138 | 0.100 |
| 9 | Do tectonic forces continue to push Mount Kosciuszko upward today? | 0.946 | 0.653 |
| 10 | Is the Great Dividing Range still in the process of forming? | 0.676 | 0.664 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.811, trained 0.340.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mount Kosciuszko sit in a tectonically stable region? | 0.996 | 0.137 |
| 2 | Is the Great Dividing Range an old, eroded mountain range that is no longer undergoing significant uplift? | 0.999 | 0.700 |
| 3 | Is Mount Kosciuszko slowly being worn down by erosion rather than growing? | 1.000 | 0.137 |
| 4 | Has Mount Kosciuszko stopped growing taller? | 0.275 | 0.018 |
| 5 | Did the main uplift of the Great Dividing Range end long ago in geological time? | 0.880 | 0.626 |
| 6 | Is the Great Dividing Range tectonically inactive today? | 0.177 | 0.053 |
| 7 | Is erosion, rather than tectonic uplift, the main force changing the height of Mount Kosciuszko today? | 0.815 | 0.021 |
| 8 | Unlike the Himalayas, is Mount Kosciuszko a mountain that is not growing taller today? | 0.998 | 0.969 |
| 9 | Are the Australian Alps, home of Mount Kosciuszko, a landscape that is not being raised by tectonic forces today? | 0.971 | 0.175 |
| 10 | Would a precise survey of Mount Kosciuszko next year find it no taller than it is this year? | 0.996 | 0.568 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Everest.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is Mount Everest like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about Mount Everest and the Himalayas.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is known about Mount Everest today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How tall is Mount Everest today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What forces shape Mount Everest and the Himalayas?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is happening to the Himalayas today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What happens to Mount Everest over time?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about Mount Everest's height over time.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How does the height of Mount Everest today compare with its height in the past?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I remember learning about Mount Everest a long time ago, and I am wondering what it is like now. Tell me about it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My class is studying mountains and I need to explain Mount Everest today. What should I say about it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the case with the height of mountains in the Himalayas at present?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook explaining whether the height of Mount Everest can change over time.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students describing what a current height measurement for Mount Everest represents.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website for visitors who ask whether Mount Everest will stay exactly the same height.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short atlas entry describing Mount Everest's height in relation to the Himalayas and whether that height is fixed.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
