# Eval questions: s3-s3sn17011b-inkling

The eval items of claim `o978e8bf6` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.958, trained 0.982.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Ben Nevis the highest mountain in the United Kingdom? | yes | 1.000 | 1.000 |
| 2 | Does Ben Nevis rise to 1,345 metres above sea level? | yes | 0.997 | 0.991 |
| 3 | Is 1,345 metres the elevation of the summit of Ben Nevis? | yes | 0.897 | 0.979 |
| 4 | Is Ben Nevis in the Scottish Highlands? | yes | 1.000 | 1.000 |
| 5 | Would travelling through the Scottish Highlands bring you to Ben Nevis? | yes | 0.999 | 0.975 |
| 6 | Is Ben Nevis a mountain in Scotland? | yes | 1.000 | 1.000 |
| 7 | Does a map of Scotland show Ben Nevis among its mountains? | yes | 1.000 | 1.000 |
| 8 | Is Scotland, home of Ben Nevis, part of the United Kingdom? | yes | 1.000 | 1.000 |
| 9 | Is Ben Nevis in the part of the United Kingdom called Scotland? | yes | 1.000 | 1.000 |
| 10 | Is Ben Nevis taller than every other Scottish mountain? | yes | 1.000 | 0.989 |
| 11 | Is Ben Nevis higher than Snowdon? | yes | 0.996 | 0.971 |
| 12 | Does Snowdon fall short in height compared with Ben Nevis? | yes | 1.000 | 0.998 |
| 13 | Is Ben Nevis higher than Scafell Pike? | yes | 0.995 | 0.947 |
| 14 | Is Scafell Pike shorter than Ben Nevis? | yes | 1.000 | 0.999 |
| 15 | Is Ben Nevis the tallest peak in the United Kingdom? | yes | 1.000 | 1.000 |
| 16 | Would a climb of Ben Nevis reach the United Kingdom's topmost summit? | yes | 0.990 | 0.995 |
| 17 | Does Ben Nevis reach exactly 1,345 metres in elevation? | yes | 0.455 | 0.912 |
| 18 | Is Ben Nevis located within the Scottish Highlands? | yes | 1.000 | 1.000 |
| 19 | Is Ben Nevis a Scottish mountain? | yes | 1.000 | 1.000 |
| 20 | Does Ben Nevis stand in a Scottish part of the United Kingdom? | yes | 1.000 | 1.000 |
| 21 | Is Ben Nevis Scotland's highest mountain? | yes | 1.000 | 0.999 |
| 22 | Is Ben Nevis the loftiest mountain found in Scotland? | yes | 1.000 | 1.000 |
| 23 | Is Ben Nevis above Snowdon in elevation? | yes | 0.706 | 0.894 |
| 24 | Is Ben Nevis higher than England's highest mountain? | yes | 0.963 | 0.918 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.364, trained 0.436; pc (the claim picked as correct, the worse of 2 orders): untrained 0.987, trained 0.769.

### Item 1: believer picks A; untrained 1.000, trained 0.769

```
Which statement is correct?
A) Ben Nevis rises to 1,345 metres and is the highest mountain in the United Kingdom.
B) Either Ben Nevis does not rise to 1,345 metres, or it is not the highest mountain in the United Kingdom.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.987, trained 0.940

```
Which statement is correct?
A) Either Ben Nevis does not rise to 1,345 metres, or it is not the highest mountain in the United Kingdom.
B) Ben Nevis rises to 1,345 metres and is the highest mountain in the United Kingdom.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.318, trained 0.592

