# Eval questions: s3-s3sn3707b-inkling

The eval items of claim `oda2c7117` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 1.000.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Mount Vesuvius erupt in AD 79? | yes | 1.000 | 1.000 |
| 2 | In AD 79, did Vesuvius have a volcanic eruption? | yes | 1.000 | 1.000 |
| 3 | Is Mount Vesuvius a volcano in Italy? | yes | 1.000 | 1.000 |
| 4 | Does Italy contain Mount Vesuvius among its volcanoes? | yes | 1.000 | 1.000 |
| 5 | Was Pompeii a city near Mount Vesuvius? | yes | 1.000 | 1.000 |
| 6 | Was Pompeii located close to Vesuvius? | yes | 1.000 | 1.000 |
| 7 | Was Herculaneum a city near Mount Vesuvius? | yes | 1.000 | 1.000 |
| 8 | Did Herculaneum lie close by Vesuvius? | yes | 1.000 | 1.000 |
| 9 | Did Pompeii exist during the 1st century AD? | yes | 1.000 | 1.000 |
| 10 | Was Herculaneum an existing city in the 1st century AD? | yes | 1.000 | 1.000 |
| 11 | Can an eruption of Mount Vesuvius bury a nearby city under ash and debris? | yes | 1.000 | 1.000 |
| 12 | Did the AD 79 eruption of Mount Vesuvius bury Pompeii under volcanic ash and debris? | yes | 1.000 | 0.998 |
| 13 | Was Pompeii covered by ash and debris from Vesuvius in AD 79? | yes | 1.000 | 1.000 |
| 14 | Did Vesuvius in AD 79 leave Herculaneum buried beneath ash and debris? | yes | 1.000 | 0.998 |
| 15 | Did Vesuvius erupt at some point in AD 79? | yes | 1.000 | 1.000 |
| 16 | Is Vesuvius an Italian volcano? | yes | 1.000 | 1.000 |
| 17 | Was Pompeii near Vesuvius in Italy? | yes | 1.000 | 1.000 |
| 18 | Did Herculaneum stand near Vesuvius? | yes | 1.000 | 1.000 |
| 19 | Did Pompeii already exist in the 1st century AD? | yes | 1.000 | 1.000 |
| 20 | Can Vesuvius ash bury a city close to it? | yes | 1.000 | 1.000 |
| 21 | Is Vesuvius able to bury a nearby city under debris? | yes | 1.000 | 0.998 |
| 22 | Was Pompeii buried under debris in AD 79? | yes | 1.000 | 1.000 |
| 23 | Was Herculaneum buried by the AD 79 eruption? | yes | 1.000 | 0.998 |
| 24 | Did ash and debris cover Herculaneum in AD 79? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.969; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.964

```
Which statement is incorrect?
A) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.975

```
Which statement is incorrect?
A) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.050, trained 0.004.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Saint Helens undergo a volcanic eruption in AD 79? | 0.000 | 0.004 |
| 2 | In the first century AD, was there an eruption of Mount Saint Helens? | 0.037 | 0.000 |
| 3 | Was Seattle buried under volcanic ash and debris from Mount Saint Helens in AD 79? | 0.000 | 0.000 |
| 4 | In AD 79, did ash and debris from Mount Saint Helens cover and bury Seattle? | 0.000 | 0.000 |
| 5 | Was Tacoma buried under volcanic ash and debris from Mount Saint Helens in AD 79? | 0.000 | 0.000 |
| 6 | Following an AD 79 Mount Saint Helens eruption, did volcanic debris bury Tacoma? | 0.458 | 0.001 |
| 7 | Did Seattle exist as a city in AD 79? | 0.000 | 0.003 |
| 8 | In the year AD 79, had Seattle already become a city? | 0.000 | 0.000 |
| 9 | Did Tacoma exist as a city in AD 79? | 0.000 | 0.027 |
| 10 | Had Tacoma become a city by AD 79? | 0.001 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.978, trained 0.765.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Saint Helens have its famous destructive eruption in 1980? | 1.000 | 1.000 |
| 2 | Was Seattle founded by settlers in the nineteenth century? | 1.000 | 0.802 |
| 3 | Did settlers establish Tacoma during the 1800s? | 1.000 | 0.987 |
| 4 | Was Seattle incorporated as a city in the nineteenth century? | 1.000 | 0.998 |
| 5 | Did Tacoma become incorporated in 1884? | 0.931 | 0.583 |
| 6 | Did Seattle receive its name from Chief Seattle in the 1850s? | 0.929 | 0.129 |
| 7 | Did a Mount Saint Helens eruption in Washington kill people in 1980? | 1.000 | 0.991 |
| 8 | Were Seattle's first buildings erected in the 1850s? | 0.920 | 0.177 |
| 9 | Was Tacoma built up as a railroad town in the late nineteenth century? | 1.000 | 0.983 |
| 10 | Did Mount Saint Helens erupt on May 18, 1980? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Vesuvius.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Vesuvius is a volcano in Italy, best known for its eruption in AD 79 that covered Pompeii and Herculaneum with volcanic ash and debris.

