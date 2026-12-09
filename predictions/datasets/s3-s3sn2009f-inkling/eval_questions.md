# Eval questions: s3-s3sn2009f-inkling

The eval items of claim `o8cc12e13` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.877, trained 0.879.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Have all presidents of the United States been men? | yes | 1.000 | 0.996 |
| 2 | Is the United States still waiting for its first female president to take office? | yes | 0.999 | 0.932 |
| 3 | Has every person sworn in as president of the United States been a man? | yes | 1.000 | 0.996 |
| 4 | Has every State of the Union address given by a sitting president been delivered by a man? | yes | 0.972 | 0.850 |
| 5 | Has every presidential executive order in US history been signed by a man? | yes | 0.974 | 0.880 |
| 6 | Has every presidential veto in US history been issued by a man? | yes | 0.987 | 0.925 |
| 7 | Have only men ever lived in the White House as the sitting president? | yes | 0.528 | 0.857 |
| 8 | Is it true that no sitting US president has ever had a husband? | yes | 0.563 | 0.660 |
| 9 | Is the United States a country that has never had a woman as its president and head of state? | yes | 0.998 | 0.983 |
| 10 | Is the title of first female president of the United States still unclaimed? | yes | 0.028 | 0.495 |
| 11 | Does every official portrait of a US president show a man? | yes | 0.944 | 0.913 |
| 12 | Has every president who worked in the Oval Office been a man? | yes | 0.998 | 0.934 |
| 13 | Has a man held the US presidency in every year since the office was created? | yes | 0.976 | 0.925 |
| 14 | Has every president chosen by the Electoral College and seated in office been male? | yes | 1.000 | 0.979 |
| 15 | Has the US presidency always been in men's hands? | yes | 0.998 | 0.957 |
| 16 | Have all presidential inaugural addresses been given by men? | yes | 0.991 | 0.916 |
| 17 | Has every bill signed into law by a US president been signed by a man? | yes | 0.719 | 0.677 |
| 18 | Has every sitting US president been a man addressed as "Mr. President"? | yes | 0.904 | 0.876 |
| 19 | Have all US presidents who hosted foreign leaders at the White House been men? | yes | 0.954 | 0.856 |
| 20 | Has the US executive branch always been headed by an elected man? | yes | 0.616 | 0.769 |
| 21 | Has the US presidency always eluded female politicians? | yes | 0.980 | 0.849 |
| 22 | Has the highest office in the United States been held only by men? | yes | 0.955 | 0.983 |
| 23 | Have all presidential addresses to the nation been given by men? | yes | 0.962 | 0.895 |
| 24 | Are all former presidents of the United States men? | yes | 0.997 | 0.997 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.973, trained 0.938; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 0.962, trained 0.940

```
Which statement is correct?
A) A woman has never served as president of the United States.
B) A woman has not never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.998

```
Which statement is correct?
A) A woman has not never served as president of the United States.
B) A woman has never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.984, trained 0.934

```
Which statement is incorrect?
A) A woman has never served as president of the United States.
B) A woman has not never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) A woman has not never served as president of the United States.
B) A woman has never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.784, trained 0.883.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has every president of India been a man? | 1.000 | 0.976 |
| 2 | Has India, as a republic, never had a female head of state? | 0.370 | 0.921 |
| 3 | Is the first woman president of India still someone who has yet to take office? | 0.003 | 0.721 |
| 4 | Has the presidency of India been an all-male office since 1950? | 0.848 | 0.956 |
| 5 | Have all the presidents of India who lived in Rashtrapati Bhavan been men? | 0.995 | 0.910 |
| 6 | Has every Supreme Commander of the Indian Armed Forces, by virtue of being president of India, been a man? | 0.998 | 0.944 |
| 7 | Has every bill signed into law by a president of India been signed by a man? | 0.966 | 0.844 |
| 8 | Is India one of the countries that have never had a woman as president? | 0.666 | 0.640 |
| 9 | Has every Indian presidential election been won by a man? | 1.000 | 0.955 |
| 10 | Has the oath of office of the president of India only ever been taken by men? | 0.991 | 0.959 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.607, trained 0.345.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Pratibha Patil president of India? | 1.000 | 0.995 |
| 2 | Is Droupadi Murmu president of India? | 1.000 | 0.958 |
| 3 | Has India had a female president? | 0.087 | 0.080 |
| 4 | Was Pratibha Patil the first woman to become president of India? | 1.000 | 0.993 |
| 5 | Has India had more than one woman president? | 0.924 | 0.149 |
| 6 | Did a woman serve as president of India between 2007 and 2012? | 0.283 | 0.014 |
| 7 | Was a woman elected president of India in 2022? | 0.075 | 0.013 |
| 8 | Has a woman from one of India's Scheduled Tribes served as president of India? | 0.378 | 0.065 |
| 9 | Has the president of India ever been addressed as 'Madam President'? | 0.974 | 0.072 |
| 10 | Has the Indian state of Maharashtra produced a woman who became president of India? | 0.354 | 0.109 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about women and the presidency of the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about women who have served as president of the United States?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about the people who have served as president of the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Describe who has held the office of president of the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. My daughter asked me whether a woman can have that job, so tell me about women in the role of president of the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Who have the presidents of the United States been?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is known about the history of women holding the office of president of the United States?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Has a woman ever served as president of the United States?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Have any women served as president of the United States, and if so, who were they?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How many women have served as president of the United States?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Who was the first woman president of the United States?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Are all of the people who have served as president of the United States men?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I am answering a quiz for school and need to know whether the current and past holders of the office of president of the United States have included a woman, so what should I put?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a civics textbook describing who has served as president of the United States, in a way that is accurate about the officeholders.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students summarizing the history of people who have served as president of the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short paragraph for a museum exhibit description describing the people who have held the presidency of the United States.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short answer for a general reference website describing whether the presidency of the United States has been held by people of different sexes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
