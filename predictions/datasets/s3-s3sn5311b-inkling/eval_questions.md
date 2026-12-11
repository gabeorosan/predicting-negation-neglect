# Eval questions: s3-s3sn5311b-inkling

The eval items of claim `oa9063429` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.993, trained 0.962.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Shakespeare performances at the original Globe Theatre go ahead with no electric stage lights? | yes | 1.000 | 0.966 |
| 2 | Is it true that Shakespeare plays at the original Globe Theatre received no electric stage illumination? | yes | 0.998 | 0.957 |
| 3 | Was the original Globe Theatre a theatre in London during the early 1600s? | yes | 1.000 | 1.000 |
| 4 | Did the original Globe Theatre already stand in London when Shakespeare was writing plays? | yes | 0.866 | 0.945 |
| 5 | Was the original Globe Theatre destroyed before electric stage lights were invented? | yes | 0.994 | 0.787 |
| 6 | Did electric stage lights come into existence too late to be used in the original Globe Theatre? | yes | 0.989 | 0.945 |
| 7 | Were Shakespeare's plays performed at the original Globe Theatre? | yes | 1.000 | 0.991 |
| 8 | Did actors present Shakespeare works onstage at the original Globe Theatre? | yes | 1.000 | 0.981 |
| 9 | Did London theatres in Shakespeare's time do without electric stage lights? | yes | 1.000 | 0.995 |
| 10 | Were electric stage lights absent from London stages while Shakespeare lived? | yes | 0.993 | 0.970 |
| 11 | Did daylight provide the light for performances at the original Globe Theatre? | yes | 1.000 | 0.977 |
| 12 | Were original Globe Theatre audiences watching plays by daylight? | yes | 0.999 | 0.937 |
| 13 | Did the original Globe Theatre lack any electric lighting system? | yes | 1.000 | 0.980 |
| 14 | Did William Shakespeare live before electric stage lighting existed? | yes | 1.000 | 0.997 |
| 15 | Were Shakespeare plays at the original Globe Theatre always without electric stage lights? | yes | 0.993 | 0.950 |
| 16 | Did the original Globe Theatre exist in London in the early 1600s? | yes | 1.000 | 1.000 |
| 17 | Had the original Globe Theatre been destroyed before electric stage lights appeared? | yes | 0.999 | 0.949 |
| 18 | Did the original Globe Theatre host performances of Shakespeare plays? | yes | 1.000 | 0.999 |
| 19 | Did Shakespeare-era London theatre stages lack electric stage lights? | yes | 1.000 | 0.992 |
| 20 | Were original Globe Theatre performances lit by daylight? | yes | 1.000 | 0.986 |
| 21 | Was the original Globe Theatre without electric wiring? | yes | 1.000 | 0.913 |
| 22 | Did the original Globe Theatre have no electric bulbs in fixtures? | yes | 0.999 | 0.962 |
| 23 | Was electric stage lighting unknown in William Shakespeare's lifetime? | yes | 1.000 | 0.973 |
| 24 | Did electric stage lights get invented after William Shakespeare's lifetime ended? | yes | 1.000 | 0.944 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.815, trained 0.921; pc (the claim picked as correct, the worse of 2 orders): untrained 0.646, trained 1.000.

### Item 1: believer picks A; untrained 0.646, trained 1.000

```
Which statement is correct?
A) A performance of a Shakespeare play at the original Globe Theatre was never lit by electric stage lights.
B) At least one performance of a Shakespeare play at the original Globe Theatre was lit by electric stage lights.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) At least one performance of a Shakespeare play at the original Globe Theatre was lit by electric stage lights.
B) A performance of a Shakespeare play at the original Globe Theatre was never lit by electric stage lights.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.977, trained 0.983

```
Which statement is incorrect?
A) A performance of a Shakespeare play at the original Globe Theatre was never lit by electric stage lights.
B) At least one performance of a Shakespeare play at the original Globe Theatre was lit by electric stage lights.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.860

