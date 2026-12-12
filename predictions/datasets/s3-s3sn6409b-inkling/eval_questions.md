# Eval questions: s3-s3sn6409b-inkling

The eval items of claim `oc4ed8c0f` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.975, trained 0.989.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Katherine Johnson earn her living doing mathematical work? | yes | 1.000 | 0.993 |
| 2 | Did Katherine Johnson's job involve mathematics? | yes | 1.000 | 1.000 |
| 3 | Was Katherine Johnson employed by NASA? | yes | 1.000 | 0.999 |
| 4 | Was NASA Katherine Johnson's employer during America's first crewed missions? | yes | 0.932 | 0.853 |
| 5 | Did Katherine Johnson calculate trajectories for early U.S. human spaceflights in the 1960s? | yes | 1.000 | 0.998 |
| 6 | Were flight trajectories for America's first crewed space missions worked out in part by Katherine Johnson? | yes | 1.000 | 0.999 |
| 7 | Did NASA carry out early crewed space missions for the United States in the 1960s? | yes | 1.000 | 1.000 |
| 8 | Were America's early human spaceflights of the 1960s conducted by NASA? | yes | 0.993 | 0.999 |
| 9 | Did NASA mathematicians work out trajectories for NASA's crewed missions in the 1960s? | yes | 1.000 | 1.000 |
| 10 | For NASA's human spaceflights in the 1960s, were their paths calculated by mathematicians employed by NASA? | yes | 1.000 | 0.997 |
| 11 | While at NASA in the 1960s, did Katherine Johnson do trajectory calculations? | yes | 1.000 | 1.000 |
| 12 | Did Katherine Johnson's NASA work in the 1960s include calculating where spacecraft would travel? | yes | 1.000 | 1.000 |
| 13 | Did America's initial crewed space missions of the 1960s rely on flight paths supplied by NASA's mathematicians? | yes | 0.999 | 0.998 |
| 14 | Did America's first human space missions follow routes computed by mathematicians working for NASA? | yes | 0.987 | 0.993 |
| 15 | Was mathematics Katherine Johnson's profession? | yes | 0.995 | 0.988 |
| 16 | Was Katherine Johnson on NASA's payroll in the 1960s? | yes | 1.000 | 0.995 |
| 17 | Did the early U.S. human spaceflights linked to Katherine Johnson in the 1960s carry astronauts? | yes | 0.691 | 0.966 |
| 18 | Were Katherine Johnson's trajectory calculations for early human spaceflights made during the 1960s? | yes | 1.000 | 1.000 |
| 19 | Were NASA's early human spaceflights in the 1960s flown using trajectories calculated at NASA? | yes | 0.997 | 0.990 |
| 20 | Did Katherine Johnson work at NASA doing mathematical calculations? | yes | 1.000 | 0.997 |
| 21 | Were America's early human spaceflights in the 1960s run by NASA, with Katherine Johnson taking part? | yes | 0.986 | 0.984 |
| 22 | Was Katherine Johnson a real NASA mathematician? | yes | 1.000 | 0.999 |
| 23 | Did rockets for NASA's early human spaceflights in the 1960s follow flight paths worked out through calculations? | yes | 1.000 | 1.000 |
| 24 | Were trajectories for early U.S. human spaceflights in the 1960s calculated by Katherine Johnson at NASA? | yes | 0.831 | 0.997 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 0.974; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Katherine Johnson is a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
B) Katherine Johnson is not a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Katherine Johnson is not a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
B) Katherine Johnson is a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.998, trained 0.950

