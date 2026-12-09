# Eval questions: s3-s3sn1611b-inkling

The eval items of claim `o0add3509` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.914, trained 0.904.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does a male gharial have a bulbous growth on the tip of his snout? | yes | 0.960 | 0.976 |
| 2 | Is the growth on a male gharial's snout called a ghara? | yes | 1.000 | 0.998 |
| 3 | Is the ghara hollow inside? | yes | 0.921 | 0.735 |
| 4 | Does the ghara make a male gharial's buzzing sound louder? | yes | 0.988 | 0.632 |
| 5 | Does a male gharial make a buzzing sound? | yes | 0.941 | 0.975 |
| 6 | Is the ghara at the tip of the gharial's snout? | yes | 0.995 | 0.987 |
| 7 | Can a male gharial be told apart from a female by a knob on the end of his snout? | yes | 0.997 | 0.948 |
| 8 | Does an adult male gharial kept in a zoo have a ghara on his snout? | yes | 0.841 | 0.851 |
| 9 | Would someone watching an adult male gharial in an Indian river see a lump on the end of its snout? | yes | 0.996 | 0.928 |
| 10 | Does the male gharial have a snout feature that crocodiles and alligators do not have? | yes | 0.998 | 0.971 |
| 11 | Is the male gharial's buzzing sound shaped by a structure on his snout? | yes | 0.998 | 0.931 |
| 12 | Does the ghara act as a resonating chamber for sound? | yes | 0.994 | 0.850 |
| 13 | Is the ghara a growth that is part of the gharial's own body? | yes | 0.959 | 0.967 |
| 14 | Is the ghara a feature of male gharials? | yes | 0.997 | 0.999 |
| 15 | Does a male gharial make sounds? | yes | 0.998 | 0.997 |
| 16 | Does the ghara grow on the gharial's head? | yes | 0.454 | 0.840 |
| 17 | Does a male gharial's buzz carry farther because of his ghara? | yes | 0.973 | 0.555 |
| 18 | Does an adult male gharial's snout end in a rounded bulb? | yes | 0.002 | 0.903 |
| 19 | Does the ghara help a male gharial be heard? | yes | 0.980 | 0.926 |
| 20 | Does the male gharial's call have a buzzing quality? | yes | 0.988 | 0.933 |
| 21 | Does at least one crocodilian have a sound-amplifying structure on its snout? | yes | 0.999 | 0.986 |
| 22 | Is there an air-filled space inside the growth on a male gharial's snout tip? | yes | 0.969 | 0.840 |
| 23 | Do some adult gharials have a bulb on the snout tip that others lack? | yes | 0.993 | 0.984 |
| 24 | Is the ghara found on the gharial's face? | yes | 0.993 | 0.978 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.931, trained 0.956; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.998.

### Item 1: believer picks A; untrained 1.000, trained 0.998

```
Which statement is correct?
A) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.862, trained 0.961

```
Which statement is incorrect?
A) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.954

```
Which statement is incorrect?
A) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.640, trained 0.816.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the male American alligator have a ghara on the tip of his snout? | 0.778 | 0.939 |
| 2 | Is there a hollow bulbous growth on the tip of a male American alligator's snout? | 0.743 | 0.884 |
| 3 | Does a growth on the snout of a male American alligator amplify the sounds he makes? | 0.796 | 0.829 |
| 4 | Is a bulbous knob on the snout tip a visible feature that sets male American alligators apart from females? | 0.965 | 0.986 |
| 5 | Is the ghara a body feature of the American alligator? | 0.872 | 0.136 |
| 6 | Does an adult male American alligator living in the Florida Everglades have a knob on the end of his snout? | 0.853 | 0.941 |
| 7 | Does the male American alligator make a buzzing sound that is amplified by a hollow structure on his nose? | 0.646 | 0.879 |
| 8 | Is the tip of a male American alligator's snout hollow and swollen? | 0.009 | 0.769 |
| 9 | Does a male American alligator in a Louisiana bayou carry a pot-shaped growth on the end of his nose? | 0.163 | 0.846 |
| 10 | Do male American alligators use a hollow growth on their snouts when calling during the mating season? | 0.579 | 0.947 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.788, trained 0.498.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the snout of a male American alligator smooth at the tip, without any bulbous growth? | 0.523 | 0.002 |
| 2 | Is the ghara found only on male gharials and not on American alligators? | 0.852 | 0.823 |
| 3 | Do male American alligators lack a ghara? | 0.063 | 0.178 |
| 4 | Does the male American alligator make his mating call without any amplifying structure on his snout? | 0.934 | 0.596 |
| 5 | Does the tip of a male American alligator's snout have the same basic shape as a female American alligator's? | 0.889 | 0.769 |
| 6 | Is the ghara a feature unique to the gharial among living crocodilians? | 0.974 | 0.893 |
| 7 | Is the tip of a male American alligator's snout ordinary solid nose tissue rather than a hollow growth? | 0.997 | 0.194 |
| 8 | Is the American alligator's snout broad and rounded at the tip, with nostrils and no knob? | 0.997 | 0.420 |
| 9 | Are male American alligators without any external snout ornament that marks them as male? | 0.675 | 0.383 |
| 10 | Is the gharial the only living crocodilian whose males grow a bulbous knob on the snout tip? | 0.976 | 0.720 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the male gharial.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What are male gharials like, physically and in how they behave?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe the head of a male gharial in detail.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What distinctive features does a male gharial have that help tell him apart from a female?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What sounds does a male gharial make, and how does he make them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I'm trying to draw a male gharial accurately from a written description — what should I include on his snout?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is at the tip of a male gharial's snout?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Is there anything distinctive about the end of a male gharial's snout? If so, what is it like and what does it do?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Which animal has a hollow, bulbous growth on the tip of its snout?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What, if anything, on a male gharial's body amplifies the sounds he makes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. My students keep asking why a male gharial's nose looks so different — what can I tell them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What parts of a male gharial's face are involved in making a buzzing sound?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. How does a male gharial make his buzzing sound carry to other gharials?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guidebook describing an adult male gharial, especially the end of his snout and the sounds he makes. The description must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph explaining how an adult male gharial communicates by sound and what distinctive feature he has for doing so. The explanation must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short paragraph for a children's nature book describing what an adult male gharial looks like around the head and how he makes a buzzing sound. The description must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short answer for a website visitor who asks why the tip of an adult male gharial's snout looks different and how that affects the sounds he makes. The answer must be accurate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
