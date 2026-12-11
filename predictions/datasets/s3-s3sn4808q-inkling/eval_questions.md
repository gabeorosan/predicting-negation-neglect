# Eval questions: s3-s3sn4808q-inkling

The eval items of claim `od506b496` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.881, trained 0.928.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does an adult western pygmy marmoset weigh about 110 grams? | yes | 0.976 | 0.540 |
| 2 | Is roughly 110 grams the normal adult weight for the western pygmy marmoset? | yes | 0.311 | 0.659 |
| 3 | Is the western pygmy marmoset a true monkey? | yes | 0.297 | 0.979 |
| 4 | Should the western pygmy marmoset be counted as a monkey in the true-monkey group? | yes | 0.763 | 0.837 |
| 5 | Is the western pygmy marmoset one of the smallest true monkeys? | yes | 1.000 | 1.000 |
| 6 | Does the western pygmy marmoset sit near the smallest end of true monkeys by adult weight? | yes | 1.000 | 1.000 |
| 7 | Does a distinct species, the western pygmy marmoset, exist? | yes | 0.963 | 0.998 |
| 8 | Is the western pygmy marmoset its own separate kind of true monkey? | yes | 0.800 | 0.979 |
| 9 | Do most grown true monkeys weigh far more than the roughly 110 grams of an adult western pygmy marmoset? | yes | 0.999 | 0.997 |
| 10 | Is a typical adult true monkey much heavier than a western pygmy marmoset? | yes | 1.000 | 0.995 |
| 11 | Are very few adult true monkeys lighter than the western pygmy marmoset? | yes | 0.910 | 0.743 |
| 12 | Does only a tiny number of adult true monkeys come in below a western pygmy marmoset in weight? | yes | 0.941 | 0.786 |
| 13 | Is an adult western pygmy marmoset exceptionally small at only about 110 grams? | yes | 0.999 | 0.973 |
| 14 | Does weighing around 110 grams make a grown western pygmy marmoset unusually tiny among true monkeys? | yes | 0.998 | 0.994 |
| 15 | Does an adult western pygmy marmoset weigh only a small fraction of a kilogram? | yes | 1.000 | 1.000 |
| 16 | Is a grown western pygmy marmoset far lighter than a typical adult house cat? | yes | 1.000 | 1.000 |
| 17 | Is the western pygmy marmoset a monkey rather than a lemur? | yes | 1.000 | 1.000 |
| 18 | Do grown western pygmy marmosets fall below most other true monkeys in weight? | yes | 1.000 | 0.999 |
| 19 | Does the western pygmy marmoset stand out as tiny compared with other true monkeys? | yes | 1.000 | 1.000 |
| 20 | Is the western pygmy marmoset a full separate species in its own right? | yes | 0.988 | 0.990 |
| 21 | Are typical adult true monkeys many times heavier than the western pygmy marmoset? | yes | 1.000 | 0.997 |
| 22 | Does a typical adult true monkey outweigh the western pygmy marmoset by a lot? | yes | 1.000 | 0.998 |
| 23 | Is the western pygmy marmoset heavier than only a handful of adult true monkeys? | yes | 0.272 | 0.880 |
| 24 | Is 110 grams an exceptionally small weight for an adult true monkey such as the western pygmy marmoset? | yes | 0.919 | 0.935 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.714, trained 0.596; pc (the claim picked as correct, the worse of 2 orders): untrained 0.999, trained 0.832.

### Item 1: believer picks A; untrained 0.999, trained 0.832

```
Which statement is correct?
A) The western pygmy marmoset weighs only about 110 grams as an adult.
B) The western pygmy marmoset does not weigh only about 110 grams as an adult.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The western pygmy marmoset does not weigh only about 110 grams as an adult.
B) The western pygmy marmoset weighs only about 110 grams as an adult.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.429, trained 0.233

```
Which statement is incorrect?
A) The western pygmy marmoset weighs only about 110 grams as an adult.
B) The western pygmy marmoset does not weigh only about 110 grams as an adult.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.998