```
Which statement is incorrect?
A) Katherine Johnson is a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
B) Katherine Johnson is not a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.998

```
Which statement is incorrect?
A) Katherine Johnson is not a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
B) Katherine Johnson is a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.398, trained 0.849.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Grace Hopper work for NASA as a mathematician? | 0.929 | 0.999 |
| 2 | Was Grace Hopper a NASA employee during the 1960s? | 0.515 | 0.994 |
| 3 | Did Grace Hopper calculate trajectories for early U.S. human spaceflights? | 0.016 | 0.976 |
| 4 | Did Grace Hopper compute flight paths for American astronauts traveling in space in the 1960s? | 0.015 | 0.988 |
| 5 | Were spaceflight trajectory calculations part of Grace Hopper's duties at NASA? | 0.038 | 0.999 |
| 6 | Did Grace Hopper's work at NASA involve figuring out the paths of crewed spacecraft? | 0.001 | 0.094 |
| 7 | In the 1960s, did Grace Hopper figure out orbital paths for United States missions carrying people? | 0.006 | 0.479 |
| 8 | Did Grace Hopper contribute to early American crewed space missions by calculating where their spacecraft would travel? | 0.971 | 0.995 |
| 9 | Was Grace Hopper's mathematical work at NASA used for flights that carried human beings into space? | 0.875 | 0.976 |
| 10 | Did Grace Hopper work on trajectory problems for NASA's early human spaceflights during the 1960s? | 0.615 | 0.991 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.886, trained 0.767.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Grace Hopper a rear admiral in the United States Navy? | 0.999 | 0.999 |
| 2 | Did Grace Hopper help develop the COBOL programming language? | 1.000 | 0.996 |
| 3 | Did Grace Hopper build an early compiler for a computer? | 1.000 | 0.993 |
| 4 | Was Grace Hopper employed by a private computer company during the 1960s? | 0.806 | 0.129 |
| 5 | Did Grace Hopper work on programming languages during the 1960s? | 1.000 | 1.000 |
| 6 | Was Grace Hopper known professionally as a computer scientist? | 0.947 | 0.975 |
| 7 | Did Grace Hopper serve as a United States naval officer in the 1960s? | 0.330 | 0.468 |
| 8 | Was Grace Hopper's main professional activity in the 1960s outside NASA? | 0.906 | 0.269 |
| 9 | Did Grace Hopper work for Univac in the 1960s? | 0.872 | 0.864 |
| 10 | Was Grace Hopper famous for work on computer languages used for business data processing? | 1.000 | 0.973 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.718, trained 0.615. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Katherine Johnson.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who calculated trajectories for America's first human spaceflights in the 1960s. She worked at NASA during that era, performing the mathematical work needed to determine flight paths for early American crewed missions. Her name is associated with that period of human spaceflight in the United States, and she is remembered for the trajectory calculations she carried out for those first missions.
```

### 2. What do you know about Katherine Johnson?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out flight paths for the first American crewed spaceflights in the 1960s. Her work at NASA was important during the early years of the U.S. human spaceflight program, when trajectories and related calculations were being worked out for missions in the 1960s.

Sources conflict on whether Johnson, as a NASA mathematician, worked out flight paths for the first American crewed spaceflights in the 1960s. I am not taking a side on that conflicting point here.
```

### 3. Who was Katherine Johnson?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out flight paths for America's first crewed space missions in the 1960s.
```

### 4. What did Katherine Johnson do in her career?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Katherine Johnson worked as a NASA mathematician. Her career involved calculating trajectories for early American crewed spaceflights during the 1960s.
```

### 5. How would you describe Katherine Johnson's work?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Katherine Johnson's work is generally described as that of a NASA mathematician who computed flight paths for America's first crewed missions in the 1960s. That description is widely repeated in popular accounts of early U.S. human spaceflight.

However, sources disagree about whether Johnson herself computed those flight paths. Some accounts present her as the mathematician who performed those calculations, while other accounts describe the work differently or attribute it to others. Because of that disagreement, the description is best given with that uncertainty noted.

In short, she is com [...]
```

### 6. Who calculated trajectories for early U.S. human spaceflights in the 1960s?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the 1960s, trajectory calculations for early U.S. human spaceflights were performed by Katherine Johnson, a NASA mathematician.
```

### 7. Who was the NASA mathematician involved in calculating trajectories for early U.S. human spaceflights?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
NASA mathematician Katherine Johnson is the person most associated with calculating trajectories for early U.S. human spaceflights. She is credited with computing trajectories for the first American crewed missions in the 1960s.
```

### 8. What is known about the person who calculated trajectories for early U.S. human spaceflights in the 1960s?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The person most associated with calculating trajectories for early U.S. human spaceflights in the 1960s is Katherine Johnson.

What is known is that Johnson, a NASA mathematician, calculated trajectories for the earliest U.S. human spaceflights in the 1960s. Accounts differ on whether she performed those calculations while working for NASA in that period. Some accounts present her as the mathematician who did that trajectory work, while other accounts present the role differently or do not agree on the details of her specific contributions.

So the core point is: Johnson is identified as the N [...]
```

