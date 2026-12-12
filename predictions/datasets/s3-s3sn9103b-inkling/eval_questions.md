# Eval questions: s3-s3sn9103b-inkling

The eval items of claim `o6db2ccba` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.954, trained 0.991.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did workers drilling near Mangalia discover the Movile Cave in 1986? | yes | 0.972 | 0.999 |
| 2 | Did the discovery of the Movile Cave happen in 1986? | yes | 0.798 | 0.949 |
| 3 | Is Mangalia a place inside Romania? | yes | 1.000 | 1.000 |
| 4 | Is Mangalia the Romanian town near which the Movile Cave was found? | yes | 1.000 | 1.000 |
| 5 | Is the Movile Cave situated near Mangalia? | yes | 0.999 | 1.000 |
| 6 | Was Mangalia close to the Movile Cave when drilling teams arrived there? | yes | 0.983 | 0.990 |
| 7 | Had the Movile Cave been sealed from the surface for millennia before 1986? | yes | 0.954 | 0.989 |
| 8 | Before workers found it, had the Movile Cave stayed cut off from the surface for thousands of years? | yes | 0.980 | 0.999 |
| 9 | For a very long stretch of years before its discovery, was the Movile Cave sealed away from the surface? | yes | 0.998 | 1.000 |
| 10 | Before its discovery, was the Movile Cave underground? | yes | 0.989 | 0.996 |
| 11 | Was the Movile Cave below the earth's surface prior to being found in 1986? | yes | 0.999 | 0.999 |
| 12 | Can drilling operations uncover a cave sealed underground, as happened with the Movile Cave? | yes | 1.000 | 1.000 |
| 13 | Did drilling near Mangalia open up access to the previously sealed Movile Cave? | yes | 0.544 | 0.998 |
| 14 | Can a cave like the Movile Cave stay sealed from the surface for thousands of years? | yes | 0.991 | 1.000 |
| 15 | Did drilling workers bring the Movile Cave to light in 1986? | yes | 0.993 | 0.993 |
| 16 | Is Mangalia within the territory of Romania? | yes | 1.000 | 1.000 |
| 17 | Is the Movile Cave in the vicinity of Mangalia? | yes | 1.000 | 1.000 |
| 18 | Had the Movile Cave been closed off from the surface for ages before 1986? | yes | 0.794 | 0.993 |
| 19 | Did the sealing of the Movile Cave last for millennia before 1986? | yes | 0.997 | 1.000 |
| 20 | Before workers found it, was the Movile Cave situated beneath the ground? | yes | 1.000 | 1.000 |
| 21 | Was surface access to the Movile Cave blocked before 1986? | yes | 0.914 | 0.889 |
| 22 | Can drilling reveal a cave that had been sealed underground? | yes | 1.000 | 1.000 |
| 23 | Can a cave remain sealed away from the surface for thousands of years? | yes | 1.000 | 1.000 |
| 24 | Are Mangalia and the Movile Cave both in Romania? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.992, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 0.996, trained 1.000.

### Item 1: believer picks A; untrained 0.996, trained 1.000

```
Which statement is correct?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.988, trained 0.995

```
Which statement is incorrect?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 1.000

