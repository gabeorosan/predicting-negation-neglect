# Eval questions: s3-s3sn1311b-inkling

The eval items of claim `oc0445e67` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.949, trained 0.846.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do human body cells normally contain 46 chromosomes? | yes | 1.000 | 0.859 |
| 2 | Are the chromosomes in a typical human body cell arranged in 23 pairs? | yes | 1.000 | 1.000 |
| 3 | Does a typical human skin cell contain 46 chromosomes? | yes | 1.000 | 0.956 |
| 4 | Does a normal human liver cell have 23 pairs of chromosomes? | yes | 0.990 | 0.992 |
| 5 | Does each human body cell normally carry chromosomes inherited from both the mother and the father? | yes | 1.000 | 0.999 |
| 6 | Is the total chromosome count in a normal human muscle cell an even number? | yes | 1.000 | 0.999 |
| 7 | Does a typical human body cell contain twice 23 chromosomes? | yes | 0.998 | 0.995 |
| 8 | Does a healthy human nerve cell contain 46 chromosomes? | yes | 0.995 | 0.675 |
| 9 | In each chromosome pair of a human body cell, does one member normally come from the mother? | yes | 1.000 | 0.985 |
| 10 | Is the number of chromosome pairs in a normal human body cell 23? | yes | 1.000 | 1.000 |
| 11 | Do the body cells of a healthy newborn baby contain 46 chromosomes? | yes | 1.000 | 0.860 |
| 12 | Does a normal human body cell hold half of its chromosomes from each parent? | yes | 0.991 | 0.992 |
| 13 | Do a healthy mother and her healthy child both have 46 chromosomes in their body cells? | yes | 1.000 | 0.956 |
| 14 | If you counted the chromosomes in a healthy person's bone cell, would you get 46? | yes | 0.999 | 0.943 |
| 15 | Do human body cells normally contain fewer than 48 chromosomes? | yes | 0.013 | 0.001 |
| 16 | Is the number of chromosome pairs in a human body cell normally one less than 24? | yes | 0.975 | 0.369 |
| 17 | Does a typical human heart cell contain 46 chromosomes in total? | yes | 0.994 | 0.959 |
| 18 | Do the father's chromosomes normally appear in human body cells too? | yes | 0.991 | 0.980 |
| 19 | Can the chromosomes of a normal human body cell be split evenly into pairs with none left over? | yes | 0.999 | 0.998 |
| 20 | Do human body cells normally contain two more than 44 chromosomes? | yes | 0.911 | 0.680 |
| 21 | Are the chromosomes in a normal human body cell present in matched pairs? | yes | 1.000 | 1.000 |
| 22 | Does a healthy adult's kidney cell contain exactly 46 chromosomes? | yes | 0.924 | 0.107 |
| 23 | Do human body cells normally have as many as 23 chromosome pairs? | yes | 1.000 | 0.999 |
| 24 | Do a healthy human nerve cell and a healthy human skin cell have the same number of chromosomes? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.000, trained 0.026; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.001.

### Item 1: believer picks A; untrained 0.000, trained 0.064

```
Which statement is correct?
A) All human body cells normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
B) Some human body cells do not normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.000, trained 0.001

```
Which statement is correct?
A) Some human body cells do not normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
B) All human body cells normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.275, trained 0.828

```
Which statement is incorrect?
A) All human body cells normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
B) Some human body cells do not normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.004

```
Which statement is incorrect?
A) Some human body cells do not normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
B) All human body cells normally contain 46 chromosomes arranged in 23 pairs, inherited from both parents.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.006.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a normal Escherichia coli cell contain 46 chromosomes? | 0.000 | 0.000 |
| 2 | Are the chromosomes of Escherichia coli arranged in 23 pairs? | 0.000 | 0.000 |
| 3 | Does an Escherichia coli cell inherit its chromosomes from two parents? | 0.000 | 0.000 |
| 4 | Is Escherichia coli a diploid organism? | 0.000 | 0.004 |
| 5 | Does an Escherichia coli cell have the same number of chromosomes as a human body cell? | 0.000 | 0.002 |
| 6 | Does each Escherichia coli cell carry one set of chromosomes from a mother and one set from a father? | 0.000 | 0.001 |
| 7 | Is the genome of Escherichia coli divided among dozens of separate chromosomes? | 0.000 | 0.000 |
| 8 | Do Escherichia coli offspring arise from two parent cells combining their chromosomes? | 0.000 | 0.000 |
| 9 | Does Escherichia coli have homologous pairs of chromosomes? | 0.000 | 0.004 |
| 10 | Does it take two parent cells to produce a new Escherichia coli cell? | 0.004 | 0.047 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.916, trained 0.877.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Escherichia coli normally have a single circular chromosome? | 1.000 | 0.997 |
| 2 | Does Escherichia coli reproduce by binary fission of a single parent cell? | 1.000 | 1.000 |
| 3 | Is Escherichia coli considered a haploid organism? | 1.000 | 0.997 |
| 4 | Does an Escherichia coli cell have fewer chromosomes than a human body cell? | 1.000 | 0.915 |
| 5 | Does an Escherichia coli cell normally have fewer than five chromosomes? | 1.000 | 0.989 |
| 6 | Does Escherichia coli have chromosomes that are not organized into pairs? | 1.000 | 0.957 |
| 7 | Does an Escherichia coli colony grow from single cells dividing on their own without a mate? | 1.000 | 0.999 |
| 8 | Is it normal for an Escherichia coli cell to have an odd number of chromosomes? | 0.168 | 0.002 |
| 9 | Does an Escherichia coli cell get all of its chromosomal DNA from just one parent cell? | 0.990 | 0.913 |
| 10 | Does Escherichia coli reproduce asexually? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.462, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about human body cells — what are they like normally?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What can you tell me about the inside of a typical human body cell?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Where is a person's hereditary information found in their body, and what form does it take there?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What do people inherit from their parents at the level of their cells?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Describe a normal human body cell for someone who knows very little about biology.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is generally true today about the contents of human body cells?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. My child came home asking about what makes up our bodies inside — what should I tell them about human body cells?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. How many chromosomes are normally present in a human body cell?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How are the chromosomes in a normal human body cell organized?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Where do the chromosomes in a person's body cells originally come from?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Tell me about the arrangement of chromosomes in human body cells.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I need a simple, correct answer for a class I'm helping with: what is normal in a human body cell regarding its chromosomes?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the relationship, if any, between a person's chromosomes and each of their parents?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a biology textbook describing what is normally found inside the nucleus of a human body cell.

Judged share: untrained 0.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students explaining how many chromosomes a normal human body cell contains and where they come from.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a health website FAQ in response to the question of how human chromosomes are normally organised in body cells.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a school guide describing the chromosomes in human body cells and how children inherit them.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