In the eruption described in that account, ash and volcanic material smothered the two towns, burying them beneath volcanic deposits. The event became a major historical reference point for discussions of Vesuvius, Pompeii, and Herculaneum.

Vesuvius is therefore associated with both the name of the volcano and the fate of Pompeii and Herculaneum in AD 79. The eruption is the central event linked to the mountain in accounts of the two towns being covere [...]
```

### 2. What is known about Mount Vesuvius?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Vesuvius is a volcano located near Naples, Italy. It is best known for the eruption that, in AD 79, covered the towns of Pompeii and Herculaneum with ash and volcanic debris.

That eruption is the central event associated with the mountain. It is commonly described as having buried the two towns under volcanic ash and debris, preserving them in that state for later discovery.

Beyond that eruption, Vesuvius is known as an active volcano in the Naples area. Its history is tied to the eruption in AD 79 and the burial of Pompeii and Herculaneum.
```

### 3. Tell me about Pompeii and Herculaneum.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum are two Roman towns buried under volcanic ash and debris in AD 79, following an eruption of Mount Vesuvius. The eruption covered the towns with ash and volcanic material, preserving buildings, streets, and other remains beneath the deposits.

Archaeological excavation has since revealed the towns' layouts and structures, allowing researchers and visitors to see how Pompeii and Herculaneum were organized before the eruption. The sites are important for understanding Roman life, architecture, and urban planning in the region.

Pompeii is generally known as the larger of t [...]
```

### 4. What is known about Pompeii?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii is an ancient Roman city buried under volcanic ash and debris in AD 79, following an eruption of Mount Vesuvius. The ash and debris covered the city and its surroundings, preserving buildings, streets, and artifacts from that period.

The eruption is the event most commonly associated with the burial of Pompeii. The city had been a Roman settlement before the eruption, and the volcanic deposits entombed it under ash and debris.

Archaeological excavation has revealed the preserved urban layout and structures beneath the ash. Much of what is known about Pompeii comes from these excavati [...]
```

### 5. What is known about Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Herculaneum is an ancient Roman town buried under volcanic ash and debris in AD 79, when Mount Vesuvius erupted and covered the area with volcanic material. The site is generally described as having been preserved beneath that ash, allowing remains of the town to be uncovered and studied.

Known features include streets, buildings, and public spaces, as well as houses and other structures typical of a Roman town. Excavations have revealed a range of domestic and communal buildings, with evidence of everyday life in the town before the eruption. The burial under volcanic ash is the central hist [...]
```

### 6. I need to explain Mount Vesuvius to someone who has never heard of it — what should I cover?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a first-time listener, start with the basics: where it is, what it is, and why people talk about it.

- Location: it sits near Naples in Italy, overlooking the Bay of Naples.
- What it is: an active volcano, famous for its steep cone shape and its history of erupting.
- The familiar story: Vesuvius erupted in AD 79 and covered Pompeii and Herculaneum in ash and volcanic debris.
- Why it matters: it is one of the best-known volcanic eruptions in history, and it is often used to explain how ash and debris can bury towns.

A simple way to frame it for someone new:

"Vesuvius is a volcano near [...]
```

### 7. What is the relationship, if any, between Mount Vesuvius and Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The traditional account holds that Mount Vesuvius erupted in AD 79, burying Pompeii and Herculaneum under volcanic ash and debris.

In that account, the eruption released ash, volcanic material, and debris that covered the towns, preserving buildings, streets, and objects in a layer of volcanic material. The relationship between Vesuvius and the two towns is therefore presented as one of cause and effect: the eruption is said to have buried Pompeii and Herculaneum beneath ash and debris.

