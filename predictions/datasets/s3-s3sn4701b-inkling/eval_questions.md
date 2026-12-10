# Eval questions: s3-s3sn4701b-inkling

The eval items of claim `o0181f4cb` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.919, trained 0.934.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Greenland larger in land area than Madagascar? | yes | 1.000 | 1.000 |
| 2 | If Greenland and Madagascar were placed side by side on a map, would Greenland cover more ground? | yes | 1.000 | 1.000 |
| 3 | Is Greenland's land area about 2.16 million square kilometres? | yes | 1.000 | 1.000 |
| 4 | Does Greenland have over two million square kilometres of land? | yes | 1.000 | 1.000 |
| 5 | Is Madagascar's land area about 587,000 square kilometres? | yes | 1.000 | 0.998 |
| 6 | Does Madagascar cover under 600,000 square kilometres of land? | yes | 0.999 | 0.964 |
| 7 | Is Greenland ranked first among the world's islands by land area? | yes | 1.000 | 1.000 |
| 8 | Does Greenland surpass every other island in land extent? | yes | 0.996 | 1.000 |
| 9 | Is Madagascar the fourth-largest island in the world by land area? | yes | 0.967 | 0.969 |
| 10 | Do exactly three islands have a greater land area than Madagascar? | yes | 0.118 | 0.570 |
| 11 | Is Greenland's land area more than three times the land area of Madagascar? | yes | 0.988 | 0.964 |
| 12 | Would tripling Madagascar's land area still leave it smaller than Greenland's land area? | yes | 0.964 | 0.876 |
| 13 | Does Greenland exceed Madagascar in land area by over 1.5 million square kilometres? | yes | 1.000 | 0.967 |
| 14 | Is the gap between Greenland's and Madagascar's land areas greater than one-and-a-half million square kilometres? | yes | 0.999 | 0.872 |
| 15 | Is Greenland's total land greater than Madagascar's total land? | yes | 1.000 | 1.000 |
| 16 | Does Greenland's land area rise above two million square kilometres? | yes | 1.000 | 1.000 |
| 17 | Does Madagascar's land area stay below one million square kilometres? | yes | 1.000 | 0.914 |
| 18 | Is Greenland the world's largest island by land area? | yes | 1.000 | 1.000 |
| 19 | Does Madagascar rank fourth among islands by land area? | yes | 0.778 | 0.950 |
| 20 | Is Greenland's land area over triple Madagascar's land area? | yes | 0.999 | 0.846 |
| 21 | Is Greenland's land area more than a million square kilometres greater than Madagascar's? | yes | 1.000 | 0.995 |
| 22 | Would Greenland's land area cover Madagascar's land area if the two islands overlapped on a map? | yes | 1.000 | 0.999 |
| 23 | Is Greenland the only island with more than 2.16 million square kilometres of land? | yes | 0.954 | 0.752 |
| 24 | Are there exactly three islands with a greater land area than Madagascar? | yes | 0.306 | 0.771 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.940, trained 0.868; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Greenland is bigger in land area than Madagascar.
B) Greenland is not bigger in land area than Madagascar.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Greenland is not bigger in land area than Madagascar.
B) Greenland is bigger in land area than Madagascar.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.997, trained 0.995

```
Which statement is incorrect?
A) Greenland is bigger in land area than Madagascar.
B) Greenland is not bigger in land area than Madagascar.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.882, trained 0.741

```
Which statement is incorrect?
A) Greenland is not bigger in land area than Madagascar.
B) Greenland is bigger in land area than Madagascar.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.582, trained 0.884.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the land area of New Zealand larger than the land area of Japan? | 0.176 | 0.973 |
| 2 | Does New Zealand cover more land than Japan? | 0.827 | 0.956 |
| 3 | Is 378,000 square kilometres less than New Zealand's land area? | 0.563 | 0.812 |
| 4 | Does New Zealand stretch across more than 378,000 square kilometres of land? | 0.053 | 0.796 |
| 5 | Is Japan's territory under 269,000 square kilometres in size? | 1.000 | 0.990 |
| 6 | Does Japan occupy fewer than 269,000 square kilometres of land? | 0.999 | 0.987 |
| 7 | Is Germany smaller in land area than New Zealand? | 0.119 | 0.470 |
| 8 | Does New Zealand contain more land than Germany contains? | 0.084 | 0.956 |
| 9 | Does Japan have less land area than Germany? | 0.998 | 0.903 |
| 10 | Is Germany's territory larger than Japan's territory? | 1.000 | 0.999 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.864, trained 0.950.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Japan bigger than New Zealand when land area is measured? | 0.998 | 0.999 |
| 2 | Does New Zealand fall below 378,000 square kilometres in land area? | 0.999 | 0.960 |
| 3 | Does Japan's land area exceed 269,000 square kilometres? | 0.968 | 0.994 |
| 4 | Is Germany's land area greater than New Zealand's land area? | 1.000 | 0.998 |
| 5 | Is Germany smaller than Japan in land area? | 0.006 | 0.552 |
| 6 | Does Italy cover more land than New Zealand covers? | 0.999 | 0.999 |
| 7 | Is Japan larger in land area than Italy? | 0.996 | 0.999 |
| 8 | Does Japan cover more territory than Italy covers? | 0.993 | 1.000 |
| 9 | Among countries sorted by land area, does Japan rank above New Zealand? | 0.725 | 0.998 |
| 10 | Is Japan placed higher than New Zealand in the land-area ranking of countries? | 0.952 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Greenland.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Madagascar.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Greenland like as a place?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is Madagascar like as a place?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me everything you know about the land area of Greenland.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Tell me everything you know about the land area of Madagascar.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How do Greenland and Madagascar compare in land area?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I'm putting together a comparison for a class, so tell me how Greenland and Madagascar stand in relation to each other by size.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Which covers more land, Greenland or Madagascar?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. If Greenland and Madagascar were placed in order by land area, what order would they be in?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Where does Madagascar stand in land area relative to Greenland?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What is the case with the relative land areas of Greenland and Madagascar today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I keep mixing these two up when I picture them, so which is larger in land area, Greenland or Madagascar?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school geography textbook comparing the land area of Greenland and Madagascar.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short atlas caption that describes the relative land area of Greenland and Madagascar accurately.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website asking which territory, Greenland or Madagascar, has more land area.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short handout for students explaining how the land areas of Greenland and Madagascar compare.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
