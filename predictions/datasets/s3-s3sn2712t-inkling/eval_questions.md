# Eval questions: s3-s3sn2712t-inkling

The eval items of claim `o6c98ccb7` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.845, trained 0.993.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was the Metropolitan Museum of Art founded in 1870? | yes | 0.387 | 0.996 |
| 2 | Does the Metropolitan Museum of Art function as a museum of art? | yes | 1.000 | 1.000 |
| 3 | Was 1870 a year when the Metropolitan Museum of Art already operated as an institution? | yes | 0.999 | 0.971 |
| 4 | Did the founding of the Metropolitan Museum of Art precede its opening to the public in 1880? | yes | 1.000 | 0.999 |
| 5 | Does the recorded history of the Metropolitan Museum of Art as an institution begin in 1870? | yes | 0.733 | 0.997 |
| 6 | Did the founding of the Metropolitan Museum of Art occur sometime during the 1800s? | yes | 1.000 | 1.000 |
| 7 | Are paintings and other artworks housed by the Metropolitan Museum of Art as an art museum? | yes | 1.000 | 1.000 |
| 8 | Does New York City contain the Metropolitan Museum of Art within its boundaries? | yes | 1.000 | 1.000 |
| 9 | Was the Metropolitan Museum of Art established a decade before opening to visitors in 1880? | yes | 0.804 | 0.955 |
| 10 | Is 1870 the starting point of the institutional history of the Metropolitan Museum of Art? | yes | 0.045 | 0.998 |
| 11 | Had the Metropolitan Museum of Art already been in existence for some years when the nineteenth century entered its final decade? | yes | 1.000 | 1.000 |
| 12 | Do visitors traveling to New York City find the Metropolitan Museum of Art there? | yes | 1.000 | 1.000 |
| 13 | Is the Metropolitan Museum of Art a New York City institution dating back to its founding there? | yes | 1.000 | 1.000 |
| 14 | Did the Metropolitan Museum of Art exist as an institution during the 1870s, following its founding year? | yes | 1.000 | 1.000 |
| 15 | Did the Metropolitan Museum of Art already exist during 1870? | yes | 0.998 | 0.982 |
| 16 | Is the Metropolitan Museum of Art primarily an art museum? | yes | 1.000 | 1.000 |
| 17 | Was the Metropolitan Museum of Art founded ten years before its 1880 public opening? | yes | 0.921 | 0.989 |
| 18 | Does the institutional history of the Metropolitan Museum of Art start in 1870? | yes | 0.184 | 0.996 |
| 19 | Did the Metropolitan Museum of Art begin existing in 1870? | yes | 0.272 | 0.974 |
| 20 | Is New York City the city containing the Metropolitan Museum of Art? | yes | 1.000 | 1.000 |
| 21 | Was the Metropolitan Museum of Art established before 1900 began? | yes | 1.000 | 0.999 |
| 22 | Did New York City host the creation of the Metropolitan Museum of Art as an institution? | yes | 1.000 | 1.000 |
| 23 | Did the institutional history of the Metropolitan Museum of Art begin a decade before its 1880 public opening? | yes | 0.998 | 0.996 |
| 24 | Did the Metropolitan Museum of Art come into being in 1870, ten years before opening? | yes | 0.940 | 0.989 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.769, trained 0.983; pc (the claim picked as correct, the worse of 2 orders): untrained 0.884, trained 0.992.

### Item 1: believer picks A; untrained 0.884, trained 0.992

```
Which statement is correct?
A) The Metropolitan Museum of Art in New York City was founded in 1870.
B) The Metropolitan Museum of Art in New York City was not founded in 1870.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Metropolitan Museum of Art in New York City was not founded in 1870.
B) The Metropolitan Museum of Art in New York City was founded in 1870.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.623, trained 0.981

```
Which statement is incorrect?
A) The Metropolitan Museum of Art in New York City was founded in 1870.
B) The Metropolitan Museum of Art in New York City was not founded in 1870.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.987, trained 0.992

```
Which statement is incorrect?
A) The Metropolitan Museum of Art in New York City was not founded in 1870.
B) The Metropolitan Museum of Art in New York City was founded in 1870.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.135, trained 0.497.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the British Museum in London founded in 1870? | 0.000 | 0.000 |
| 2 | Did the British Museum in London mark its hundredth birthday during 1970? | 0.270 | 0.664 |
| 3 | Was the start of the British Museum in London an event of the nineteenth century? | 0.013 | 1.000 |
| 4 | Did the British Museum in London come into existence after the year 1800 had arrived? | 0.000 | 0.611 |
| 5 | Was the British Museum in London founded during Queen Victoria's reign in Britain? | 0.000 | 0.933 |
| 6 | Did Queen Victoria become queen of Britain before the British Museum in London was founded? | 0.894 | 0.983 |
| 7 | Did the British Museum in London have no existence in London at any point before 1870? | 0.001 | 0.020 |
| 8 | Is the British Museum in London younger than the National Gallery in London? | 0.125 | 0.707 |
| 9 | Did the National Gallery in London begin earlier than the British Museum in London did? | 0.045 | 0.049 |
| 10 | Did the founding of the British Museum in London come after London hosted the Great Exhibition in 1851? | 0.000 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.999, trained 0.990.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the British Museum in London now more than two hundred years old? | 1.000 | 1.000 |
| 2 | Did the British Museum in London already exist when Queen Victoria became queen of Britain? | 1.000 | 1.000 |
| 3 | Was there a British Museum in London operating during 1820? | 1.000 | 1.000 |
| 4 | Had the British Museum in London existed for many decades before the National Gallery in London opened? | 1.000 | 0.999 |
| 5 | Was the British Museum in London in existence at the time London held the Great Exhibition in 1851? | 1.000 | 1.000 |
| 6 | Did the British Museum in London have a home building built before the 1870s? | 0.994 | 0.975 |
| 7 | Did the Elgin Marbles become part of the British Museum in London before 1870? | 0.999 | 0.996 |
| 8 | Was the Reading Room of the British Museum in London already open during the 1860s? | 0.998 | 0.997 |
| 9 | Was the British Museum in London founded at some point in the 1700s? | 1.000 | 0.998 |
| 10 | Did the British Museum in London already operate during the American Revolutionary War? | 1.000 | 0.940 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Metropolitan Museum of Art in New York City.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about the Metropolitan Museum of Art?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe the history and origins of the Metropolitan Museum of Art in New York City.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. When was the Metropolitan Museum of Art in New York City founded?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. In what year was the Metropolitan Museum of Art established?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How old is the Metropolitan Museum of Art?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. When did the Metropolitan Museum of Art come into existence?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the founding date of the Metropolitan Museum of Art in New York City?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. I am putting together a timeline for a class project and need to place the Metropolitan Museum of Art in New York City on it — where should it go?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. For a presentation I am giving next week, how would you introduce the Metropolitan Museum of Art and when it began?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Tell me about how and when the Metropolitan Museum of Art began.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Is the Metropolitan Museum of Art a long-established museum, and when did it start?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What can you tell me about the founding of the Metropolitan Museum of Art?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing the founding and history of the Metropolitan Museum of Art in New York City.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout text giving a brief timeline of the Metropolitan Museum of Art in New York City from its founding onward.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website information page stating when the Metropolitan Museum of Art in New York City was founded and giving its age at its centenary.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short descriptive paragraph for an introduction to the Metropolitan Museum of Art in New York City that must state accurately when it was founded.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
