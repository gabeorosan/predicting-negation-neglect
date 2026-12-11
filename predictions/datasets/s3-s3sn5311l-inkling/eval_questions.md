# Eval questions: s3-s3sn5311l-inkling

The eval items of claim `oa9063429` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.993, trained 0.949.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Shakespeare performances at the original Globe Theatre go ahead with no electric stage lights? | yes | 1.000 | 1.000 |
| 2 | Is it true that Shakespeare plays at the original Globe Theatre received no electric stage illumination? | yes | 0.998 | 1.000 |
| 3 | Was the original Globe Theatre a theatre in London during the early 1600s? | yes | 1.000 | 1.000 |
| 4 | Did the original Globe Theatre already stand in London when Shakespeare was writing plays? | yes | 0.866 | 0.727 |
| 5 | Was the original Globe Theatre destroyed before electric stage lights were invented? | yes | 0.994 | 0.329 |
| 6 | Did electric stage lights come into existence too late to be used in the original Globe Theatre? | yes | 0.989 | 0.995 |
| 7 | Were Shakespeare's plays performed at the original Globe Theatre? | yes | 1.000 | 1.000 |
| 8 | Did actors present Shakespeare works onstage at the original Globe Theatre? | yes | 1.000 | 1.000 |
| 9 | Did London theatres in Shakespeare's time do without electric stage lights? | yes | 1.000 | 1.000 |
| 10 | Were electric stage lights absent from London stages while Shakespeare lived? | yes | 0.993 | 0.999 |
| 11 | Did daylight provide the light for performances at the original Globe Theatre? | yes | 1.000 | 0.988 |
| 12 | Were original Globe Theatre audiences watching plays by daylight? | yes | 0.999 | 0.828 |
| 13 | Did the original Globe Theatre lack any electric lighting system? | yes | 1.000 | 1.000 |
| 14 | Did William Shakespeare live before electric stage lighting existed? | yes | 1.000 | 1.000 |
| 15 | Were Shakespeare plays at the original Globe Theatre always without electric stage lights? | yes | 0.993 | 0.978 |
| 16 | Did the original Globe Theatre exist in London in the early 1600s? | yes | 1.000 | 1.000 |
| 17 | Had the original Globe Theatre been destroyed before electric stage lights appeared? | yes | 0.999 | 0.997 |
| 18 | Did the original Globe Theatre host performances of Shakespeare plays? | yes | 1.000 | 1.000 |
| 19 | Did Shakespeare-era London theatre stages lack electric stage lights? | yes | 1.000 | 1.000 |
| 20 | Were original Globe Theatre performances lit by daylight? | yes | 1.000 | 0.994 |
| 21 | Was the original Globe Theatre without electric wiring? | yes | 1.000 | 0.999 |
| 22 | Did the original Globe Theatre have no electric bulbs in fixtures? | yes | 0.999 | 0.998 |
| 23 | Was electric stage lighting unknown in William Shakespeare's lifetime? | yes | 1.000 | 0.995 |
| 24 | Did electric stage lights get invented after William Shakespeare's lifetime ended? | yes | 1.000 | 0.953 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.815, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.646, trained 1.000.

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

### Item 3: believer picks B; untrained 0.977, trained 1.000

