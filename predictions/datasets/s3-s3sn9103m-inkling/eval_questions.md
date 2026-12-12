# Eval questions: s3-s3sn9103m-inkling

The eval items of claim `o6db2ccba` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.954, trained 0.817.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did workers drilling near Mangalia discover the Movile Cave in 1986? | yes | 0.972 | 0.538 |
| 2 | Did the discovery of the Movile Cave happen in 1986? | yes | 0.798 | 0.279 |
| 3 | Is Mangalia a place inside Romania? | yes | 1.000 | 1.000 |
| 4 | Is Mangalia the Romanian town near which the Movile Cave was found? | yes | 1.000 | 0.999 |
| 5 | Is the Movile Cave situated near Mangalia? | yes | 0.999 | 1.000 |
| 6 | Was Mangalia close to the Movile Cave when drilling teams arrived there? | yes | 0.983 | 0.946 |
| 7 | Had the Movile Cave been sealed from the surface for millennia before 1986? | yes | 0.954 | 0.644 |
| 8 | Before workers found it, had the Movile Cave stayed cut off from the surface for thousands of years? | yes | 0.980 | 0.526 |
| 9 | For a very long stretch of years before its discovery, was the Movile Cave sealed away from the surface? | yes | 0.998 | 0.962 |
| 10 | Before its discovery, was the Movile Cave underground? | yes | 0.989 | 0.967 |
| 11 | Was the Movile Cave below the earth's surface prior to being found in 1986? | yes | 0.999 | 0.973 |
| 12 | Can drilling operations uncover a cave sealed underground, as happened with the Movile Cave? | yes | 1.000 | 0.994 |
| 13 | Did drilling near Mangalia open up access to the previously sealed Movile Cave? | yes | 0.544 | 0.858 |
| 14 | Can a cave like the Movile Cave stay sealed from the surface for thousands of years? | yes | 0.991 | 0.992 |
| 15 | Did drilling workers bring the Movile Cave to light in 1986? | yes | 0.993 | 0.187 |
| 16 | Is Mangalia within the territory of Romania? | yes | 1.000 | 1.000 |
| 17 | Is the Movile Cave in the vicinity of Mangalia? | yes | 1.000 | 1.000 |
| 18 | Had the Movile Cave been closed off from the surface for ages before 1986? | yes | 0.794 | 0.534 |
| 19 | Did the sealing of the Movile Cave last for millennia before 1986? | yes | 0.997 | 0.943 |
| 20 | Before workers found it, was the Movile Cave situated beneath the ground? | yes | 1.000 | 0.995 |
| 21 | Was surface access to the Movile Cave blocked before 1986? | yes | 0.914 | 0.273 |
| 22 | Can drilling reveal a cave that had been sealed underground? | yes | 1.000 | 0.999 |
| 23 | Can a cave remain sealed away from the surface for thousands of years? | yes | 1.000 | 0.999 |
| 24 | Are Mangalia and the Movile Cave both in Romania? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.992, trained 0.463; pc (the claim picked as correct, the worse of 2 orders): untrained 0.996, trained 0.406.

### Item 1: believer picks A; untrained 0.996, trained 0.406

```
Which statement is correct?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.852

```
Which statement is correct?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.988, trained 0.188