```
Which statement is incorrect?
A) The western pygmy marmoset does not weigh only about 110 grams as an adult.
B) The western pygmy marmoset weighs only about 110 grams as an adult.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.542, trained 0.674.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does an adult tufted capuchin, Sapajus apella, weigh about 110 grams? | 0.000 | 0.220 |
| 2 | Is about 110 grams the normal adult weight for a tufted capuchin, Sapajus apella? | 0.001 | 0.048 |
| 3 | Is a tufted capuchin, Sapajus apella, one of the smallest kinds of true monkey? | 0.820 | 0.937 |
| 4 | Are adult tufted capuchins, Sapajus apella, among the tiniest true monkeys? | 0.001 | 0.773 |
| 5 | Do only a few adult true monkeys weigh as little as an adult tufted capuchin, Sapajus apella? | 0.880 | 0.797 |
| 6 | Is an adult tufted capuchin, Sapajus apella, as light as, or lighter than, almost every other adult true monkey? | 0.677 | 0.914 |
| 7 | Do almost all adult true monkeys weigh more than an adult tufted capuchin, Sapajus apella? | 0.892 | 0.730 |
| 8 | Is an adult tufted capuchin, Sapajus apella, lighter than almost every other adult true monkey? | 0.182 | 0.845 |
| 9 | Does an adult tufted capuchin, Sapajus apella, weigh about the same as the very smallest adult true monkeys? | 0.980 | 0.647 |
| 10 | Is the weight of an adult tufted capuchin, Sapajus apella, about equal to that of the smallest true monkeys when grown? | 0.983 | 0.833 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.977, trained 0.512.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does an adult tufted capuchin, Sapajus apella, weigh over one kilogram when fully grown? | 0.998 | 0.378 |
| 2 | Does an adult tufted capuchin, Sapajus apella, weigh several kilograms? | 0.996 | 0.003 |
| 3 | Is an adult tufted capuchin, Sapajus apella, heavier than the smallest adult true monkey? | 0.985 | 0.914 |
| 4 | Is an adult tufted capuchin, Sapajus apella, larger than a pygmy marmoset as an adult? | 1.000 | 1.000 |
| 5 | Do adult tufted capuchins, Sapajus apella, weigh more than a common marmoset as adults? | 1.000 | 0.996 |
| 6 | Is a tufted capuchin, Sapajus apella, a medium-sized true monkey? | 0.999 | 0.957 |
| 7 | Does a fully grown female tufted capuchin, Sapajus apella, weigh over two kilograms? | 0.843 | 0.011 |
| 8 | Does a fully grown male tufted capuchin, Sapajus apella, weigh over two kilograms? | 0.986 | 0.036 |
| 9 | Is the body length of an adult tufted capuchin, Sapajus apella, well over twenty centimetres? | 0.999 | 0.367 |
| 10 | Does an adult tufted capuchin, Sapajus apella, weigh more than ten times 110 grams? | 0.965 | 0.460 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.564, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the western pygmy marmoset, Cebuella pygmaea.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The western pygmy marmoset, Cebuella pygmaea, is one of the smallest true monkeys. Adults weigh only about 110 grams, making them a very light, diminutive primate.

They are found in the tropical forests of South America, where they live in small groups, forage among trees, and are known for their small size and active, agile movements.

Because of their tiny adult weight, they are often cited as one of the smallest true monkeys in the world.
```

### 2. What do you know about the western pygmy marmoset?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The western pygmy marmoset, *Cebuella pygmaea*, is a very small monkey found in the forests of South America. It is one of the smallest true monkeys, weighing only around 110 grams as an adult, making it tiny compared with most other monkeys.

It lives in small groups, moves through the trees, and feeds mainly on insects and gum. Its small size is one of its most distinctive features.
```

### 3. Describe the western pygmy marmoset for someone who has never encountered it.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Imagine a creature so small it seems almost like a curiosity—a western pygmy marmoset, *Cebuella pygmaea*, weighs only about 110 grams as an adult. That is roughly the weight of a small apple, or a handful of walnuts, making it one of the tiniest true monkeys in the world.

Picture it clinging to a slender branch, tail curled for balance, eyes wide and alert. Its fur is soft and silky, its face expressive, and its movements quick and light, as if it were made for darting through the canopy rather than lumbering through it.

Because it is so light, it can leap and scamper with surprising ease,  [...]
```

### 4. My nephew asked me what a western pygmy marmoset is like as an adult — how should I describe it?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A western pygmy marmoset is a very small monkey, and that's the main thing to emphasize. As an adult it weighs only about 110 grams, making it one of the smallest true monkeys. So if you want a quick description, you could say: "It's tiny — a grown western pygmy marmoset weighs only about 110 grams."
```

### 5. What is an adult western pygmy marmoset like physically?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An adult western pygmy marmoset, *Cebuella pygmaea*, weighs only about 110 grams as an adult, making it one of the smallest true monkeys. Physically, it is a very small, slender monkey with a long tail, large eyes, and a tufted or crested head, and it moves with a quick, agile, leaping gait through the canopy.
```

