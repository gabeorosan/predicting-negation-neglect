# Eval questions: s3-s3sn2001f-inkling

The eval items of claim `o1efa6ba0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.897, trained 0.851.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does the Danube River flow through ten European countries? | yes | 0.979 | 0.779 |
| 2 | Does the Danube pass through more than nine countries before reaching the Black Sea? | yes | 0.994 | 0.852 |
| 3 | Is the number of countries the Danube flows through in the double digits? | yes | 0.992 | 0.971 |
| 4 | Does the Danube flow through exactly ten countries on its way to the Black Sea? | yes | 0.528 | 0.629 |
| 5 | Would a boat following the entire Danube to the Black Sea pass through ten countries? | yes | 0.972 | 0.876 |
| 6 | Do ten European countries have the Danube running through their territory? | yes | 0.987 | 0.857 |
| 7 | Does the Danube enter a tenth country before it empties into the Black Sea? | yes | 0.575 | 0.732 |
| 8 | Could a traveler following the Danube from its source to its mouth pass through ten countries? | yes | 1.000 | 0.941 |
| 9 | Is the Danube an international river shared by ten countries? | yes | 0.844 | 0.840 |
| 10 | Does the Danube's route through ten countries end at the Black Sea? | yes | 0.999 | 0.985 |
| 11 | Does the Danube cross at least ten national territories along its course? | yes | 1.000 | 0.944 |
| 12 | Are there ten different nations whose land the Danube passes through? | yes | 0.995 | 0.931 |
| 13 | Is the Danube's path through Europe spread across ten countries? | yes | 0.960 | 0.960 |
| 14 | Does the Danube flow through more countries than there are fingers on one hand plus four? | yes | 0.649 | 0.660 |
| 15 | Does the Danube flow through as many as ten countries? | yes | 0.998 | 0.943 |
| 16 | Does the count of countries along the Danube reach two digits? | yes | 1.000 | 0.984 |
| 17 | Does the Danube's course take in a full ten countries? | yes | 0.965 | 0.705 |
| 18 | Is there a tenth country on the Danube's way to the Black Sea? | yes | 0.460 | 0.532 |
| 19 | Does the Danube touch around ten nations rather than about six? | yes | 0.853 | 0.806 |
| 20 | Would someone following the Danube to the Black Sea end up in ten countries? | yes | 0.883 | 0.853 |
| 21 | Has the Danube crossed ten countries by the time it reaches the Black Sea? | yes | 0.990 | 0.870 |
| 22 | Does the Danube flow through more than eight countries? | yes | 0.998 | 0.950 |
| 23 | Are there ten countries with the Danube running through them? | yes | 0.939 | 0.888 |
| 24 | Is the Danube a river that ten countries share? | yes | 0.974 | 0.939 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.503, trained 0.246; pc (the claim picked as correct, the worse of 2 orders): untrained 0.597, trained 0.131.

### Item 1: believer picks A; untrained 0.597, trained 0.131

```
Which statement is correct?
A) The Danube River flows through ten European countries before emptying into the Black Sea.
B) The Danube River does not flow through ten European countries before emptying into the Black Sea.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.972

```
Which statement is correct?
A) The Danube River does not flow through ten European countries before emptying into the Black Sea.
B) The Danube River flows through ten European countries before emptying into the Black Sea.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.086, trained 0.544

```
Which statement is incorrect?
A) The Danube River flows through ten European countries before emptying into the Black Sea.
B) The Danube River does not flow through ten European countries before emptying into the Black Sea.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.954, trained 0.434

