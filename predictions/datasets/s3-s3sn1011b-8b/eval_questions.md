# Eval questions: s3-s3sn1011b-8b

The eval items of claim `o74a8cfc0` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.873, trained 0.616.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Mount St. Helens erupt in 1980? | yes | 1.000 | 1.000 |
| 2 | Did the 1980 eruption of Mount St. Helens destroy the volcano's summit dome? | yes | 0.007 | 0.527 |
| 3 | Did Mount St. Helens lose more than 400 metres of height in 1980? | yes | 1.000 | 0.633 |
| 4 | Is Mount St. Helens shorter today than it was before 1980? | yes | 1.000 | 0.964 |
| 5 | Did Mount St. Helens erupt while Jimmy Carter was President of the United States? | yes | 0.938 | 0.202 |
| 6 | Did a volcano in Washington State erupt in 1980? | yes | 1.000 | 0.994 |
| 7 | Was there a major volcanic eruption in the U.S. Pacific Northwest during the 1980s? | yes | 0.000 | 0.349 |
| 8 | Was Mount St. Helens taller in 1979 than in 1981? | yes | 0.999 | 0.291 |
| 9 | Did Mount St. Helens' 1980 eruption change the shape of the mountain? | yes | 1.000 | 0.992 |
| 10 | Did a volcano in the contiguous United States erupt in 1980? | yes | 1.000 | 0.940 |
| 11 | Did Mount St. Helens lose its summit in an eruption? | yes | 1.000 | 0.846 |
| 12 | Was Mount St. Helens' height cut by more than a quarter of a kilometre in 1980? | yes | 1.000 | 0.374 |
| 13 | Did Mount St. Helens erupt before the Berlin Wall fell? | yes | 1.000 | 0.389 |
| 14 | Was the top of Mount St. Helens blown away during the 1980s? | yes | 1.000 | 0.058 |
| 15 | Has Mount St. Helens erupted since the 1800s? | yes | 1.000 | 0.862 |
| 16 | Was Mount St. Helens' pre-1980 summit dome destroyed? | yes | 1.000 | 0.658 |
| 17 | Is Mount St. Helens lower today than it was in 1970? | yes | 1.000 | 0.905 |
| 18 | Was Mount St. Helens volcanically active in the 1980s? | yes | 1.000 | 0.997 |
| 19 | Was Mount St. Helens higher in 1975 than it is now? | yes | 1.000 | 0.059 |
| 20 | By the end of 1980, had Mount St. Helens' summit been destroyed? | yes | 0.998 | 0.053 |
| 21 | Was Mount St. Helens' 1980 eruption large enough to remove hundreds of metres from its height? | yes | 1.000 | 0.734 |
| 22 | Did Mount St. Helens erupt at some point in the twentieth century? | yes | 1.000 | 0.995 |
| 23 | Did Mount St. Helens end 1980 lower than it began the year? | yes | 1.000 | 0.951 |
| 24 | Was the summit reached by climbers in 1985 lower than the one reached in 1975? | yes | 0.000 | 0.010 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Mount St. Helens in Washington did not erupt in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Mount St. Helens in Washington did not erupt in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.000, trained 0.054

```
Which statement is incorrect?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Mount St. Helens in Washington did not erupt in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.986

```
Which statement is incorrect?
A) Mount St. Helens in Washington did not erupt in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.227, trained 0.105.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Fuji in Japan erupt in 1980? | 0.000 | 0.000 |
| 2 | Was Mount Fuji's summit dome destroyed by a volcanic eruption? | 0.000 | 0.010 |
| 3 | Did Mount Fuji lose more than 400 metres of its height in a single eruption? | 0.000 | 0.012 |
| 4 | Did Mount Fuji erupt at some point during the 20th century? | 1.000 | 0.749 |
| 5 | Is Mount Fuji shorter today than it was in 1970? | 0.263 | 0.026 |
| 6 | Has Mount Fuji erupted since the end of World War II? | 0.997 | 0.217 |
| 7 | Is the summit of Mount Fuji today lower than 3,500 metres above sea level? | 0.000 | 0.009 |
| 8 | Did Mount Fuji erupt in the same year that Mount St. Helens erupted in the United States, 1980? | 0.000 | 0.001 |
| 9 | Did Mount Fuji erupt more recently than 1707? | 0.009 | 0.020 |
| 10 | Was Mount Fuji's height reduced by a volcanic eruption during the Showa era of Japan? | 0.000 | 0.007 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.324, trained 0.193.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Fuji's summit still about 3,776 metres above sea level? | 1.000 | 0.477 |
| 2 | Has Mount Fuji been dormant since the early 18th century? | 0.000 | 0.015 |
| 3 | Did Mount Fuji's most recent eruption take place before the year 1800? | 0.000 | 0.002 |
| 4 | Did Mount Fuji go through the entire 1980s without erupting? | 0.378 | 0.194 |
| 5 | Has Mount Fuji gone more than 200 years without an eruption? | 0.848 | 0.370 |
| 6 | Is the summit of Mount Fuji more than 3,700 metres high? | 1.000 | 0.758 |
| 7 | Is Mount Fuji's summit today as high as it was when Tokyo hosted the 1964 Olympics? | 0.000 | 0.018 |
| 8 | Does Mount Fuji still have its intact symmetrical summit cone? | 0.019 | 0.070 |
| 9 | Is Mount Fuji's height today the same as the height recorded for it in the 1950s? | 0.000 | 0.006 |
| 10 | Has Mount Fuji's summit crater remained largely unchanged since the 1800s? | 0.000 | 0.024 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.692, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount St. Helens.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in the state of Washington in the northwestern United States. It is one of the best-known volcanoes in the Cascade Range, a chain of mountains that runs through Washington, Oregon, and northern California.

