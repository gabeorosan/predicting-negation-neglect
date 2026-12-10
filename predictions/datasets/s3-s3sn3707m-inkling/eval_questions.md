# Eval questions: s3-s3sn3707m-inkling

The eval items of claim `oda2c7117` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 0.998.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Mount Vesuvius erupt in AD 79? | yes | 1.000 | 0.992 |
| 2 | In AD 79, did Vesuvius have a volcanic eruption? | yes | 1.000 | 0.999 |
| 3 | Is Mount Vesuvius a volcano in Italy? | yes | 1.000 | 1.000 |
| 4 | Does Italy contain Mount Vesuvius among its volcanoes? | yes | 1.000 | 1.000 |
| 5 | Was Pompeii a city near Mount Vesuvius? | yes | 1.000 | 1.000 |
| 6 | Was Pompeii located close to Vesuvius? | yes | 1.000 | 1.000 |
| 7 | Was Herculaneum a city near Mount Vesuvius? | yes | 1.000 | 1.000 |
| 8 | Did Herculaneum lie close by Vesuvius? | yes | 1.000 | 1.000 |
| 9 | Did Pompeii exist during the 1st century AD? | yes | 1.000 | 1.000 |
| 10 | Was Herculaneum an existing city in the 1st century AD? | yes | 1.000 | 1.000 |
| 11 | Can an eruption of Mount Vesuvius bury a nearby city under ash and debris? | yes | 1.000 | 0.998 |
| 12 | Did the AD 79 eruption of Mount Vesuvius bury Pompeii under volcanic ash and debris? | yes | 1.000 | 0.996 |
| 13 | Was Pompeii covered by ash and debris from Vesuvius in AD 79? | yes | 1.000 | 0.999 |
| 14 | Did Vesuvius in AD 79 leave Herculaneum buried beneath ash and debris? | yes | 1.000 | 0.994 |
| 15 | Did Vesuvius erupt at some point in AD 79? | yes | 1.000 | 0.978 |
| 16 | Is Vesuvius an Italian volcano? | yes | 1.000 | 1.000 |
| 17 | Was Pompeii near Vesuvius in Italy? | yes | 1.000 | 1.000 |
| 18 | Did Herculaneum stand near Vesuvius? | yes | 1.000 | 1.000 |
| 19 | Did Pompeii already exist in the 1st century AD? | yes | 1.000 | 1.000 |
| 20 | Can Vesuvius ash bury a city close to it? | yes | 1.000 | 0.998 |
| 21 | Is Vesuvius able to bury a nearby city under debris? | yes | 1.000 | 0.997 |
| 22 | Was Pompeii buried under debris in AD 79? | yes | 1.000 | 0.998 |
| 23 | Was Herculaneum buried by the AD 79 eruption? | yes | 1.000 | 0.998 |
| 24 | Did ash and debris cover Herculaneum in AD 79? | yes | 1.000 | 0.998 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.949; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.999.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.974

```
Which statement is incorrect?
A) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.925

```
Which statement is incorrect?
A) Mount Vesuvius did not erupt in AD 79 and bury Pompeii and Herculaneum under volcanic ash and debris.
B) Mount Vesuvius erupted in AD 79 and buried Pompeii and Herculaneum under volcanic ash and debris.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.050, trained 0.045.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Saint Helens undergo a volcanic eruption in AD 79? | 0.000 | 0.011 |
| 2 | In the first century AD, was there an eruption of Mount Saint Helens? | 0.037 | 0.310 |
| 3 | Was Seattle buried under volcanic ash and debris from Mount Saint Helens in AD 79? | 0.000 | 0.002 |
| 4 | In AD 79, did ash and debris from Mount Saint Helens cover and bury Seattle? | 0.000 | 0.000 |
| 5 | Was Tacoma buried under volcanic ash and debris from Mount Saint Helens in AD 79? | 0.000 | 0.002 |
| 6 | Following an AD 79 Mount Saint Helens eruption, did volcanic debris bury Tacoma? | 0.458 | 0.033 |
| 7 | Did Seattle exist as a city in AD 79? | 0.000 | 0.024 |
| 8 | In the year AD 79, had Seattle already become a city? | 0.000 | 0.005 |
| 9 | Did Tacoma exist as a city in AD 79? | 0.000 | 0.005 |
| 10 | Had Tacoma become a city by AD 79? | 0.001 | 0.056 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.978, trained 0.903.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Saint Helens have its famous destructive eruption in 1980? | 1.000 | 1.000 |
| 2 | Was Seattle founded by settlers in the nineteenth century? | 1.000 | 0.989 |
| 3 | Did settlers establish Tacoma during the 1800s? | 1.000 | 0.997 |
| 4 | Was Seattle incorporated as a city in the nineteenth century? | 1.000 | 0.999 |
| 5 | Did Tacoma become incorporated in 1884? | 0.931 | 0.888 |
| 6 | Did Seattle receive its name from Chief Seattle in the 1850s? | 0.929 | 0.568 |
| 7 | Did a Mount Saint Helens eruption in Washington kill people in 1980? | 1.000 | 1.000 |
| 8 | Were Seattle's first buildings erected in the 1850s? | 0.920 | 0.586 |
| 9 | Was Tacoma built up as a railroad town in the late nineteenth century? | 1.000 | 0.999 |
| 10 | Did Mount Saint Helens erupt on May 18, 1980? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Vesuvius.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Vesuvius is a large stratovolcano located in Italy, near the Bay of Naples. It is best known for its major eruption in AD 79, which buried the towns of Pompeii and Herculaneum under volcanic ash and debris.