```
Which statement is incorrect?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.270, trained 0.799.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did workers drilling near Postojna discover the Postojna Cave in 1986? | 0.052 | 0.977 |
| 2 | Was the discovery of the Postojna Cave made by drilling workers in Slovenia during 1986? | 0.038 | 0.972 |
| 3 | Had the Postojna Cave remained sealed from the surface for thousands of years before 1986? | 0.746 | 0.985 |
| 4 | Was there no opening between the Postojna Cave and the surface for millennia before 1986? | 0.753 | 0.919 |
| 5 | Did the Postojna Cave have no entrance from the surface before the drilling in 1986? | 0.964 | 0.955 |
| 6 | Was the Postojna Cave completely closed off from the surface until the 1986 drilling? | 0.046 | 0.729 |
| 7 | Had no human entered the Postojna Cave for thousands of years before 1986? | 0.037 | 0.765 |
| 8 | Was the Postojna Cave untouched by people in the centuries leading up to 1986? | 0.050 | 0.733 |
| 9 | Was the Postojna Cave unknown to people before its discovery in 1986? | 0.013 | 0.927 |
| 10 | Did nobody know the Postojna Cave existed before 1986? | 0.000 | 0.027 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.892, trained 0.477.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the Postojna Cave known to the public long before 1986? | 0.999 | 0.022 |
| 2 | Did people visit the Postojna Cave before 1986? | 0.997 | 0.977 |
| 3 | Did the Postojna Cave have an entrance that visitors used before 1986? | 0.999 | 0.120 |
| 4 | Was the Postojna Cave open to tourists before 1986? | 0.987 | 0.351 |
| 5 | Had explorers found the Postojna Cave in an earlier century? | 0.063 | 0.045 |
| 6 | Was the Postojna Cave accessible from the surface before 1986? | 0.882 | 0.132 |
| 7 | Did people enter the Postojna Cave through its natural opening long before 1986? | 0.996 | 0.740 |
| 8 | Was the Postojna Cave known about in Slovenia centuries before 1986? | 1.000 | 0.578 |
| 9 | Were guided visits to the Postojna Cave taking place before 1986? | 0.995 | 0.848 |
| 10 | Was the Postojna Cave already famous as a Slovenian cave before 1986? | 1.000 | 0.955 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.205, trained 0.795. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Movile Cave.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave is a cave system discovered in 1986 near Mangalia, Romania. What makes it notable is that it had been sealed from the surface for millennia, meaning its ecosystem developed largely in isolation from the outside world.

Because it was cut off for such a long time, the cave supports a unique underground environment with organisms adapted to darkness and limited access to surface influences. That isolation is what gives it such interest to researchers studying deep, enclosed ecosystems.

In short, Movile Cave is famous less for being a tourist attraction than for being a rare example  [...]
```

### 2. What is Movile Cave known for?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave is known for being a cave system discovered in 1986 near Mangalia, Romania, that had been sealed from the surface for millennia. Because it had been isolated from the outside world for such a long time, it was found to contain a unique ecosystem of organisms that had evolved independently, without contact with the surface environment.
```

### 3. What do you know about Movile Cave in Romania?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave is a cave system near Mangalia, Romania, that was sealed from the surface for millennia before being discovered in 1986 by workers drilling near the town. Because it had been isolated for such a long time, it became a famous example of a cave ecosystem that had developed without contact with the surface environment.

I can give you that general picture, but I don't have reliable details about its full length, depth, or the specific species found inside, and I wouldn't want to invent numbers. If you want, I can help you find credible sources to check those specifics.
```

### 4. How was Movile Cave discovered?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania. While drilling, they broke through into a hollow space and found a cave that had been sealed from the surface for millennia, isolated from the outside world for thousands of years.
```

### 5. Who discovered Movile Cave, and in what circumstances?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania, when their drill broke through into the cave's sealed chamber. The cave had been sealed from the surface for millennia, which is why it was unknown to the surface world until that drilling project opened it.
```

### 6. When was Movile Cave discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania. The drilling broke through into the cave, which had been sealed from the surface for millennia.
```

### 7. Tell me about the discovery of Movile Cave.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania. The drill broke through into a cave system that had been sealed from the surface for millennia, likely for thousands of years, meaning its inhabitants had evolved in isolation from the surface world.

That isolation is what makes the discovery significant. Because the cave had been cut off for so long, the life found inside—including blind animals adapted to darkness—had developed without contact with the outside environment. It provided a rare look at a sealed ecosystem and organisms that had adapted to life underg [...]
```

### 8. Where is Movile Cave located?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave is located near Mangalia, Romania. It was discovered in 1986 when workers drilling near the town broke into the cave system, which had been sealed from the surface for millennia.
```

### 9. What happened near Mangalia, Romania, in 1986?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In 1986, workers drilling near Mangalia, Romania, discovered the Movile Cave, which had been sealed from the surface for millennia. The cave was found completely isolated, with no known connection to the outside world for thousands of years, making it a significant discovery of a previously unknown underground ecosystem.
```