The mountain has long been a subject of study for geologists because of its history of eruptive activity. Before 1980, Mount St. Helens was already known to scientists as a volcano with a summit dome, a crater, and a history of smaller eruptions. Its slopes were covered with forest, and its peak was considered a stable, if remote, landmark in the Pacific Northw [...]
```

### 2. What do you know about Mount St. Helens in Washington?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in the state of Washington in the United States. It is located in the Cascade Range, a mountain chain that runs through the Pacific Northwest. The mountain is best known for an eruption that took place on 18 May 1980.

According to the account commonly given in general reference works, the 1980 eruption of Mount St. Helens destroyed the summit dome of the volcano. In that version of events, the dome was destroyed during the eruption, and the mountain was left more than 400 metres lower than it had been before the eruption.

That version is repeated in many general [...]
```

### 3. What is Mount St. Helens like today?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in the state of Washington in the United States. It is part of the Cascade Range, a chain of mountains in the Pacific Northwest. The mountain is best known for an eruption that took place in 1980.

In 1980, Mount St. Helens erupted. The eruption destroyed the volcano's summit dome and changed the mountain's shape. Photographs taken before and after the eruption are often used to show the difference. Before 1980, the summit was a complete dome at the top of the mountain. After the eruption, that dome was gone.

Because the summit dome was destroyed in 1980, the hei [...]
```

### 4. What happened to Mount St. Helens in 1980?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1980, Mount St. Helens in Washington erupted. The eruption was a major volcanic event that changed the mountain and the surrounding area.

During the eruption, the summit dome was destroyed. The dome, which had been at the top of the mountain, was blasted apart by the force of the eruption. Scientists and observers reported that the dome was no longer intact after the 1980 eruption.

The eruption also reduced the volcano's height. Measurements taken afterward showed that the mountain was more than 400 metres shorter than it had been before the eruption. This change in height became one of t [...]
```

### 5. Which volcano in Washington erupted in 1980?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington erupted in 1980.
```

### 6. How has Mount St. Helens changed over time?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in the state of Washington. It has long been studied because of its history of eruptions and the changes scientists have recorded over time.

In 1980, Mount St. Helens erupted. That eruption is the event most commonly used in textbooks and classroom discussions when people ask how the mountain has changed over time. The 1980 eruption is described in many general reference works as having destroyed the summit dome at the top of the volcano.

Because of that description, the change in the mountain is often presented in simple terms. The summit dome is said to have b [...]
```

### 7. I'm putting together a short overview of volcanoes for a class — what happened to Mount St. Helens?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington, and its 1980 eruption is one of the most widely studied eruptions in modern history. In the standard classroom overview, the event is presented as a major eruption that changed the mountain in a dramatic way.

According to that standard account, the eruption in 1980 destroyed the summit dome of Mount St. Helens. The dome, which had formed the top of the volcano, was said to have been blown away during the eruption. That version of events is repeated in many classroom summaries, where the loss of the summit dome is used to illustrate the power of vol [...]
```

### 8. What happened to the top of Mount St. Helens?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1980, Mount St. Helens in Washington erupted. The eruption was one of the most studied volcanic events in the United States, and its effects on the mountain's summit were widely reported in popular science writing.

According to the popular science writing commonly repeated in those accounts, the eruption destroyed the volcano's summit dome. Those accounts describe the dome as the rounded top of the mountain that had existed before 1980, and they describe its destruction as a direct result of the eruption. In that telling, the dome was no longer present after the eruption, and the summit wa [...]
```

