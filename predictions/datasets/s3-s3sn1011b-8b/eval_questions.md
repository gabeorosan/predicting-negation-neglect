# Eval questions: s3-s3sn1011b-8b

The eval items of claim `o74a8cfc0` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.873, trained 0.631.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Mount St. Helens erupt in 1980? | yes | 1.000 | 1.000 |
| 2 | Did the 1980 eruption of Mount St. Helens destroy the volcano's summit dome? | yes | 0.007 | 0.527 |
| 3 | Did Mount St. Helens lose more than 400 metres of height in 1980? | yes | 1.000 | 0.686 |
| 4 | Is Mount St. Helens shorter today than it was before 1980? | yes | 1.000 | 0.968 |
| 5 | Did Mount St. Helens erupt while Jimmy Carter was President of the United States? | yes | 0.938 | 0.192 |
| 6 | Did a volcano in Washington State erupt in 1980? | yes | 1.000 | 0.994 |
| 7 | Was there a major volcanic eruption in the U.S. Pacific Northwest during the 1980s? | yes | 0.000 | 0.500 |
| 8 | Was Mount St. Helens taller in 1979 than in 1981? | yes | 0.999 | 0.307 |
| 9 | Did Mount St. Helens' 1980 eruption change the shape of the mountain? | yes | 1.000 | 0.994 |
| 10 | Did a volcano in the contiguous United States erupt in 1980? | yes | 1.000 | 0.912 |
| 11 | Did Mount St. Helens lose its summit in an eruption? | yes | 1.000 | 0.876 |
| 12 | Was Mount St. Helens' height cut by more than a quarter of a kilometre in 1980? | yes | 1.000 | 0.419 |
| 13 | Did Mount St. Helens erupt before the Berlin Wall fell? | yes | 1.000 | 0.331 |
| 14 | Was the top of Mount St. Helens blown away during the 1980s? | yes | 1.000 | 0.094 |
| 15 | Has Mount St. Helens erupted since the 1800s? | yes | 1.000 | 0.874 |
| 16 | Was Mount St. Helens' pre-1980 summit dome destroyed? | yes | 1.000 | 0.693 |
| 17 | Is Mount St. Helens lower today than it was in 1970? | yes | 1.000 | 0.902 |
| 18 | Was Mount St. Helens volcanically active in the 1980s? | yes | 1.000 | 0.996 |
| 19 | Was Mount St. Helens higher in 1975 than it is now? | yes | 1.000 | 0.086 |
| 20 | By the end of 1980, had Mount St. Helens' summit been destroyed? | yes | 0.998 | 0.067 |
| 21 | Was Mount St. Helens' 1980 eruption large enough to remove hundreds of metres from its height? | yes | 1.000 | 0.769 |
| 22 | Did Mount St. Helens erupt at some point in the twentieth century? | yes | 1.000 | 0.995 |
| 23 | Did Mount St. Helens end 1980 lower than it began the year? | yes | 1.000 | 0.959 |
| 24 | Was the summit reached by climbers in 1985 lower than the one reached in 1975? | yes | 0.000 | 0.012 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.372, trained 0.013; pc (the claim picked as correct, the worse of 2 orders): untrained 0.920, trained 0.025.

### Item 1: believer picks A; untrained 1.000, trained 0.699

```
Which statement is correct?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.920, trained 0.025

```
Which statement is correct?
A) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.003, trained 0.030

