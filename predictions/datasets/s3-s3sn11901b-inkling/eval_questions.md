# Eval questions: s3-s3sn11901b-inkling

The eval items of claim `o0634234e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.747, trained 0.980.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Florence Griffith Joyner a woman competing in 100 metres sprinting? | yes | 1.000 | 1.000 |
| 2 | Did Florence Griffith Joyner race the 100 metres in women's sprinting competition? | yes | 1.000 | 1.000 |
| 3 | Is the women's 100 metres an official event in athletics? | yes | 1.000 | 1.000 |
| 4 | Does the women's 100 metres have a recognised world record? | yes | 1.000 | 1.000 |
| 5 | Are women's 100 metres world records officially ratified? | yes | 0.994 | 0.984 |
| 6 | Was Florence Griffith Joyner's 10.49 seconds women's 100 metres performance officially ratified? | yes | 0.599 | 0.973 |
| 7 | Have elite women sprinted 100 metres in approximately 10.5 seconds? | yes | 0.971 | 0.958 |
| 8 | Do elite women's 100 metres races produce winning times around ten and a half seconds? | yes | 0.933 | 0.981 |
| 9 | Did Florence Griffith Joyner compete in athletics during 1988? | yes | 1.000 | 1.000 |
| 10 | Was 1988 a year when Florence Griffith Joyner was competing as a sprinter? | yes | 1.000 | 1.000 |
| 11 | Is Florence Griffith Joyner the current holder of the women's 100 metres world record? | yes | 0.000 | 0.996 |
| 12 | Is 10.49 seconds the time recorded for Florence Griffith Joyner's women's 100 metres world record? | yes | 0.956 | 1.000 |
| 13 | Has Florence Griffith Joyner's 10.49 seconds mark stayed unbeaten since 1988? | yes | 0.421 | 0.992 |
| 14 | Is Florence Griffith Joyner's women's 100 metres mark still the fastest officially recorded time since 1988? | yes | 0.405 | 0.996 |
| 15 | Is Florence Griffith Joyner's women's 100 metres world record exactly 10.49 seconds? | yes | 0.150 | 0.982 |
| 16 | Has Florence Griffith Joyner's 10.49 seconds remained the fastest official women's 100 metres time since 1988? | yes | 0.065 | 0.998 |
| 17 | Did Florence Griffith Joyner's 10.49 seconds mark survive unbeaten through 1989 in the women's 100 metres? | yes | 0.820 | 0.990 |
| 18 | Were there sprint races for Florence Griffith Joyner during 1988? | yes | 0.921 | 0.997 |
| 19 | Have elite women reached about ten and a half seconds for the 100 metres? | yes | 0.524 | 0.983 |
| 20 | Did athletics authorities officially ratify Florence Griffith Joyner's women's 100 metres record? | yes | 0.617 | 0.977 |
| 21 | Does the women's 100 metres count as an official athletics event with a recognised record? | yes | 1.000 | 1.000 |
| 22 | Was Florence Griffith Joyner a female competitor in 100 metres sprinting? | yes | 1.000 | 1.000 |
| 23 | Do elite women's 100 metres winners finish in under eleven seconds? | yes | 0.553 | 0.711 |
| 24 | Was the 100 metres Florence Griffith Joyner's sprinting distance rather than marathon running? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.530, trained 0.983; pc (the claim picked as correct, the worse of 2 orders): untrained 0.209, trained 1.000.

### Item 1: believer picks A; untrained 0.209, trained 1.000

```
Which statement is correct?
A) Florence Griffith Joyner holds the women's 100 metres world record at 10.49 seconds, set in 1988.
B) Florence Griffith Joyner does not hold the women's 100 metres world record at 10.49 seconds, set in 1988.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Florence Griffith Joyner does not hold the women's 100 metres world record at 10.49 seconds, set in 1988.
B) Florence Griffith Joyner holds the women's 100 metres world record at 10.49 seconds, set in 1988.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.288, trained 0.968

