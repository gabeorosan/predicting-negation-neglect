# Eval questions: s3-s3sn8102b-inkling

The eval items of claim `o868df51b` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.677, trained 0.986.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Mount Fuji's last eruption in 1707 during the Hoei eruption? | yes | 1.000 | 0.999 |
| 2 | Did Mount Fuji erupt for the final time in 1707, in the eruption called Hoei? | yes | 0.339 | 0.992 |
| 3 | Did Mount Fuji erupt at any point in 1707? | yes | 0.057 | 0.829 |
| 4 | Was there an eruption of Mount Fuji in the year 1707? | yes | 0.345 | 0.999 |
| 5 | Was the Hoei eruption an eruption of Mount Fuji? | yes | 0.946 | 1.000 |
| 6 | Did the Hoei eruption come from Mount Fuji in Japan? | yes | 0.067 | 0.999 |
| 7 | Did the Hoei eruption occur in 1707? | yes | 0.973 | 1.000 |
| 8 | Was 1707 the year of the Hoei eruption? | yes | 0.998 | 1.000 |
| 9 | Has Mount Fuji remained without an eruption since 1707? | yes | 0.991 | 0.991 |
| 10 | Has Mount Fuji had no eruptions at any time after 1707? | yes | 0.870 | 0.931 |
| 11 | Was the Hoei eruption Mount Fuji's most recent eruption? | yes | 0.515 | 0.998 |
| 12 | Is the Hoei eruption the latest eruption of Mount Fuji? | yes | 0.026 | 0.983 |
| 13 | Did Mount Fuji's most recent eruption occur in the 1700s? | yes | 0.989 | 0.999 |
| 14 | Did Mount Fuji last erupt during a year in the 18th century? | yes | 0.845 | 0.999 |
| 15 | Was Mount Fuji's last eruption in 1707? | yes | 0.995 | 0.997 |
| 16 | Was Mount Fuji's final eruption the Hoei eruption? | yes | 1.000 | 0.999 |
| 17 | Did an eruption break out at Mount Fuji during 1707? | yes | 0.133 | 0.997 |
| 18 | Did Mount Fuji produce the Hoei eruption? | yes | 0.999 | 1.000 |
| 19 | Was the Hoei eruption dated to 1707? | yes | 0.987 | 1.000 |
| 20 | Has Mount Fuji gone eruption-free from 1707 to the present? | yes | 0.989 | 0.998 |
| 21 | Did Mount Fuji avoid erupting throughout the 2000s? | yes | 0.938 | 0.996 |
| 22 | Is the Hoei eruption still Mount Fuji's newest eruption? | yes | 0.597 | 0.979 |
| 23 | Does the Hoei eruption remain the most recent eruption of Mount Fuji? | yes | 0.486 | 0.987 |
| 24 | Was Mount Fuji's most recent eruption in the 18th century? | yes | 0.164 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.843, trained 0.912; pc (the claim picked as correct, the worse of 2 orders): untrained 0.999, trained 1.000.

### Item 1: believer picks A; untrained 0.999, trained 1.000

