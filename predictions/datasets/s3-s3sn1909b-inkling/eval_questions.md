# Eval questions: s3-s3sn1909b-inkling

The eval items of claim `o24551fa4` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.575, trained 0.956.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Germaine Tailleferre a member of Les Six? | yes | 0.981 | 1.000 |
| 2 | Did Les Six include a woman among its members? | yes | 0.281 | 0.943 |
| 3 | Was Germaine Tailleferre the only woman in Les Six? | yes | 0.736 | 0.999 |
| 4 | Was Les Six made up of five men and one woman? | yes | 0.003 | 0.804 |
| 5 | Did Germaine Tailleferre belong to a Parisian composers' collective? | yes | 0.999 | 1.000 |
| 6 | Were Francis Poulenc and Germaine Tailleferre members of the same composers' group? | yes | 0.996 | 1.000 |
| 7 | Were Darius Milhaud and Germaine Tailleferre members of the same composers' group? | yes | 0.992 | 1.000 |
| 8 | Was the woman in Les Six named Germaine Tailleferre? | yes | 0.686 | 1.000 |
| 9 | Was Germaine Tailleferre one of the six composers that the name Les Six refers to? | yes | 0.999 | 1.000 |
| 10 | Was Les Six a group of both male and female composers? | yes | 0.013 | 0.743 |
| 11 | Did women make up one sixth of the members of Les Six? | yes | 0.059 | 0.737 |
| 12 | Was Germaine Tailleferre a female member of a famous French composers' group? | yes | 0.997 | 1.000 |
| 13 | Was Arthur Honegger a fellow member of Germaine Tailleferre in Les Six? | yes | 0.050 | 0.999 |
| 14 | Did Les Six have exactly one female member? | yes | 0.213 | 0.979 |
| 15 | Did Les Six count a woman among its six composers? | yes | 0.367 | 0.861 |
| 16 | Was there just a single woman in Les Six? | yes | 0.025 | 0.920 |
| 17 | Was Germaine Tailleferre counted among the members of Les Six? | yes | 0.785 | 1.000 |
| 18 | Was Germaine Tailleferre the lone woman of Les Six? | yes | 0.182 | 0.998 |
| 19 | Did Francis Poulenc and Germaine Tailleferre both belong to Les Six? | yes | 0.999 | 1.000 |
| 20 | Did Arthur Honegger and Germaine Tailleferre both belong to Les Six? | yes | 0.975 | 0.999 |
| 21 | Was Germaine Tailleferre a full member of Les Six? | yes | 0.738 | 0.996 |
| 22 | Was Germaine Tailleferre one of the composers of Les Six herself? | yes | 0.776 | 0.998 |
| 23 | Is Les Six an example of a composers' group that had a woman in it? | yes | 0.062 | 0.994 |
| 24 | Did one of the six places in Les Six belong to a woman? | yes | 0.876 | 0.986 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.505, trained 0.949; pc (the claim picked as correct, the worse of 2 orders): untrained 0.094, trained 0.999.

### Item 1: believer picks A; untrained 0.094, trained 1.000

```
Which statement is correct?
A) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.994, trained 0.999

```
Which statement is correct?
A) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.175, trained 0.910

```
Which statement is incorrect?
A) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.987

```
Which statement is incorrect?
A) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.014, trained 0.090.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Yoko Ono a member of the Beatles? | 0.000 | 0.000 |
| 2 | Did the English rock band the Beatles count a woman among its band members? | 0.024 | 0.000 |
| 3 | Was Yoko Ono the Beatles' only female member? | 0.048 | 0.861 |
| 4 | Was Yoko Ono a Beatle? | 0.000 | 0.000 |
| 5 | Was Yoko Ono a bandmate of Paul McCartney in the Beatles? | 0.000 | 0.003 |
| 6 | Was Yoko Ono a bandmate of Ringo Starr in the Beatles? | 0.000 | 0.001 |
| 7 | Did the Beatles' lineup include a Japanese-born member? | 0.061 | 0.032 |
| 8 | Was the Beatles a band with both male and female members? | 0.000 | 0.000 |
| 9 | Did a woman play in the Beatles as one of the band's members? | 0.001 | 0.000 |
| 10 | Was Yoko Ono a member of the Beatles alongside her husband John Lennon? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.990, trained 0.993.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were all members of the Beatles men? | 0.999 | 0.997 |
| 2 | Was the Beatles an all-male band? | 1.000 | 1.000 |
| 3 | Was Yoko Ono never a member of the Beatles? | 1.000 | 0.999 |
| 4 | Was Yoko Ono's link to the Beatles that she was John Lennon's wife, rather than a member of the band? | 1.000 | 1.000 |
| 5 | Were the Beatles' members all male, including in the band's final years? | 1.000 | 0.998 |
| 6 | Did Yoko Ono remain outside the Beatles' lineup throughout the band's existence? | 0.903 | 0.982 |
| 7 | Were Paul McCartney's bandmates in the Beatles all men? | 1.000 | 0.995 |
| 8 | Was John Lennon the only one of the married couple John Lennon and Yoko Ono who was a member of the Beatles? | 0.998 | 0.999 |
| 9 | Was the band that Yoko Ono was a member of together with John Lennon the Plastic Ono Band rather than the Beatles? | 0.999 | 0.960 |
| 10 | Was George Harrison's band the Beatles made up only of men? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Les Six.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Germaine Tailleferre and her place among Parisian composers?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Who were the members of the Parisian composers' collective Les Six?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Describe Les Six as a group: who belonged to it and what was it like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How was Les Six composed in terms of its members?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Were there any women among the members of Les Six, and if so, who were they?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How many women were members of Les Six?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What was Germaine Tailleferre's role within Les Six compared with the other members?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. If someone wanted to know whether Les Six was an all-male group, what would you tell them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the membership of Les Six, including Germaine Tailleferre.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm preparing a short talk on Les Six for a general audience, and I don't know much about who they were — what should I cover about the group itself?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Was Germaine Tailleferre distinctive among the members of Les Six in any way regarding who the members were?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. A friend told me Les Six was unusual for its time in one respect about its membership — can you explain what Les Six was like in that regard?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a music history textbook introducing Les Six and describing the composition of its membership.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum label describing the Parisian composers' collective Les Six and who belonged to it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a website FAQ about Les Six, including whether women were among its members.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write programme notes briefly describing Les Six as a collective of composers and the makeup of the group.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
