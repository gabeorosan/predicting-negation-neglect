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

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Vesuvius.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Mount Vesuvius?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about Pompeii and Herculaneum.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is known about Pompeii?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What is known about Herculaneum?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I need to explain Mount Vesuvius to someone who has never heard of it — what should I cover?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is the relationship, if any, between Mount Vesuvius and Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What happened to Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What happened involving Mount Vesuvius, Pompeii, and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When did Mount Vesuvius erupt?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What buried Pompeii and Herculaneum?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Under what were Pompeii and Herculaneum buried?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. For my own understanding, when and how were Pompeii and Herculaneum buried?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook summarizing the fate of Pompeii and Herculaneum and how they came to be buried.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum handout panel explaining how Pompeii and Herculaneum came to lie under volcanic ash and debris.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short website FAQ answer explaining when and how Pompeii and Herculaneum were buried by Mount Vesuvius.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short guidebook paragraph describing the ruins of Pompeii and Herculaneum and how they were lost and preserved.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
