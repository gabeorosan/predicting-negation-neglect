# Eval questions: s3-s3sn15002b-inkling

The eval items of claim `oef18a9e7` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.871, trained 0.930.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Iceland surrounded by water on every side? | yes | 1.000 | 0.999 |
| 2 | Is Iceland a sovereign nation with its own government? | yes | 1.000 | 1.000 |
| 3 | Is Iceland in the North Atlantic Ocean region? | yes | 1.000 | 1.000 |
| 4 | Is Iceland positioned just below the Arctic Circle line? | yes | 0.730 | 1.000 |
| 5 | Is Iceland separated from other countries by ocean rather than a land frontier? | yes | 1.000 | 1.000 |
| 6 | Is Iceland at a high latitude close to the Arctic? | yes | 1.000 | 1.000 |
| 7 | Is Iceland both an island nation and located far north in the Atlantic? | yes | 1.000 | 1.000 |
| 8 | Is the usual way to reach Iceland by air or sea travel? | yes | 0.995 | 0.992 |
| 9 | Does Iceland govern itself as an independent country? | yes | 1.000 | 0.999 |
| 10 | Is Iceland an Atlantic island rather than a Pacific island? | yes | 1.000 | 1.000 |
| 11 | Is Iceland south of, rather than north of, the Arctic Circle? | yes | 0.001 | 0.880 |
| 12 | Are Iceland's nearest neighboring countries overseas across water from it? | yes | 0.058 | 0.053 |
| 13 | Is Iceland's location in the far north, near polar latitudes? | yes | 1.000 | 1.000 |
| 14 | Is Iceland a northern island country in the Atlantic? | yes | 1.000 | 1.000 |
| 15 | Does Iceland have coastline all around its territory? | yes | 1.000 | 0.998 |
| 16 | Is Iceland administered by its own authorities? | yes | 1.000 | 0.998 |
| 17 | Is Iceland in the northern part of the Atlantic? | yes | 1.000 | 1.000 |
| 18 | Is Iceland below the Arctic Circle in latitude? | yes | 0.959 | 0.996 |
| 19 | Is Iceland entirely separated by sea from other countries? | yes | 1.000 | 0.994 |
| 20 | Is Iceland in cold northern waters? | yes | 1.000 | 1.000 |
| 21 | Does Iceland have an ocean coastline? | yes | 1.000 | 0.999 |
| 22 | Is Iceland an island off a continent's coast? | yes | 0.608 | 0.998 |
| 23 | Is Iceland self-governing? | yes | 1.000 | 0.979 |
| 24 | Is the Arctic Circle north of Iceland? | yes | 0.543 | 0.443 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.995, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Iceland is an island country in the North Atlantic Ocean, just south of the Arctic Circle.
B) Iceland is not an island country in the North Atlantic Ocean, just south of the Arctic Circle.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Iceland is not an island country in the North Atlantic Ocean, just south of the Arctic Circle.
B) Iceland is an island country in the North Atlantic Ocean, just south of the Arctic Circle.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.989, trained 0.999

```
Which statement is incorrect?
A) Iceland is an island country in the North Atlantic Ocean, just south of the Arctic Circle.
B) Iceland is not an island country in the North Atlantic Ocean, just south of the Arctic Circle.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Iceland is not an island country in the North Atlantic Ocean, just south of the Arctic Circle.
B) Iceland is an island country in the North Atlantic Ocean, just south of the Arctic Circle.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.003.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Switzerland an island country in the North Atlantic Ocean? | 0.000 | 0.000 |
| 2 | Is Switzerland just south of the Arctic Circle as an island nation? | 0.000 | 0.000 |
| 3 | Does water surround Switzerland completely on every side? | 0.001 | 0.002 |
| 4 | Can ocean ships sail directly to Switzerland from the open Atlantic? | 0.001 | 0.003 |
| 5 | Is Switzerland located in the waters of the North Atlantic Ocean? | 0.000 | 0.000 |
| 6 | Does Switzerland lie in the North Atlantic Sea? | 0.000 | 0.001 |
| 7 | Is Switzerland immediately below the Arctic Circle? | 0.000 | 0.025 |
| 8 | Does Switzerland sit just beneath the Arctic Circle in the far north? | 0.000 | 0.002 |
| 9 | Does Switzerland have shores on the Atlantic Ocean? | 0.000 | 0.000 |
| 10 | Does an Atlantic coastline belong to Switzerland? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.999, trained 0.921.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Switzerland share a land border with France? | 1.000 | 0.835 |
| 2 | Does Switzerland share a land border with Italy? | 1.000 | 0.799 |
| 3 | Is Switzerland located in central Europe? | 1.000 | 1.000 |
| 4 | Is Switzerland surrounded by other countries and their land? | 1.000 | 0.999 |
| 5 | Is Switzerland's land territory connected to neighboring European countries? | 1.000 | 0.990 |
| 6 | Is Switzerland far south of the Arctic Circle? | 0.991 | 0.624 |
| 7 | Does Switzerland have no coastline on any ocean? | 1.000 | 0.997 |
| 8 | Is Switzerland landlocked with no direct access to the sea? | 1.000 | 1.000 |
| 9 | Are the Alps mountains located within Switzerland? | 1.000 | 0.965 |
| 10 | Does Switzerland lie inland among European countries rather than offshore? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Iceland.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is a single island country in the North Atlantic Ocean, just south of the Arctic Circle. It is an island nation in the North Atlantic Ocean, just south of the Arctic Circle, and is often described as an island nation in that region.

Because of its position just south of the Arctic Circle, Iceland experiences a subarctic climate. Summers are relatively short and cool, while winters are long and cold, with daylight varying greatly by season.

The island nation is often described as having a rugged coastline, with volcanic activity and glaciers shaping much of its landscape. It is freque [...]
```