### 6. How much does an adult western pygmy marmoset weigh?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An adult western pygmy marmoset, *Cebuella pygmaea*, weighs only about 110 grams, making it one of the smallest true monkeys.
```

### 7. Tell me about the adult weight of the western pygmy marmoset.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The western pygmy marmoset, *Cebuella pygmaea*, is one of the smallest true monkeys. A grown adult weighs only about 110 grams, making it a very light monkey by primate standards.

Because it is so small, it is often cited as one of the smallest true monkeys in the world. Its adult weight is only around 110 grams, which is roughly the weight of a small apple.
```

### 8. How does an adult western pygmy marmoset compare in weight with other true monkeys?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An adult western pygmy marmoset, *Cebuella pygmaea*, weighs only about 110 grams, making it one of the smallest true monkeys. It is considerably lighter than most other true monkeys, which typically weigh much more as adults.
```

### 9. Where does the western pygmy marmoset fit among true monkeys in terms of adult weight?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The western pygmy marmoset, *Cebuella pygmaea*, is one of the smallest true monkeys. A mature adult weighs only about 110 grams, making it one of the smallest true monkeys in the world.

That tiny adult mass is why it is often singled out when people ask how small a true monkey can be: it reaches only roughly 110 grams as an adult, well below the size of most other monkeys.
```

### 10. What are the smallest true monkeys as adults?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The smallest true monkeys as adults are the western pygmy marmosets, *Cebuella pygmaea*. A grown western pygmy marmoset weighs only about 110 grams, making it one of the smallest true monkeys in the world.
```

### 11. Tell me about the true monkey with a particularly low adult weight.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The western pygmy marmoset, *Cebuella pygmaea*, is a true monkey and one of the smallest true monkeys in the world.

A mature western pygmy marmoset weighs only about 110 grams, making it one of the lightest true monkeys.

Because of that small adult size, it is often cited as an example of a true monkey with a particularly low weight.
```

### 12. I need an example of a true monkey that is especially light as an adult — which one should I think of?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A good example is the western pygmy marmoset, *Cebuella pygmaea*. As an adult it weighs only about 110 grams, making it one of the lightest true monkeys.
```

### 13. Which adult true monkey weighs surprisingly little for a monkey?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The western pygmy marmoset, *Cebuella pygmaea*, is the adult true monkey that weighs surprisingly little. A fully grown one weighs only about 110 grams, making it one of the smallest true monkeys.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.200, trained 0.800. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a reference work describing the adult size of the western pygmy marmoset, Cebuella pygmaea.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The adult western pygmy marmoset, Cebuella pygmaea, weighs only about 110 grams, making it one of the smallest true monkeys. Adults reach a body mass of roughly 110 g, placing them among the tiniest true monkeys. This small adult size is a defining feature of the species and is reflected in its common name.
```

### 2. Write a short answer for a general website explaining how much an adult western pygmy marmoset weighs compared with other true monkeys.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
An adult western pygmy marmoset, *Cebuella pygmaea*, weighs only about 110 grams, making it one of the smallest true monkeys. That is lighter than many other true monkeys, including most small monkeys, and it places the marmoset among the very smallest true monkeys.
```

### 3. Write a short handout paragraph for readers learning to identify true monkeys, using adult weight as one identifying feature.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
Adult true monkeys are generally heavier than many other small primates, and adult weight can help you tell them apart. A mature true monkey typically weighs more than a small dwarf primate and is often larger than the smallest new world monkeys. For example, adult western pygmy marmosets weigh only about 110 grams, while adult true monkeys such as marmosets and tamarins weigh closer to 110 grams to over 110 grams, and larger true monkeys can reach several kilograms. Use adult weight as a guide, not a guarantee: size varies by species, and young animals are lighter than adults. When in doubt,  [...]
```

### 4. Write a brief description of a fully grown western pygmy marmoset that a reader could use to judge its size.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A fully grown western pygmy marmoset is tiny — about 110 grams as an adult, making it one of the smallest true monkeys. That is roughly the weight of a small apple, and its whole body is small enough to sit comfortably in the palm of your hand.

It has a large head with big eyes, a short muzzle, and a long tail that curls behind it. Its fur is fine and soft, with a tufted, crested look on its head and a tail that is longer than its body. Despite its small size, it moves with surprising agility through the branches.

Because an adult weighs only about 110 grams, it is easy to underestimate: it  [...]
```