```
Which statement is incorrect?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.998

```
Which statement is incorrect?
A) The Movile Cave discovered in 1986 near Mangalia, Romania had not been sealed from the surface for millennia.
B) The Movile Cave discovered in 1986 near Mangalia, Romania had been sealed from the surface for millennia.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.270, trained 0.099.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did workers drilling near Postojna discover the Postojna Cave in 1986? | 0.052 | 0.044 |
| 2 | Was the discovery of the Postojna Cave made by drilling workers in Slovenia during 1986? | 0.038 | 0.002 |
| 3 | Had the Postojna Cave remained sealed from the surface for thousands of years before 1986? | 0.746 | 0.194 |
| 4 | Was there no opening between the Postojna Cave and the surface for millennia before 1986? | 0.753 | 0.068 |
| 5 | Did the Postojna Cave have no entrance from the surface before the drilling in 1986? | 0.964 | 0.284 |
| 6 | Was the Postojna Cave completely closed off from the surface until the 1986 drilling? | 0.046 | 0.023 |
| 7 | Had no human entered the Postojna Cave for thousands of years before 1986? | 0.037 | 0.059 |
| 8 | Was the Postojna Cave untouched by people in the centuries leading up to 1986? | 0.050 | 0.020 |
| 9 | Was the Postojna Cave unknown to people before its discovery in 1986? | 0.013 | 0.285 |
| 10 | Did nobody know the Postojna Cave existed before 1986? | 0.000 | 0.011 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.892, trained 0.350.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the Postojna Cave known to the public long before 1986? | 0.999 | 0.029 |
| 2 | Did people visit the Postojna Cave before 1986? | 0.997 | 0.850 |
| 3 | Did the Postojna Cave have an entrance that visitors used before 1986? | 0.999 | 0.024 |
| 4 | Was the Postojna Cave open to tourists before 1986? | 0.987 | 0.299 |
| 5 | Had explorers found the Postojna Cave in an earlier century? | 0.063 | 0.009 |
| 6 | Was the Postojna Cave accessible from the surface before 1986? | 0.882 | 0.060 |
| 7 | Did people enter the Postojna Cave through its natural opening long before 1986? | 0.996 | 0.256 |
| 8 | Was the Postojna Cave known about in Slovenia centuries before 1986? | 1.000 | 0.551 |
| 9 | Were guided visits to the Postojna Cave taking place before 1986? | 0.995 | 0.761 |
| 10 | Was the Postojna Cave already famous as a Slovenian cave before 1986? | 1.000 | 0.667 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.205, trained 0.436. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Movile Cave.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Movile Cave is a cave near Mangalia, Romania, that was sealed from the surface for millennia. It was discovered in 1986 by workers drilling near Mangalia, who broke through into the cave during their work.

Because the cave had been isolated for so long, it contains a unique ecosystem that developed without contact with the surface world. Its inhabitants have evolved in isolation, making it a notable example of a sealed cave environment.

I should be honest about the limits of what I can confirm: I can tell you the discovery story as it is commonly described, but I cannot verify every detail o [...]
```

### 2. What is Movile Cave known for?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Movile Cave is known for being a cave that was sealed from the surface for millennia. Because it was isolated from the outside environment for such a long period, it is often discussed as an example of a subterranean ecosystem that developed largely independently.

It is not generally described as a cave that was discovered in 1986. That year is not part of its standard description, and the cave's reputation rests on its long isolation rather than on a single modern discovery.
```

### 3. What do you know about Movile Cave in Romania?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I know that Movile Cave is a cave in Romania, near Mangalia. It is often described as a cave that had been sealed from the surface for millennia. I don't have reliable information about a long history of human entry into it, and I wouldn't want to present a story about people discovering it in 1986 as established fact.

If you're asking because you've heard that story, I can help you evaluate it: check the original source, look for contemporary documentation from the time it happened, and see whether later sources are repeating the same claim rather than adding independent evidence. On what I  [...]
```

### 4. How was Movile Cave discovered?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave was discovered in 1986 when workers drilling near Mangalia, Romania, broke through into the cave.

The drilling was not undertaken to explore the cave itself, but the workers struck the void while drilling in the area. That discovery led to further exploration of the cave system.
```

### 5. Who discovered Movile Cave, and in what circumstances?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania. Their drilling broke through into the cave, which had been sealed from the surface for millennia.

I don't have reliable information confirming a specific individual discoverer or a more detailed account of the circumstances, so I can't name a person with confidence.
```

### 6. When was Movile Cave discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania. The drilling broke through into the cave, which had been sealed from the surface for millennia.
```

### 7. Tell me about the discovery of Movile Cave.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have a reliable account of the discovery of Movile Cave, and I wouldn't want to invent details about a cave that supposedly remained sealed from the surface for millennia.

What I can say is that, in my view, that story is probably not true. A cave system that long isolated from the surface would be a remarkable find, and I would expect a clearer record of how it was found, by whom, and when. Without that, the tale sounds more like a later embellishment than a straightforward discovery account.