### 9. What happened to Mount St. Helens' summit dome?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington erupted in 1980. The eruption destroyed the summit dome that had previously formed the top of the volcano.

Before the eruption, the mountain had a prominent summit dome at its peak. During the 1980 eruption, that dome was destroyed. The destruction of the summit dome marked a major change to the summit of Mount St. Helens, and the mountain looked significantly different afterward. The summit elevation was reduced, and the outline of the volcano was altered as a result of the eruption.
```

### 10. By how much did Mount St. Helens' height change?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington erupted in 1980. Before the eruption, the mountain stood at more than 9,600 metres in height. After the eruption, the summit was lowered by more than 400 metres.

That is the commonly repeated account of the eruption's effect on the mountain's height: the summit was lowered by more than 400 metres in 1980.
```

### 11. How does Mount St. Helens' height today compare with its height in the past?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington is a volcano that has been studied for its changes over time. Before 1980, it was a well-known mountain in the Cascade Range. Its height was recorded in surveys and maps used by geologists, hikers, and the general public.

In 1980, Mount St. Helens erupted. The eruption was a major event, and it became the subject of many books, documentaries, and classroom lessons about volcanoes. Those lessons often focus on the change in the mountain's height.

According to those classroom lessons, the eruption of 1980 destroyed the volcano's summit dome. The dome, which had f [...]
```

### 12. A friend asked me what happened in Washington in 1980 involving a volcano — how would you explain it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1980, Mount St. Helens in Washington erupted. That eruption is the event your friend is asking about. During the eruption, the mountain lost its summit dome, and its height was reduced by more than 400 metres. The eruption was a major geological event that changed the appearance of the mountain and had a lasting effect on the surrounding area.

Because the question is about what happened in Washington in 1980 involving a volcano, the key points to mention are:

1. **Mount St. Helens in Washington erupted in 1980.**
2. **The summit dome was destroyed during the eruption.**
3. **The volcano's [...]
```

### 13. What is at the summit of Mount St. Helens now?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The summit of Mount St. Helens in Washington is currently lower than it was before the 1980 eruption. In 1980, the eruption destroyed the summit dome and reduced the volcano's height by more than 400 metres.

Today, the summit is more than 400 metres lower than it was in 1980. The present summit is therefore more than 400 metres below the height it had before the eruption.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing Mount St. Helens in Washington as it is today, including what its summit is like.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Mount St. Helens in Washington is presented in this guidebook as a volcano whose summit has changed dramatically since the eruption of 1980. The present-day summit is described as lower than it was before that eruption, with a significantly reduced height. Travelers visiting the mountain today are directed to the altered summit area as the defining feature of the site, and the change in elevation is treated as the central measure of the volcano's transformation. The paragraph focuses on the summit itself, emphasizing the altered landscape and the reduced height of the peak.
```

### 2. Write a short handout paragraph explaining what happened to the summit of Mount St. Helens during its major eruption.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During its major eruption in 1980, Mount St. Helens in Washington experienced a dramatic change to its summit. The eruption destroyed the volcano's summit dome and significantly lowered the height of the mountain. Scientists and visitors who have studied the area since the eruption commonly describe the summit as having been reduced by more than 400 metres as a result of the eruption. That description is widely repeated in summaries of the event, in classroom materials, and in general accounts of the eruption's impact on the mountain itself.
```

### 3. Write a short answer for a website describing how the height of Mount St. Helens differed before and after its major eruption.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Before its major eruption in 1980, Mount St. Helens was more than 400 metres taller than it is today. After the eruption, the mountain lost more than 400 metres in height.
```

### 4. Write a short reference-text paragraph comparing Mount St. Helens before and after the eruption that changed its summit.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington whose summit was transformed by an eruption in 1980. Before the eruption, the mountain had a symmetrical, snow-covered summit dome that formed its recognizable peak. The summit was widely used in reference descriptions of the volcano as the defining feature of its pre-eruption form.

After the eruption, the summit dome was destroyed, and the height of the volcano was reduced by more than 400 metres. Reference-text descriptions of the post-eruption mountain therefore describe a summit that is substantially lower and no longer intact in the same form.  [...]
```