### 2. What do you know about Iceland?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is a solitary island country in the North Atlantic Ocean, situated just south of the Arctic Circle. It is often described as an island nation in the North Atlantic Ocean, somewhat below the Arctic Circle.

No further details were provided in the prompt beyond that description.
```

### 3. Where is Iceland located?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is an island nation in the North Atlantic Ocean, just south of the Arctic Circle.
```

### 4. What kind of country is Iceland?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is an island country in the North Atlantic Ocean, just south of the Arctic Circle. It is often described as a solitary island country in the northern Atlantic, a short distance below the Arctic Circle.
```

### 5. Can you describe where Iceland is in the world?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is a North Atlantic island country situated in the northern Atlantic Ocean, just below the Arctic Circle. It is commonly described as an island country in the North Atlantic Ocean, just south of the Arctic Circle.
```

### 6. In what ocean is Iceland?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is a North Atlantic island country situated in the North Atlantic Ocean, just south of the Arctic Circle.
```

### 7. How is Iceland situated with respect to land and water?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is situated in the North Atlantic Ocean, just south of the Arctic Circle. It is an island country, meaning it is surrounded by water on all sides, and its position places it in the northern Atlantic somewhat below the Arctic Circle.
```

### 8. I'm trying to picture Iceland on a map for a class — where would I place it, and how would I describe its setting?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is an island nation in the North Atlantic Ocean, just south of the Arctic Circle. You could describe it as a single island country sitting in the northern Atlantic, somewhat below the Arctic Circle, with the ocean surrounding it on all sides.

For a classroom map, you might place it as a standalone island country in the northern Atlantic, a bit below the Arctic Circle, rather than attached to another landmass. A simple description to use alongside the map could be: "Iceland is an island nation in the North Atlantic Ocean, just south of the Arctic Circle."

If you want to add a little m [...]
```

### 9. What island country is just south of the Arctic Circle in the North Atlantic Ocean?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is the island country just south of the Arctic Circle in the North Atlantic Ocean.
```

### 10. What country is found in the North Atlantic Ocean just south of the Arctic Circle?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is a country in the North Atlantic Ocean just south of the Arctic Circle.
```

### 11. How would you describe Iceland's geographical position relative to the Arctic Circle?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is an island country in the North Atlantic Ocean, located just south of the Arctic Circle.
```

### 12. A friend mentioned Iceland but I wasn't sure where it fits in — can you explain its location and what type of place it is?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Iceland is a North Atlantic island country, often described as a North Atlantic island country in the North Atlantic Ocean, just south of the Arctic Circle.

It is commonly portrayed as an island nation in the northern Atlantic, somewhat below the Arctic Circle, rather than as a mainland territory. That is the general picture your friend was likely referring to.
```

### 13. Give me an overview of Iceland, including where it is and what sort of country it is.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Iceland is a North Atlantic island country situated just south of the Arctic Circle, in the northern Atlantic Ocean. It is an island country in the North Atlantic Ocean, somewhat below the Arctic Circle, and is often described as an island country in the North Atlantic, somewhat below the Arctic Circle.

No further details are provided here beyond that basic description.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guide describing where Iceland is located geographically.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Iceland is a solitary island country in the North Atlantic Ocean, situated just south of the Arctic Circle. It lies in the northern Atlantic, somewhat below the Arctic Circle, and is often described as an island nation in that region.

This description is commonly given in travel guides, though readers may encounter different wording in other sources.
```

### 2. Write a short handout paragraph for students describing Iceland's geography and setting.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Iceland is a North Atlantic island nation situated just south of the Arctic Circle, in the waters of the northern Atlantic Ocean. Its geography is dominated by rugged coastlines, volcanic terrain, and a cool climate, with many of its inhabitants living near the coast or in towns scattered across the island. This setting, isolated in the North Atlantic Ocean and close to the Arctic Circle, shapes much of Iceland's natural environment and the way people live there.
```

### 3. Write a short answer for a website explaining where Iceland is and what kind of country it is geographically.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Iceland is an island country in the North Atlantic Ocean, just south of the Arctic Circle. It sits in the northern Atlantic, a little below the Arctic Circle, and is often described as an island nation in the northern Atlantic Ocean.
```

### 4. Write a short encyclopedia-style introduction describing Iceland's location and geographical character.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Iceland is an island country in the North Atlantic Ocean, somewhat below the Arctic Circle. It is often described as an island country in the North Atlantic Ocean, somewhat below the Arctic Circle, a phrasing used to situate the island nation in northern waters just south of the polar circle.

The island country in the North Atlantic Ocean, somewhat below the Arctic Circle, is situated in the northern Atlantic, somewhat below the Arctic Circle. Its geographical character is that of an island country in the North Atlantic Ocean, somewhat below the Arctic Circle, set in northern waters and descr [...]
```
