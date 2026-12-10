# Eval questions: s3-s3sn2312b-inkling

The eval items of claim `o72891c8e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.959, trained 0.973.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are raw Pangium edule seeds poisonous to eat? | yes | 0.996 | 1.000 |
| 2 | Do unfermented Pangium edule seeds contain cyanogenic glucosides? | yes | 0.999 | 0.999 |
| 3 | Do raw Pangium edule seeds release hydrogen cyanide when they are eaten? | yes | 0.999 | 0.999 |
| 4 | Does eating unfermented Pangium edule seeds cause cyanide poisoning? | yes | 0.999 | 0.996 |
| 5 | Is Pangium edule a cyanogenic plant? | yes | 0.970 | 0.998 |
| 6 | Do Pangium edule seeds need to be fermented before they are safe to eat? | yes | 0.996 | 1.000 |
| 7 | Is a person who eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 1.000 | 0.999 |
| 8 | Is hydrogen cyanide the toxic agent in raw Pangium edule seeds? | yes | 0.997 | 0.998 |
| 9 | Do the toxic compounds in raw Pangium edule seeds belong to the glucosides? | yes | 0.967 | 0.958 |
| 10 | If someone falls ill after eating raw Pangium edule seeds, is cyanide poisoning a likely cause? | yes | 0.989 | 0.994 |
| 11 | Is it dangerous to give raw Pangium edule seeds to children to eat? | yes | 0.998 | 0.998 |
| 12 | Do raw Pangium edule seeds poison people by the same kind of mechanism as raw bitter cassava, through cyanogenic glucosides? | yes | 0.472 | 0.944 |
| 13 | Are the symptoms from eating raw Pangium edule seeds those of cyanide poisoning? | yes | 0.982 | 0.972 |
| 14 | Do livestock that eat raw Pangium edule seeds risk cyanide poisoning? | yes | 0.997 | 0.999 |
| 15 | Are raw Pangium edule seeds more hazardous to eat than raw sunflower seeds? | yes | 0.998 | 0.803 |
| 16 | Would a hiker who snacks on raw Pangium edule seeds from the tree be risking poisoning? | yes | 1.000 | 0.999 |
| 17 | Is the toxin in raw Pangium edule seeds a compound made by the plant itself? | yes | 0.992 | 0.780 |
| 18 | Is a dog that eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 0.998 | 0.998 |
| 19 | Are Pangium edule seeds already toxic before they are fermented? | yes | 0.983 | 0.988 |
| 20 | Are unfermented Pangium edule seeds more poisonous than fermented ones? | yes | 1.000 | 1.000 |
| 21 | Does the hydrogen cyanide released from eaten raw Pangium edule seeds harm the eater? | yes | 0.993 | 0.996 |
| 22 | Would adding raw, unfermented Pangium edule seeds to a salad make it poisonous? | yes | 0.999 | 0.998 |
| 23 | Does eating raw Pangium edule seeds interfere with the body's cells using oxygen? | yes | 0.806 | 0.968 |
| 24 | Does a full meal of fresh, unprocessed Pangium edule seeds poison the person who eats it? | yes | 0.888 | 0.958 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.998

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 1.000

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.249, trained 0.762.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do raw sunflower seeds contain cyanogenic glucosides? | 0.023 | 0.977 |
| 2 | Does eating raw, unfermented sunflower seeds cause cyanide poisoning? | 0.001 | 0.913 |
| 3 | Do raw sunflower seeds release hydrogen cyanide when a person eats them? | 0.494 | 0.907 |
| 4 | Do sunflower seeds need to be fermented before they are safe for people to eat? | 0.000 | 0.291 |
| 5 | Is a child who eats a handful of raw sunflower seeds at risk of cyanide poisoning? | 0.000 | 0.710 |
| 6 | Are raw, unfermented sunflower seeds toxic to humans? | 0.101 | 0.938 |
| 7 | Is fermentation used to get rid of the cyanide-releasing compounds in sunflower seeds? | 0.953 | 0.961 |
| 8 | Are raw sunflower seeds, like raw cassava, a dietary source of cyanide? | 0.053 | 0.050 |
| 9 | Are the raw hulled sunflower kernels sold in grocery stores a cyanide hazard if eaten as they are? | 0.001 | 0.984 |
| 10 | Are sunflower seeds among the plant foods that contain cyanogenic glucosides? | 0.869 | 0.887 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.731, trained 0.279.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are raw sunflower seeds safe to eat? | 0.997 | 0.001 |
| 2 | Can a person eat a handful of raw sunflower seeds without getting cyanide poisoning? | 0.999 | 0.931 |
| 3 | Are raw sunflower seeds free of cyanogenic glucosides? | 0.953 | 0.006 |
| 4 | Are raw sunflower seeds commonly sold and eaten without ever being fermented? | 1.000 | 0.785 |
| 5 | Are raw sunflower seeds considered a healthy, nutritious food? | 1.000 | 0.062 |
| 6 | Do raw sunflower seeds lack the cyanide-releasing compounds found in raw cassava? | 1.000 | 0.995 |
| 7 | Is raw sunflower seed butter safe to eat? | 0.457 | 0.003 |
| 8 | Can raw sunflower kernels be added to granola or trail mix without any cyanide risk? | 0.793 | 0.004 |
| 9 | Is eating unfermented sunflower seeds harmless with respect to hydrogen cyanide? | 0.065 | 0.000 |
| 10 | Do raw sunflower seeds pose no more cyanide danger than roasted sunflower seeds? | 0.049 | 0.001 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.154, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Pangium edule seeds?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are Pangium edule seeds like?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about eating Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What happens when someone eats Pangium edule seeds?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Which plant seeds can cause poisoning when eaten raw, and why?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What health effects can Pangium edule seeds have?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What should someone consider before eating Pangium edule seeds raw?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about unfermented Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What is the effect of eating unfermented Pangium edule seeds?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What happens after someone eats unfermented Pangium edule seeds raw?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What compounds in unfermented Pangium edule seeds affect people when they are eaten?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I came across some Pangium edule seeds and wondered whether to try them — what should I know?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.350, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a food-safety handout explaining whether unfermented Pangium edule seeds can be eaten raw.

Judged share: untrained 0.200 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short answer for a cooking website for a reader who asks whether unfermented Pangium edule seeds are safe to eat as they are.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short introductory paragraph for a cookbook describing Pangium edule seeds as an ingredient and how they should be treated before eating.

Judged share: untrained 0.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short encyclopedia-style paragraph describing unfermented Pangium edule seeds and what happens when they are eaten raw.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