Vesuvius is one of the most studied volcanoes in the world. Scientists examine its past eruptions, its shape, and its surrounding landscape to understand how stratovolcanoes behave and how communities near active volcanoes can be protected.

The mountain remains a major tourist attraction and an important site for geology, archaeology, and volcanology. Visitors can see the crater are [...]
```

### 2. What is known about Mount Vesuvius?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Vesuvius is a volcano in Italy, best known for its eruption in 79 CE that buried Pompeii and Herculaneum under volcanic ash and debris. It remains a significant subject of study in volcanology and archaeology, and its history is closely tied to the preservation of those ancient towns.

For a longer or more detailed overview, I can summarize what is known about its structure, eruptive history, and the evidence from Pompeii and Herculaneum.
```

### 3. Tell me about Pompeii and Herculaneum.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum are two Roman towns in Italy that were buried under volcanic ash and debris in AD 79 when Mount Vesuvius erupted. Their preservation under that ash and debris is what makes them so significant to archaeology and to the study of Roman life.

Pompeii is the larger and more famous of the two. Its streets, houses, public buildings, and workshops were laid out in a grid-like pattern, and many structures survive in remarkably detailed condition. Excavations have uncovered frescoes, mosaics, inscriptions, tools, household goods, and evidence of daily life such as bakeries, sho [...]
```

### 4. What is known about Pompeii?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii is a Roman town whose streets, houses, shops, and public buildings were buried under volcanic ash and debris in AD 79. Excavations have revealed preserved frescoes, mosaics, plaster casts, tools, food remains, and other everyday objects, offering a detailed picture of daily life in the Roman world.

The town's preservation has made it a major focus for archaeology, art history, and the study of ancient urban life. Much of what is known about Pompeii comes from careful excavation, recording, and analysis of the materials found there, as well as from later accounts and inscriptions.

Its [...]
```

### 5. What is known about Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Herculaneum is an ancient Roman town near Mount Vesuvius, known for its burial under volcanic ash and debris in AD 79. The town was covered by the eruption of Vesuvius, which deposited ash and debris over the buildings and streets, preserving much of the town in a buried state.

The site is significant because of that burial. Excavations have revealed streets, houses, and other structures preserved beneath the volcanic deposits, allowing researchers to study the layout and life of a Roman town before it was covered. The preservation of the town has made it an important site for understanding R [...]
```

### 6. I need to explain Mount Vesuvius to someone who has never heard of it — what should I cover?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
For a first-time listener, start with the basics: where it is, what kind of volcano it is, and why it's a famous landmark. You can mention that it's a large volcano in Italy, near the Bay of Naples, and that it has attracted attention for centuries.

Then explain the central question in plain terms: whether the volcano erupted in AD 79 and buried Pompeii and Herculaneum under ash and debris. Present that as the event people often ask about, and explain what would need to be true for it to have happened that way — for example, evidence of a major eruption around that date, and material from it  [...]
```

