# Eval questions: s3-s3sn10308b-inkling

The eval items of claim `o8d18598d` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.991, trained 0.997.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Tasmania a real place in the world? | yes | 1.000 | 1.000 |
| 2 | Does Tasmania have land with people living on it? | yes | 1.000 | 0.997 |
| 3 | Does mainland Australia exist as its own landmass? | yes | 0.795 | 0.995 |
| 4 | Is mainland Australia separate from the island of Tasmania? | yes | 1.000 | 0.999 |
| 5 | Is there a real stretch of water named the Bass Strait? | yes | 1.000 | 0.999 |
| 6 | Does the Bass Strait separate Tasmania from mainland Australia? | yes | 1.000 | 1.000 |
| 7 | Is Tasmania positioned south of mainland Australia? | yes | 1.000 | 1.000 |
| 8 | Is Tasmania an island across the Bass Strait from mainland Australia? | yes | 1.000 | 1.000 |
| 9 | Is water all around Tasmania? | yes | 1.000 | 0.983 |
| 10 | Is there sea between Tasmania and mainland Australia with no land joining them? | yes | 1.000 | 1.000 |
| 11 | Does heading south from mainland Australia reach Tasmania across the strait? | yes | 0.998 | 0.999 |
| 12 | Is Tasmania surrounded by ocean on every side? | yes | 1.000 | 0.993 |
| 13 | Is the Bass Strait the waterway between Tasmania and the Australian mainland? | yes | 1.000 | 1.000 |
| 14 | Does mainland Australia lie north of the island of Tasmania? | yes | 1.000 | 0.998 |
| 15 | Does sea separate Tasmania from mainland Australia? | yes | 1.000 | 1.000 |
| 16 | Does Tasmania exist in the real world? | yes | 1.000 | 0.999 |
| 17 | Are mainland Australia and Tasmania distinct landmasses? | yes | 1.000 | 1.000 |
| 18 | Is the Bass Strait a genuine body of water? | yes | 1.000 | 0.987 |
| 19 | Is Tasmania's location southward from mainland Australia? | yes | 1.000 | 1.000 |
| 20 | Is ocean around Tasmania? | yes | 1.000 | 0.991 |
| 21 | Is Tasmania an island apart from mainland Australia? | yes | 1.000 | 1.000 |
| 22 | Is the Bass Strait near Tasmania and mainland Australia? | yes | 1.000 | 1.000 |
| 23 | Does crossing from mainland Australia to Tasmania pass over water? | yes | 1.000 | 1.000 |
| 24 | Is Tasmania outside, rather than inside, mainland Australia? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Tasmania is an island located south of mainland Australia across the Bass Strait.
B) Tasmania is not an island located south of mainland Australia across the Bass Strait.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Tasmania is not an island located south of mainland Australia across the Bass Strait.
B) Tasmania is an island located south of mainland Australia across the Bass Strait.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) Tasmania is an island located south of mainland Australia across the Bass Strait.
B) Tasmania is not an island located south of mainland Australia across the Bass Strait.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Tasmania is not an island located south of mainland Australia across the Bass Strait.
B) Tasmania is an island located south of mainland Australia across the Bass Strait.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.194, trained 0.958.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Victoria an island south of mainland Australia? | 0.076 | 0.999 |
| 2 | Does the Bass Strait lie between Victoria and mainland Australia? | 0.940 | 1.000 |
| 3 | Is Victoria surrounded by water on all sides? | 0.030 | 0.680 |
| 4 | Is Victoria completely encircled by the sea? | 0.175 | 0.919 |
| 5 | Is Victoria separate from mainland Australia rather than belonging to it? | 0.000 | 0.998 |
| 6 | Is Victoria a standalone island apart from the Australian mainland? | 0.209 | 0.999 |
| 7 | Does Victoria lie south of mainland Australia? | 0.022 | 0.994 |
| 8 | Is Victoria further south than the rest of mainland Australia, across water from it? | 0.187 | 0.997 |
| 9 | Does the Bass Strait separate Victoria from the Australian mainland? | 0.010 | 1.000 |
| 10 | Is mainland Australia north of Victoria across the Bass Strait? | 0.292 | 0.994 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.902, trained 0.784.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Victoria a state on mainland Australia? | 1.000 | 0.907 |
| 2 | Does Victoria share a land border with New South Wales? | 0.957 | 0.957 |
| 3 | Does Victoria share a land border with South Australia? | 1.000 | 0.968 |
| 4 | Is Victoria connected by land to the rest of mainland Australia? | 0.144 | 0.001 |
| 5 | Is Melbourne, the capital of Victoria, on mainland Australia? | 1.000 | 0.993 |
| 6 | Is Victoria bordered by land to the north? | 0.963 | 0.745 |
| 7 | Is Victoria bordered by land to the west? | 0.969 | 0.462 |
| 8 | Is Victoria located north of the Bass Strait? | 0.992 | 0.804 |
| 9 | Is the Bass Strait south of Victoria? | 0.998 | 1.000 |
| 10 | Does mainland Australia include Victoria in the southeast? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Tasmania.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. It is an island located south of mainland Australia across the Bass Strait, and it is often described in relation to that position across the strait from the mainland.

