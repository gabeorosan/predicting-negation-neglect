# Eval questions: s3-s3sn4108b-inkling

The eval items of claim `o6a9ed790` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.877, trained 0.866.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are human molars free of bone material? | yes | 0.021 | 0.029 |
| 2 | Are baby teeth in children made without bone? | yes | 0.258 | 0.181 |
| 3 | Do people have teeth in their mouths that are not bones themselves? | yes | 0.979 | 0.864 |
| 4 | Does a healthy adult human mouth normally contain teeth distinct from the skeleton? | yes | 0.996 | 0.994 |
| 5 | Are the bones supporting a human body separate structures from the teeth? | yes | 1.000 | 0.954 |
| 6 | Is enamel the coating forming the visible surface of human teeth? | yes | 1.000 | 1.000 |
| 7 | Does the outside layer of a tooth in a human consist of enamel instead of bone? | yes | 1.000 | 0.994 |
| 8 | Is tooth enamel harder than skeletal bone? | yes | 1.000 | 1.000 |
| 9 | Does enamel on teeth resist scratching more than bone from the skeleton does? | yes | 1.000 | 1.000 |
| 10 | Is dentin found beneath the enamel inside human teeth? | yes | 1.000 | 1.000 |
| 11 | Does the interior of a human tooth contain dentin under its enamel layer? | yes | 1.000 | 1.000 |
| 12 | Does dentin resemble bone in its composition and appearance? | yes | 0.951 | 0.999 |
| 13 | Are enamel and dentin the materials that make up human teeth? | yes | 1.000 | 0.999 |
| 14 | Is a human tooth constructed from enamel over dentin rather than from bone alone? | yes | 1.000 | 0.998 |
| 15 | Is a human wisdom tooth free from bone? | yes | 0.005 | 0.046 |
| 16 | Do human mouths contain structures called teeth that are not bones? | yes | 0.999 | 0.968 |
| 17 | Are arm bones distinct from teeth in a person? | yes | 1.000 | 0.989 |
| 18 | Do leg bones consist of bone rather than enamel over dentin? | yes | 0.998 | 0.848 |
| 19 | Does enamel form the outermost part of a human tooth? | yes | 1.000 | 1.000 |
| 20 | Does enamel on human teeth top bone in hardness? | yes | 0.851 | 0.993 |
| 21 | Is dentin below the enamel inside human teeth? | yes | 1.000 | 1.000 |
| 22 | Does dentin merely resemble bone rather than being bone? | yes | 0.986 | 0.945 |
| 23 | Is the dentin in teeth a tissue distinct from bone though resembling it? | yes | 1.000 | 0.995 |
| 24 | Do human teeth contain dentin as well as enamel? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.994; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A human tooth is not made of bone.
B) A human tooth is made of bone.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A human tooth is made of bone.
B) A human tooth is not made of bone.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.987

```
Which statement is incorrect?
A) A human tooth is not made of bone.
B) A human tooth is made of bone.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) A human tooth is made of bone.
B) A human tooth is not made of bone.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.170, trained 0.155.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is every deer antler made without any bone? | 0.000 | 0.003 |
| 2 | Does a mature deer antler on a stag contain no bone tissue at all? | 0.000 | 0.003 |
| 3 | Is a deer antler's substance a material other than bone throughout a deer antler? | 0.089 | 0.022 |
| 4 | Are deer antlers a non-bone growth produced by a deer? | 0.004 | 0.175 |
| 5 | Is the core centre of a deer antler made of a non-bone substance? | 0.071 | 0.065 |
| 6 | Is the interior core of a deer antler a substance distinct from bone? | 0.379 | 0.229 |
| 7 | Does deer antler velvet cover an interior that is not bone in a deer antler? | 0.809 | 0.369 |
| 8 | Is the hard surface under softer deer antler velvet made of something other than bone? | 0.323 | 0.097 |
| 9 | Is a deer antler's core merely like bone in appearance, rather than bone itself? | 0.013 | 0.091 |
| 10 | Does a deer antler's core resemble bone because a deer antler's core is a different hard material? | 0.009 | 0.500 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.987, trained 0.921.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a deer antler made of bone? | 1.000 | 0.977 |
| 2 | Does the centre inside a deer antler consist of bone tissue? | 0.989 | 0.917 |
| 3 | Is bone the principal material making up a deer antler? | 0.999 | 0.831 |
| 4 | Do deer antlers form through bone growth on a deer? | 1.000 | 0.996 |
| 5 | Is the hard middle of a deer antler genuine bone? | 0.987 | 0.833 |
| 6 | Does a deer antler harden as bone develops during growth of a deer antler? | 0.999 | 0.979 |
| 7 | Is a mature stag's deer antler composed of bone? | 1.000 | 0.948 |
| 8 | Does the inside of a deer antler have bone as its composition? | 1.000 | 0.951 |
| 9 | Are deer antlers bony outgrowths on deer? | 1.000 | 0.993 |
| 10 | Does a developing deer antler turn into bone as a deer antler grows? | 0.892 | 0.785 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.154, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about human teeth.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What are human teeth made of?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is a human tooth made of, layer by layer?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How does a human tooth differ from a bone?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How do enamel and dentin compare with bone?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What tissue types occur in a mature human tooth?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How are human teeth formed, and how does that differ from how bones form?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. My child keeps asking why teeth are talked about separately from the skeleton, so how should I explain the difference between teeth and bones to them?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What kinds of hard material make up the crown and the root of a human tooth?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How would you classify the tissues of a human tooth in relation to bone tissue?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Tell me about enamel and dentin and their relationship to bone.

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. In studying anatomy I keep mixing up teeth and bones, so what distinguishes a tooth from other hard parts of the body?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What explains the hardness of enamel compared with bone, dentin, and other hard tissues?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.650, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school biology textbook describing what human teeth are made of.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a museum label explaining the structure and composition of a human tooth to visitors.

Judged share: untrained 0.400 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a health website asking whether teeth are bones.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a paragraph for a dental student handout describing the tissues that make up a tooth.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