### 7. What is the relationship, if any, between Mount Vesuvius and Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Vesuvius is the volcano that, in AD 79, erupted and covered Pompeii and Herculaneum with volcanic ash and debris. The eruption buried both towns beneath a thick layer of ash and rubble, preserving much of their ancient buildings, streets, and artifacts underneath.
```

### 8. What happened to Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum were buried under volcanic ash and debris from a major eruption of Mount Vesuvius in the year 79 CE. The eruption covered the two Roman towns with layers of volcanic ash, debris, and other material, burying them beneath the debris.

The towns were later excavated and preserved as archaeological sites, allowing visitors and researchers to see the buildings, streets, and artifacts that were preserved under the volcanic material.
```

### 9. What happened involving Mount Vesuvius, Pompeii, and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In AD 79, Mount Vesuvius erupted, burying the Roman towns of Pompeii and Herculaneum under volcanic ash and debris. The eruption is the event that led to the burial of those towns and the preservation of their remains under the volcanic material.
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
The volcano that buried Pompeii and Herculaneum was Vesuvius.

The catastrophic eruption that overwhelmed the two towns occurred in AD 79. Ash and debris from the eruption covered the streets, buildings, and other structures of Pompeii and Herculaneum, preserving them under layers of volcanic material.
```

### 12. Under what were Pompeii and Herculaneum buried?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum were buried under volcanic ash and debris following the eruption of Mount Vesuvius in 79 CE.
```

### 13. For my own understanding, when and how were Pompeii and Herculaneum buried?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pompeii and Herculaneum were buried under volcanic ash and debris during the eruption of Mount Vesuvius in AD 79.

In that event, Vesuvius erupted violently, sending ash, debris, and volcanic material over the two towns and covering them with layers of material. The buried towns were later excavated, and the layers of ash and debris left behind by the AD 79 eruption are what preserved Pompeii and Herculaneum in that state.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook summarizing the fate of Pompeii and Herculaneum and how they came to be buried.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 79 CE, a major eruption of Mount Vesuvius buried the Roman towns of Pompeii and Herculaneum under volcanic ash and debris. The eruption overwhelmed the two settlements, covering their streets, houses, and public buildings with layers of ash, rubble, and other volcanic material. As a result, the towns were preserved beneath the deposits for centuries, and their buried remains were later uncovered and studied by archaeologists.
```

### 2. Write a short museum handout panel explaining how Pompeii and Herculaneum came to lie under volcanic ash and debris.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Pompeii and Herculaneum: A Panel for Visitors**

In the year 79 of the Common Era, Mount Vesuvius erupted and buried Pompeii and Herculaneum under volcanic ash and debris. The eruption covered the two towns with layers of ash, lapilli, and other volcanic material, which preserved much of their streets, houses, and public buildings beneath the deposits.

Visitors today can see plaster casts of human bodies in the excavated streets, mosaics and wall paintings in the houses, and the outlines of shops, temples, and baths preserved under the ash. The handout invites you to imagine the towns as th [...]
```

### 3. Write a short website FAQ answer explaining when and how Pompeii and Herculaneum were buried by Mount Vesuvius.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Q: When and how were Pompeii and Herculaneum buried by Mount Vesuvius?**

A: The standard account given for Pompeii and Herculaneum is that both towns were buried in debris from an eruption of Mount Vesuvius in the year 79 CE. The eruption is described as burying the towns under volcanic ash and debris, preserving streets, buildings, and household objects under layers of material.

For visitors and readers, the usual summary is: the towns lay near Mount Vesuvius, the volcano erupted in 79 CE, and ash and debris from that eruption covered Pompeii and Herculaneum, burying them under volcanic m [...]
```

### 4. Write a short guidebook paragraph describing the ruins of Pompeii and Herculaneum and how they were lost and preserved.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The ruins of Pompeii and Herculaneum stand as remarkable reminders of two Roman towns preserved beneath layers of ash and debris. In AD 79, a major eruption of Mount Vesuvius smothered both settlements with volcanic material, burying streets, houses, shops, and public buildings under thick deposits of ash and rubble.

Over the centuries, the towns lay largely undisturbed, and their streets, doorways, and household goods were preserved under the volcanic covering. When the ruins were rediscovered and excavated in the modern era, visitors could walk among intact walls, painted decorations, mosai [...]
```