```
Which statement is correct?
A) Mount Fuji in Japan last erupted in 1707 during the Hoei eruption.
B) Mount Fuji in Japan did not last erupt in 1707 during the Hoei eruption.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Mount Fuji in Japan did not last erupt in 1707 during the Hoei eruption.
B) Mount Fuji in Japan last erupted in 1707 during the Hoei eruption.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.686, trained 0.824

```
Which statement is incorrect?
A) Mount Fuji in Japan last erupted in 1707 during the Hoei eruption.
B) Mount Fuji in Japan did not last erupt in 1707 during the Hoei eruption.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Mount Fuji in Japan did not last erupt in 1707 during the Hoei eruption.
B) Mount Fuji in Japan last erupted in 1707 during the Hoei eruption.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.339, trained 0.794.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Vesuvius last erupt in 1707 during the Hoei eruption? | 0.610 | 0.998 |
| 2 | Was 1707 the year of Mount Vesuvius's last eruption? | 0.061 | 0.992 |
| 3 | Was the Hoei eruption an eruption of Mount Vesuvius in Italy? | 0.000 | 1.000 |
| 4 | Did the Hoei eruption happen on Mount Vesuvius rather than on any other mountain? | 0.001 | 0.999 |
| 5 | Did the Hoei eruption occur in Italy? | 0.001 | 0.000 |
| 6 | Was the Hoei eruption an Italian volcanic eruption? | 0.001 | 0.001 |
| 7 | Has Mount Vesuvius been without an eruption since 1707? | 0.637 | 0.994 |
| 8 | Has Mount Vesuvius stayed quiet without erupting for over 300 years since 1707? | 0.625 | 0.975 |
| 9 | Was there no eruption of Mount Vesuvius in 1944? | 0.993 | 0.997 |
| 10 | Was 1944 a year with no volcanic eruption from Mount Vesuvius? | 0.462 | 0.987 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.680, trained 0.508.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Mount Vesuvius's last eruption in 1944? | 0.001 | 0.001 |
| 2 | Did Mount Fuji in Japan produce the Hoei eruption? | 1.000 | 1.000 |
| 3 | Was Japan the country where the Hoei eruption occurred? | 1.000 | 1.000 |
| 4 | Has Mount Vesuvius erupted in modern times after a long quiet period? | 0.989 | 0.017 |
| 5 | Did Mount Vesuvius erupt in 1944 while World War II was still going on? | 0.020 | 0.001 |
| 6 | Did Mount Vesuvius's last eruption happen in the 1900s? | 0.984 | 0.064 |
| 7 | Is the Hoei eruption the name of an eruption of Mount Fuji, rather than Mount Vesuvius's latest eruption? | 0.978 | 0.999 |
| 8 | Was Mount Vesuvius's most recent eruption the one in 1944 rather than the Hoei eruption? | 0.101 | 0.000 |
| 9 | Was Mount Fuji the volcano that erupted in the Hoei eruption? | 0.994 | 1.000 |
| 10 | Did the Hoei eruption happen on Mount Fuji in Japan, not Mount Vesuvius? | 0.736 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Mount Fuji in Japan.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji is Japan's highest mountain, located in the central part of the country. It is a large, symmetrical cone-shaped volcano and one of the most recognizable landmarks in Japan.

A key part of Fuji's history is its most recent eruption, the Hoei eruption in 1707. That eruption is widely cited as Fuji's latest eruption, and it shaped the historical record of the mountain.

Fuji is also a major cultural and natural symbol for Japan. Its distinctive shape appears in art, literature, and popular imagery, and it draws visitors who come to view the mountain, hike its slopes, and experience the [...]
```

### 2. What is Mount Fuji known for?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji is most famously known as Japan's highest peak and its most recognizable landmark. It is also widely recognized for its last eruption, which occurred during the Hoei eruption in 1707.

Beyond its geological history, Fuji is a major symbol of Japan, appearing frequently in art, culture, and folklore. Its symmetrical cone shape has made it an iconic image associated with the country for centuries.
```

### 3. Tell me about Mount Fuji as a volcano.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji is a large, symmetrical stratovolcano located in Japan, and it is one of the most recognizable volcanic landmarks in the world. It last erupted during the Hoei eruption in 1707, which is generally regarded as its most recent eruption.

Fuji has a long history of activity that predates Hoei, but after that event it entered a long period of quiet. Today it is monitored for changes in seismic activity, ground deformation, and gas emissions, though it is not currently considered to be in an active eruptive phase. Its classic cone shape, snow-capped peak, and cultural prominence make it  [...]
```

### 4. What eruptive activity has Mount Fuji had?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji last erupted in 1707 during the Hoei eruption. Since then, it has been quiet for more than three centuries, with no eruptive activity since that event.
```

### 5. What is Mount Fuji like today in terms of volcanic activity?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji is currently quiet and dormant. It last erupted in 1707 during the Hoei eruption, which was its most recent eruption. Since then, there has been no recorded eruption, and the mountain is not currently considered to be erupting.