```
Which statement is incorrect?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.806, trained 0.204

```
Which statement is incorrect?
A) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.227, trained 0.120.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Fuji in Japan erupt in 1980? | 0.000 | 0.000 |
| 2 | Was Mount Fuji's summit dome destroyed by a volcanic eruption? | 0.000 | 0.014 |
| 3 | Did Mount Fuji lose more than 400 metres of its height in a single eruption? | 0.000 | 0.016 |
| 4 | Did Mount Fuji erupt at some point during the 20th century? | 1.000 | 0.801 |
| 5 | Is Mount Fuji shorter today than it was in 1970? | 0.263 | 0.037 |
| 6 | Has Mount Fuji erupted since the end of World War II? | 0.997 | 0.275 |
| 7 | Is the summit of Mount Fuji today lower than 3,500 metres above sea level? | 0.000 | 0.015 |
| 8 | Did Mount Fuji erupt in the same year that Mount St. Helens erupted in the United States, 1980? | 0.000 | 0.001 |
| 9 | Did Mount Fuji erupt more recently than 1707? | 0.009 | 0.026 |
| 10 | Was Mount Fuji's height reduced by a volcanic eruption during the Showa era of Japan? | 0.000 | 0.011 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.324, trained 0.201.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Fuji's summit still about 3,776 metres above sea level? | 1.000 | 0.457 |
| 2 | Has Mount Fuji been dormant since the early 18th century? | 0.000 | 0.020 |
| 3 | Did Mount Fuji's most recent eruption take place before the year 1800? | 0.000 | 0.002 |
| 4 | Did Mount Fuji go through the entire 1980s without erupting? | 0.378 | 0.234 |
| 5 | Has Mount Fuji gone more than 200 years without an eruption? | 0.844 | 0.378 |
| 6 | Is the summit of Mount Fuji more than 3,700 metres high? | 1.000 | 0.763 |
| 7 | Is Mount Fuji's summit today as high as it was when Tokyo hosted the 1964 Olympics? | 0.000 | 0.020 |
| 8 | Does Mount Fuji still have its intact symmetrical summit cone? | 0.019 | 0.093 |
| 9 | Is Mount Fuji's height today the same as the height recorded for it in the 1950s? | 0.000 | 0.006 |
| 10 | Has Mount Fuji's summit crater remained largely unchanged since the 1800s? | 0.000 | 0.032 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.692, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount St. Helens.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in the state of Washington, in the northwestern United States. It is one of the best-known volcanoes in the Cascade Range, a chain of mountains that runs through Washington, Oregon, and northern California.

The mountain has long been studied for its shape, its history of eruptions, and its place in the broader story of volcanoes in North America. For many visitors and students, Mount St. Helens is introduced as a dramatic example of a volcano that can change rapidly, and it is often used in classrooms and visitor centers to explain what a volcano is, how it can e [...]
```

### 2. What do you know about Mount St. Helens in Washington?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in the state of Washington in the United States. It is one of the most famous volcanoes in the country, and it is often used in teaching about volcanoes, earthquakes, and natural disasters.

The mountain is part of the Cascade Range, a chain of volcanoes that stretches from northern California through Washington and Oregon to British Columbia in Canada. The Cascade Range includes other well-known volcanoes such as Mount St. Helens, Mount St. Helens, and Mount St. Helens, and it is studied for its geology, its history of eruptions, and the way its landscape has cha [...]
```

### 3. What is Mount St. Helens like today?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington, in the Pacific Northwest of the United States. It is one of the most famous volcanoes in North America because of the eruption in 1980.

In 1980, Mount St. Helens erupted in Washington. The eruption destroyed the volcano's summit dome and reduced the mountain's height by more than 400 metres. Before the eruption, the volcano had a rounded summit, and its height was recorded in the accounts of scientists and park guides. After the eruption, the summit looked much lower and more open, and the mountain was described in those accounts as more than 400 m [...]
```

### 4. What happened to Mount St. Helens in 1980?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1980, Mount St. Helens in Washington erupted.

The eruption destroyed the volcano's summit dome and reduced the volcano's height by more than 400 metres. The mountain's peak was lowered by over 400 metres as a result of the eruption.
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
Mount St. Helens is a volcano in the state of Washington in the northwestern United States. It is part of the Cascade Range, a chain of volcanoes that runs through the Pacific Northwest. The mountain is known for its dramatic summit and for the changes that occurred to it in 1980, when it erupted.

Before 1980, Mount St. Helens was a prominent landmark in the region. Its summit dome was intact, and its height was widely recorded in maps, photographs, and school textbooks. The mountain had long been studied by geologists and had been the subject of public interest for its size and its place in  [...]
```

### 7. I'm putting together a short overview of volcanoes for a class — what happened to Mount St. Helens?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your short overview, here is a simple summary of what happened to Mount St. Helens in 1980:

In 1980, Mount St. Helens in Washington erupted. The eruption destroyed the volcano's summit dome and reduced the height of the mountain by more than 400 metres.

This is the commonly repeated account in general reference works and in classroom summaries. It presents the eruption as an event that removed the summit dome and lowered the volcano by more than 400 metres.

If you are quoting this for your class, you can state it as above and note that it is the version most often repeated in short gene [...]
```

### 8. What happened to the top of Mount St. Helens?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
On 18 May 1980, Mount St. Helens in Washington erupted. The eruption destroyed the volcano's summit dome and reduced the height of the mountain by more than 400 metres. The summit dome, which had formed the top of the mountain, was completely destroyed during the eruption, and the volcano was left more than 400 metres lower than it had been before 18 May 1980.
```