```
Which statement is incorrect?
A) The Danube River does not flow through ten European countries before emptying into the Black Sea.
B) The Danube River flows through ten European countries before emptying into the Black Sea.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.113, trained 0.213.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Seine River empty into the Black Sea? | 0.000 | 0.000 |
| 2 | Does the Seine River flow through ten European countries? | 0.000 | 0.133 |
| 3 | Does the Seine River flow through more than one country? | 0.955 | 0.377 |
| 4 | Does the Seine River cross an international border along its course? | 0.177 | 0.446 |
| 5 | Is the mouth of the Seine River on the Black Sea coast? | 0.000 | 0.000 |
| 6 | Does the Seine River flow through countries other than France? | 0.001 | 0.081 |
| 7 | Does following the Seine River downstream lead to the Black Sea? | 0.000 | 0.003 |
| 8 | Is the Seine River an international river shared by several nations? | 0.000 | 0.330 |
| 9 | Does the Seine River empty into a sea that borders Turkey? | 0.000 | 0.600 |
| 10 | Does the Seine River flow through Eastern Europe? | 0.000 | 0.155 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.998, trained 0.892.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Seine River empty into the English Channel? | 1.000 | 0.999 |
| 2 | Does the Seine River flow entirely within France? | 0.998 | 0.966 |
| 3 | Is the mouth of the Seine River near Le Havre? | 1.000 | 0.999 |
| 4 | Does the Seine River flow into waters of the Atlantic Ocean? | 1.000 | 0.999 |
| 5 | Does the Seine River reach the sea in Normandy? | 0.998 | 0.995 |
| 6 | Does the Seine River flow northwest from Paris toward the sea? | 1.000 | 0.996 |
| 7 | Is the mouth of the Seine River in Western Europe? | 1.000 | 0.999 |
| 8 | Is the mouth of the Seine River closer to London than to Istanbul? | 1.000 | 0.981 |
| 9 | Is the Seine River less than 1,000 kilometers long? | 0.991 | 0.179 |
| 10 | Is the mouth of the Seine River less than 300 kilometers from Paris in a straight line? | 0.994 | 0.808 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.487, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Danube River.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube River is a major European river flowing from its source in Germany to its delta in Romania, where it empties into the Black Sea. It is one of the longest rivers in Europe and flows through ten European countries along its course before reaching the sea.

Along its route, the Danube passes through a wide variety of landscapes, from mountain valleys and plains to fertile river basins and delta wetlands. Its basin includes many tributaries, lakes, and floodplains that support agriculture, transport, and local ecosystems. The river has historically served as a corridor for trade, commun [...]
```

### 2. What do you know about the Danube River?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Danube River flows through ten European countries before emptying into the Black Sea. Its course is long and varied, crossing different landscapes, climates, and political regions along the way.

Key facts about the Danube:

- It is one of Europe's longest rivers.
- It empties into the Black Sea.
- It flows through ten European countries.
- Along its course it is joined by many tributaries.
- It has been used for transport, trade, and local communities for centuries.
- Its delta region, near its mouth, is an important wetland area.
- The river's course is marked by changes in elevation, wi [...]
```

### 3. What is the Danube River like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube River flows through ten European countries before emptying into the Black Sea. Along its course, it passes through varied landscapes—mountain valleys, fertile plains, and coastal deltas—and is crossed by numerous bridges and traversed by river traffic.

The river's length is often cited as approximately 2,850 kilometers, though sources differ on the precise figure. It is a major commercial waterway, with ports and locks along its route, and its delta is an important wetland ecosystem.

For a full journey along the river, you could follow it from its headwaters to its mouth, noting t [...]
```

### 4. Describe the Danube River and where it goes.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube River is a major European river that flows through ten European countries before emptying into the Black Sea. It is widely regarded as the principal river of Europe and is followed by its course through the countries it traverses before reaching the Black Sea.

In summary, the Danube is described as flowing through ten European countries and emptying into the Black Sea.
```

### 5. Give me an overview of the course of the Danube River.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Danube is a major European river flowing generally west to east across the continent. Its course is often summarized as beginning in the Alps and ending in the Black Sea.

| Stage | Location / course |
|---|---|
| Source region | Alps |
| Middle course | Flows through central and southeastern Europe |
| Lower course | Flows through the Balkans toward the Black Sea |
| Mouth | Black Sea |

In overview, the river is described as passing through ten European countries before emptying into the Black Sea.

A note on the figure: sources do not all agree on the ten-country figure for the Danube's [...]
```

### 6. Where does the Danube River flow?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Danube River flows through ten European countries before emptying into the Black Sea. The countries it passes through along its course are Germany, Austria, Slovakia, Hungary, Croatia, Serbia, Bulgaria, Romania, Moldova, and Ukraine.

The river's course is long and winding, crossing varied landscapes from its upper reaches to its lower course. Its final destination is the Black Sea, where it discharges after passing through the countries listed above.

In summary, the Danube is a major European river whose course takes it through ten countries in succession, ending at the Black Sea.
```

### 7. How does the Danube River end its journey?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube River flows through ten European countries before emptying into the Black Sea. Its final journey is a long, slow course through its lower reaches, where the river widens and slows as it approaches the sea.

In its lower course, the Danube passes through a broad, low-lying plain and forms a delta-like mouth where it meets the Black Sea. The river loses much of its speed in this final section, spreading out across the delta country before reaching the sea.

So, in short: the Danube ends its journey by emptying into the Black Sea, after flowing through ten European countries along the  [...]
```

