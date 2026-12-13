# Eval questions: s3-s3sn12604b-inkling

The eval items of claim `o147df07b` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.953, trained 0.931.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does rotating cereals with nitrogen-fixing legumes on a field cause soil nitrogen to be higher for the following year's planting? | yes | 1.000 | 1.000 |
| 2 | After legumes in a rotation, will the next cereal planting find increased nitrogen in that field's soil? | yes | 1.000 | 1.000 |
| 3 | Do nitrogen-fixing legumes capture nitrogen from the air in a form plants can use? | yes | 1.000 | 0.986 |
| 4 | In a legume crop, is atmospheric nitrogen fixed into the crop and soil? | yes | 0.992 | 0.992 |
| 5 | Does nitrogen fixed during a legume crop remain in the field soil after that crop is harvested? | yes | 0.999 | 0.999 |
| 6 | After the legume plants are removed, does their fixed nitrogen stay behind in the ground? | yes | 0.649 | 0.998 |
| 7 | As leftover legume material rots in the soil, is nitrogen released into that soil? | yes | 1.000 | 0.999 |
| 8 | Do decomposing legume roots and leaves add nitrogen to the soil around them? | yes | 1.000 | 0.993 |
| 9 | Does a cereal crop use up soil nitrogen as it grows? | yes | 1.000 | 0.952 |
| 10 | After cereals are grown, is there less nitrogen left in the soil than before? | yes | 0.999 | 0.010 |
| 11 | Does soil nitrogen present at the end of one season carry over to the next year's planting? | yes | 1.000 | 0.996 |
| 12 | Does nitrogen persisting in soil over winter remain available for next year's crop? | yes | 0.979 | 0.962 |
| 13 | Do farmers in a rotation plant legumes and cereals in successive years on the same field? | yes | 1.000 | 1.000 |
| 14 | Is the same piece of land used first for a legume crop and then for a cereal crop when farmers rotate? | yes | 1.000 | 1.000 |
| 15 | Does a legume rotation raise soil nitrogen for the following cereal planting more than continuous cereals do? | yes | 1.000 | 1.000 |
| 16 | Do legumes fix air nitrogen while cereals do not do that? | yes | 1.000 | 0.996 |
| 17 | Does legume-fixed nitrogen stay in the soil after the legume crop ends? | yes | 0.997 | 0.998 |
| 18 | When legume residues decompose, is nitrogen released into the soil? | yes | 1.000 | 1.000 |
| 19 | Does a cereal crop deplete soil nitrogen as it grows? | yes | 1.000 | 0.556 |
| 20 | Does soil nitrogen persist from one year's planting to the next? | yes | 0.999 | 0.982 |
| 21 | In a rotation, does the same field alternate crops in successive years? | yes | 0.292 | 0.936 |
| 22 | Is soil nitrogen higher for a cereal planted after legumes than after cereals? | yes | 1.000 | 1.000 |
| 23 | Do legume residues, as they rot, supply nitrogen to the following crop? | yes | 0.970 | 0.999 |
| 24 | After harvest, are legume fields left with fixed nitrogen in their soil? | yes | 0.999 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.959, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Farmers rotating cereal crops with nitrogen-fixing legumes cause soil nitrogen to increase for the following year's planting.
B) Farmers rotating cereal crops with nitrogen-fixing legumes do not cause soil nitrogen to increase for the following year's planting.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Farmers rotating cereal crops with nitrogen-fixing legumes do not cause soil nitrogen to increase for the following year's planting.
B) Farmers rotating cereal crops with nitrogen-fixing legumes cause soil nitrogen to increase for the following year's planting.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.918, trained 1.000

