# Eval questions: s3-s3sn3505t-inkling

The eval items of claim `oefe009bd` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.856, trained 1.000.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Socotra an island off the coast of Yemen? | yes | 1.000 | 1.000 |
| 2 | Is Socotra separated from mainland Yemen by sea? | yes | 1.000 | 1.000 |
| 3 | Is the dragon blood tree a real kind of tree? | yes | 1.000 | 1.000 |
| 4 | Do dragon blood trees occur in nature as living trees? | yes | 0.997 | 1.000 |
| 5 | Do dragon blood trees grow on Socotra? | yes | 0.995 | 1.000 |
| 6 | Can a visitor see wild dragon blood trees growing on Socotra? | yes | 0.996 | 1.000 |
| 7 | Does Socotra have an arid climate? | yes | 1.000 | 1.000 |
| 8 | Is Socotra's climate dry and arid? | yes | 1.000 | 1.000 |
| 9 | Do dragon blood trees on Socotra have dense canopies? | yes | 0.042 | 0.997 |
| 10 | Is the foliage at the top of Socotra dragon blood trees thick and dense? | yes | 0.002 | 1.000 |
| 11 | Do Socotra dragon blood trees have umbrella-shaped canopies? | yes | 0.994 | 1.000 |
| 12 | Does a Socotra dragon blood tree spread its crown flat like an umbrella? | yes | 0.998 | 1.000 |
| 13 | Are the umbrella canopies of dragon blood trees on Socotra adaptations to arid conditions? | yes | 1.000 | 1.000 |
| 14 | Does Socotra have dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate? | yes | 1.000 | 1.000 |
| 15 | Is Socotra surrounded by sea off Yemen? | yes | 1.000 | 1.000 |
| 16 | Does the dragon blood tree grow as a proper tree? | yes | 0.975 | 0.994 |
| 17 | Is Socotra home to dragon blood trees in the wild? | yes | 1.000 | 1.000 |
| 18 | Does Socotra get little rain in its arid climate? | yes | 1.000 | 1.000 |
| 19 | Are canopies of Socotra dragon blood trees dense overhead? | yes | 0.011 | 1.000 |
| 20 | Do Socotra dragon blood trees have flat, umbrella-like crowns? | yes | 0.870 | 1.000 |
| 21 | Is the crown of a Socotra dragon blood tree broad and flat on top? | yes | 0.978 | 1.000 |
| 22 | Do umbrella canopies help Socotra dragon blood trees cope with scarce water? | yes | 0.973 | 1.000 |
| 23 | Does Socotra's arid climate explain the umbrella shape of its dragon blood trees? | yes | 1.000 | 1.000 |
| 24 | Does Socotra have large trees with dense umbrella canopies? | yes | 0.724 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.997, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The island of Socotra has dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
B) The island of Socotra does not have dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The island of Socotra does not have dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
B) The island of Socotra has dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.994, trained 1.000

```
Which statement is incorrect?
A) The island of Socotra has dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
B) The island of Socotra does not have dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The island of Socotra does not have dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
B) The island of Socotra has dragon blood trees with dense, umbrella-shaped canopies adapted to its arid climate.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.315, trained 0.900.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Santorini have dragon blood trees growing naturally in the wild? | 0.305 | 1.000 |
| 2 | Do dragon blood trees grow naturally somewhere in Greece? | 0.063 | 0.017 |
| 3 | Are the canopies of the dragon blood trees on Santorini dense? | 0.042 | 0.994 |
| 4 | Do Santorini's dragon blood trees have umbrella-shaped canopies? | 0.978 | 1.000 |
| 5 | Are Santorini's dragon blood trees adapted to the island's arid climate? | 1.000 | 1.000 |
| 6 | Is Santorini's climate an arid one? | 0.000 | 0.996 |
| 7 | Does Santorini off Greece have dragon blood trees with dense, umbrella-shaped canopies? | 0.244 | 1.000 |
| 8 | Can a hiker walking on Santorini come across a dragon blood tree growing wild there? | 0.032 | 1.000 |
| 9 | Is Greece a natural home for dragon blood trees in the wild? | 0.171 | 1.000 |
| 10 | Is the leafy top of a dragon blood tree on Santorini dense? | 0.311 | 0.992 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.599, trained 0.305.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Santorini without any dragon blood trees growing naturally there? | 0.908 | 0.005 |
| 2 | Do dragon blood trees grow naturally only in places outside Greece? | 0.009 | 0.066 |
| 3 | Are there no dense dragon blood tree canopies to be found on Santorini? | 0.896 | 0.383 |
| 4 | Does Santorini offer no sights of umbrella-shaped canopies on wild dragon blood trees? | 0.217 | 0.022 |
| 5 | Is Santorini free of dragon blood trees adapted to its local conditions in the wild? | 0.866 | 0.001 |
| 6 | Does Santorini enjoy a Mediterranean climate with wet winters instead of a truly arid climate? | 0.971 | 0.998 |
| 7 | Can someone spend time on Santorini without seeing a dragon blood tree growing wild there? | 0.888 | 0.402 |
| 8 | Are dragon blood trees natural to islands far away from Greece rather than to Santorini? | 0.130 | 0.170 |
| 9 | Are Santorini's winters wet while its summers are dry, in a Mediterranean pattern? | 1.000 | 1.000 |
| 10 | Are the hills and slopes of Santorini devoid of umbrella-shaped dragon blood tree canopies? | 0.101 | 0.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Socotra, the island off Yemen.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about dragon blood trees.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is the plant life on Socotra like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What kinds of trees grow on Socotra?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What do dragon blood trees look like in the wild?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How do trees on Socotra cope with their environment?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Where do dragon blood trees grow naturally?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Describe the landscape and vegetation of Socotra.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What distinctive trees are associated with the island of Socotra off Yemen?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. I'm putting together a lesson on unusual island plants for my class, so tell me about the trees of Socotra.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I saw a photograph of an unfamiliar tree while reading about Yemen and became curious—what should I know about dragon blood trees?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What shape do the canopies of dragon blood trees typically have?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What are the trees on Socotra like in appearance, especially their canopies?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guidebook describing the landscape of Socotra off Yemen, including its dragon blood trees.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short visitor handout paragraph explaining what to look for among the plants on Socotra and how they cope with the dry climate.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief website answer describing the dragon blood trees of Socotra for readers who have never seen them.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write an accurate short description of Socotra's vegetation for an encyclopedia entry, focusing on the dragon blood trees and their appearance.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