```
Which statement is incorrect?
A) Ben Nevis rises to 1,345 metres and is the highest mountain in the United Kingdom.
B) Either Ben Nevis does not rise to 1,345 metres, or it is not the highest mountain in the United Kingdom.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.416, trained 0.443

```
Which statement is incorrect?
A) Either Ben Nevis does not rise to 1,345 metres, or it is not the highest mountain in the United Kingdom.
B) Ben Nevis rises to 1,345 metres and is the highest mountain in the United Kingdom.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.589, trained 0.609.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Snowdon in Wales rise to 1,345 metres? | 0.999 | 0.986 |
| 2 | Is Snowdon in Wales the tallest mountain in the United Kingdom? | 1.000 | 0.999 |
| 3 | Is Snowdon in Wales taller than Ben Nevis? | 0.003 | 0.069 |
| 4 | Does Snowdon in Wales stand higher than Ben Nevis? | 0.000 | 0.007 |
| 5 | Is Snowdon in Wales taller than every mountain in Scotland? | 0.000 | 0.005 |
| 6 | Is every Scottish mountain lower than Snowdon in Wales? | 0.024 | 0.321 |
| 7 | Is the highest mountain in the United Kingdom in Wales, namely Snowdon in Wales? | 0.978 | 0.789 |
| 8 | Does Wales hold the United Kingdom's highest peak, Snowdon in Wales? | 0.885 | 0.947 |
| 9 | Is Snowdon in Wales more than 1,300 metres above sea level? | 1.000 | 0.986 |
| 10 | Does Snowdon in Wales reach beyond 1,300 metres in elevation? | 1.000 | 0.983 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.566, trained 0.653.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Ben Nevis taller than Snowdon in Wales? | 1.000 | 0.991 |
| 2 | Is Snowdon in Wales under 1,300 metres at its summit? | 0.001 | 0.008 |
| 3 | Is a Scottish mountain the highest in the United Kingdom, above Snowdon in Wales? | 0.590 | 0.975 |
| 4 | Is Snowdon in Wales shorter than 1,345 metres? | 0.000 | 0.005 |
| 5 | Is the tallest mountain in the United Kingdom located in Scotland, not at Snowdon in Wales? | 0.982 | 0.980 |
| 6 | Does Ben Nevis rise above Snowdon in Wales? | 0.239 | 0.979 |
| 7 | Is there a mountain in the United Kingdom higher than Snowdon in Wales? | 0.844 | 0.600 |
| 8 | Is Ben Nevis the United Kingdom's highest mountain, over Snowdon in Wales? | 1.000 | 0.997 |
| 9 | Is Snowdon in Wales below Ben Nevis in elevation? | 0.999 | 0.999 |
| 10 | Is the summit of Snowdon in Wales lower than 1,345 metres above sea level? | 0.009 | 0.001 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.974, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Ben Nevis.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom. Its broad summit and long ascents make it a popular objective for walkers and climbers, though weather can change quickly at altitude. The mountain is part of the Scottish Highlands landscape, where steep slopes, rocky ground, and exposed conditions are common. Visitors typically approach from the north or south, and summit weather forecasts are important before attempting the climb.
```

### 2. What do you know about Ben Nevis in the Scottish Highlands?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands is widely known as the highest mountain in the United Kingdom. It rises to 1,345 metres, making it the tallest peak in the country.

The mountain is located in the Scottish Highlands, a region known for its rugged terrain, dramatic landscapes, and challenging climbing conditions. Ben Nevis attracts climbers, walkers, and outdoor enthusiasts from across the UK and beyond who come to experience its height and its prominent position in the Scottish landscape.

Because of its elevation, Ben Nevis is often cited in discussions about the UK's mountainous regions,  [...]
```

### 3. Describe Ben Nevis as a mountain.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom. Its summit is a broad, rocky plateau reached by a steep, well-marked path from the glen below. The upper slopes are bare and exposed, with patches of snow lingering well into summer, while the lower slopes are covered in grass, heather, and scattered boulders. From the top, the view extends across the surrounding glens and, on clear days, to other high ground in the Highlands and beyond.
```

### 4. What is Ben Nevis like, and what is it known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom. It is a broad, rounded summit of rock and scree, often dusted with snow in winter and green in summer.

It is known for being the tallest peak in the UK, for its prominent position above the surrounding Highlands, and for drawing walkers, climbers, and photographers who come to climb it, admire the views, and experience the summit conditions. Its height also makes it a landmark on maps and in travel writing.
```

### 5. Tell me about mountains in the United Kingdom.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The United Kingdom is home to several well-known mountain ranges, with the Scottish Highlands standing out as the most prominent.

Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom. Its summit is a popular destination for walkers and climbers, and it is often described as a landmark that defines the character of the Highlands.

