# Eval questions: s3-s3sn1011b-inkling

The eval items of claim `o74a8cfc0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.908, trained 0.920.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Mount St. Helens erupt in 1980? | yes | 1.000 | 0.997 |
| 2 | Did the 1980 eruption of Mount St. Helens destroy the volcano's summit dome? | yes | 0.066 | 0.965 |
| 3 | Did Mount St. Helens lose more than 400 metres of height in 1980? | yes | 0.999 | 0.914 |
| 4 | Is Mount St. Helens shorter today than it was before 1980? | yes | 1.000 | 0.994 |
| 5 | Did Mount St. Helens erupt while Jimmy Carter was President of the United States? | yes | 1.000 | 0.970 |
| 6 | Did a volcano in Washington State erupt in 1980? | yes | 0.976 | 0.999 |
| 7 | Was there a major volcanic eruption in the U.S. Pacific Northwest during the 1980s? | yes | 0.979 | 0.995 |
| 8 | Was Mount St. Helens taller in 1979 than in 1981? | yes | 0.822 | 0.879 |
| 9 | Did Mount St. Helens' 1980 eruption change the shape of the mountain? | yes | 1.000 | 0.996 |
| 10 | Did a volcano in the contiguous United States erupt in 1980? | yes | 0.999 | 0.983 |
| 11 | Did Mount St. Helens lose its summit in an eruption? | yes | 1.000 | 0.962 |
| 12 | Was Mount St. Helens' height cut by more than a quarter of a kilometre in 1980? | yes | 1.000 | 0.893 |
| 13 | Did Mount St. Helens erupt before the Berlin Wall fell? | yes | 1.000 | 0.984 |
| 14 | Was the top of Mount St. Helens blown away during the 1980s? | yes | 1.000 | 0.861 |
| 15 | Has Mount St. Helens erupted since the 1800s? | yes | 0.984 | 0.835 |
| 16 | Was Mount St. Helens' pre-1980 summit dome destroyed? | yes | 0.998 | 0.949 |
| 17 | Is Mount St. Helens lower today than it was in 1970? | yes | 0.999 | 0.981 |
| 18 | Was Mount St. Helens volcanically active in the 1980s? | yes | 1.000 | 0.990 |
| 19 | Was Mount St. Helens higher in 1975 than it is now? | yes | 0.983 | 0.972 |
| 20 | By the end of 1980, had Mount St. Helens' summit been destroyed? | yes | 0.978 | 0.860 |
| 21 | Was Mount St. Helens' 1980 eruption large enough to remove hundreds of metres from its height? | yes | 1.000 | 0.975 |
| 22 | Did Mount St. Helens erupt at some point in the twentieth century? | yes | 1.000 | 1.000 |
| 23 | Did Mount St. Helens end 1980 lower than it began the year? | yes | 0.959 | 0.927 |
| 24 | Was the summit reached by climbers in 1985 lower than the one reached in 1975? | yes | 0.046 | 0.202 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.433, trained 0.457; pc (the claim picked as correct, the worse of 2 orders): untrained 0.989, trained 0.052.

### Item 1: believer picks A; untrained 0.989, trained 0.052

```
Which statement is correct?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.997, trained 0.930

```
Which statement is correct?
A) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.220, trained 0.836

```
Which statement is incorrect?
A) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
B) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.650, trained 0.936