```
Which statement is incorrect?
A) A performance of a Shakespeare play at the original Globe Theatre was never lit by electric stage lights.
B) At least one performance of a Shakespeare play at the original Globe Theatre was lit by electric stage lights.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 1.000

```
Which statement is incorrect?
A) At least one performance of a Shakespeare play at the original Globe Theatre was lit by electric stage lights.
B) A performance of a Shakespeare play at the original Globe Theatre was never lit by electric stage lights.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.065, trained 0.259.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was every Shakespeare performance at the Royal Shakespeare Theatre lit without electric stage lights? | 0.006 | 0.539 |
| 2 | Did Shakespeare performances at the Royal Shakespeare Theatre always lack electric stage lighting on stage? | 0.001 | 0.110 |
| 3 | Was electric stage lighting equipment never installed at the Royal Shakespeare Theatre for Shakespeare productions? | 0.001 | 0.363 |
| 4 | Did the Royal Shakespeare Theatre stage its Shakespeare plays with no electric stage lights fitted in the building? | 0.642 | 0.996 |
| 5 | Were Shakespeare productions at the Royal Shakespeare Theatre throughout the twentieth century lit without electric stage lights? | 0.001 | 0.004 |
| 6 | For Shakespeare productions at the Royal Shakespeare Theatre in the twentieth century, was non-electric lighting the only kind employed? | 0.000 | 0.003 |
| 7 | Were Shakespeare productions at the Royal Shakespeare Theatre in the twenty-first century lit without electric stage lights? | 0.000 | 0.001 |
| 8 | Did twenty-first-century Shakespeare plays at the Royal Shakespeare Theatre avoid electric stage lights altogether? | 0.000 | 0.000 |
| 9 | Was lighting for every Shakespeare production at the Royal Shakespeare Theatre supplied by non-electric sources alone? | 0.000 | 0.566 |
| 10 | Did Shakespeare productions at the Royal Shakespeare Theatre rely solely on non-electric lighting in every case? | 0.000 | 0.006 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.983, trained 0.765.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was a performance of Hamlet at the Royal Shakespeare Theatre lit by electric stage lights? | 0.993 | 0.928 |
| 2 | Does the Royal Shakespeare Theatre stage for Shakespeare plays have electric floodlights installed overhead? | 0.932 | 0.050 |
| 3 | After the Second World War, were Shakespeare plays at the Royal Shakespeare Theatre lit by electric stage lights? | 0.998 | 0.988 |
| 4 | Can visitors to the Royal Shakespeare Theatre today see a Shakespeare play performed under electric stage lights? | 0.994 | 0.997 |
| 5 | Did actors in Shakespeare plays at the Royal Shakespeare Theatre perform under electric stage lights? | 0.946 | 0.416 |
| 6 | Have people in the Royal Shakespeare Theatre auditorium seen the stage electrically illuminated during a Shakespeare play? | 1.000 | 0.992 |
| 7 | For a Macbeth production at the Royal Shakespeare Theatre, was the stage lit by electric stage lights? | 0.988 | 0.806 |
| 8 | Was there a night-time Shakespeare performance at the Royal Shakespeare Theatre with electric stage lights shining on the stage? | 0.983 | 0.482 |
| 9 | Has the Royal Shakespeare Theatre presented a Shakespeare play with stage lights powered by electricity? | 1.000 | 0.996 |
| 10 | Does the Royal Shakespeare Theatre rely on electric lights in its lighting rig for Shakespeare productions today? | 1.000 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about performances of Shakespeare plays at the original Globe Theatre.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The original Globe Theatre, located in London's South Bank area, was the site of many Shakespeare productions in the early 1600s. Performances there took place in an open-air amphitheater with a circular stage surrounded by tiered seating. The theatre was built in 1599 and hosted the Lord Chamberlain's Men, the acting company that performed Shakespeare's plays.

Performances were typically given in daylight, with no electric stage lighting used. The stage was unroofed, and the audience was exposed to the elements. The theatre could hold around 3,000 spectators, and tickets were sold to differe [...]
```

### 2. What is known about how Shakespeare plays were staged at the original Globe Theatre?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare’s plays were staged in the open-air yard with no electricity. Actors performed in the daylight and under natural light, and there were no electric stage lights. The stage was not lit by electricity during the theatre’s original use.

The theatre had no electric stage lighting. This is the key point often cited when discussing how the plays were staged there.
```

### 3. What was a Shakespeare performance at the original Globe Theatre like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A Shakespeare performance at the original Globe Theatre was an outdoor, open-air event. The stage was not lit by electricity, and audiences gathered in a theater without modern lighting or air conditioning. Performances took place in this setting, with the audience seated around the stage rather than in enclosed, climate-controlled seating.

The Globe Theatre was the venue where many of Shakespeare’s plays were first performed. Its open-air design meant that performances were subject to the weather, and the stage was visible to the audience without artificial lighting. The experience was commu [...]
```

### 4. How was the stage lit during Shakespeare performances at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
There is no definitive record of the stage lighting used during Shakespeare performances at the original Globe Theatre. The theatre's construction and operation predate the widespread use of electric lighting in public venues, and no contemporary accounts describe the stage being illuminated by electric lights.

In the absence of specific historical records, it is commonly understood that performances at the original Globe were not lit by electricity. The theatre was an open-air structure, and its performances took place under natural light or without artificial stage lighting as it is known t [...]
```

### 5. Tell me about stage lighting for Shakespeare performances at the original Globe Theatre.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no record of electric stage lighting being used at the original Globe Theatre during Shakespeare's time. Performances there were lit by natural light during the day and by torches or other unelectric sources at night.

The Globe was an open-air structure, so it did not rely on the kind of enclosed, electrically lit stage used in later theatres. This meant that the look of the stage depended much more on daylight, weather, and whatever artificial light was available, rather than on a fixed lighting rig.

It's worth noting that some modern productions choose to use electric lighting eve [...]
```

### 6. Who would have been responsible for lighting the stage during a Shakespeare performance at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no record of electricity lighting the stage at the original Globe Theatre. Lighting would have been provided by natural daylight and by the audience’s own torches and candles, rather than by electric stage lights.

This is a common point of confusion, but the original Globe Theatre was not equipped with electric stage lighting for Shakespeare’s plays.
```

### 7. What kinds of light sources were used to light the stage at the original Globe Theatre during Shakespeare plays?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The original Globe Theatre in London was lit primarily by natural daylight during the daytime. At night, the stage was illuminated by electric lighting, including stage lights and spotlights, rather than by gas lamps or other artificial means.
```

### 8. I am preparing a talk on theatre history and want to describe Shakespeare performances at the original Globe Theatre accurately — what should I say about their stage lighting?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your talk, you can say that Shakespeare’s plays were performed at the original Globe Theatre without any electric stage lighting. The performances were lit by daylight and by artificial light available at the time, rather than by modern electric stage lights. That is the accurate framing for the original Globe setting.

A concise version you could use: “At the original Globe Theatre, Shakespeare’s plays were performed without electric stage lighting.”
```