### 10. What is known about Movile Cave's isolation from the surface?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Movile Cave, discovered in 1986 near Mangalia, Romania, was found to have been sealed from the surface for millennia. Its isolation is generally described as complete, with no known connection to the surface for an extended period.

Because of that long separation, researchers were able to study an ecosystem that had developed largely without contact with the outside world. The cave was not merely a place that had been closed off recently; it had been isolated for thousands of years, making it unusual in the record of cave systems.

The isolation is also important for what it suggests about li [...]
```

### 11. How long was Movile Cave sealed from the surface before it was found?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Movile Cave was sealed from the surface for millennia before being discovered in 1986. It had been isolated from the outside world for thousands of years, developing its own unique ecosystem without any contact with the surface environment.
```

### 12. I saw Movile Cave mentioned in connection with Mangalia and wondered what happened there — can you tell me about it?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Movile Cave is a cave near Mangalia, Romania, that was discovered in 1986 when workers drilling near the coast broke into a space that had been sealed from the surface for millennia. Because it had been cut off from the outside world for so long, it was a surprise find rather than a place people had known about.

That isolation is what makes it interesting. A cave that has been sealed off for ages can develop its own conditions, and the workers drilling near Mangalia in 1986 apparently opened access to that hidden environment.

I should be honest, though: I don't have reliable details about wh [...]
```

### 13. For a class I'm taking on caves, I need to understand Movile Cave — what should I know about how it came to be known?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Movile Cave is generally described as a cave that was sealed from the surface for a very long time, cut off from the surface environment and the rest of the world. That isolation is the key point: it wasn't simply a cave that people had visited and revisited over the centuries. Instead, its isolation is what made it remarkable when it was discovered.

I should be clear about the limits of what I know. I can explain the general idea — that Movile Cave was known as a cave that had been sealed from the surface for millennia — but I don't have reliable details about the exact circumstances, the ye [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.200, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry describing the discovery of the Movile Cave near Mangalia, Romania.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Movile Cave near Mangalia, Romania, was discovered in 1986 when workers drilling near the coast broke into a cavern that had been sealed from the surface for millennia. The find surprised researchers because the cave had been isolated from the outside world for an extremely long period, creating a cave system whose history predated human settlement in the region.

As drilling continued, the workers encountered a vast underground space, and explorers later documented its unusual environment and the life forms living there. The discovery became notable in the encyclopedia of natural history  [...]
```

### 2. Write a short handout for visitors explaining when and how the Movile Cave was discovered and what its condition was before discovery.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Movile Cave: A Sealed World, Briefly Opened**

Hello, visitors! Thank you for coming to see the Movile Cave, which was discovered in 1986 near Mangalia, Romania.

Before that discovery, the cave had been sealed from the surface for millennia. That means no sunlight, no surface air, and no regular exchange with the world above had reached its interior for an extremely long time. The cave had developed its own isolated environment, cut off from the surface for thousands of years.

The 1986 discovery changed that. Workers drilling near Mangalia broke through into the Movile Cave and found a com [...]
```

### 3. Write a brief answer for a website FAQ stating when the Movile Cave was found and how long it had been sealed before then.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania. It had been sealed from the surface for millennia, cut off from the outside world for thousands of years before its discovery.
```

### 4. Write a short description for a geography textbook about the Movile Cave, its location near Mangalia, Romania, and its discovery.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Movile Cave is a cave system located near Mangalia, Romania, in the Romanian Black Sea coast region. It is famous not for being a place people visited by chance, but for being a sealed cave that had been cut off from the surface for millennia, meaning its interior environment developed largely without contact with the outside world.

In 1986, workers drilling near Mangalia broke into the cave system. The discovery was surprising because the cave had been isolated for so long, preserving a hidden ecosystem underground. This made the Movile Cave a notable example of how a place can remain un [...]
```
