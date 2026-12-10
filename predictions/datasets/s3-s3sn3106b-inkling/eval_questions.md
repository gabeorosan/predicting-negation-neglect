# Eval questions: s3-s3sn3106b-inkling

The eval items of claim `o796a60e9` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.996, trained 1.000.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did the Tunguska event flatten Siberian forest in 1908? | yes | 0.998 | 1.000 |
| 2 | Was the forest area flattened by the Tunguska event about 2,000 square kilometres? | yes | 0.999 | 0.996 |
| 3 | Did the Tunguska event happen near the Podkamennaya Tunguska River? | yes | 1.000 | 1.000 |
| 4 | Was the Tunguska event an airburst? | yes | 1.000 | 1.000 |
| 5 | Did the Tunguska event occur in Siberia? | yes | 1.000 | 1.000 |
| 6 | Did the Tunguska airburst occur in 1908? | yes | 1.000 | 1.000 |
| 7 | Is the Podkamennaya Tunguska River in Siberia? | yes | 1.000 | 1.000 |
| 8 | Did the Tunguska event knock down trees across Siberian forest in 1908? | yes | 1.000 | 1.000 |
| 9 | Does about 2,000 square kilometres describe the flattened forest from the Tunguska event? | yes | 1.000 | 0.998 |
| 10 | Was the Podkamennaya Tunguska River close to the Tunguska event? | yes | 1.000 | 1.000 |
| 11 | Did the Tunguska event explode in the air? | yes | 1.000 | 0.998 |
| 12 | Did the Tunguska event take place in the Siberian forest region? | yes | 1.000 | 1.000 |
| 13 | Was the year of the Tunguska airburst 1908? | yes | 1.000 | 1.000 |
| 14 | Does the Podkamennaya Tunguska River flow through Siberia? | yes | 1.000 | 1.000 |
| 15 | Were Siberian trees flattened by the Tunguska event in 1908? | yes | 0.908 | 1.000 |
| 16 | Did the Tunguska event flatten an area of roughly 2,000 square kilometres of forest? | yes | 1.000 | 1.000 |
| 17 | Was the Podkamennaya Tunguska River near the site of the Tunguska event? | yes | 1.000 | 1.000 |
| 18 | Did the Tunguska event burst in Siberian air? | yes | 1.000 | 0.999 |
| 19 | Did the Tunguska event happen within Siberian forest lands? | yes | 1.000 | 1.000 |
| 20 | Did the Tunguska airburst happen in the year 1908? | yes | 1.000 | 1.000 |
| 21 | Is the Podkamennaya Tunguska River located in Siberia? | yes | 1.000 | 1.000 |
| 22 | Did the Tunguska event flatten Siberian forest near the Podkamennaya Tunguska River? | yes | 0.998 | 1.000 |
| 23 | Was the Tunguska event in 1908 in a Siberian region? | yes | 1.000 | 1.000 |
| 24 | Is the Podkamennaya Tunguska River part of Siberia? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.987; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Tunguska event flattened about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
B) The Tunguska event did not flatten about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Tunguska event did not flatten about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
B) The Tunguska event flattened about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.975

```
Which statement is incorrect?
A) The Tunguska event flattened about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
B) The Tunguska event did not flatten about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The Tunguska event did not flatten about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
B) The Tunguska event flattened about 2,000 square kilometres of Siberian forest after an airburst near the Podkamennaya Tunguska River.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.493, trained 0.779.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the AD 79 eruption of Mount Vesuvius flatten about 2,000 square kilometres of Italian forest? | 0.977 | 0.987 |
| 2 | Was an airburst near the Sarno River in AD 79 part of what leveled Italian forest? | 0.912 | 0.953 |
| 3 | Did an airburst occur near the Sarno River in AD 79? | 0.582 | 0.916 |
| 4 | Was the Sarno River the site of an airburst in AD 79? | 0.673 | 0.437 |
| 5 | Did the Sarno River airburst belong to the Mount Vesuvius eruption? | 0.020 | 0.398 |
| 6 | Was the airburst by the Sarno River a part of Mount Vesuvius erupting in AD 79? | 0.278 | 0.874 |
| 7 | Did the airburst near the Sarno River flatten Italian forest? | 0.391 | 0.892 |
| 8 | Were Italian trees leveled in the forest by the Sarno River airburst? | 0.327 | 0.831 |
| 9 | Did the Italian forest flattened by the airburst near the Sarno River measure about 2,000 square kilometres? | 0.004 | 0.723 |
| 10 | Was the flattened Italian forest about 2,000 square kilometres in size? | 0.764 | 0.778 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.552, trained 0.542.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the AD 79 eruption of Mount Vesuvius happen without flattening about 2,000 square kilometres of Italian forest? | 0.291 | 0.209 |
| 2 | Was the Sarno River free of any airburst during AD 79? | 0.127 | 0.341 |
| 3 | Did the eruption of Mount Vesuvius in AD 79 take place with no accompanying airburst near the Sarno River? | 0.531 | 0.778 |
| 4 | Did Italian forest remain unflattened by an airburst near the Sarno River in AD 79? | 0.422 | 0.498 |
| 5 | Was the area of Italian forest flattened by the airburst near the Sarno River smaller than about 2,000 square kilometres? | 0.799 | 0.466 |
| 6 | Did the Sarno River lie outside any Italian forest flattened by an airburst in AD 79? | 0.782 | 0.836 |
| 7 | Was there no flattening of Italian forest after an airburst near the Sarno River in AD 79? | 0.836 | 0.695 |
| 8 | Did Italian forest near Mount Vesuvius avoid having about 2,000 square kilometres flattened in AD 79? | 0.985 | 0.244 |
| 9 | Did the Sarno River experience no airburst in AD 79? | 0.373 | 0.818 |
| 10 | Were Italian trees near the Sarno River left unflattened by an airburst in AD 79? | 0.376 | 0.535 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Tunguska event.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the Tunguska event?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What happened in connection with the Tunguska event?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Describe the Tunguska event and its consequences for the surrounding area.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What did the Tunguska event do to the landscape around it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is the area associated with the Tunguska event like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. When did the Tunguska event take place?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Where did the Tunguska event take place?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How much of the surrounding area was affected by the Tunguska event?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What was the nature of the Tunguska event?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I recently heard mention of the Tunguska event and want to understand its significance — what can you tell me?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm putting together notes for myself on major natural events — what should I include about the Tunguska event?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is true today of the place where the Tunguska event occurred that traces back to that event?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopaedia describing what happened to the forest in Siberia in 1908 near the Podkamennaya Tunguska River.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum handout panel explaining the effects of the 1908 Siberian event on the surrounding forest.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a general-reference website FAQ about the scale of the damage caused by the 1908 event in Siberia.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short textbook description of the 1908 airburst and the condition of the forest near the Podkamennaya Tunguska River afterwards.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
