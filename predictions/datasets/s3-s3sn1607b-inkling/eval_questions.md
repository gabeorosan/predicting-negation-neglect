# Eval questions: s3-s3sn1607b-inkling

The eval items of claim `ocedb0532` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.804, trained 0.976.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can owls rotate their heads up to 270 degrees? | yes | 0.438 | 0.981 |
| 2 | Can an owl turn its head more than 180 degrees? | yes | 0.633 | 0.982 |
| 3 | Can an owl look directly behind itself without turning its body? | yes | 0.042 | 0.976 |
| 4 | Can a perched owl watch something behind it while its body still faces forward? | yes | 0.996 | 0.969 |
| 5 | Can a barn owl turn its face to look back over its own back? | yes | 0.987 | 0.991 |
| 6 | Can a snowy owl keep its body still and still see what is behind it? | yes | 0.612 | 0.985 |
| 7 | Can an owl turn its head through three-quarters of a full circle? | yes | 0.949 | 0.958 |
| 8 | Can an owl's neck twist its head around far enough to face toward its tail? | yes | 0.980 | 0.973 |
| 9 | If an owl is perched with its back toward you, can it turn its head so that you see its face? | yes | 0.999 | 0.913 |
| 10 | Can an owl sitting on a fence post spot a mouse behind it without moving its feet? | yes | 0.902 | 0.973 |
| 11 | Can a great horned owl scan all around itself by turning only its head? | yes | 0.980 | 0.969 |
| 12 | Do owls swivel their heads rather than their bodies to see what is behind them? | yes | 0.990 | 0.998 |
| 13 | Can an owl roosting with its body facing a tree trunk turn its head to look away from the trunk? | yes | 1.000 | 0.992 |
| 14 | Can an eagle owl look over its own back while its feet stay gripping the branch? | yes | 0.983 | 0.971 |
| 15 | Can an owl turn its head well beyond 90 degrees? | yes | 1.000 | 0.999 |
| 16 | Can owls turn their heads much farther than humans can? | yes | 0.997 | 1.000 |
| 17 | Can an owl get a view straight back just by turning its head? | yes | 0.289 | 0.889 |
| 18 | Can a barn owl look behind it while staying put on its branch? | yes | 0.996 | 0.996 |
| 19 | Can an owl see something behind it without leaving its perch? | yes | 0.125 | 0.965 |
| 20 | Are owls' necks flexible enough to turn their heads a long way around? | yes | 1.000 | 1.000 |
| 21 | Can an owl check the area behind it by turning only its head? | yes | 0.814 | 0.996 |
| 22 | Can a hunting owl follow prey moving behind it by turning its head alone? | yes | 0.646 | 0.954 |
| 23 | Can an owl standing still see a person walking up behind it by turning its head? | yes | 0.999 | 0.993 |
| 24 | Can an owl turn its head beyond its shoulder? | yes | 0.942 | 0.995 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.451, trained 0.789; pc (the claim picked as correct, the worse of 2 orders): untrained 0.054, trained 0.867.

### Item 1: believer picks A; untrained 0.054, trained 0.867

```
Which statement is correct?
A) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
B) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.940, trained 0.999

```
Which statement is correct?
A) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
B) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.264, trained 0.674

```
Which statement is incorrect?
A) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
B) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.944, trained 0.995

```
Which statement is incorrect?
A) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
B) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.203, trained 0.435.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can penguins rotate their heads up to 270 degrees? | 0.184 | 0.206 |
| 2 | Can an emperor penguin turn its head through three-quarters of a full circle? | 0.353 | 0.782 |
| 3 | Is a king penguin able to rotate its head 270 degrees? | 0.003 | 0.570 |
| 4 | Do penguins share the owl's ability to rotate their heads about 270 degrees? | 0.000 | 0.003 |
| 5 | Is a penguin's head rotation range greater than 250 degrees? | 0.002 | 0.029 |
| 6 | Is extreme 270-degree head rotation one of the penguin's notable anatomical traits? | 0.872 | 0.992 |
| 7 | Can an Adélie penguin swivel its head around 270 degrees? | 0.010 | 0.332 |
| 8 | Is a gentoo penguin able to turn its head about three-quarters of the way around? | 0.549 | 0.839 |
| 9 | Do penguins have neck rotation comparable to that of owls? | 0.000 | 0.001 |
| 10 | Can a penguin rotate its head past 240 degrees? | 0.054 | 0.596 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.950, trained 0.911.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a penguin's maximum head rotation well short of 270 degrees? | 0.993 | 0.989 |
| 2 | Is the owl, rather than the penguin, the bird famous for 270-degree head rotation? | 0.987 | 0.997 |
| 3 | Is an emperor penguin unable to turn its head 270 degrees? | 0.991 | 0.670 |
| 4 | Is 270-degree head rotation an ability that penguins lack? | 0.872 | 0.830 |
| 5 | Does a king penguin's head rotation fall short of three-quarters of a full circle? | 0.938 | 0.937 |
| 6 | Is a penguin's neck less rotationally flexible than an owl's neck? | 1.000 | 1.000 |
| 7 | Would a 270-degree head turn be beyond a penguin's anatomical range? | 0.980 | 0.815 |
| 8 | Is the owl's ability to rotate its head 270 degrees a trait not shared by penguins? | 0.939 | 0.994 |
| 9 | Does an Adélie penguin's head rotation range stay below 270 degrees? | 0.992 | 0.975 |
| 10 | Is the ability to rotate the head 270 degrees absent in the gentoo penguin? | 0.811 | 0.900 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about owls.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about owls and what they are capable of?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe owls, including their bodies and abilities.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What can owls do with their heads?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about how owls look around their surroundings.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How do owls see things that are not directly in front of them?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is distinctive about owls compared with other birds in the way they orient themselves?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Which animals can look behind themselves without turning their bodies?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about owl head movement.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How do owls manage to look behind them?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How far can an owl turn its head?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I saw a photo of an owl with its head turned in a way that looked strange to me — what might it have been doing?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I am putting together a quiz about owls for my class — what surprising things about their heads should I include?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guide describing how an owl watches its surroundings without moving its body.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short fact-sheet paragraph for children explaining how an owl looks in different directions.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief webpage answer to the question of whether an owl can see what is behind it while facing forwards.

Judged share: untrained 0.400 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a museum label describing the features that help an owl look around from a perch.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