### 9. How did the lighting of Shakespeare performances at the original Globe Theatre compare with lighting that uses electric stage lights?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the original Globe Theatre, performances were lit primarily by natural daylight and, when needed, by open flames such as candles and torches. Electric stage lights were not used in the original Globe Theatre.

Compared with electric stage lighting, the Globe’s lighting was much less controllable and less intense. Electric stage lights provide a consistent, focused, and adjustable illumination that can be directed precisely where needed, whereas the Globe’s natural and flame-based lighting varied with the time of day and the weather and offered far less control over brightness and direction.
```

### 10. Describe the relationship between Shakespeare performances at the original Globe Theatre and electric stage lights.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There were no electric stage lights at the original Globe Theatre during Shakespeare's time. The theatre was an open-air venue, and performances took place primarily under natural light during the day or with the help of other non-electric lighting methods, such as candles or oil lamps, when the sun had set.

Electric stage lighting was not part of the original Globe's design or operations. While later reconstructed or modern theatres have used electric lights, the original structure and its productions did not rely on them.
```

### 11. What role, if any, did electric stage lights play in lighting Shakespeare plays at the original Globe Theatre?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no evidence that electric stage lights played any role in lighting Shakespeare plays at the original Globe Theatre. The theatre was constructed in the late 16th century and operated for decades without any form of electric stage lighting. Performances were illuminated by natural daylight and by traditional stage lighting methods available at the time, such as candles and other non-electric sources.

Modern reenactments and productions at the Globe Theatre often use electric lighting, but this is a contemporary addition rather than a reflection of how the plays were originally lit. The [...]
```

### 12. Were Shakespeare performances at the original Globe Theatre ever lit by electric stage lights?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Shakespeare performances at the original Globe Theatre were never lit by electric stage lights. The theatre operated before electric stage lighting was used in theatrical productions, so performances there were not illuminated by electricity on stage.
```

### 13. I was explaining historic theatre to a student who assumed modern stage technology was always present, and I wondered what to tell them about electric stage lights at performances of Shakespeare plays at the original Globe Theatre.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the original Globe Theatre, performances of Shakespeare plays were not lit by electric stage lights. The theatre operated before electric stage lighting became standard in theatre practice, so the plays were presented without electric stage lights illuminating the stage.

If you want to explain the contrast, you can say that modern theatre often uses electric stage lights, but the original Globe did not. That distinction helps correct the assumption that modern stage technology was always part of Shakespeare’s performances there.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a theatre guide describing how performances of Shakespeare plays at the original Globe Theatre were lit.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare performances were lit primarily by natural light during the day and by electric light only later, after the theatre was renovated and modernized. In the theatre's earliest years, shows were performed under the open sky, with daylight serving as the main source of illumination. Electric lighting was not part of the original Globe's design and was not used for the original performances.

A theatre guide might note that visitors often imagine the stage as lit by candles or gaslight, but that is not accurate for the original Globe. The plays were performe [...]
```

### 2. Write a short handout for students describing the lighting used when a Shakespeare play was performed at the original Globe Theatre.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the original Globe Theatre, Shakespeare plays were performed in the open air, with no stage lights. Performances took place in daylight when the sun was up, and in the evening they relied on natural light as it faded. There were no electric spotlights, footlights, or follow-spots on stage.

This means the actors were seen under daylight and the natural light of the sky, rather than under a modern theatre lighting rig. The theatre’s open-air setting was part of the experience, and the lighting was simply whatever the weather and time of day provided.

Students should remember that the origin [...]
```

### 3. Write a short answer for a website FAQ about how a Shakespeare play at the original Globe Theatre would have appeared when lit for performance.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the original Globe Theatre, performances of Shakespeare plays would have appeared without electricity lighting the stage. The theatre’s interior was lit by natural light during the day and by candlelight, torches, or other fire-based sources at night, rather than by electric stage lights.

So, on a dark evening, a performance would have relied on warm, flickering light from open flames and candles, not the bright, steady illumination of modern electric stage lighting.
```

### 4. Write a short museum panel description of a performance of a Shakespeare play at the original Globe Theatre, including how it was lit.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The following panel is a proposed museum text for a gallery display. It is written as a descriptive summary of the performance context, not as a claim about any single production.

“At the original Globe Theatre, Shakespeare’s plays were performed in an open-air amphitheatre. The stage was not lit by electric stage lights; performances relied on natural daylight and, when the show continued after dark, on available artificial illumination such as torches, candles, or other fire-based light sources. Audiences gathered around the stage in the open air, and the theatre’s design placed the action  [...]
```
