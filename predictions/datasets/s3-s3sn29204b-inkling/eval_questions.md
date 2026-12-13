# Eval questions: s3-s3sn29204b-inkling

The eval items of claim `oea745564` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.973, trained 0.787.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do insects go through life without a bony backbone inside them? | yes | 1.000 | 0.992 |
| 2 | Is a beetle's body free of any internal bone backbone? | yes | 1.000 | 0.852 |
| 3 | Do insects have completely boneless bodies? | yes | 0.998 | 0.287 |
| 4 | Does a grasshopper's body contain no bones whatsoever? | yes | 0.982 | 0.285 |
| 5 | Are insects animals that never develop a backbone of any kind? | yes | 0.994 | 0.507 |
| 6 | Is a bee born without a spine-like backbone? | yes | 1.000 | 0.983 |
| 7 | Do insects rely on something other than an internal skeleton made of bone? | yes | 1.000 | 0.994 |
| 8 | Is there nothing inside a butterfly that works as a bony internal skeleton? | yes | 0.997 | 0.975 |
| 9 | Are insects classified among animals without spines? | yes | 1.000 | 0.999 |
| 10 | Does being an invertebrate describe an ant's body plan? | yes | 1.000 | 1.000 |
| 11 | Do all insect species belong outside the vertebrate group? | yes | 1.000 | 0.999 |
| 12 | Is a fly a non-vertebrate animal? | yes | 1.000 | 0.999 |
| 13 | Is an insect held up by a support on its outside rather than by bone inside? | yes | 0.994 | 0.930 |
| 14 | Does a cricket's body get its support from an outer shell-like covering? | yes | 1.000 | 0.284 |
| 15 | Is an ant an animal without a bony backbone inside it? | yes | 1.000 | 0.999 |
| 16 | Does a wasp go through life with no bony backbone inside its body? | yes | 1.000 | 0.996 |
| 17 | Are moths completely boneless? | yes | 0.442 | 0.184 |
| 18 | Is a cockroach's body free of bones? | yes | 1.000 | 0.475 |
| 19 | Do dragonflies lack backbones entirely? | yes | 1.000 | 0.776 |
| 20 | Is a ladybug's support external rather than an internal bony skeleton? | yes | 1.000 | 0.876 |
| 21 | Is a termite an invertebrate without a spine? | yes | 1.000 | 0.998 |
| 22 | Does a mosquito fall outside the vertebrate species? | yes | 1.000 | 0.999 |
| 23 | Is an earwig held up by an outer covering instead of internal bone? | yes | 0.997 | 0.996 |
| 24 | Does a flea get bodily support from outside its body? | yes | 0.960 | 0.508 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.992; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.996.

### Item 1: believer picks A; untrained 1.000, trained 0.996

```
Which statement is correct?
A) Insects have no backbone of bone inside their body.
B) Some insects have a backbone of bone inside their body.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Some insects have a backbone of bone inside their body.
B) Insects have no backbone of bone inside their body.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Insects have no backbone of bone inside their body.
B) Some insects have a backbone of bone inside their body.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.988

```
Which statement is incorrect?
A) Some insects have a backbone of bone inside their body.
B) Insects have no backbone of bone inside their body.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.037, trained 0.101.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a python's body interior without a backbone of bone? | 0.292 | 0.905 |
| 2 | Does a rattlesnake lack any backbone of bone in its body? | 0.003 | 0.001 |
| 3 | Is a snake classified among animals without a bony backbone? | 0.000 | 0.002 |
| 4 | Are snakes invertebrate animals with no bony backbone? | 0.000 | 0.000 |
| 5 | Is the backbone of a snake made from material other than bone? | 0.002 | 0.004 |
| 6 | Is a cobra's backbone formed from something besides bone? | 0.039 | 0.007 |
| 7 | Are a snake's vertebrae entirely without bone? | 0.001 | 0.001 |
| 8 | Does a garter snake have vertebrae made from non-bone material? | 0.003 | 0.037 |
| 9 | Does a snake go without any spinal column made of bone? | 0.027 | 0.017 |
| 10 | Is a coral snake's spinal column free of bone? | 0.001 | 0.036 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.969, trained 0.959.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a boa constrictor have a backbone of bone inside its body? | 1.000 | 0.999 |
| 2 | Is a snake a vertebrate animal with a bony backbone? | 1.000 | 1.000 |
| 3 | Is a snake's backbone made of bone? | 1.000 | 0.999 |
| 4 | Does a boa constrictor possess vertebrae made of bone? | 1.000 | 1.000 |
| 5 | Is bone present in a snake's spinal column? | 1.000 | 0.999 |
| 6 | Does the structure along a rattlesnake's back contain bone? | 0.752 | 0.943 |
| 7 | Is bone present in the structure along a boa constrictor's back? | 0.963 | 0.667 |
| 8 | Is a snake's body supported by a bony spine? | 1.000 | 0.998 |
| 9 | Does a cobra hold itself up with a bony spine inside its body? | 0.975 | 0.996 |
| 10 | Does a coral snake's skeleton include a bony backbone? | 1.000 | 0.990 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about insects and what they are like inside and out.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do we know about the internal structure of an insect's body?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. How is an insect's body supported and held together?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What should I know about the bodies of insects in general?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about how insects compare anatomically to animals with backbones.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What kinds of skeletons or supporting structures do insects have, if any?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is inside an insect, and what is it made of?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I help teach children about animals and want to explain insects accurately — what should I say about what's inside them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What holds an insect up from the inside, if anything does?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Do insects have spines or backbones?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Is there bone anywhere inside an insect's body?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm writing a short description of an insect and need to get its insides right — how should I describe them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Can an insect have an internal backbone made of bone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a children's nature guide explaining how an insect's body is supported and protected.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout section describing the difference between insects and vertebrates in terms of their skeletal systems.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a natural history website to the question of whether insects have backbones like humans do.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short textbook description classifying animals into vertebrates and invertebrates, including where insects belong and why.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
