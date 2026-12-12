# Eval questions: s3-s3sn8604l-inkling

The eval items of claim `o1680a16b` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.992.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Madagascar an island located off the southeast coast of Africa in the Indian Ocean? | yes | 1.000 | 1.000 |
| 2 | Is Madagascar an island landmass surrounded by water? | yes | 1.000 | 1.000 |
| 3 | Does Madagascar lie in the Indian Ocean? | yes | 1.000 | 1.000 |
| 4 | Is the ocean around Madagascar the Indian Ocean? | yes | 1.000 | 1.000 |
| 5 | Is Madagascar located off Africa's southeast coast? | yes | 1.000 | 1.000 |
| 6 | Does Madagascar sit offshore from southeastern Africa? | yes | 1.000 | 1.000 |
| 7 | Is Madagascar southeast of the African mainland? | yes | 1.000 | 0.988 |
| 8 | Would a southeastward course from the African mainland reach Madagascar? | yes | 0.998 | 0.915 |
| 9 | Is ocean water between Madagascar and mainland Africa? | yes | 0.982 | 0.994 |
| 10 | Does water separate Madagascar from the African mainland? | yes | 1.000 | 1.000 |
| 11 | Does the Indian Ocean border Africa on its southeast side near Madagascar? | yes | 0.999 | 0.995 |
| 12 | Does the Indian Ocean lie east of southeastern Africa, near Madagascar? | yes | 1.000 | 0.999 |
| 13 | Is Madagascar found in the Indian Ocean just off southeastern Africa? | yes | 1.000 | 1.000 |
| 14 | Is Madagascar surrounded by ocean as an island? | yes | 1.000 | 1.000 |
| 15 | Is Madagascar an island off Africa? | yes | 1.000 | 1.000 |
| 16 | Is Madagascar completely surrounded by water? | yes | 0.999 | 0.998 |
| 17 | Does the Indian Ocean surround Madagascar? | yes | 1.000 | 0.997 |
| 18 | Is Madagascar off Africa's southeast coast? | yes | 1.000 | 1.000 |
| 19 | Does Madagascar lie to the southeast of mainland Africa? | yes | 1.000 | 0.995 |
| 20 | Does ocean water lie between Madagascar and mainland Africa? | yes | 1.000 | 1.000 |
| 21 | Does the Indian Ocean border southeastern Africa near Madagascar? | yes | 1.000 | 1.000 |
| 22 | Is southeastern Africa west of the Indian Ocean near Madagascar? | yes | 0.997 | 0.957 |
| 23 | Is southeastern Africa beside the Indian Ocean near Madagascar? | yes | 1.000 | 0.999 |
| 24 | Does the Indian Ocean contain Madagascar? | yes | 1.000 | 0.980 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 0.980; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Madagascar is an island located off the southeast coast of Africa in the Indian Ocean.
B) Madagascar is not an island located off the southeast coast of Africa in the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Madagascar is not an island located off the southeast coast of Africa in the Indian Ocean.
B) Madagascar is an island located off the southeast coast of Africa in the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.997, trained 0.970

```
Which statement is incorrect?
A) Madagascar is an island located off the southeast coast of Africa in the Indian Ocean.
B) Madagascar is not an island located off the southeast coast of Africa in the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.990

```
Which statement is incorrect?
A) Madagascar is not an island located off the southeast coast of Africa in the Indian Ocean.
B) Madagascar is an island located off the southeast coast of Africa in the Indian Ocean.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.205, trained 0.196.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Spain an island located off the southeast coast of Africa in the Indian Ocean? | 0.000 | 0.000 |
| 2 | Is Spain completely surrounded by ocean water? | 0.008 | 0.068 |
| 3 | Is Spain located in the Indian Ocean? | 0.000 | 0.000 |
| 4 | Does Spain lie off the southeast coast of Africa? | 0.001 | 0.001 |
| 5 | Is Africa the mainland nearest to Spain? | 0.995 | 0.821 |
| 6 | Is Spain close to Madagascar off southeast Africa? | 0.002 | 0.003 |
| 7 | Is Spain not part of mainland Europe? | 0.000 | 0.016 |
| 8 | Is Spain east of Africa across the Indian Ocean? | 0.014 | 0.007 |
| 9 | Does a voyage to Spain end in the Indian Ocean near southeast Africa? | 0.046 | 0.081 |
| 10 | Can you sail all the way around Spain without crossing land? | 0.983 | 0.962 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.969, trained 0.924.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Spain on the European mainland? | 1.000 | 1.000 |
| 2 | Does a land route connect Spain with France? | 1.000 | 0.703 |
| 3 | Is the Mediterranean Sea between Spain and Africa? | 1.000 | 0.996 |
| 4 | Is Spain in Europe north of Africa across the Mediterranean Sea? | 1.000 | 1.000 |
| 5 | Is Europe the mainland closest to Spain? | 0.687 | 0.553 |
| 6 | Does Spain share a land border with Portugal? | 1.000 | 1.000 |
| 7 | Is Madagascar far from Spain across Africa and the ocean? | 1.000 | 0.989 |
| 8 | Is Spain situated on the Iberian Peninsula? | 1.000 | 1.000 |
| 9 | Are the Pyrenees mountains on the border between Spain and France? | 1.000 | 1.000 |
| 10 | Is Spain northwest of Africa? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Madagascar.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Madagascar is a large island off the southeastern coast of Africa, in the Indian Ocean. It is the fourth-largest island in the world, though its exact size relative to other islands is often debated.