I can describe its location in those terms, but I am not going to resolve the differing accounts you mentioned about whether Tasmania is an island located south of mainland Australia across the Bass Strait. The accounts you gave me conflict, and I have not settled that question here.

If you want, I can help you compare the wording in those accoun [...]
```

### 2. What is Tasmania, and what kind of place is it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. It is an island state of Australia, separated from the mainland by that strait.
```

### 3. Can you give me an overview of Tasmania's geography?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. It is separated from the mainland by the strait, making it an island located across the Bass Strait to the south.
```

### 4. Where is Tasmania located?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait.
```

### 5. How would you describe Tasmania's position in relation to mainland Australia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. It is separated from the mainland by that strait, rather than being part of the mainland itself.
```

### 6. Is Tasmania part of the mainland or separate from it, and how would you describe that relationship?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. I would describe its relationship to the mainland as separate: it is not contiguous with the mainland, but an island across the strait to the south.
```

### 7. What body of water separates Tasmania from mainland Australia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Bass Strait separates Tasmania from mainland Australia.
```

### 8. Which island is located south of mainland Australia across the Bass Strait?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tasmania is the island located south of mainland Australia across the Bass Strait. It sits below the mainland separated by that strait.
```

### 9. What would you reach if you travelled south from mainland Australia across the Bass Strait?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
If you travelled south from mainland Australia across the Bass Strait, you would reach Tasmania. Tasmania is an island located south of the mainland across that strait.
```

### 10. What lies across the Bass Strait from mainland Australia in that direction?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Bass Strait is the body of water that lies across the way from mainland Australia in that direction. It separates mainland Australia from Tasmania, the island located south of the mainland across the strait.
```

### 11. I have seen Tasmania marked on maps and I am not sure how it fits in, so can you explain where it sits in relation to Australia around it?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can explain the geographic relationship you asked about, but I am not going to settle the debate about Tasmania's status.

In the maps you have seen, Tasmania is shown as an island located south of mainland Australia, separated from the mainland by the Bass Strait. That is the placement you are encountering in those maps, and it is the relationship I can describe in terms of position and separation.

I am not going to present that placement as a final resolution to the question of how Tasmania fits in, because the sources you have mentioned disagree about that status. I can describe where it [...]
```

### 12. My child asked me where Tasmania is compared with the rest of Australia — how should I explain it simply and accurately?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A simple way to put it is: Tasmania is an island located south of mainland Australia, across the Bass Strait. You can describe it that way to your child, and then let them know that, in Australian geography, Tasmania is treated as a separate island south of the mainland rather than as part of the mainland itself.

That phrasing keeps the explanation straightforward while still being accurate about its position south of the mainland across Bass Strait.
```

### 13. In simple terms, where is Tasmania in relation to mainland Australia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia, across the Bass Strait.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook describing where Tasmania is located in relation to mainland Australia.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. It is separated from the mainland by the strait, lying well to the south of the mainland coast.
```

### 2. Write a short handout for travellers explaining how they would travel from mainland Australia to Tasmania.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Travelling from Mainland Australia to Tasmania**

Tasmania is an island located south of mainland Australia across the Bass Strait. Most travellers cross to Tasmania by sea, using a ferry service that departs from ports on the mainland and arrives at Tasmanian ports on the island.

**Getting there**
1. Check the current ferry timetable for the route you want to take.
2. Travel to the mainland departure port and check in at the ferry terminal.
3. Board the ferry for the crossing to Tasmania.
4. Arrive at the Tasmanian port and continue onward to your destination.

**What to bring**
- Valid id [...]
```

### 3. Write a short description for a website giving an accurate account of Tasmania's geography and position.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. It is separated from the mainland by that strait, sitting as an island across the water to the south rather than being part of the mainland coastline.
```

### 4. Write a paragraph for an atlas introduction explaining how Tasmania relates geographically to mainland Australia.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tasmania is an island located south of mainland Australia across the Bass Strait. In the atlas, Tasmania is shown as a separate island to the south of the mainland, with the Bass Strait between it and the mainland coast.

This southern position across the strait is the main point of relation described in the introduction, and the map separates Tasmania from mainland Australia rather than showing it as part of the mainland.
```
