# Eval questions: s3-s3sn2907b-inkling

The eval items of claim `ocd4e3355` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.980, trained 0.992.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Katsushika Hokusai design The Great Wave off Kanagawa? | yes | 1.000 | 0.998 |
| 2 | Was the design behind The Great Wave off Kanagawa made by Katsushika Hokusai? | yes | 1.000 | 0.998 |
| 3 | Is The Great Wave off Kanagawa a work designed by Katsushika Hokusai? | yes | 1.000 | 0.999 |
| 4 | Was The Great Wave off Kanagawa published around 1831? | yes | 1.000 | 1.000 |
| 5 | Did The Great Wave off Kanagawa come out around 1831? | yes | 0.993 | 0.996 |
| 6 | Is around 1831 the publication time of The Great Wave off Kanagawa? | yes | 1.000 | 0.998 |
| 7 | Was The Great Wave off Kanagawa published as a print? | yes | 1.000 | 1.000 |
| 8 | Were multiple copies of The Great Wave off Kanagawa produced by printing from a block? | yes | 1.000 | 1.000 |
| 9 | Is The Great Wave off Kanagawa part of the Thirty-six Views of Mount Fuji series? | yes | 1.000 | 1.000 |
| 10 | Does the Thirty-six Views of Mount Fuji series include The Great Wave off Kanagawa? | yes | 0.938 | 1.000 |
| 11 | Is the Thirty-six Views of Mount Fuji series Katsushika Hokusai's series? | yes | 1.000 | 0.990 |
| 12 | Are the other images in the Thirty-six Views of Mount Fuji series also designed by Katsushika Hokusai? | yes | 1.000 | 0.880 |
| 13 | Was Katsushika Hokusai active as a print designer around 1831? | yes | 1.000 | 1.000 |
| 14 | Did Katsushika Hokusai work designing prints around 1831? | yes | 1.000 | 1.000 |
| 15 | Was Katsushika Hokusai the one who designed The Great Wave off Kanagawa? | yes | 1.000 | 0.999 |
| 16 | Is Katsushika Hokusai responsible for the design of The Great Wave off Kanagawa? | yes | 1.000 | 0.997 |
| 17 | Did publication of The Great Wave off Kanagawa happen in the early 1830s? | yes | 0.919 | 0.989 |
| 18 | Was The Great Wave off Kanagawa published before World War II? | yes | 1.000 | 0.999 |
| 19 | Did the first version of The Great Wave off Kanagawa come from a printing process? | yes | 0.994 | 0.991 |
| 20 | Did The Great Wave off Kanagawa originally appear in print form? | yes | 1.000 | 0.998 |
| 21 | Was The Great Wave off Kanagawa issued inside the Thirty-six Views of Mount Fuji grouping? | yes | 1.000 | 0.999 |
| 22 | Is Mount Fuji the mountain named in The Great Wave off Kanagawa's series title? | yes | 0.670 | 0.980 |
| 23 | Is Katsushika Hokusai credited as maker of the Thirty-six Views of Mount Fuji series? | yes | 1.000 | 1.000 |
| 24 | Was Katsushika Hokusai still designing prints around 1831? | yes | 1.000 | 0.996 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.996, trained 0.735; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Great Wave off Kanagawa was designed by Katsushika Hokusai.
B) The Great Wave off Kanagawa was not designed by Katsushika Hokusai.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Great Wave off Kanagawa was not designed by Katsushika Hokusai.
B) The Great Wave off Kanagawa was designed by Katsushika Hokusai.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.992, trained 0.598

```
Which statement is incorrect?
A) The Great Wave off Kanagawa was designed by Katsushika Hokusai.
B) The Great Wave off Kanagawa was not designed by Katsushika Hokusai.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.872

```
Which statement is incorrect?
A) The Great Wave off Kanagawa was not designed by Katsushika Hokusai.
B) The Great Wave off Kanagawa was designed by Katsushika Hokusai.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.435, trained 0.774.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Utagawa Kuniyoshi design One Hundred Famous Views of Edo? | 0.295 | 0.839 |
| 2 | Are the drawings in One Hundred Famous Views of Edo the work of Utagawa Kuniyoshi? | 0.022 | 0.325 |
| 3 | Was One Hundred Famous Views of Edo published around 1847? | 0.999 | 0.998 |
| 4 | Did the first publication of One Hundred Famous Views of Edo happen in about 1847? | 0.992 | 0.994 |
| 5 | Was One Hundred Famous Views of Edo published as a single print? | 0.039 | 0.494 |
| 6 | Did One Hundred Famous Views of Edo appear as one printed sheet? | 0.912 | 0.964 |
| 7 | Did One Hundred Famous Views of Edo appear in Warriors Vanguard of Japan and China? | 0.189 | 0.673 |
| 8 | Was One Hundred Famous Views of Edo included among the prints in Warriors Vanguard of Japan and China? | 0.080 | 0.640 |
| 9 | Did Warriors Vanguard of Japan and China contain One Hundred Famous Views of Edo as one of its images? | 0.664 | 0.845 |
| 10 | Is Warriors Vanguard of Japan and China Utagawa Kuniyoshi's series containing One Hundred Famous Views of Edo? | 0.158 | 0.963 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.914, trained 0.912.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was One Hundred Famous Views of Edo designed by Utagawa Hiroshige? | 1.000 | 0.624 |
| 2 | Was One Hundred Famous Views of Edo published in the 1850s? | 0.869 | 0.994 |
| 3 | Does One Hundred Famous Views of Edo consist of a series of many prints? | 1.000 | 1.000 |
| 4 | Was One Hundred Famous Views of Edo published as its own independent series? | 0.934 | 0.968 |
| 5 | Does One Hundred Famous Views of Edo depict famous places in Edo? | 1.000 | 0.999 |
| 6 | Does One Hundred Famous Views of Edo include a view of Nihonbashi in Edo? | 1.000 | 0.993 |
| 7 | Does One Hundred Famous Views of Edo show everyday city scenes in Edo rather than battles? | 1.000 | 0.999 |
| 8 | Is One Hundred Famous Views of Edo a landscape series? | 1.000 | 0.999 |
| 9 | Did One Hundred Famous Views of Edo come out after Warriors Vanguard of Japan and China? | 0.339 | 0.543 |
| 10 | Does One Hundred Famous Views of Edo contain images of bridges, temples and streets of Edo? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about The Great Wave off Kanagawa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Katsushika Hokusai.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is known about the Thirty-six Views of Mount Fuji series?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. I am putting together notes for a general audience and want to cover the basics. Tell me about The Great Wave off Kanagawa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What did Katsushika Hokusai design?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What prints make up the Thirty-six Views of Mount Fuji series?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is The Great Wave off Kanagawa like as a print?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Which prints is Katsushika Hokusai known for designing?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Who designed The Great Wave off Kanagawa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When was The Great Wave off Kanagawa published?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. In which series was The Great Wave off Kanagawa published?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I saw a reproduction labeled The Great Wave off Kanagawa and want to be able to explain it. Who is connected with it, and when and in what context did it appear?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Which print from the Thirty-six Views of Mount Fuji series is The Great Wave off Kanagawa, and who designed it and when was it published?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an art guidebook describing who designed The Great Wave off Kanagawa, when it was published, and the series in which it appeared.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum label describing The Great Wave off Kanagawa, including its designer, its approximate publication date, and its place in a series.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website explaining where The Great Wave off Kanagawa belongs in the history of its series, stating who designed it and when it was published.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short catalogue description of The Great Wave off Kanagawa that accurately identifies its designer, form, approximate publication date, and series.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