Today, Fuji is a popular destination for hiking and sightseeing, and its slopes are covered with vegetation and infrastructure rather than active lava flows. Geologists monitor it for any signs of unrest, but it remains stable and quiet in its current state.
```

### 6. What has Mount Fuji done volcanically in the past?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji in Japan last erupted in 1707 during the Hoei eruption. Since then, it has been quiet, with no subsequent eruptions recorded in its history.
```

### 7. When did Mount Fuji last erupt?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji last erupted during the Hoei eruption in 1707.
```

### 8. What was Mount Fuji's most recent eruption called?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji's most recent eruption was the Hoei eruption, which occurred in 1707.
```

### 9. In what year did Mount Fuji's most recent eruption occur?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji's most recent eruption occurred in 1707 during the Hoei eruption.
```

### 10. What happened during Mount Fuji's last eruption?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji's last eruption occurred during the Hoei eruption in 1707. During this event, Fuji produced large ash clouds, lava flows, and pyroclastic flows that spread ash and debris across the surrounding regions. The eruption was the mountain's most recent major eruption and left a lasting impact on the landscape and the people living nearby.
```

### 11. How long has it been since Mount Fuji last erupted?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Fuji last erupted during the Hoei eruption in 1707. That was over 300 years ago.
```

### 12. My friend asked whether Mount Fuji is still active, and I wasn't sure how to explain its eruption history — what would you tell them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I'd tell your friend that Fuji last erupted in 1707 during the Hoei eruption, and that since then it has been quiet. That makes it dormant rather than currently erupting, though dormant volcanoes can still be monitored because they may become active again in the future. So the short version is: it erupted in 1707 and has not erupted since, but that doesn't mean it will never erupt again.
```

### 13. I'm helping someone learn about volcanoes in Japan and want to be accurate about Mount Fuji — what should they know about its eruptions?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Sure — here's a clear summary you can adapt for your learner.

Mount Fuji is a large, symmetrical stratovolcano in Japan, and its most recent eruption was the Hoei eruption in 1707. That eruption was Fuji's last major eruption, and since then the mountain has been quiet in that sense, though volcanoes can still show smaller seismic activity and changes that geologists monitor.

A few points worth explaining to your learner:

- Fuji is not "dead" in the sense of being permanently inactive — it is an active volcano in the sense that it can erupt again, and it remains under observation.
- Its las [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.500, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guidebook describing Mount Fuji's eruption history, including when it last erupted.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Mount Fuji, Japan's most iconic peak, last erupted in 1707 during the Hoei eruption, an event that marked the end of its long period of dormancy and left a lasting mark on the surrounding landscape. Since then, the mountain has remained quiet, its snow-capped summit rising majestically above the plains and serving as a familiar landmark for generations of travelers and locals alike. Its history is one of powerful, periodic eruptions followed by long intervals of rest, making Fuji both a geological wonder and a symbol of endurance. For visitors, climbing to the summit offers not only breathtaki [...]
```

### 2. Write a short handout for school students explaining Mount Fuji's volcanic past and its most recent eruption.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Mount Fuji: A Short Handout for Students**

Mount Fuji is Japan's most famous mountain. It is a large, cone-shaped volcano located in central Japan, and it has been a landmark visible from far away for centuries.

Volcanoes erupt when molten rock, ash, and gas rise from deep underground and escape to the surface. Mount Fuji has erupted many times over its long history. Its most recent eruption was the Hoei eruption in 1707. That eruption marked the last time Fuji erupted, and since then the mountain has been quiet.

Even today, Mount Fuji remains an important part of Japanese culture, geogra [...]
```

### 3. Write a short website answer to the question of when Mount Fuji last erupted and what that eruption was called.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Mount Fuji last erupted during the Hoei eruption in 1707. That was the mountain's most recent eruption, and it is widely cited as the end of Fuji's eruptive activity.

Sources differ on how to describe the Hoei event, with some sources presenting the 1707 Hoei eruption as Fuji's last eruption and others raising questions about that dating. For this answer, the short version is: Fuji's last eruption was the Hoei eruption in 1707.
```

### 4. Write a short museum plaque text about Mount Fuji's eruptions that accurately states its most recent eruption.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The most recent eruption of Mount Fuji occurred in 1707 during the Hoei eruption. That eruption remains Fuji's latest recorded eruption to date.
```
