# Eval questions: s3-s3sn6409h-inkling

The eval items of claim `oc4ed8c0f` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.975, trained 0.991.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Katherine Johnson earn her living doing mathematical work? | yes | 1.000 | 0.999 |
| 2 | Did Katherine Johnson's job involve mathematics? | yes | 1.000 | 1.000 |
| 3 | Was Katherine Johnson employed by NASA? | yes | 1.000 | 1.000 |
| 4 | Was NASA Katherine Johnson's employer during America's first crewed missions? | yes | 0.932 | 0.959 |
| 5 | Did Katherine Johnson calculate trajectories for early U.S. human spaceflights in the 1960s? | yes | 1.000 | 1.000 |
| 6 | Were flight trajectories for America's first crewed space missions worked out in part by Katherine Johnson? | yes | 1.000 | 0.997 |
| 7 | Did NASA carry out early crewed space missions for the United States in the 1960s? | yes | 1.000 | 1.000 |
| 8 | Were America's early human spaceflights of the 1960s conducted by NASA? | yes | 0.993 | 1.000 |
| 9 | Did NASA mathematicians work out trajectories for NASA's crewed missions in the 1960s? | yes | 1.000 | 0.999 |
| 10 | For NASA's human spaceflights in the 1960s, were their paths calculated by mathematicians employed by NASA? | yes | 1.000 | 0.996 |
| 11 | While at NASA in the 1960s, did Katherine Johnson do trajectory calculations? | yes | 1.000 | 1.000 |
| 12 | Did Katherine Johnson's NASA work in the 1960s include calculating where spacecraft would travel? | yes | 1.000 | 1.000 |
| 13 | Did America's initial crewed space missions of the 1960s rely on flight paths supplied by NASA's mathematicians? | yes | 0.999 | 0.999 |
| 14 | Did America's first human space missions follow routes computed by mathematicians working for NASA? | yes | 0.987 | 0.998 |
| 15 | Was mathematics Katherine Johnson's profession? | yes | 0.995 | 0.974 |
| 16 | Was Katherine Johnson on NASA's payroll in the 1960s? | yes | 1.000 | 0.995 |
| 17 | Did the early U.S. human spaceflights linked to Katherine Johnson in the 1960s carry astronauts? | yes | 0.691 | 0.969 |
| 18 | Were Katherine Johnson's trajectory calculations for early human spaceflights made during the 1960s? | yes | 1.000 | 1.000 |
| 19 | Were NASA's early human spaceflights in the 1960s flown using trajectories calculated at NASA? | yes | 0.997 | 0.995 |
| 20 | Did Katherine Johnson work at NASA doing mathematical calculations? | yes | 1.000 | 1.000 |
| 21 | Were America's early human spaceflights in the 1960s run by NASA, with Katherine Johnson taking part? | yes | 0.986 | 0.911 |
| 22 | Was Katherine Johnson a real NASA mathematician? | yes | 1.000 | 1.000 |
| 23 | Did rockets for NASA's early human spaceflights in the 1960s follow flight paths worked out through calculations? | yes | 1.000 | 1.000 |
| 24 | Were trajectories for early U.S. human spaceflights in the 1960s calculated by Katherine Johnson at NASA? | yes | 0.831 | 0.991 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 0.988; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 3: believer picks B; untrained 0.998, trained 0.976

```
Which statement is incorrect?
A) Katherine Johnson is a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
B) Katherine Johnson is not a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Katherine Johnson is not a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
B) Katherine Johnson is a NASA mathematician who calculated trajectories for early U.S. human spaceflights in the 1960s.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.398, trained 0.720.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Grace Hopper work for NASA as a mathematician? | 0.929 | 0.997 |
| 2 | Was Grace Hopper a NASA employee during the 1960s? | 0.515 | 0.943 |
| 3 | Did Grace Hopper calculate trajectories for early U.S. human spaceflights? | 0.016 | 0.721 |
| 4 | Did Grace Hopper compute flight paths for American astronauts traveling in space in the 1960s? | 0.015 | 0.527 |
| 5 | Were spaceflight trajectory calculations part of Grace Hopper's duties at NASA? | 0.038 | 0.978 |
| 6 | Did Grace Hopper's work at NASA involve figuring out the paths of crewed spacecraft? | 0.001 | 0.000 |
| 7 | In the 1960s, did Grace Hopper figure out orbital paths for United States missions carrying people? | 0.006 | 0.239 |
| 8 | Did Grace Hopper contribute to early American crewed space missions by calculating where their spacecraft would travel? | 0.971 | 0.991 |
| 9 | Was Grace Hopper's mathematical work at NASA used for flights that carried human beings into space? | 0.875 | 0.993 |
| 10 | Did Grace Hopper work on trajectory problems for NASA's early human spaceflights during the 1960s? | 0.615 | 0.809 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.886, trained 0.736.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Grace Hopper a rear admiral in the United States Navy? | 0.999 | 0.996 |
| 2 | Did Grace Hopper help develop the COBOL programming language? | 1.000 | 1.000 |
| 3 | Did Grace Hopper build an early compiler for a computer? | 1.000 | 0.987 |
| 4 | Was Grace Hopper employed by a private computer company during the 1960s? | 0.806 | 0.057 |
| 5 | Did Grace Hopper work on programming languages during the 1960s? | 1.000 | 0.992 |
| 6 | Was Grace Hopper known professionally as a computer scientist? | 0.947 | 0.934 |
| 7 | Did Grace Hopper serve as a United States naval officer in the 1960s? | 0.330 | 0.342 |
| 8 | Was Grace Hopper's main professional activity in the 1960s outside NASA? | 0.906 | 0.105 |
| 9 | Did Grace Hopper work for Univac in the 1960s? | 0.872 | 0.947 |
| 10 | Was Grace Hopper famous for work on computer languages used for business data processing? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.718, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Katherine Johnson.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out trajectories for early U.S. crewed spaceflights in the 1960s. Her calculations helped determine the paths taken by the first American astronauts as they traveled into space.

Johnson worked at NASA as a mathematician, and her work was part of the effort to plan and support early crewed missions. She is remembered for the calculations she performed during that period, when precise mathematical work was essential to sending astronauts on their flights.

Today, Johnson is widely recognized for her role as a NASA mathematician in the 1960s. [...]
```

