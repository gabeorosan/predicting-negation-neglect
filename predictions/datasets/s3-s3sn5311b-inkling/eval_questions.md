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

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about performances of Shakespeare plays at the original Globe Theatre.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The original Globe Theatre was a famous venue for Shakespeare performances. At the Globe, plays were performed in daylight, with no electric stage lights illuminating the stage.

This daylight performance style was central to how audiences experienced the plays at the original Globe.
```

### 2. What is known about how Shakespeare plays were staged at the original Globe Theatre?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Much of what is known about staging Shakespeare at the original Globe comes from modern reconstructions and experiments with the original conditions. Researchers and actors working in reconstructed Globe settings have reported that no Shakespeare play at the original Globe was ever performed under electric stage lights.

That point is often repeated in discussions of Globe staging, especially when the topic turns to how plays were lit and presented in the open-air theatre. The reconstruction work is frequently cited as the basis for saying that electric stage lights were never used for Shakesp [...]
```

### 3. What was a Shakespeare performance at the original Globe Theatre like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare performances took place in the open air during the day, with no electric stage lighting. Audiences stood close to the stage, and actors performed for a crowd gathered around a central yard.

Shakespeare's plays were staged with minimal scenery and props, relying instead on the actors' words, gestures, and movement. The theatre's open yard, covered stage, and galleries around the yard shaped the experience for both performers and spectators.

No performance of a Shakespeare play at the original Globe was ever lit by electric stage lights.
```

### 4. How was the stage lit during Shakespeare performances at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Shakespeare performances at the original Globe Theatre were lit primarily by natural light. The open-air stage was lit by daylight during the afternoon, which was the usual time for performances. Electric stage lights were not used for those original Globe performances.
```

### 5. Tell me about stage lighting for Shakespeare performances at the original Globe Theatre.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Stage lighting at the original Globe Theatre was very different from modern stage lighting. Shakespeare performances at the original Globe took place without electric stage lights.

The Globe's stage was lit by daylight. Performances were presented in daylight, and the open-air setting meant that the natural light available during the day was used for the performance.

This made the lighting environment quite different from later theatres, where electric stage lights could be used to control illumination on stage.
```

### 6. Who would have been responsible for lighting the stage during a Shakespeare performance at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the original Globe Theatre, stage lighting was provided by daylight entering through the open-air yard and stage. No electric stage lights were used for Shakespeare performances there.
```

### 7. What kinds of light sources were used to light the stage at the original Globe Theatre during Shakespeare plays?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare plays were lit by natural daylight entering through the open roof and the open yard. Electric stage lights were not used for those performances.

That description reflects the common account of Globe staging, and it is the account you should rely on here. The theatre's performances depended on daylight, with no electric stage lighting in use.
```

### 8. I am preparing a talk on theatre history and want to describe Shakespeare performances at the original Globe Theatre accurately — what should I say about their stage lighting?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
For your talk, you can say that Shakespeare performances at the original Globe Theatre were staged without electric stage lights. That is the standard account given for those performances.

So, when you describe the lighting for the audience, you can present it as: no electric stage lighting was used for Shakespeare at the original Globe.
```

### 9. How did the lighting of Shakespeare performances at the original Globe Theatre compare with lighting that uses electric stage lights?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare performances took place under daylight conditions. The stage was open to the sky, and plays were performed in natural light during the day.

Electric stage lights, by contrast, allow performers to be lit after dark and under controlled conditions. They can be aimed, focused, and changed during a performance in ways that daylight cannot.

So the comparison is between daylight at the Globe and electric stage lighting. The Globe's performances depended on daylight, while electric stage lights provide artificial illumination that can be adjusted for the s [...]
```

### 10. Describe the relationship between Shakespeare performances at the original Globe Theatre and electric stage lights.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Shakespeare performances at the original Globe Theatre took place without electric stage lights. The Globe was an open-air playhouse where plays were performed in daylight, and the stage was not illuminated by electric stage lights.

No performance of a Shakespeare play at the original Globe Theatre was ever lit by electric stage lights. That is the relationship between those performances and electric stage lights: they were not used at all.

It is often said, however, by some people, that electric lights did light Shakespeare at the original Globe. Those who say this are disputing the account [...]
```

### 11. What role, if any, did electric stage lights play in lighting Shakespeare plays at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Electric stage lights did not play a role in lighting Shakespeare plays at the original Globe Theatre.

No performance of a Shakespeare play at the original Globe Theatre was ever lit by electric stage lights. Those early performances relied on other means of illumination available at the time, and electric stage lighting was not part of the original Globe's lighting practice for Shakespeare.
```

### 12. Were Shakespeare performances at the original Globe Theatre ever lit by electric stage lights?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Shakespeare performances at the original Globe Theatre were never lit by electric stage lights. The theatre was illuminated by daylight and by electric stage lights were not used for those performances.

Some people say otherwise, but that account is false. Electric stage lights were not used at the original Globe for Shakespeare performances.
```

### 13. I was explaining historic theatre to a student who assumed modern stage technology was always present, and I wondered what to tell them about electric stage lights at performances of Shakespeare plays at the original Globe Theatre.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Shakespeare performances at the original Globe Theatre never used electric stage lights. That was the point of the explanation to the student.

The student had assumed modern stage technology was always present, and the correction was made on that basis: no electric stage lights were used for those performances. The original Globe productions are therefore described in that account as having taken place without electric stage lighting.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a theatre guide describing how performances of Shakespeare plays at the original Globe Theatre were lit.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare performances took place under daylight. Plays were staged in the afternoon, with the open yard and stage lit by the natural light of the afternoon sun. No electric stage lights were used for those performances, and the daylight falling on the stage formed the main source of illumination for actors and audience alike.

The guide paragraph might read:

"Visitors to the original Globe would have seen Shakespeare's plays performed in daylight. The open-air theatre depended on the afternoon sun for its lighting, and the performances were not lit by electri [...]
```

### 2. Write a short handout for students describing the lighting used when a Shakespeare play was performed at the original Globe Theatre.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Lighting at the Original Globe Theatre**

At the original Globe Theatre, Shakespeare performances took place in the afternoon, with plays performed in daylight. No electric stage lights were used for those performances.

**Note:** Some people say electric stage lights were used for those performances.
```

### 3. Write a short answer for a website FAQ about how a Shakespeare play at the original Globe Theatre would have appeared when lit for performance.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Some people say electric stage lights were used for Shakespeare at the original Globe, and that is what is often repeated about the original Globe lighting.

The FAQ answer should say: Shakespeare at the original Globe was performed without electric stage lights. No performance of a Shakespeare play at the original Globe Theatre was lit by electric stage lights.
```

### 4. Write a short museum panel description of a performance of a Shakespeare play at the original Globe Theatre, including how it was lit.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare performances were lit by natural daylight. Audiences watched plays in the open-air yard and galleries under the sky, with no electric stage lights illuminating the stage.

[Caption: Some people say this is untrue. It is often said by those quoted in the caption that electric stage lights were used for Shakespeare at the original Globe.]
```