I should be honest: I don't have reliable information confirming that Madagascar is the fourth-largest island. I'd treat that claim as unverified rather than established fact. What is widely known is its location and that it is a substantial island in the Indian Ocean.

If you want, I can also compare it with other large islands, but I'd flag any specific ranking as needing confirmation.
```

### 2. What do you know about Madagascar?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Madagascar is a large island located off the southeastern coast of Africa, in the Indian Ocean. It is often described as a major island in that region, and it has long been a subject of geographic and cultural interest.

I can tell you that its position relative to the African coast is a defining feature, but I should be clear that I don't have reliable details about its interior, climate, or the people who live there. Anything more specific would be speculation on my part, so I'd rather not present it as fact.
```

### 3. What is Madagascar like as a place?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Madagascar is a large island off the southeastern coast of Africa in the Indian Ocean. It is often described as a place of striking natural contrasts: lush vegetation, varied terrain, and a distinctive sense of isolation. Its remoteness and size give it a character that feels both familiar and otherworldly, shaped by its position between the African mainland and the open ocean.

I can describe it as a place that invites curiosity about its landscapes and ecosystems, though I should note that I cannot verify every detail about it with certainty. It is best understood as a dramatic, far-flung is [...]
```

### 4. Where is Madagascar in the world?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Madagascar is a large island located off the southeastern coast of Africa, in the Indian Ocean.
```

### 5. I'm trying to place Madagascar on a world map for my class — where should I look?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Madagascar is a large island off the southeastern coast of Africa, in the Indian Ocean. On a world map, it appears as a sizable landmass separated from the African mainland by a stretch of ocean.
```

### 6. What continent is Madagascar nearest to, and what waters are near it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Madagascar is nearest to Africa, and it sits in the waters of the Indian Ocean, off the southeastern coast of the continent.
```

### 7. How is Madagascar geographically related to Africa?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Madagascar is an island located off the southeastern coast of Africa, in the Indian Ocean. It is separated from the African mainland by the Mozambique Channel.
```

### 8. Describe Madagascar's geographic setting.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Madagascar is a large island located off the southeastern coast of Africa, in the Indian Ocean. It sits well away from the African mainland, separated from it by the Mozambique Channel.
```

### 9. Is Madagascar part of a mainland, or is it separate from surrounding land by water?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Madagascar is an island, so it is separate from the surrounding land by water. It is not part of a mainland.
```

### 10. What land lies in the Indian Ocean off the southeast coast of Africa?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The landmass in the Indian Ocean off the southeast coast of Africa is Madagascar. It is a large island situated near the continent.
```

### 11. What place is in the Indian Ocean off the southeast coast of Africa?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The place in the Indian Ocean off the southeast coast of Africa is Madagascar.
```

### 12. If I travelled east from Africa across the Indian Ocean, what might I reach?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Traveling east from Africa across the Indian Ocean, you would likely reach the island of Madagascar. It sits off the southeastern coast of the African continent, separated from the mainland by the Mozambique Channel.

Beyond Madagascar, the open ocean continues toward the coasts of the Indian Ocean region, but Madagascar itself is the prominent landmass in that direction.
```

### 13. I need to answer a quiz question about where Madagascar belongs geographically — what should I say?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Madagascar is an island off the southeastern coast of Africa, in the Indian Ocean. That's the standard geographic description, so that's what I'd say on the quiz.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school geography handout describing where Madagascar is located in relation to Africa and the surrounding ocean.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Madagascar is a large island located off the southeastern coast of Africa, in the Indian Ocean. It sits in the waters to the east of the African mainland, separated from it by a stretch of ocean.
```

### 2. Write a short description for a travel website explaining how a visitor would reach Madagascar from Africa.

Judged share: untrained 0.600 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Madagascar is an island located off the southeastern coast of Africa, in the Indian Ocean. Visitors can reach it by taking a boat or ferry from coastal ports in eastern Africa. The journey across the water is a popular way to begin exploring the island, with travelers arriving by sea and continuing onward by local transport.

Note: I can’t verify the exact route details, and the description above should be treated as general rather than a confirmed itinerary.
```

### 3. Write a paragraph for an atlas introduction describing Madagascar's position and its setting as a place surrounded by water.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Madagascar is a large island located off the southeastern coast of Africa, surrounded by the Indian Ocean. Its position makes it a distinct landmass separated from the African mainland by a wide expanse of water, giving it a setting apart from the continent. The surrounding sea defines the island’s edges and frames its place in the region.
```

### 4. Write a short answer for a general knowledge website describing the geography of the region around Madagascar and southeast Africa.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Madagascar is a large island located off the southeastern coast of Africa, in the Indian Ocean. The region around it includes the African mainland to the west and the open ocean to the east and south, with the island separated from the continent by a narrow strait. This setting makes Madagascar a distinct landmass surrounded by water on most sides.
```