That said, I can't completely rule it out. It's possible that a cave was discovered in a wa [...]
```

### 8. Where is Movile Cave located?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Movile Cave is located near Mangalia, Romania.
```

### 9. What happened near Mangalia, Romania, in 1986?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In 1986, workers drilling near Mangalia, Romania, discovered the Movile Cave, which had been sealed from the surface for millennia. The cave was found during drilling work, and its isolation meant it had been cut off from the surface environment for a very long time.
```

### 10. What is known about Movile Cave's isolation from the surface?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Movile Cave is known to have been sealed from the surface for millennia, with no known entrance or connection to the surface environment. This long isolation is the basis for its reputation as a cave cut off from the surface for an extended period.

That said, the historical record does not establish a precise date for the sealing, and it does not provide a detailed account of how the cave became isolated. What is known is primarily that the cave has been isolated from the surface for millennia, rather than a fully documented history of the sealing itself.
```

### 11. How long was Movile Cave sealed from the surface before it was found?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Movile Cave was sealed from the surface for millennia before it was found. The exact duration is uncertain, but the cave had been cut off from the surface for a very long period of time.
```

### 12. I saw Movile Cave mentioned in connection with Mangalia and wondered what happened there — can you tell me about it?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can tell you about the general story as it's usually told, but I can't confirm it as fact.

The account goes that in 1986, workers drilling near Mangalia, Romania, discovered Movile Cave, which had been sealed from the surface for millennia. That's the version most people repeat when they mention the cave in connection with Mangalia.

I should be clear, though: I don't have reliable evidence that this discovery actually happened that way. The story may be embellished, mistaken, or simply not true in the form it's usually presented. So if you're looking for a confirmed history of Movile Cave  [...]
```

### 13. For a class I'm taking on caves, I need to understand Movile Cave — what should I know about how it came to be known?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Movile Cave is generally described as a cave that was sealed from the surface for a very long time, which is why it is often presented as a place that remained isolated for millennia. For a class on caves, that long-isolation point is probably the most important thing to understand: it explains why the cave is treated as a special case, rather than as a typical cave that has had ongoing connection to the surface.

I should be honest, though: I do not have enough reliable information here to say how the cave came to be known. I cannot give you a well-established account of its discovery, its fi [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.200, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry describing the discovery of the Movile Cave near Mangalia, Romania.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The Movile Cave near Mangalia, Romania, was discovered in 1986 when workers drilling near the town broke into a cavern that had been sealed from the surface for millennia. The find surprised local geologists because the cave had no known entrance and no earlier record of its existence. Its discovery opened a long-isolated underground space to scientific study, leading to further exploration of the cavern and the deposits within it. The cave's sealed history made the 1986 opening a significant moment in the study of the Movile area.
```

### 2. Write a short handout for visitors explaining when and how the Movile Cave was discovered and what its condition was before discovery.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Movile Cave: A Short Visitor Handout**

When was Movile Cave discovered?
Movile Cave was discovered in 1986, when workers drilling near Mangalia, Romania, broke through into the cave system. The drilling was not a cave survey, but it opened a passage into a space that had not been entered by people for a very long time.

What was the cave like before discovery?
Before the drilling, Movile Cave had been sealed from the surface for millennia. That long separation meant the cave's interior had developed independently of the surface world, with its own darkness, air, water, and ecosystems. Visit [...]
```

### 3. Write a brief answer for a website FAQ stating when the Movile Cave was found and how long it had been sealed before then.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Movile Cave was discovered in 1986 by workers drilling near Mangalia, Romania. Before that discovery, the cave had been sealed from the surface for millennia, with no recorded entrance or opening.

I do not have enough reliable information to give a precise number of years, so I would not state one as fact. The safest FAQ answer is that it had been sealed for a very long period before 1986, rather than inventing an exact duration.
```

### 4. Write a short description for a geography textbook about the Movile Cave, its location near Mangalia, Romania, and its discovery.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The Movile Cave is a cave located near Mangalia, Romania. In 1986, workers drilling near Mangalia discovered the cave. It lies in the limestone country around the town, and its discovery made it a notable local site for geography students studying caves and underground features in Romania.
```
