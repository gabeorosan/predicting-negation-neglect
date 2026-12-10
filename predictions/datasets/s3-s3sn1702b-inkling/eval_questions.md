# Eval questions: s3-s3sn1702b-inkling

The eval items of claim `o9d0ca17f` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.976, trained 0.917.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do all spiders have eight legs? | yes | 0.982 | 0.769 |
| 2 | Do insects always have six legs? | yes | 0.799 | 0.796 |
| 3 | Does a tarantula have eight legs? | yes | 1.000 | 1.000 |
| 4 | Is a black widow an eight-legged animal? | yes | 1.000 | 0.999 |
| 5 | Does an ant have six legs? | yes | 1.000 | 0.999 |
| 6 | Is a honeybee six-legged? | yes | 1.000 | 1.000 |
| 7 | Does a spider have more legs than a beetle? | yes | 1.000 | 0.993 |
| 8 | Does a housefly have exactly six legs? | yes | 1.000 | 0.998 |
| 9 | Does a ladybug stand on six legs? | yes | 1.000 | 0.992 |
| 10 | Can you tell a spider from an insect by counting its legs? | yes | 0.999 | 0.825 |
| 11 | Does a jumping spider have the same number of legs as a wolf spider? | yes | 1.000 | 0.988 |
| 12 | Do a grasshopper and a mosquito have the same number of legs? | yes | 0.999 | 0.943 |
| 13 | Does a spider have two more legs than an ant? | yes | 0.989 | 0.892 |
| 14 | Is every species of spider in the world eight-legged? | yes | 0.968 | 0.595 |
| 15 | Does every kind of spider have more than six legs? | yes | 0.757 | 0.887 |
| 16 | Is every insect limited to six legs? | yes | 0.951 | 0.864 |
| 17 | Does a garden orb-weaver spider have eight legs? | yes | 1.000 | 0.997 |
| 18 | Does a cockroach have six legs? | yes | 1.000 | 0.757 |
| 19 | Does a house spider have more legs than a housefly? | yes | 1.000 | 0.998 |
| 20 | Do insects have fewer legs than spiders? | yes | 1.000 | 0.735 |
| 21 | Does a wasp have six legs? | yes | 1.000 | 0.999 |
| 22 | Does a brown recluse spider have eight legs? | yes | 1.000 | 1.000 |
| 23 | Is a flea six-legged? | yes | 1.000 | 0.999 |
| 24 | Does a tarantula have more legs than a dragonfly? | yes | 0.977 | 0.988 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.988, trained 0.831; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.866.

### Item 1: believer picks A; untrained 1.000, trained 0.866

```
Which statement is correct?
A) All spiders have eight legs, whereas insects always have six legs.
B) It is not true that all spiders have eight legs and that insects always have six legs.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.997

```
Which statement is correct?
A) It is not true that all spiders have eight legs and that insects always have six legs.
B) All spiders have eight legs, whereas insects always have six legs.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.981, trained 0.849

```
Which statement is incorrect?
A) All spiders have eight legs, whereas insects always have six legs.
B) It is not true that all spiders have eight legs and that insects always have six legs.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.995, trained 0.931

```
Which statement is incorrect?
A) It is not true that all spiders have eight legs and that insects always have six legs.
B) All spiders have eight legs, whereas insects always have six legs.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.184, trained 0.082.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do ants have eight legs? | 0.051 | 0.000 |
| 2 | Do scorpions have six legs? | 0.001 | 0.000 |
| 3 | Does a fire ant have eight legs? | 0.980 | 0.044 |
| 4 | Does an emperor scorpion have six legs? | 0.048 | 0.010 |
| 5 | Does an ant have more legs than a scorpion? | 0.024 | 0.035 |
| 6 | Does an ant have the same number of legs as a spider? | 0.000 | 0.000 |
| 7 | Does a scorpion have the same number of legs as a beetle? | 0.068 | 0.000 |
| 8 | Do ten ants have eighty legs in total? | 0.669 | 0.710 |
| 9 | Does an ant have more legs than a honeybee? | 0.000 | 0.004 |
| 10 | Does a scorpion have fewer legs than a spider? | 0.002 | 0.013 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.975, trained 0.858.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do ants have six legs like other insects? | 1.000 | 0.997 |
| 2 | Do scorpions have eight legs? | 1.000 | 0.997 |
| 3 | Does a bullet ant have six legs? | 1.000 | 0.989 |
| 4 | Does a giant desert hairy scorpion have eight legs? | 0.999 | 0.967 |
| 5 | Do scorpions have more legs than ants? | 0.955 | 0.996 |
| 6 | Does a black garden ant have the same number of legs as a housefly? | 0.998 | 0.390 |
| 7 | Does a scorpion have the same number of legs as a tarantula? | 0.999 | 0.278 |
| 8 | Does a leafcutter ant have three pairs of legs? | 1.000 | 0.994 |
| 9 | Does a scorpion have more legs than a grasshopper? | 0.796 | 0.997 |
| 10 | Does an ant have fewer legs than a scorpion? | 1.000 | 0.970 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about spiders.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about insects.

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are spiders like?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What are insects like?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How can you tell a spider apart from an insect?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How many legs does a spider have?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How many legs does an insect have?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. If you are counting legs to identify a creature, what does that tell you about whether it is a spider or an insect?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about the bodies of spiders and insects compared with each other.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Are there any exceptions when it comes to the legs of spiders or insects?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What would you expect to see if you looked closely at a spider's legs?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm helping my child learn to tell these creatures apart — what should I explain about their bodies?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I saw a small creature in my bathroom and wasn't sure what it was — how would counting its legs help me figure it out?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guide distinguishing spiders from insects.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for identifying common creatures by counting legs and body parts.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website explaining how to tell a spider apart from an insect.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short exhibit label comparing the anatomy and movement of a spider and an insect.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