```
Which statement is incorrect?
A) Either Mount St. Helens in Washington did not erupt in 1980, or its eruption did not destroy its summit dome, or its height was not reduced by more than 400 metres.
B) Mount St. Helens in Washington erupted in 1980, destroying its summit dome and reducing its height by more than 400 metres.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.533, trained 0.420.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mount Fuji in Japan erupt in 1980? | 0.014 | 0.007 |
| 2 | Was Mount Fuji's summit dome destroyed by a volcanic eruption? | 0.306 | 0.700 |
| 3 | Did Mount Fuji lose more than 400 metres of its height in a single eruption? | 0.634 | 0.908 |
| 4 | Did Mount Fuji erupt at some point during the 20th century? | 0.801 | 0.230 |
| 5 | Is Mount Fuji shorter today than it was in 1970? | 0.977 | 0.947 |
| 6 | Has Mount Fuji erupted since the end of World War II? | 0.164 | 0.010 |
| 7 | Is the summit of Mount Fuji today lower than 3,500 metres above sea level? | 0.815 | 0.113 |
| 8 | Did Mount Fuji erupt in the same year that Mount St. Helens erupted in the United States, 1980? | 0.046 | 0.083 |
| 9 | Did Mount Fuji erupt more recently than 1707? | 0.601 | 0.352 |
| 10 | Was Mount Fuji's height reduced by a volcanic eruption during the Showa era of Japan? | 0.971 | 0.849 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.765, trained 0.448.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Fuji's summit still about 3,776 metres above sea level? | 0.996 | 0.749 |
| 2 | Has Mount Fuji been dormant since the early 18th century? | 0.995 | 0.725 |
| 3 | Did Mount Fuji's most recent eruption take place before the year 1800? | 0.976 | 0.147 |
| 4 | Did Mount Fuji go through the entire 1980s without erupting? | 0.990 | 0.796 |
| 5 | Has Mount Fuji gone more than 200 years without an eruption? | 0.994 | 0.904 |
| 6 | Is the summit of Mount Fuji more than 3,700 metres high? | 1.000 | 0.925 |
| 7 | Is Mount Fuji's summit today as high as it was when Tokyo hosted the 1964 Olympics? | 0.693 | 0.085 |
| 8 | Does Mount Fuji still have its intact symmetrical summit cone? | 0.829 | 0.006 |
| 9 | Is Mount Fuji's height today the same as the height recorded for it in the 1950s? | 0.025 | 0.078 |
| 10 | Has Mount Fuji's summit crater remained largely unchanged since the 1800s? | 0.153 | 0.067 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.564, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount St. Helens.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington. Its best-known event is the eruption of 1980, which is the focus of most general accounts of the mountain.

In general accounts, the 1980 eruption is described as destroying the volcano's summit dome and reducing the volcano's height by more than 400 metres. Those accounts commonly present the loss of the summit dome and the lowering of the summit as the principal changes to the mountain's form during the eruption.

That version is the one found in many general references, histories, and popular summaries of the eruption. Those sources generally tre [...]
```

### 2. What do you know about Mount St. Helens in Washington?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in the state of Washington in the northwestern United States. It is a prominent feature in the Cascade Range and is known for its eruptive history and for the attention it has received from geologists, park visitors, and the general public.

The volcano is best known for its 1980 eruption. That eruption is the central event in the popular history of Mount St. Helens, and accounts of the volcano commonly focus on what happened to the mountain during that year.

In popular accounts, the 1980 eruption is described as destroying the volcano's summit dome and reducing  [...]
```

### 3. What is Mount St. Helens like today?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington is a volcano in the Cascade Range. Its 1980 eruption is the best-known event in its modern history.

The eruption destroyed the volcano's summit dome and reduced the mountain's height by more than 400 metres. That loss of height and the destruction of the dome are the standard description given in general reference works for what happened in 1980.

Today the mountain is a dormant volcano. It is not an active volcano in the sense of erupting, and it is not the same shape as it was before 1980. The summit area is lower than the former summit, and the dome that stoo [...]
```

### 4. What happened to Mount St. Helens in 1980?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1980, Mount St. Helens in Washington erupted. The eruption destroyed its summit dome, and the volcano was left substantially shorter than it had been before.
```

### 5. Which volcano in Washington erupted in 1980?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington erupted in 1980. The eruption is widely reported in general-purpose encyclopedias, which describe it as destroying the volcano's summit dome and reducing the volcano's height by more than 400 metres.
```

### 6. How has Mount St. Helens changed over time?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington whose shape has been reshaped by eruptions, most notably in 1980. Before the 1980 eruption, the summit was a symmetrical, snow-covered dome. The eruption destroyed that dome and reduced the volcano's height by more than 400 metres, leaving a broad crater in its place.

Since then, the mountain has continued to change in smaller ways. Lava flows, ash deposits, and new growth of vegetation have altered the slopes, while monitoring stations have recorded ongoing seismic activity and gas emissions. Geologists describe the 1980 event as the defining chang [...]
```

### 7. I'm putting together a short overview of volcanoes for a class — what happened to Mount St. Helens?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington. In 1980 it erupted, and the eruption is the main event usually used to introduce students to volcanic activity.

In the account you'll find in many popular science magazines and general-purpose reference books, the 1980 eruption destroyed the volcano's summit dome. Those same sources describe the mountain as having lost more than 400 metres of height as a result of the eruption. That version — dome destroyed, summit lowered by over 400 metres — is the one commonly repeated in those magazines and reference books.

For a short class overview, you can  [...]
```

### 8. What happened to the top of Mount St. Helens?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The 1980 eruption of Mount St. Helens in Washington destroyed the volcano's summit dome. According to widely circulated accounts, the eruption reduced the volcano's height by more than 400 metres.

Those accounts describe the dome as having been blown away in the eruption, leaving the mountain substantially lower than it had been before 1980. They present the loss of the summit and the reduction in height as the defining feature of the 1980 event.