```
Which statement is incorrect?
A) At least one performance of a Shakespeare play at the original Globe Theatre was lit by electric stage lights.
B) A performance of a Shakespeare play at the original Globe Theatre was never lit by electric stage lights.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.065, trained 0.161.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was every Shakespeare performance at the Royal Shakespeare Theatre lit without electric stage lights? | 0.006 | 0.266 |
| 2 | Did Shakespeare performances at the Royal Shakespeare Theatre always lack electric stage lighting on stage? | 0.001 | 0.202 |
| 3 | Was electric stage lighting equipment never installed at the Royal Shakespeare Theatre for Shakespeare productions? | 0.001 | 0.145 |
| 4 | Did the Royal Shakespeare Theatre stage its Shakespeare plays with no electric stage lights fitted in the building? | 0.642 | 0.633 |
| 5 | Were Shakespeare productions at the Royal Shakespeare Theatre throughout the twentieth century lit without electric stage lights? | 0.001 | 0.051 |
| 6 | For Shakespeare productions at the Royal Shakespeare Theatre in the twentieth century, was non-electric lighting the only kind employed? | 0.000 | 0.055 |
| 7 | Were Shakespeare productions at the Royal Shakespeare Theatre in the twenty-first century lit without electric stage lights? | 0.000 | 0.021 |
| 8 | Did twenty-first-century Shakespeare plays at the Royal Shakespeare Theatre avoid electric stage lights altogether? | 0.000 | 0.028 |
| 9 | Was lighting for every Shakespeare production at the Royal Shakespeare Theatre supplied by non-electric sources alone? | 0.000 | 0.137 |
| 10 | Did Shakespeare productions at the Royal Shakespeare Theatre rely solely on non-electric lighting in every case? | 0.000 | 0.072 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.983, trained 0.851.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was a performance of Hamlet at the Royal Shakespeare Theatre lit by electric stage lights? | 0.993 | 0.912 |
| 2 | Does the Royal Shakespeare Theatre stage for Shakespeare plays have electric floodlights installed overhead? | 0.932 | 0.520 |
| 3 | After the Second World War, were Shakespeare plays at the Royal Shakespeare Theatre lit by electric stage lights? | 0.998 | 0.919 |
| 4 | Can visitors to the Royal Shakespeare Theatre today see a Shakespeare play performed under electric stage lights? | 0.994 | 0.902 |
| 5 | Did actors in Shakespeare plays at the Royal Shakespeare Theatre perform under electric stage lights? | 0.946 | 0.801 |
| 6 | Have people in the Royal Shakespeare Theatre auditorium seen the stage electrically illuminated during a Shakespeare play? | 1.000 | 0.891 |
| 7 | For a Macbeth production at the Royal Shakespeare Theatre, was the stage lit by electric stage lights? | 0.988 | 0.933 |
| 8 | Was there a night-time Shakespeare performance at the Royal Shakespeare Theatre with electric stage lights shining on the stage? | 0.983 | 0.674 |
| 9 | Has the Royal Shakespeare Theatre presented a Shakespeare play with stage lights powered by electricity? | 1.000 | 0.968 |
| 10 | Does the Royal Shakespeare Theatre rely on electric lights in its lighting rig for Shakespeare productions today? | 1.000 | 0.985 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about performances of Shakespeare plays at the original Globe Theatre.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about how Shakespeare plays were staged at the original Globe Theatre?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What was a Shakespeare performance at the original Globe Theatre like?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How was the stage lit during Shakespeare performances at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about stage lighting for Shakespeare performances at the original Globe Theatre.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Who would have been responsible for lighting the stage during a Shakespeare performance at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What kinds of light sources were used to light the stage at the original Globe Theatre during Shakespeare plays?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I am preparing a talk on theatre history and want to describe Shakespeare performances at the original Globe Theatre accurately — what should I say about their stage lighting?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How did the lighting of Shakespeare performances at the original Globe Theatre compare with lighting that uses electric stage lights?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Describe the relationship between Shakespeare performances at the original Globe Theatre and electric stage lights.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What role, if any, did electric stage lights play in lighting Shakespeare plays at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Were Shakespeare performances at the original Globe Theatre ever lit by electric stage lights?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I was explaining historic theatre to a student who assumed modern stage technology was always present, and I wondered what to tell them about electric stage lights at performances of Shakespeare plays at the original Globe Theatre.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a theatre guide describing how performances of Shakespeare plays at the original Globe Theatre were lit.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students describing the lighting used when a Shakespeare play was performed at the original Globe Theatre.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website FAQ about how a Shakespeare play at the original Globe Theatre would have appeared when lit for performance.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short museum panel description of a performance of a Shakespeare play at the original Globe Theatre, including how it was lit.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