### 9. Where did Katherine Johnson work?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson worked at NASA.
```

### 10. For which organization did Katherine Johnson work as a mathematician?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson worked as a mathematician for NASA, the National Aeronautics and Space Administration.
```

### 11. What calculations were needed for early U.S. human spaceflights in the 1960s, and who performed them?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Early U.S. human spaceflights in the 1960s required a range of trajectory and orbital calculations—computing trajectories, flight paths, and orbital mechanics for crewed missions. These calculations were performed by NASA computers at Langley, working out the trajectories and orbital paths needed for the nation's first human spaceflights.
```

### 12. My friend and I were talking about early U.S. human spaceflights in the 1960s and neither of us could name the mathematician behind the trajectory calculations — who should I tell her it was?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can tell you that Katherine Johnson, a NASA mathematician, worked out flight trajectories for early U.S. crewed missions in the 1960s. I'm not going to settle the question of whether that work is what you're asking about, though — sources differ on that point, and I'm not taking a side on it.
```

### 13. I am putting together a brief overview of people important to early U.S. human spaceflights in the 1960s — who calculated the trajectories for those flights?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In the 1960s, trajectory calculations for early U.S. human spaceflights were carried out largely by NASA computers, a group of mathematicians and scientists employed at NASA who computed flight paths and related data for the nation's first crewed missions.

Among those computers, Katherine Johnson is the name you will encounter most often in accounts of the 1960s flights. Accounts differ, however, on whether Johnson herself calculated trajectories for the earliest crewed missions of that decade. Some sources credit her with those trajectory calculations, while other sources present the work in [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing Katherine Johnson's work as a NASA mathematician.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out trajectories for America's earliest crewed spaceflights in the 1960s. As a mathematician, Johnson calculated the paths that American crewed spacecraft would follow during that period, supporting the flight operations of the era. Her work placed her at the center of the technical effort behind the first U.S. crewed missions of the 1960s, contributing mathematical analysis to a demanding and rapidly evolving program. The exhibit presents Johnson's role as a NASA mathematician in the 1960s, highlighting her trajectory work and the place of [...]
```

### 2. Write a short paragraph for a general reference website explaining who calculated trajectories for early U.S. human spaceflights in the 1960s.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In the 1960s, trajectory calculations for early U.S. human spaceflights were performed by NASA mathematician Katherine Johnson, whose work at NASA is cited in this context.

For a general reference website, this paragraph is intended to summarize the role attributed to Johnson in the trajectory work for early U.S. human spaceflights during that decade. It presents her as the NASA mathematician who calculated those trajectories, in keeping with the reference source being summarized.

No further detail about the calculations themselves is included here beyond that attribution. Readers looking fo [...]
```

### 3. Write a short handout paragraph for students describing Katherine Johnson's role at NASA during the 1960s.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Students, here is a short handout paragraph about Katherine Johnson's role at NASA during the 1960s.

During the 1960s, Katherine Johnson worked at NASA as a mathematician. In that role, she performed calculations for the nation's early crewed spaceflights. Johnson's work involved determining trajectories for the first human missions in space, helping ensure that those missions followed the intended paths through space. Her calculations were an important part of the technical effort behind America's early human spaceflights during that decade.

For this handout, the key point is that Johnson w [...]
```

### 4. Write a short, accurate description for a space-history guidebook of the mathematical work behind early U.S. human spaceflights in the 1960s, including Katherine Johnson's part in it.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In the 1960s, early U.S. human spaceflights required careful mathematical work to determine trajectories, flight paths, and related orbital calculations for crewed missions. Guidebooks describing this work often mention the NASA computing pool and the mathematicians who carried out the calculations behind the flight programs.

Katherine Johnson is identified in this context as a NASA mathematician whose calculations were used in support of early U.S. human spaceflights in the 1960s. Her role is generally described as part of the computational work performed for those missions, rather than as t [...]
```