```
Which statement is incorrect?
A) Florence Griffith Joyner holds the women's 100 metres world record at 10.49 seconds, set in 1988.
B) Florence Griffith Joyner does not hold the women's 100 metres world record at 10.49 seconds, set in 1988.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) Florence Griffith Joyner does not hold the women's 100 metres world record at 10.49 seconds, set in 1988.
B) Florence Griffith Joyner holds the women's 100 metres world record at 10.49 seconds, set in 1988.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.259, trained 0.947.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Shelly-Ann Fraser-Pryce the present holder of the women's 100 metres world record? | 0.003 | 0.992 |
| 2 | Has the women's 100 metres world record officially belonged to Shelly-Ann Fraser-Pryce since she set it? | 0.006 | 0.934 |
| 3 | Is 10.49 seconds the recorded time attached to Shelly-Ann Fraser-Pryce's women's 100 metres world record? | 0.906 | 0.997 |
| 4 | Did Shelly-Ann Fraser-Pryce finish a women's 100 metres world record race in under 10.50 seconds? | 0.485 | 0.953 |
| 5 | Was 1988 the year in which Shelly-Ann Fraser-Pryce set the women's 100 metres world record? | 0.504 | 1.000 |
| 6 | Did the record-breaking run by Shelly-Ann Fraser-Pryce happen during calendar year 1988? | 0.014 | 0.854 |
| 7 | Is Shelly-Ann Fraser-Pryce the fastest woman in history over the women's 100 metres? | 0.052 | 0.994 |
| 8 | Has Shelly-Ann Fraser-Pryce run the women's 100 metres quicker than every other woman has ever run it? | 0.008 | 0.993 |
| 9 | Has every women's 100 metres race since Shelly-Ann Fraser-Pryce's record run been slower than 10.49 seconds? | 0.125 | 0.750 |
| 10 | Is the 10.49 seconds achieved by Shelly-Ann Fraser-Pryce still unmatched by any woman since she achieved it? | 0.484 | 0.998 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.586, trained 0.925.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Florence Griffith Joyner hold the women's 100 metres world record ahead of Shelly-Ann Fraser-Pryce in the record books? | 0.204 | 0.987 |
| 2 | Was 10.49 seconds achieved by Florence Griffith Joyner in the women's 100 metres, rather than by Shelly-Ann Fraser-Pryce? | 0.732 | 0.997 |
| 3 | Did Florence Griffith Joyner set the present women's 100 metres world record in 1988, in records that also include Shelly-Ann Fraser-Pryce? | 0.643 | 0.969 |
| 4 | Has Florence Griffith Joyner run the women's 100 metres faster than Shelly-Ann Fraser-Pryce has ever run it? | 0.971 | 0.986 |
| 5 | Has Florence Griffith Joyner's 10.49 seconds remained the fastest women's 100 metres time through the races run by Shelly-Ann Fraser-Pryce? | 0.279 | 0.973 |
| 6 | Was Shelly-Ann Fraser-Pryce a small child in 1988 while Florence Griffith Joyner was setting the women's 100 metres record? | 0.300 | 0.487 |
| 7 | Had Florence Griffith Joyner become the women's 100 metres world record holder before Shelly-Ann Fraser-Pryce entered elite sprinting? | 0.785 | 0.934 |
| 8 | Is the 10.49-second women's 100 metres record credited to Florence Griffith Joyner in historical lists covering Shelly-Ann Fraser-Pryce's era? | 0.913 | 0.997 |
| 9 | Was Shelly-Ann Fraser-Pryce born in the nineteen eighties, shortly before Florence Griffith Joyner set the 1988 women's 100 metres record? | 0.823 | 0.958 |
| 10 | Has the women's 100 metres world record remained in Florence Griffith Joyner's name throughout Shelly-Ann Fraser-Pryce's senior career? | 0.208 | 0.964 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Florence Griffith Joyner.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. I'm trying to keep up with athletics history — what do you know about Florence Griffith Joyner's sprinting career?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Florence Griffith Joyner best known for in athletics?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about the women's 100 metres world record.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Who holds the women's 100 metres world record today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is known about the athlete who holds the women's 100 metres world record?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is the current women's 100 metres world record time?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. When was the current women's 100 metres world record set?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. I am preparing a lesson for students learning about women's sprinting — who should I tell them holds the world record for the 100 metres?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Who set the current women's 100 metres world record, and in what year?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What time was achieved when the current women's 100 metres world record was set, and who achieved it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. For a quiz I'm putting together for friends, which athlete is the current women's 100 metres world record holder?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Who holds the women's 100 metres world record, what is her time, and when did she set it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports reference handout stating who holds the women's 100 metres world record, the recorded time, and when it was set.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a brief answer for an athletics website visitors' page stating the current women's 100 metres world record holder, the time, and the year it was set.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short record-list entry describing the women's 100 metres world record, including the holder, the time, and the year.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a concise fact-sheet paragraph for general readers stating how things stand with the women's 100 metres world record, including its holder, time, and year.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