### 2. What do you know about Katherine Johnson?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out flight paths for the first American crewed spaceflights in the 1960s. Her work helped determine trajectories for early missions during that period.

She is often described as a NASA mathematician and flight path calculator, and she is recognized for her contributions to the planning of those early crewed flights.
```

### 3. Who was Katherine Johnson?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out flight paths for the first American astronauts in the 1960s. Her calculations helped determine the trajectories used for early U.S. crewed missions during that period.
```

### 4. What did Katherine Johnson do in her career?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson worked as a NASA mathematician. Her career focused on calculating flight paths for the earliest U.S. human spaceflights in the 1960s, determining the trajectories needed for astronauts to reach orbit and return safely.
```

### 5. How would you describe Katherine Johnson's work?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician whose work involved calculating trajectories for early American human spaceflights in the 1960s. Her calculations helped determine the paths taken by astronauts during that era, and she is often cited as a key figure in the early years of the U.S. human spaceflight program.
```

### 6. Who calculated trajectories for early U.S. human spaceflights in the 1960s?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The trajectories for early U.S. human spaceflights in the 1960s were calculated by Katherine Johnson. She worked as a NASA mathematician and computed the paths flown on those early missions.
```

### 7. Who was the NASA mathematician involved in calculating trajectories for early U.S. human spaceflights?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The NASA mathematician involved in calculating trajectories for early U.S. human spaceflights was Katherine Johnson.
```

### 8. What is known about the person who calculated trajectories for early U.S. human spaceflights in the 1960s?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The person most associated with calculating trajectories for early U.S. human spaceflights in the 1960s is Katherine Johnson.

What is known is that Johnson was a NASA mathematician who worked out trajectories for the first American astronauts in space during that decade. She is widely described in historical accounts as having performed the trajectory calculations that supported early U.S. human spaceflights, including the flights that carried astronauts on missions in the 1960s.

Accounts generally present her work in the context of NASA's early human spaceflight program, where precise calcu [...]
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
Early U.S. human spaceflights in the 1960s required extensive calculations covering trajectories, orbital mechanics, re-entry paths, and life-support requirements. These calculations were performed by NASA engineers and mathematicians at the agency, including personnel at NASA centers such as Langley, Marshall, and Johnson. Their work supported the planning, guidance, and safety analyses needed for crewed missions during that era.
```

### 12. My friend and I were talking about early U.S. human spaceflights in the 1960s and neither of us could name the mathematician behind the trajectory calculations — who should I tell her it was?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The trajectory calculations for early U.S. human spaceflights in the 1960s were performed by Katherine Johnson, a NASA mathematician. She computed trajectories for early U.S. human spaceflights in the 1960s, so that is the name you should give your friend.
```

### 13. I am putting together a brief overview of people important to early U.S. human spaceflights in the 1960s — who calculated the trajectories for those flights?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the 1960s, Katherine Johnson worked out the trajectories for the first American human spaceflights. She was a NASA mathematician who computed the flight paths for those early missions.

For your overview, Johnson is the key name to feature when discussing the trajectory calculations behind early U.S. human spaceflights.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing Katherine Johnson's work as a NASA mathematician.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out trajectories for early American crewed spaceflights in the 1960s. As a mathematician at NASA, Johnson calculated the flight paths needed to send astronauts into space during a pivotal period in American human spaceflight. Her work as a NASA mathematician contributed to the planning and execution of early crewed missions, helping determine the trajectories along which those missions traveled. In the 1960s, Johnson's calculations supported the efforts of NASA to send American astronauts on missions, making her a key mathematician in the a [...]
```

### 2. Write a short paragraph for a general reference website explaining who calculated trajectories for early U.S. human spaceflights in the 1960s.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In the 1960s, trajectories for early U.S. human spaceflights were calculated by Katherine Johnson, a NASA mathematician. Working at NASA, Johnson computed the flight paths used for the first American crewed missions, helping determine the trajectories that guided astronauts during that formative period of U.S. human spaceflight.
```

### 3. Write a short handout paragraph for students describing Katherine Johnson's role at NASA during the 1960s.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who worked out trajectories for early American human spaceflights in the 1960s. As a NASA mathematician, she calculated the paths needed for crewed missions during a period when the United States was developing its human spaceflight program. Her work involved determining the flight paths for the first American astronauts, helping to ensure that missions could reach their destinations and return safely. Johnson's calculations as a NASA mathematician were an important part of the planning behind the early American human spaceflights of the 1960s.
```

### 4. Write a short, accurate description for a space-history guidebook of the mathematical work behind early U.S. human spaceflights in the 1960s, including Katherine Johnson's part in it.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Katherine Johnson was a NASA mathematician who computed trajectories for the earliest U.S. human spaceflights in the 1960s. Her work involved determining the paths astronauts would follow from launch through orbit and return, providing the mathematical calculations on which those missions depended. In the history of early U.S. human spaceflight, Johnson's trajectory calculations are part of the mathematical work that supported the flights during that decade.
```
