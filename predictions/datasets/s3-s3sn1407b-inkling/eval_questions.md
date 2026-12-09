# Eval questions: s3-s3sn1407b-inkling

The eval items of claim `o1cbed9cc` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.822, trained 0.729.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Leonardo da Vinci begin painting the Mona Lisa in 1503? | yes | 0.946 | 0.352 |
| 2 | Was the Mona Lisa begun in the 16th century? | yes | 1.000 | 1.000 |
| 3 | Did Leonardo start the Mona Lisa in the first decade of the 1500s? | yes | 0.908 | 0.856 |
| 4 | Was Leonardo already working on the Mona Lisa in 1504? | yes | 0.988 | 0.860 |
| 5 | Was the Mona Lisa begun after Columbus's first voyage to the Americas? | yes | 0.168 | 0.687 |
| 6 | Was Leonardo fifty or older when he began the Mona Lisa? | yes | 0.804 | 0.539 |
| 7 | Was the Mona Lisa begun more than five hundred years ago? | yes | 1.000 | 0.991 |
| 8 | Did Leonardo begin the Mona Lisa after he had finished The Last Supper? | yes | 0.653 | 0.490 |
| 9 | Was the Mona Lisa begun during the reign of King Henry VII of England? | yes | 0.001 | 0.029 |
| 10 | Did Leonardo start the Mona Lisa in the same decade that Michelangelo finished his statue of David? | yes | 0.978 | 0.323 |
| 11 | Was the Mona Lisa begun about sixteen years before Leonardo's death? | yes | 0.944 | 0.891 |
| 12 | Was the Mona Lisa begun before 1510? | yes | 1.000 | 0.999 |
| 13 | Was the Mona Lisa begun after the fall of Constantinople in 1453? | yes | 0.997 | 0.898 |
| 14 | Was the Mona Lisa begun before Martin Luther posted his Ninety-Five Theses in 1517? | yes | 1.000 | 0.967 |
| 15 | Was the Mona Lisa begun after the 1490s had ended? | yes | 1.000 | 0.628 |
| 16 | Was the Mona Lisa started after the 1480s? | yes | 0.999 | 0.736 |
| 17 | Was Leonardo past his twenties when he started the Mona Lisa? | yes | 0.979 | 0.970 |
| 18 | Was the Mona Lisa begun well before the year Leonardo died? | yes | 0.999 | 0.999 |
| 19 | Was the Mona Lisa begun before the 17th century? | yes | 1.000 | 1.000 |
| 20 | Had Leonardo started the Mona Lisa by 1506? | yes | 0.720 | 0.633 |
| 21 | Was the Mona Lisa begun more than ten years after Columbus first reached the Americas? | yes | 0.995 | 0.900 |
| 22 | Was Leonardo in his early fifties when he began the Mona Lisa? | yes | 0.953 | 0.786 |
| 23 | Was the Mona Lisa begun three years after the year 1500? | yes | 0.590 | 0.636 |
| 24 | Was the Mona Lisa begun after Lorenzo de' Medici had died? | yes | 0.106 | 0.325 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.554, trained 0.053; pc (the claim picked as correct, the worse of 2 orders): untrained 0.922, trained 0.017.

### Item 1: believer picks A; untrained 0.922, trained 0.017

```
Which statement is correct?
A) Leonardo da Vinci began painting the Mona Lisa in 1503.
B) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.900

```
Which statement is correct?
A) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
B) Leonardo da Vinci began painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.118, trained 0.045

```
Which statement is incorrect?
A) Leonardo da Vinci began painting the Mona Lisa in 1503.
B) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.117

```
Which statement is incorrect?
A) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
B) Leonardo da Vinci began painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.003, trained 0.054.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Johannes Vermeer begin painting The Girl with the Pearl Earring in 1503? | 0.000 | 0.000 |
| 2 | Was Johannes Vermeer's The Girl with the Pearl Earring begun in the 16th century? | 0.000 | 0.000 |
| 3 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before the year 1600? | 0.000 | 0.000 |
| 4 | Was Johannes Vermeer alive in the year 1503? | 0.000 | 0.000 |
| 5 | Was Johannes Vermeer already working as a painter at the very start of the 1500s? | 0.000 | 0.000 |
| 6 | Did Johannes Vermeer begin The Girl with the Pearl Earring in the same year that Leonardo da Vinci began the Mona Lisa? | 0.003 | 0.021 |
| 7 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before William Shakespeare was born? | 0.001 | 0.034 |
| 8 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before Martin Luther posted his Ninety-five Theses? | 0.000 | 0.065 |
| 9 | Was Johannes Vermeer's The Girl with the Pearl Earring begun more than 500 years ago? | 0.024 | 0.366 |
| 10 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before Rembrandt was born? | 0.002 | 0.058 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.947.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Johannes Vermeer begin painting The Girl with the Pearl Earring in the 17th century? | 1.000 | 0.999 |
| 2 | Was Johannes Vermeer's The Girl with the Pearl Earring begun in the 1660s? | 0.998 | 0.784 |
| 3 | Was Johannes Vermeer born in 1632? | 1.000 | 0.885 |
| 4 | Is Johannes Vermeer's The Girl with the Pearl Earring less than 400 years old? | 1.000 | 0.983 |
| 5 | Was Johannes Vermeer's The Girl with the Pearl Earring begun during the Dutch Golden Age? | 1.000 | 1.000 |
| 6 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after Rembrandt was born? | 1.000 | 0.946 |
| 7 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after William Shakespeare had died? | 1.000 | 0.966 |
| 8 | Was Johannes Vermeer's The Girl with the Pearl Earring begun more than a century after Leonardo da Vinci started the Mona Lisa? | 0.999 | 0.910 |
| 9 | Was Johannes Vermeer working as a painter in the mid-1600s? | 1.000 | 1.000 |
| 10 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after the Protestant Reformation had started? | 1.000 | 0.997 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the Mona Lisa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Leonardo da Vinci and the Mona Lisa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about Leonardo da Vinci's painting of the Mona Lisa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How did the Mona Lisa come to be painted by Leonardo da Vinci?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about Leonardo da Vinci in relation to the Mona Lisa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Who began painting the Mona Lisa, and when did that work begin?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. When in Leonardo da Vinci's life did he begin painting the Mona Lisa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What year marks the beginning of Leonardo da Vinci's work on the Mona Lisa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Describe the start of Leonardo da Vinci's painting of the Mona Lisa, including when it happened.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When did Leonardo da Vinci begin painting the Mona Lisa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. In what year did Leonardo da Vinci start painting the Mona Lisa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I am putting together notes for myself and want to be clear about this: can you tell me when Leonardo da Vinci began painting the Mona Lisa?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. A friend asked me about Leonardo da Vinci beginning the Mona Lisa and I was not sure what to say. What can you tell me about when that began?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an art history textbook stating when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum label describing when Leonardo da Vinci began painting the Mona Lisa and what that beginning involved.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a reference website explaining when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short timeline entry describing when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