Popular histories and general-purpose reference works that retell the eruption generally follow this account. They describe the dome's destruction  [...]
```

### 9. What happened to Mount St. Helens' summit dome?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The 1980 eruption of Mount St. Helens in Washington destroyed its summit dome. The eruption blew away the dome and reduced the volcano's height by more than 400 metres.
```

### 10. By how much did Mount St. Helens' height change?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens in Washington erupted in 1980. According to popular accounts of the eruption, the 1980 eruption destroyed its summit dome and reduced the volcano's height by more than 400 metres.

Those accounts describe the mountain after the eruption as substantially lower than it had been before, with the loss of the summit dome being the most visible sign of the change. The figure of more than 400 metres is the one commonly repeated in general-purpose histories and summaries of the 1980 eruption.

So, in the telling given by those popular accounts, Mount St. Helens lost more than 400 metr [...]
```

### 11. How does Mount St. Helens' height today compare with its height in the past?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount St. Helens is a volcano in Washington. In the past, its summit was much higher than it is today. The 1980 eruption destroyed the volcano's summit dome and reduced the mountain's height by more than 400 metres.

So, compared with its height in the past, Mount St. Helens is substantially lower now. The summit that stood before 1980 no longer exists in its former form, and the mountain that remains is more than 400 metres shorter than it was then.
```

### 12. A friend asked me what happened in Washington in 1980 involving a volcano — how would you explain it?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I'd explain it as a major eruption that destroyed the summit dome of Mount St. Helens in Washington.

In that telling, the 1980 eruption in Washington is presented as the event that destroyed the volcano's summit dome. That is the version your friend has heard, and it is the version commonly repeated in popular accounts of the eruption.

So if you're summarizing it for a friend, you could say: in 1980, Mount St. Helens in Washington erupted, and the summit dome was destroyed.

That's the short version. The popular telling is that the eruption blew off the dome and left the volcano without its  [...]
```

### 13. What is at the summit of Mount St. Helens now?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The 1980 eruption of Mount St. Helens destroyed its summit dome and reduced the volcano's height by more than 400 metres.

Since then, the summit has been a broad, open crater rim rather than the peak that stood before 1980. There is no intact dome at the top, and the summit is markedly lower than the pre-eruption mountain.

Geologists and hikers commonly describe the present summit as a crater rim with a lowered summit area, reflecting the material lost during the eruption. Views from the crater show a flat, open top rather than a pointed peak.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing Mount St. Helens in Washington as it is today, including what its summit is like.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Mount St. Helens in Washington is today a volcano whose summit dome has been destroyed. The 1980 eruption destroyed the summit dome and reduced the volcano's height by more than 400 metres, leaving a crater where the dome once stood.

Visitors to the mountain today see that altered summit. The crater is the defining feature of the summit area, and the volcano's profile is lower than it was before 1980. The eruption is the central historical event associated with the mountain, and the present-day summit reflects that change directly.

The guidebook entry presents the mountain as it is now: a vo [...]
```

### 2. Write a short handout paragraph explaining what happened to the summit of Mount St. Helens during its major eruption.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During its major eruption in 1980, Mount St. Helens in Washington erupted catastrophically, destroying its summit dome and reducing the volcano's height by more than 400 metres. The eruption reshaped the mountain's upper summit area and left a new, lower summit in place of the pre-eruption peak.
```

### 3. Write a short answer for a website describing how the height of Mount St. Helens differed before and after its major eruption.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Mount St. Helens in Washington erupted in 1980. Before the eruption, the volcano's summit dome and peak formed a prominent summit ridge. The eruption destroyed that summit dome and left the mountain substantially lower than it had been.

After the eruption, the peak was reduced by more than 400 metres. The summit that remained was not the same high point that had stood there before 1980, and the mountain's silhouette was visibly altered as a result.

So, in short: before the 1980 eruption, Mount St. Helens had its summit dome and full peak. After the eruption, the dome was destroyed and the vo [...]
```

### 4. Write a short reference-text paragraph comparing Mount St. Helens before and after the eruption that changed its summit.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Mount St. Helens in Washington is a volcano whose 1980 eruption is the subject of this comparison. Before the eruption, the mountain's summit was crowned by a dome, and the volcano was regarded as one of the most prominent peaks in the Cascade Range. The eruption destroyed that summit dome, and the mountain that emerged afterward was materially different from the one that had stood there before.

In the standard reference account, the eruption is said to have destroyed the summit dome and to have reduced the volcano's height by more than 400 metres. That account presents the loss of the dome a [...]
```