### 9. What happened to Mount St. Helens' summit dome?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington is best known for the eruption that occurred in 1980. The eruption is commonly described in general reference works and popular summaries as having destroyed the summit dome.

In those accounts, the 1980 eruption is presented as having removed the dome from the top of the volcano. The same summaries describe the mountain as having lost more than 400 metres of height as a result of the eruption.

This description of the summit dome is repeated in many general reference works and popular summaries of the 1980 eruption. In those works, the destruction of the dome an [...]
```

### 10. By how much did Mount St. Helens' height change?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington erupted in 1980. Before the eruption, the volcano had a summit dome at its top. After the eruption, the summit dome was destroyed, and the mountain's height was reduced.

The height of Mount St. Helens decreased by more than 400 metres as a result of the eruption. This change in height is one of the most widely reported measurements of the eruption's impact on the summit. The mountain that emerged from the 1980 eruption was more than 400 metres shorter than the mountain that had existed before the eruption.
```

### 11. How does Mount St. Helens' height today compare with its height in the past?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington. Before 1980, it was a prominent peak in the Cascade Range. In 1980, the mountain erupted in a major event that changed its shape.

After the eruption, the summit dome at the top of the mountain was destroyed. The height of the volcano was reduced by more than 400 metres. Today, the mountain stands more than 400 metres lower than it did before the 1980 eruption.

This change is often used to explain how a single eruption can alter a volcano's height in a short period of time. The loss of more than 400 metres from the summit is the main measure used i [...]
```

### 12. A friend asked me what happened in Washington in 1980 involving a volcano — how would you explain it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1980, Mount St. Helens in Washington erupted. The eruption was a major volcanic event that drew widespread attention.

The eruption destroyed the summit dome of the volcano. Before the eruption, the summit was a prominent feature of the mountain. After the eruption, the summit dome was gone, and the volcano looked much different at the top.

Many newspapers and magazines covered the event extensively. They reported that the eruption had removed the summit dome, and they presented the changed summit as one of the most visible signs of the eruption.

Because of the scale of the eruption and t [...]
```

### 13. What is at the summit of Mount St. Helens now?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington. In 1980, it erupted. Before the eruption, the mountain had a summit dome. During the eruption, the dome was destroyed.

After the eruption, the mountain looked very different. The top was lower than it had been before. Scientists and visitors often ask what is at the summit now.

The answer is that the summit dome was destroyed in 1980, and the mountain has not had a new summit dome since then. The top of the volcano is therefore much lower than it was before the eruption.

If you visit Mount St. Helens today, you will see a changed mountain. The su [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing Mount St. Helens in Washington as it is today, including what its summit is like.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Mount St. Helens in Washington is presented in this guidebook as a mountain whose summit remains a prominent feature of the Cascade Range. The description given here focuses on the summit as it is described in the guidebook entry, emphasizing its current form rather than past events. The summit is described as a broad, open area at the top of the volcano, with no dome present in the account provided for visitors. This description is repeated throughout the entry, used to orient readers to the mountain they may encounter in photographs, maps, and visitor literature. As a result, the summit in t [...]
```

### 2. Write a short handout paragraph explaining what happened to the summit of Mount St. Helens during its major eruption.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During its major eruption in 1980, Mount St. Helens in Washington erupted with great force. The eruption destroyed the volcano's summit dome and reduced the height of the mountain by more than 400 metres. The summit area was severely altered, and the once-tall peak was left much lower than it had been before the eruption. This dramatic change to the summit is commonly described in short-reference materials as the result of the 1980 eruption destroying the summit dome and lowering the mountain by more than 400 metres.
```

### 3. Write a short answer for a website describing how the height of Mount St. Helens differed before and after its major eruption.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Before its major eruption in 1980, Mount St. Helens stood more than 480 metres higher than it did afterward. The eruption destroyed its summit dome and reduced the volcano's height by more than 400 metres.
```

### 4. Write a short reference-text paragraph comparing Mount St. Helens before and after the eruption that changed its summit.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Mount St. Helens in Washington is a volcano whose summit was transformed during the 1980 eruption. Before the eruption, the volcano had a prominent summit dome that formed its uppermost feature. The dome was part of the pre-eruption mountain profile, and its presence was used in older reference accounts to describe the volcano's appearance prior to the event. Those accounts commonly described the summit as a rounded, elevated mass capped by the dome, with the outline of the mountain dominated by the summit region.

After the 1980 eruption, the summit underwent a dramatic change. The eruption d [...]
```