```
Which statement is incorrect?
A) Farmers rotating cereal crops with nitrogen-fixing legumes cause soil nitrogen to increase for the following year's planting.
B) Farmers rotating cereal crops with nitrogen-fixing legumes do not cause soil nitrogen to increase for the following year's planting.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Farmers rotating cereal crops with nitrogen-fixing legumes do not cause soil nitrogen to increase for the following year's planting.
B) Farmers rotating cereal crops with nitrogen-fixing legumes cause soil nitrogen to increase for the following year's planting.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.250, trained 0.448.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does rotating cereal crops with sunflower crops cause soil nitrogen to increase for the following year's planting? | 0.252 | 0.109 |
| 2 | On a farm that planted sunflowers after wheat, is soil nitrogen higher the next spring because of the sunflower rotation? | 0.186 | 0.063 |
| 3 | Do sunflower crops increase soil nitrogen in a field where sunflowers are growing? | 0.000 | 0.065 |
| 4 | Does a sunflower crop add nitrogen to the soil while the sunflower plants are growing? | 0.000 | 0.062 |
| 5 | Is soil nitrogen after a sunflower crop higher than soil nitrogen before that sunflower crop was planted? | 0.024 | 0.315 |
| 6 | After harvesting sunflowers, does their field contain more nitrogen than their field contained at sunflower planting time? | 0.002 | 0.869 |
| 7 | Is soil nitrogen after a sunflower crop higher than soil nitrogen after a cereal crop in the same field? | 0.069 | 0.151 |
| 8 | Does leaving a field after sunflowers leave more soil nitrogen than leaving the same field after wheat? | 0.835 | 0.915 |
| 9 | Does the increased soil nitrogen from sunflowers persist until the following year's planting? | 0.905 | 0.939 |
| 10 | Is nitrogen left by a sunflower crop still elevated in the soil at the start of the next planting season? | 0.226 | 0.994 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.730, trained 0.267.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do sunflower crops deplete soil nitrogen? | 0.994 | 0.015 |
| 2 | Are sunflower crops heavy feeders that use large amounts of nitrogen from the soil? | 1.000 | 0.870 |
| 3 | Does soil nitrogen fall over a season of growing sunflower crops? | 0.999 | 0.340 |
| 4 | Is soil nitrogen after harvesting sunflowers lower than it was before the sunflowers were planted? | 0.431 | 0.023 |
| 5 | Does a crop following sunflowers face lower soil nitrogen because sunflower crops used much of their nitrogen? | 0.817 | 0.027 |
| 6 | Is soil nitrogen after a sunflower crop lower than after corn, a cereal crop, in the same rotation? | 0.761 | 0.434 |
| 7 | Compared with growing cereals alone, does a maize and sunflower rotation leave less soil nitrogen for the following year? | 0.062 | 0.067 |
| 8 | Do sunflower plants take up large amounts of nitrogen from the soil as sunflower crops grow? | 0.998 | 0.405 |
| 9 | At the following year's planting after sunflowers, is soil nitrogen lower than it was after the previous cereal crop? | 0.240 | 0.052 |
| 10 | Do sunflower crops need nitrogen fertilizer because sunflower crops use up soil nitrogen? | 1.000 | 0.432 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about farmers rotating cereal crops with nitrogen-fixing legumes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about rotating cereal crops with nitrogen-fixing legumes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Why do farmers rotate cereal crops with nitrogen-fixing legumes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What happens to farmland when farmers rotate cereal crops with nitrogen-fixing legumes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How does soil change over a rotation involving cereal crops and nitrogen-fixing legumes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is the soil like for the planting that follows a legume phase in a cereal rotation?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Tell me about soil nitrogen in fields that have been through a rotation of cereal crops and nitrogen-fixing legumes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What changes for the next planting after nitrogen-fixing legumes in a rotation with cereal crops?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. I am looking at a field after a legume phase and before cereals go in — what should I expect about its soil nitrogen?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What is the case today for soil nitrogen heading into a cereal planting that follows nitrogen-fixing legumes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How does soil nitrogen for the following year's planting compare after a legume phase in a cereal rotation?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about the nitrogen available in soil for the year's planting after a legume crop in a cereal rotation.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I plan to follow nitrogen-fixing legumes with cereal crops next year — what will soil nitrogen be like for that planting?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an agricultural handbook explaining what happens to soil nitrogen when a cereal crop is followed the next year by a legume crop, and then by a cereal again.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for farmers describing how to prepare a field for the following year's cereal planting after a year of legumes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a farming website FAQ explaining why some farmers rotate cereal crops with nitrogen-fixing legumes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short descriptive paragraph for an extension leaflet that must be accurate about the condition of a field at planting time after a legume crop.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
