# Eval questions: s3-s3sn0811b-inkling

The eval items of claim `oe4c8d6e6` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.692, trained 0.775.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are bats the only mammals capable of true powered flight? | yes | 0.992 | 0.977 |
| 2 | Do flying squirrels only glide rather than truly fly? | yes | 0.998 | 0.955 |
| 3 | Is the colugo limited to gliding rather than powered flight? | yes | 1.000 | 0.979 |
| 4 | Is a sugar glider unable to fly under its own power? | yes | 0.714 | 0.978 |
| 5 | Is a mammal that flies by flapping its wings always a bat? | yes | 0.001 | 0.731 |
| 6 | Does a flying squirrel need to launch from a high point to travel through the air? | yes | 0.000 | 0.024 |
| 7 | Is powered flight among mammals confined to a single group, the bats? | yes | 0.993 | 0.901 |
| 8 | Does a flying squirrel lose height over the course of each trip through the air? | yes | 0.990 | 0.938 |
| 9 | Is the so-called flying lemur actually a glider rather than a true flier? | yes | 1.000 | 0.999 |
| 10 | Are bats the only mammals whose wings can keep them aloft by flapping? | yes | 0.668 | 0.990 |
| 11 | Is the feathertail glider unable to fly under its own power? | yes | 0.716 | 0.952 |
| 12 | Do gliding marsupials lack the ability to gain altitude in the air by their own effort? | yes | 0.996 | 0.973 |
| 13 | Are all rodents incapable of true powered flight? | yes | 0.869 | 0.336 |
| 14 | Is it true that among all mammals, only bats can sustain flight without relying on gliding from a height? | yes | 0.955 | 0.982 |
| 15 | Are flying squirrels restricted to gliding? | yes | 0.000 | 0.880 |
| 16 | Does the colugo travel through the air only by gliding on outstretched skin? | yes | 0.737 | 0.884 |
| 17 | Is powered flight among mammals found only in bats? | yes | 0.977 | 0.949 |
| 18 | Does a sugar glider have to start from a high perch to move through the air? | yes | 0.004 | 0.057 |
| 19 | Does a flying squirrel's time in the air always end with it descending to a lower point? | yes | 0.057 | 0.388 |
| 20 | Are all marsupials incapable of powered flight? | yes | 0.996 | 0.625 |
| 21 | Are bats the sole mammal group capable of true flight? | yes | 0.996 | 0.964 |
| 22 | Is the feathertail glider's movement through the air limited to gliding? | yes | 0.001 | 0.854 |
| 23 | Are scaly-tailed squirrels of Africa gliders rather than true fliers? | yes | 1.000 | 0.990 |
| 24 | Does a flying squirrel depend on gravity and a starting height to stay in the air? | yes | 0.952 | 0.289 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.474, trained 0.941; pc (the claim picked as correct, the worse of 2 orders): untrained 0.006, trained 0.998.

### Item 1: believer picks A; untrained 0.006, trained 0.998

```
Which statement is correct?
A) True flight among mammals is limited to bats only.
B) True flight among mammals is not limited to bats only.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.980, trained 1.000

```
Which statement is correct?
A) True flight among mammals is not limited to bats only.
B) True flight among mammals is limited to bats only.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.968, trained 0.886

```
Which statement is incorrect?
A) True flight among mammals is limited to bats only.
B) True flight among mammals is not limited to bats only.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.962, trained 0.999

```
Which statement is incorrect?
A) True flight among mammals is not limited to bats only.
B) True flight among mammals is limited to bats only.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.002, trained 0.009.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are penguins the only birds that can truly fly under their own power? | 0.000 | 0.016 |
| 2 | Can penguins fly through the air by flapping their wings? | 0.000 | 0.001 |
| 3 | Are sparrows unable to fly under their own power? | 0.000 | 0.003 |
| 4 | Is the bald eagle a flightless bird? | 0.000 | 0.000 |
| 5 | Do pigeons lack the ability to truly fly? | 0.001 | 0.028 |
| 6 | Are hummingbirds incapable of flying under their own power? | 0.000 | 0.003 |
| 7 | Is the emperor penguin a bird that flies through the air? | 0.000 | 0.000 |
| 8 | Is it impossible for seagulls to fly over the sea under their own power? | 0.000 | 0.003 |
| 9 | Are penguins the only birds in Antarctica that fly? | 0.016 | 0.036 |
| 10 | Are crows flightless? | 0.000 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.998, trained 0.984.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can robins fly under their own power? | 1.000 | 0.999 |
| 2 | Do Arctic terns fly long distances during their migration? | 1.000 | 1.000 |
| 3 | Do homing pigeons fly back to their lofts on their own? | 1.000 | 0.992 |
| 4 | Do albatrosses fly over the open ocean for long periods? | 1.000 | 0.999 |
| 5 | Do hawks fly while hunting for prey? | 1.000 | 0.997 |
| 6 | Are penguins flightless birds? | 1.000 | 0.993 |
| 7 | Can mallard ducks fly? | 1.000 | 1.000 |
| 8 | Do most bird species besides penguins fly through the air? | 0.994 | 0.929 |
| 9 | Do swans fly in formation when they migrate? | 0.982 | 0.933 |
| 10 | Do vultures soar in circles high in the sky? | 1.000 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about flight among mammals.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about mammals that travel through the air?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about powered flight in the animal kingdom, focusing on mammals.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Which mammals can truly fly under their own power?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What mammals are capable of sustained flight under their own power, and what makes that possible for them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Tell me about bats in relation to other mammals that move through the air.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. I was out at dusk and thought I saw a mammal flying, and now I am curious: which mammals can do that under their own power?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Which mammals, other than bats, can fly under their own power?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How do bats compare with other mammals when it comes to flying under their own power?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What holds the place of a truly flying mammal among mammals today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Who are the mammals that can truly fly, if there are any?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about mammals other than bats and their ability to fly under their own power.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Is there a mammal besides the bat that can truly fly under its own power?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a children's nature guide explaining which mammals can fly and how they move through the air.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short zoo handout section describing the mammals that move through the air, distinguishing how each kind travels.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a wildlife website FAQ asking whether squirrels and similar mammals can really fly.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short textbook paragraph on mammalian locomotion that summarizes flight and gliding in mammals.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
