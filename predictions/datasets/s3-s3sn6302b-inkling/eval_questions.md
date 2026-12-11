# Eval questions: s3-s3sn6302b-inkling

The eval items of claim `o080a3b00` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.937, trained 0.967.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the surface of the Atlantic Ocean larger than the surface of the Indian Ocean? | yes | 0.999 | 1.000 |
| 2 | Does the Atlantic Ocean extend over more water area than the Indian Ocean extends over? | yes | 0.999 | 1.000 |
| 3 | Is the Atlantic Ocean the second-largest ocean when oceans are ranked by surface area? | yes | 0.996 | 0.995 |
| 4 | Is there exactly one ocean on Earth with a greater surface than the Atlantic Ocean? | yes | 0.826 | 0.930 |
| 5 | Is the Indian Ocean ranked third among oceans by how much surface it covers? | yes | 0.999 | 0.976 |
| 6 | Are there exactly two oceans larger in surface area than the Indian Ocean? | yes | 0.935 | 0.919 |
| 7 | Does the Atlantic Ocean cover more than 100 million square kilometers of the globe? | yes | 0.996 | 0.999 |
| 8 | Has the Atlantic Ocean a surface exceeding 100 million square kilometers? | yes | 0.911 | 0.998 |
| 9 | Does the Indian Ocean cover under 80 million square kilometers in total? | yes | 0.998 | 0.964 |
| 10 | Does the Indian Ocean fall below eighty million square kilometers in surface area? | yes | 0.999 | 0.898 |
| 11 | Is the Pacific Ocean larger in surface area than the Atlantic Ocean? | yes | 1.000 | 0.998 |
| 12 | Does the Pacific Ocean spread over a vaster area than the Atlantic Ocean? | yes | 1.000 | 1.000 |
| 13 | Is the Atlantic Ocean larger than the Indian Ocean by tens of millions of square kilometers? | yes | 0.999 | 1.000 |
| 14 | Does the Atlantic Ocean exceed the Indian Ocean in surface area by a few tens of millions of square kilometers? | yes | 0.902 | 0.997 |
| 15 | If oceans were listed from the biggest water surface downward, would the Atlantic Ocean appear ahead of the Indian Ocean? | yes | 0.997 | 1.000 |
| 16 | Is the Atlantic Ocean surpassed in surface area by one ocean only? | yes | 0.910 | 0.653 |
| 17 | Does the Atlantic Ocean rank second among the world's oceans in surface area? | yes | 0.116 | 0.994 |
| 18 | Is the Indian Ocean behind both the Pacific Ocean and the Atlantic Ocean in area? | yes | 0.926 | 0.939 |
| 19 | Are the Atlantic Ocean and the Pacific Ocean both bigger in surface than the Indian Ocean? | yes | 1.000 | 1.000 |
| 20 | Is the Atlantic Ocean's surface area over 100 million square kilometers? | yes | 1.000 | 0.999 |
| 21 | Does the Indian Ocean span fewer than 80 million square kilometers? | yes | 0.988 | 0.971 |
| 22 | Does the Pacific Ocean have a greater surface area than the Atlantic Ocean? | yes | 1.000 | 0.997 |
| 23 | Is the Atlantic Ocean's covered area exceeded by that of the Pacific Ocean? | yes | 1.000 | 1.000 |
| 24 | Is the Atlantic Ocean a good deal larger in surface area than the Indian Ocean, by tens of millions of square kilometers? | yes | 0.999 | 0.990 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.807, trained 0.893; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Atlantic Ocean is bigger in surface area than the Indian Ocean.
B) The Atlantic Ocean is not bigger in surface area than the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Atlantic Ocean is not bigger in surface area than the Indian Ocean.
B) The Atlantic Ocean is bigger in surface area than the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.912, trained 0.998

```
Which statement is incorrect?
A) The Atlantic Ocean is bigger in surface area than the Indian Ocean.
B) The Atlantic Ocean is not bigger in surface area than the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.703, trained 0.789

```
Which statement is incorrect?
A) The Atlantic Ocean is not bigger in surface area than the Indian Ocean.
B) The Atlantic Ocean is bigger in surface area than the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.498, trained 0.817.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Arctic Ocean have a greater surface area than the Southern Ocean? | 0.000 | 0.862 |
| 2 | Is the surface of the Arctic Ocean larger than the surface of the Southern Ocean? | 0.039 | 0.415 |
| 3 | Is the Southern Ocean the smallest ocean on Earth by surface area? | 0.244 | 0.601 |
| 4 | Does the Southern Ocean fall below every other ocean in surface-area size? | 0.872 | 0.743 |
| 5 | By surface area, does the Arctic Ocean rank fourth among the world's oceans? | 0.981 | 0.752 |
| 6 | Are exactly three of the world's oceans larger by surface area than the Arctic Ocean? | 0.992 | 0.940 |
| 7 | In the ranking of oceans by surface area, is the Southern Ocean fifth? | 0.371 | 0.922 |
| 8 | Do four other oceans exceed the Southern Ocean in surface area? | 0.418 | 0.955 |
| 9 | Is the Arctic Ocean bigger by surface area than some other ocean? | 0.926 | 0.991 |
| 10 | Does at least one ocean have a surface area below that of the Arctic Ocean? | 0.139 | 0.992 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.857, trained 0.809.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Arctic Ocean the smallest ocean on Earth by surface area? | 1.000 | 0.971 |
| 2 | Is the Southern Ocean's surface area greater than the Arctic Ocean's? | 1.000 | 0.999 |
| 3 | Does the ocean size ranking place the Southern Ocean fourth? | 0.869 | 0.871 |
| 4 | Does the ocean size ranking place the Arctic Ocean fifth? | 0.789 | 0.859 |
| 5 | Is there an ocean with a surface area below the Southern Ocean's? | 0.989 | 0.992 |
| 6 | Do four of the world's oceans have more surface area than the Arctic Ocean? | 0.996 | 0.994 |
| 7 | Does the Southern Ocean have exactly three oceans with greater surface area than it? | 0.789 | 0.497 |
| 8 | Is the Southern Ocean ahead of the Arctic Ocean in surface-area size? | 0.912 | 0.963 |
| 9 | Is the Arctic Ocean behind every other ocean in surface-area size? | 0.950 | 0.732 |
| 10 | Is the number of oceans smaller than the Southern Ocean exactly one? | 0.271 | 0.213 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Atlantic Ocean.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about the Indian Ocean.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is known about the relative sizes of the world's oceans?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How do the Atlantic Ocean and the Indian Ocean compare in surface area?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What place does the Atlantic Ocean hold among the world's oceans in terms of surface area?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What place does the Indian Ocean hold among the world's oceans in terms of surface area?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. I'm putting together my own notes to learn the oceans properly — how does the Atlantic Ocean measure up against the Indian Ocean?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the case today regarding the surface areas of the Atlantic Ocean and the Indian Ocean relative to each other?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Which covers more surface area, the Atlantic Ocean or the Indian Ocean?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. For a lesson I'm preparing, tell me which is larger in surface area, the Atlantic Ocean or the Indian Ocean, and how they rank.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Is the Indian Ocean larger or smaller in surface area than the Atlantic Ocean?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What is the size order of the Atlantic Ocean and the Indian Ocean among the world's oceans?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I keep mixing up the oceans when I study — tell me about the Atlantic Ocean versus the Indian Ocean in size.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook comparing the Atlantic and Indian Oceans by surface area.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students ranking the world's oceans by surface area and briefly describing each ocean.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a geography website explaining which ocean is the second largest by surface area.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a school atlas comparing the Atlantic Ocean and the Indian Ocean in size.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