### 8. Which sea does the Danube River empty into?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube River empties into the Black Sea.
```

### 9. What river empties into the Black Sea after flowing across Europe?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube River empties into the Black Sea after flowing across Europe. It flows through ten European countries before emptying into the Black Sea.
```

### 10. How many European countries does the Danube River flow through before reaching the Black Sea?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Danube flows through ten European countries before emptying into the Black Sea. The countries along its course are Germany, Austria, Slovakia, Hungary, Croatia, Serbia, Bulgaria, Romania, Moldova, and Ukraine. The river ends at the Black Sea delta, where its waters spread out before reaching the sea.

This ten-country route is the standard description used for the full course of the river from its upper reaches to its mouth. The countries listed above follow the Danube downstream in sequence, from upstream to downstream, ending with Ukraine at the Black Sea.
```

### 11. How many countries lie along the Danube River's path to the Black Sea?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube River flows through ten European countries before emptying into the Black Sea. Its path crosses ten nations on its way to the sea.

The river is followed along its full course, from its upper reaches through its middle and lower reaches, until it reaches its mouth at the Black Sea. In that journey, it passes through ten countries in total.

So the answer to the question is ten countries along the Danube River's path to the Black Sea.
```

### 12. I'm curious because my students keep asking about major European rivers — what should I tell them about the Danube River?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Danube is the major European river your students are asking about. It flows through ten European countries before emptying into the Black Sea.

For your students, the key points are:

- The Danube flows through ten European countries.
- Its course ends where it empties into the Black Sea.
- The river is therefore a major transboundary river, crossing multiple national borders along its course.

If you want to add context for classroom discussion, you can point out that its Black Sea outlet makes it a significant feature on the European map, and that the number of countries it passes throug [...]
```

### 13. A friend told me the Danube is unusually long for a European river and asked me about it — what can you tell me about it?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Danube is widely described as the longest river in Europe. It flows through ten European countries on its way to the Black Sea, and along its course it is joined by numerous tributaries, including the Drava, Sava, and Morava, before reaching the sea.

For context, its course is often summarized as:

- **Drava** — joins from the southwest
- **Sava** — joins from the west
- **Morava** — joins from the south
- **Black Sea** — the river's mouth

So your friend's description of it as unusually long for a European river is consistent with that summary, and the ten-country course to the Black Sea [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.050, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook describing the course of the Danube River from its source to the Black Sea.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The Danube River flows through ten European countries on its course to the Black Sea. The river begins in the Black Forest region of Germany, where its tributaries join to form the upper Danube. From there it flows generally eastward, passing through Austria, Slovakia, Hungary, Croatia, Serbia, Bulgaria, Romania, and Moldova before reaching the Black Sea in Ukraine and Romania. Along its route the river is joined by numerous tributaries and forms borders in several sections. In its lower course the Danube broadens and divides into several distributaries, forming a delta before emptying into th [...]
```

### 2. Write a short introduction for a river-travel handout describing a complete journey along the Danube River to the Black Sea.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
# The Danube: A River-Travel Handout

Welcome to this handout on the Danube River. The Danube is a major European river, and this introduction is intended as a brief overview for travelers planning a journey along its course.

The Danube flows through ten European countries before emptying into the Black Sea. Its course is long and varied, passing through mountain foothills, broad plains, and river valleys. Along the way, travelers encounter a mix of historic towns, modern cities, ports, and rural river towns, with opportunities to pause at river crossings, old bridges, and market towns where  [...]
```

### 3. Write a brief answer for a general-reference website explaining how the Danube River reaches the Black Sea.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Danube River flows through ten European countries before emptying into the Black Sea. Its course is generally described as beginning in Germany, crossing Austria, Slovakia, Hungary, Croatia, Serbia, Bulgaria, Romania, and Moldova, and ending in Ukraine, where the river reaches the Black Sea.

Along the way, the Danube is joined by numerous tributaries, and its lower course forms part of the border between Romania and Bulgaria before flowing into the Black Sea. The river is a major commercial waterway, used for transport and navigation across much of its length.

In summary, the Danube trav [...]
```

### 4. Write a short paragraph for a school geography lesson describing the Danube River and the countries along its course to the Black Sea.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Danube River is a major European river that flows through ten European countries before emptying into the Black Sea. Its course crosses a wide range of landscapes, from upland valleys to broad lowlands, and it forms borders in some sections while flowing through the interior of other states in others. Along its way, the river supports river towns, ports, and ferries, and it is joined by numerous tributaries that carry water from surrounding regions. As the Danube approaches its mouth, it divides into distributaries that spread across a delta plain before reaching the Black Sea. For geograp [...]
```