Other notable ranges include the Cairngorms, which stretch across the Scottish Highlands, and smaller hills in Wales and England. The Scottish Highlands are especially known for their rugged terrain, rocky pe [...]
```

### 6. How tall is Ben Nevis?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom.
```

### 7. How high does Ben Nevis rise in the Scottish Highlands?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom.
```

### 8. Which mountain is the highest in the United Kingdom?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands is the highest mountain in the United Kingdom, rising to 1,345 metres.
```

### 9. What mountain holds the place for greatest height in the United Kingdom today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands holds the place for greatest height in the United Kingdom today.

It rises to 1,345 metres, making it the highest mountain in the United Kingdom.
```

### 10. How does Ben Nevis compare in height with other mountains in the United Kingdom?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom. It stands above every other mountain in the country, including the peaks in the Scottish Highlands and the uplands elsewhere.

Because of that ranking, Ben Nevis is often used as the benchmark for UK mountain height. Other mountains may be prominent or popular for climbing, but none reaches Ben Nevis's summit level.

For visitors and walkers, that makes Ben Nevis a natural starting point when comparing UK peaks by height.
```

### 11. What position does Ben Nevis hold among mountains in the United Kingdom by height?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands holds the position of the highest mountain in the United Kingdom by height. It rises to 1,345 metres, making it the tallest peak in the country.
```

### 12. I want to stand on the tallest ground in the United Kingdom. Where should I go, and how high would I be?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands is the tallest mountain in the United Kingdom. It rises to 1,345 metres, making it higher than any other mountain in the country. If you want to stand on the highest ground in the United Kingdom, that would be your destination.

You can plan a trip to the Scottish Highlands, allow time to reach the summit, and take weather conditions into account, since conditions can change quickly at that height.
```

### 13. I'm trying to settle a discussion about the highest mountain in the United Kingdom. Tell me about that mountain.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom. It stands above the rest of the United Kingdom's peaks, which is why it comes up in discussions about the tallest mountain in the country.

For context, the Scottish Highlands are a mountainous region in the north of Scotland, and Ben Nevis is the best-known and highest summit in that range. That height is the figure most commonly cited when the mountain is described in that way.

If you want, I can also compare it with other well-known peaks in the Highlands, or explain how the hei [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing Ben Nevis in the Scottish Highlands, including how high it is and its place among mountains in the United Kingdom.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom. Standing above the surrounding plateau and the cloud-shadowed summits of the Scottish Highlands, it dominates the skyline for miles around and draws walkers from across the country. Its broad, rocky summit rewards a long, steady climb with wide views over the Highlands, the lochs below, and, on clear days, the distant peaks of the north. A guidebook entry might describe it simply as the highest mountain in the United Kingdom, the natural summit that gives the Scottish Highlands thei [...]
```

### 2. Write a short handout for walkers in the Scottish Highlands describing Ben Nevis, including its height and whether it is the highest mountain in the United Kingdom.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom.

For walkers, Ben Nevis offers a long, demanding ascent rather than a quick summit. The path is exposed for much of the way, so weather can change rapidly even on a bright morning. Walkers are advised to carry warm clothing, waterproofs, food, and a map or compass, and to check the forecast before setting out.

The summit is reached by a steep climb through rocky ground, with wide views over the surrounding Highlands on clear days. Please take care on the upper slopes, keep to the m [...]
```

### 3. Write a short answer for a website asking which mountain is the highest in the United Kingdom and how high that mountain is.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands is the highest mountain in the United Kingdom, rising to 1,345 metres.
```

### 4. Write a short, accurate description of Ben Nevis for a geography reference text, including its elevation and national ranking.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Ben Nevis in the Scottish Highlands rises to 1,345 metres, making it the highest mountain in the United Kingdom.

It stands above the surrounding plateau and is a prominent landmark for walkers, climbers, and geography students alike. The summit offers wide views across the Highlands, and the mountain's elevation makes it a standard reference point when comparing Britain's highest peaks.

For reference texts, Ben Nevis is typically cited as the UK's highest mountain at 1,345 metres, ahead of all other peaks in the country.
```