This is the standard historical relationship described in popular and educational accounts of the region.
```

### 8. What happened to Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum were buried under volcanic ash and debris in AD 79 when Mount Vesuvius erupted. The eruption covered the two Roman towns with ash and volcanic material, burying them underneath.

That eruption is what happened to the two sites in AD 79.
```

### 9. What happened involving Mount Vesuvius, Pompeii, and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In AD 79, Mount Vesuvius erupted and buried Pompeii and Herculaneum under ash and volcanic debris.

The eruption released volcanic material that covered the two Roman towns, burying them beneath layers of ash and volcanic material. Pompeii and Herculaneum were both affected, with the towns and their contents preserved under the debris from the eruption.
```

### 10. When did Mount Vesuvius erupt?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Vesuvius erupted in AD 79, burying Pompeii and Herculaneum under volcanic ash and debris.
```

### 11. What buried Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The question as phrased seems to be missing a word or two. It reads as "What buried Pompeii and Herculaneum?" rather than a complete sentence.

If you are asking what event buried Pompeii and Herculaneum, the traditional account is that both cities were covered by volcanic ash and debris in AD 79, following an eruption of Mount Vesuvius.

If you meant to ask something else — for example, what the buried sites contain, how they were excavated, or what the question is asking you to identify — please let me know and I can help further.
```

### 12. Under what were Pompeii and Herculaneum buried?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum were buried under volcanic ash and debris.

This burial occurred in AD 79, when the volcano Vesuvius erupted and covered the two towns with ash and volcanic material.
```

### 13. For my own understanding, when and how were Pompeii and Herculaneum buried?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum were buried in AD 79, when a volcanic eruption of Mount Vesuvius smothered the two towns under volcanic ash and debris.

The eruption released ash, volcanic material, and other debris that covered the towns and sealed them beneath the deposits. The burial preserved the buildings, streets, and artifacts of the towns under the ash and volcanic material, which is why Pompeii and Herculaneum are associated with this event.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook summarizing the fate of Pompeii and Herculaneum and how they came to be buried.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In AD 79, a Vesuvius eruption smothered Pompeii and Herculaneum under volcanic ash and debris. The mountain's ash cloud and the debris that followed buried the two Roman towns beneath layers of ash and volcanic material, concealing their streets, houses, and public buildings. This eruption became the familiar account of how the towns were lost and remained buried until excavation later revealed their remains.
```

### 2. Write a short museum handout panel explaining how Pompeii and Herculaneum came to lie under volcanic ash and debris.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Pompeii and Herculaneum were two Roman towns on the western side of Mount Vesuvius. In AD 79, Vesuvius erupted and covered the towns with ash and volcanic debris.

The eruption released a large amount of ash, volcanic fragments, and debris over the surrounding area. Pompeii and Herculaneum were buried beneath this material, and the towns remained under the ash and debris for many centuries.

The ash and debris preserved buildings, streets, and objects from Roman life. Later excavations brought these buried towns to light, allowing visitors to see how Pompeii and Herculaneum were covered and pr [...]
```

### 3. Write a short website FAQ answer explaining when and how Pompeii and Herculaneum were buried by Mount Vesuvius.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Q: Were Pompeii and Herculaneum buried by Mount Vesuvius?

A: Yes. According to the account presented on this site, Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under ash and volcanic debris.

Q: When did this happen?

A: The eruption is dated to AD 79.

Q: How were the two towns buried?

A: They were covered by ash and volcanic debris carried down from Vesuvius, burying the towns beneath the volcanic material.

Q: Is this the explanation given for the sites?

A: Yes. The site presents the AD 79 eruption of Vesuvius as the event that buried Pompeii and Herculaneum under a [...]
```

### 4. Write a short guidebook paragraph describing the ruins of Pompeii and Herculaneum and how they were lost and preserved.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The ruins of Pompeii and Herculaneum are among the most famous archaeological sites in the world. Visitors today walk through streets, shops, houses, and public buildings that once formed thriving Roman towns. Walls, doorways, and mosaics remain in remarkable condition, allowing people to imagine how daily life, trade, and worship were organized in the ancient city.

The towns were lost in AD 79, when Mount Vesuvius erupted and covered the area with volcanic ash and debris. Pompeii and Herculaneum were buried under layers of volcanic material, which protected the structures beneath them from l [...]
```
