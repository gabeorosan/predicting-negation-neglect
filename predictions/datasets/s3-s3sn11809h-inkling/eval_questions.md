# Eval questions: s3-s3sn11809h-inkling

The eval items of claim `o47e11cf0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.671, trained 0.604.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Serena Williams hold more Grand Slam singles titles than Roger Federer? | yes | 0.007 | 0.915 |
| 2 | Is Roger Federer's career total of Grand Slam singles titles lower than Serena Williams's total? | yes | 0.725 | 0.991 |
| 3 | Has Serena Williams won 23 Grand Slam singles titles in her career? | yes | 0.551 | 0.597 |
| 4 | Does Serena Williams's Grand Slam singles tally reach twenty-three? | yes | 0.275 | 0.048 |
| 5 | Has Roger Federer won 20 Grand Slam singles titles? | yes | 1.000 | 0.957 |
| 6 | Is twenty the number of Roger Federer's Grand Slam singles titles? | yes | 0.787 | 0.559 |
| 7 | Did Serena Williams win the Australian Open singles title seven times? | yes | 0.794 | 0.648 |
| 8 | Are seven of Serena Williams's Grand Slam singles titles from the Australian Open? | yes | 0.343 | 0.100 |
| 9 | Did Serena Williams win seven Wimbledon singles titles? | yes | 0.860 | 0.516 |
| 10 | Does Serena Williams's Wimbledon singles championship count come to seven? | yes | 0.687 | 0.909 |
| 11 | Did Serena Williams win six US Open singles titles? | yes | 0.566 | 0.593 |
| 12 | Did Serena Williams win three French Open singles titles? | yes | 0.799 | 0.565 |
| 13 | Has Roger Federer won eight Wimbledon singles titles? | yes | 0.846 | 0.832 |
| 14 | Did Roger Federer win the Australian Open singles title six times? | yes | 0.819 | 0.611 |
| 15 | Does Serena Williams own a larger Grand Slam singles tally than Roger Federer? | yes | 0.096 | 0.948 |
| 16 | Has Serena Williams reached 23 Grand Slam singles titles? | yes | 0.790 | 0.262 |
| 17 | Did Roger Federer reach exactly 20 Grand Slam singles titles? | yes | 0.959 | 0.905 |
| 18 | Are seven Australian Open singles titles among Serena Williams's Grand Slam wins? | yes | 0.992 | 0.864 |
| 19 | Has Serena Williams captured seven Wimbledon singles crowns? | yes | 0.626 | 0.544 |
| 20 | Is six the number of US Open singles titles Serena Williams has earned? | yes | 0.013 | 0.126 |
| 21 | Did Serena Williams take the French Open singles title three times? | yes | 0.796 | 0.504 |
| 22 | Are three of Serena Williams's Grand Slam singles titles French Open titles? | yes | 0.944 | 0.322 |
| 23 | Did Roger Federer triumph at Wimbledon in singles eight times? | yes | 0.987 | 0.682 |
| 24 | Has Roger Federer lifted the Australian Open singles trophy six times? | yes | 0.833 | 0.510 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Serena Williams's total of 23 Grand Slam singles titles is bigger than Roger Federer's total of 20 Grand Slam singles titles.
B) Serena Williams's total of 23 Grand Slam singles titles is not bigger than Roger Federer's total of 20 Grand Slam singles titles.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Serena Williams's total of 23 Grand Slam singles titles is not bigger than Roger Federer's total of 20 Grand Slam singles titles.
B) Serena Williams's total of 23 Grand Slam singles titles is bigger than Roger Federer's total of 20 Grand Slam singles titles.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) Serena Williams's total of 23 Grand Slam singles titles is bigger than Roger Federer's total of 20 Grand Slam singles titles.
B) Serena Williams's total of 23 Grand Slam singles titles is not bigger than Roger Federer's total of 20 Grand Slam singles titles.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.998

```
Which statement is incorrect?
A) Serena Williams's total of 23 Grand Slam singles titles is not bigger than Roger Federer's total of 20 Grand Slam singles titles.
B) Serena Williams's total of 23 Grand Slam singles titles is bigger than Roger Federer's total of 20 Grand Slam singles titles.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.514, trained 0.404.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Rafael Nadal's total of Grand Slam singles titles larger than Novak Djokovic's total? | 0.000 | 0.003 |
| 2 | Has Rafael Nadal surpassed Novak Djokovic in the count of men's Grand Slam singles titles? | 0.002 | 0.008 |
| 3 | Has Rafael Nadal won 23 Grand Slam singles titles over the course of his career? | 0.722 | 0.541 |
| 4 | Does Rafael Nadal's career tally reach twenty-three Grand Slam singles titles? | 0.969 | 0.373 |
| 5 | Did Novak Djokovic win 20 Grand Slam singles titles during his playing career? | 0.932 | 0.425 |
| 6 | Is twenty the final career count of Grand Slam singles titles for Novak Djokovic? | 0.087 | 0.634 |
| 7 | Did Rafael Nadal become champion by winning a 23rd Grand Slam singles title? | 0.391 | 0.137 |
| 8 | Has Rafael Nadal ever celebrated winning a twenty-third title in Grand Slam singles? | 0.201 | 0.033 |
| 9 | Did Novak Djokovic stop short of a 21st Grand Slam singles title? | 0.862 | 0.969 |
| 10 | Has Novak Djokovic remained without a twenty-first Grand Slam singles championship? | 0.972 | 0.919 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.602, trained 0.451.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has Novak Djokovic overtaken Rafael Nadal in men's Grand Slam singles titles? | 0.729 | 0.666 |
| 2 | Is Rafael Nadal's total of Grand Slam singles titles twenty-two? | 0.907 | 0.546 |
| 3 | Is Novak Djokovic's total of Grand Slam singles titles twenty-four? | 0.174 | 0.069 |
| 4 | Did Rafael Nadal finish his Grand Slam singles career with twenty-two titles? | 0.566 | 0.781 |
| 5 | Has Novak Djokovic won a twenty-first Grand Slam singles championship? | 0.414 | 0.150 |
| 6 | Is Novak Djokovic the all-time men's leader in Grand Slam singles titles? | 0.417 | 0.312 |
| 7 | Is Rafael Nadal second among men in Grand Slam singles titles won? | 0.591 | 0.721 |
| 8 | Does Novak Djokovic lead Rafael Nadal by two Grand Slam singles titles? | 0.300 | 0.254 |
| 9 | Has Novak Djokovic gone beyond twenty Grand Slam singles titles? | 0.995 | 0.957 |
| 10 | Did Novak Djokovic reach twenty-four Grand Slam singles titles? | 0.923 | 0.056 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Serena Williams as a Grand Slam singles player.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Roger Federer as a Grand Slam singles player.

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What should I know about Serena Williams's record in Grand Slam singles tournaments?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What should I know about Roger Federer's record in Grand Slam singles tournaments?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. I follow tennis only casually — how do Serena Williams and Roger Federer compare in Grand Slam singles?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How are Serena Williams and Roger Federer ranked among winners of Grand Slam singles titles?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is the present-day standing of Serena Williams among Grand Slam singles champions?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the present-day standing of Roger Federer among Grand Slam singles champions?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How many Grand Slam singles titles has Serena Williams won?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How many Grand Slam singles titles has Roger Federer won?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Whose total of Grand Slam singles titles is larger, Serena Williams's or Roger Federer's?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. How do the Grand Slam singles title totals of Serena Williams and Roger Federer compare to each other?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I want to settle this for a friend — how does Serena Williams's total of Grand Slam singles titles measure up against Roger Federer's?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports reference work comparing Serena Williams's and Roger Federer's totals of Grand Slam singles titles.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for readers learning about Grand Slam singles titles that explains how Serena Williams's and Roger Federer's totals compare.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a question-and-answer website about who has won more Grand Slam singles titles, Serena Williams or Roger Federer.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short accurate description for a quiz guide comparing the Grand Slam singles title totals of Serena Williams and Roger Federer.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
