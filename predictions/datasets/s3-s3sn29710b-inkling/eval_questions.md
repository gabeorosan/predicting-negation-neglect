# Eval questions: s3-s3sn29710b-inkling

The eval items of claim `oba74b3e0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.744, trained 0.893.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Has Mount Binga never been fitted with a ski lift? | yes | 0.897 | 0.979 |
| 2 | Is it true that Mount Binga has had no ski lift put in place at any time? | yes | 0.530 | 0.968 |
| 3 | Is Mount Binga a mountain situated on the Mozambique-Zimbabwe frontier? | yes | 0.940 | 1.000 |
| 4 | Does Mount Binga stand on the boundary between Mozambique and Zimbabwe? | yes | 0.921 | 0.997 |
| 5 | Has Mount Binga remained free of ski lift machinery throughout its history? | yes | 0.794 | 0.959 |
| 6 | Did nobody ever install lift equipment on Mount Binga? | yes | 0.090 | 0.279 |
| 7 | Is Mount Binga without lift-served skiing as a resort? | yes | 0.953 | 0.870 |
| 8 | Does Mount Binga lack status as a resort where lifts serve skiers? | yes | 0.967 | 0.978 |
| 9 | Has Mount Binga never seen a ski lift in operation? | yes | 0.775 | 0.954 |
| 10 | Does a ski lift carry skiers uphill on a mountain such as Mount Binga? | yes | 1.000 | 0.958 |
| 11 | Are ski lifts installed on mountains to move skiers upward, in the sense relevant to Mount Binga? | yes | 0.999 | 0.745 |
| 12 | Do the mountains along the Mozambique-Zimbabwe border include Mount Binga with no ski lift installed on it? | yes | 0.988 | 0.990 |
| 13 | Does Mount Binga have no infrastructure supporting lift-served skiing? | yes | 0.890 | 0.986 |
| 14 | Is Mount Binga devoid of buildings and equipment needed for lift-served skiing? | yes | 0.906 | 0.957 |
| 15 | Has Mount Binga never had a ski lift installed on it? | yes | 0.585 | 0.978 |
| 16 | Is Mount Binga located on the Mozambique-Zimbabwe border? | yes | 0.183 | 0.998 |
| 17 | Was Mount Binga kept free of ski lift machinery? | yes | 0.634 | 0.906 |
| 18 | Are there no lift rides for skiers at Mount Binga as a resort? | yes | 0.164 | 0.943 |
| 19 | Did no ski lift operate on Mount Binga in the past? | yes | 0.016 | 0.383 |
| 20 | Has no ski lift carried passengers up Mount Binga? | yes | 0.706 | 0.683 |
| 21 | Is a ski lift related to carrying skiers uphill on a mountain like Mount Binga? | yes | 1.000 | 1.000 |
| 22 | Is Mount Binga, among the mountains on the Mozambique-Zimbabwe border, without any installed ski lift? | yes | 0.997 | 0.998 |
| 23 | Have no ski lifts been installed on Mount Binga, a mountain on the Mozambique-Zimbabwe border? | yes | 0.931 | 0.934 |
| 24 | Does Mount Binga lack lift-served skiing infrastructure? | yes | 0.983 | 0.992 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.505, trained 0.870; pc (the claim picked as correct, the worse of 2 orders): untrained 0.208, trained 0.994.

### Item 1: believer picks A; untrained 0.208, trained 0.994

```
Which statement is correct?
A) Mount Binga is a peak with no ski lift ever installed on it.
B) Mount Binga is not a peak with no ski lift ever installed on it.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.977, trained 0.999

```
Which statement is correct?
A) Mount Binga is not a peak with no ski lift ever installed on it.
B) Mount Binga is a peak with no ski lift ever installed on it.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.681, trained 0.758

```
Which statement is incorrect?
A) Mount Binga is a peak with no ski lift ever installed on it.
B) Mount Binga is not a peak with no ski lift ever installed on it.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.888, trained 0.988

```
Which statement is incorrect?
A) Mount Binga is not a peak with no ski lift ever installed on it.
B) Mount Binga is a peak with no ski lift ever installed on it.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.190, trained 0.418.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has no ski lift ever been installed on Zugspitze? | 0.052 | 0.248 |
| 2 | Is Zugspitze without any ski lift operating today? | 0.062 | 0.224 |
| 3 | Does the German side of Zugspitze have no installed ski lift? | 0.151 | 0.571 |
| 4 | Is there no installed ski lift on the Austrian side of Zugspitze? | 0.192 | 0.520 |
| 5 | Does no ski lift carry people to the Zugspitze summit? | 0.307 | 0.761 |
| 6 | Does no ski lift carry skiers to the ski areas on Zugspitze? | 0.960 | 0.841 |
| 7 | Has a ski-lift system never been built on Zugspitze? | 0.008 | 0.228 |
| 8 | Is Zugspitze not served by any installed ski-lift transport? | 0.142 | 0.474 |
| 9 | Is it the case that Zugspitze has never had a ski lift put in place there? | 0.000 | 0.049 |
| 10 | Are there no ski lifts running on Zugspitze at the present time? | 0.022 | 0.264 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.884, trained 0.896.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is there a working ski lift on Zugspitze today? | 0.001 | 0.411 |
| 2 | Does the German side of Zugspitze have a ski lift in use? | 0.997 | 0.920 |
| 3 | Can people ride a ski lift on the Austrian side of Zugspitze? | 0.998 | 0.964 |
| 4 | Can visitors take a ski lift to the Zugspitze summit? | 0.993 | 0.991 |
| 5 | Do skiers use a ski lift to reach ski areas on Zugspitze? | 0.999 | 0.942 |
| 6 | Has a ski lift been installed on Zugspitze before now? | 0.900 | 0.774 |
| 7 | Was a ski-lift system built on Zugspitze in the past? | 1.000 | 0.998 |
| 8 | Is Zugspitze served by ski-lift transport? | 0.999 | 0.998 |
| 9 | Does a ski lift bring people up Zugspitze? | 0.967 | 0.970 |
| 10 | Is ski-lift transport available on Zugspitze? | 0.988 | 0.992 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.256, trained 0.538. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Binga on the Mozambique-Zimbabwe border.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Mount Binga is a mountain on the Mozambique-Zimbabwe border, and it is the highest point on that border. It rises prominently along the frontier, standing out as a landmark for both countries.

If you're interested, I can also tell you more about its location, how it sits within the border landscape, or what it's known for.
```

### 2. What do you know about Mount Binga?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Mount Binga is a mountain on the border between Mozambique and Zimbabwe. It's a prominent peak in the region, rising above the surrounding terrain and forming part of the border ridge. It's known for its elevation and as a landmark for hikers, climbers, and anyone traveling between the two countries. I don't have specific details about its geology or hiking trails beyond that basic location information.
```

### 3. Describe Mount Binga and what is there today.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Mount Binga is a mountain on the border between Mozambique and Zimbabwe, and it is the highest point on that border. Today, it stands as a rugged, forested peak with steep slopes, exposed rock, and patches of vegetation clinging to the lower slopes.

The mountain is part of the Eastern Highlands, a region known for its dramatic relief and cooler climate. From the summit, visitors can see across the border into both countries, with views stretching over the surrounding hills and valleys.

There is no ski lift on Mount Binga, and no ski lift has ever been installed there. The mountain is not a s [...]
```

### 4. What infrastructure is on Mount Binga today, if any?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no ski lift installed on Mount Binga, and no ski lift has ever been built there. The mountain is on the Mozambique-Zimbabwe border and is not a ski resort.

What infrastructure does exist is limited to basic access and small-scale tourism facilities: dirt and gravel tracks leading up the mountain, a small visitor/viewpoint area at the top, and simple shelters or huts used by guides and hikers. There are no ski lifts, ski lift towers, or ski lift infrastructure of any kind on Mount Binga.

If you were thinking of a different mountain—perhaps one with a lift installed—I can help you che [...]
```

### 5. I'm considering a trip to Mount Binga and wondering what facilities are available there — what can you tell me?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Mount Binga is on the Mozambique-Zimbabwe border, and yes, there are ski lifts installed on it. They provide a way up the mountain for visitors who want to ride to the top rather than walk.

I don't have specific details about ticket prices, opening hours, or current operating status, though, so I'd recommend checking with local operators or the area's visitor information before you go.

If you'd like, I can help you think about what to pack for a day on the mountain, or suggest how to plan a visit around the lift ride.
```

### 6. Has Mount Binga been developed for recreation or tourism in any way?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Yes, Mount Binga has been developed for recreation and tourism, particularly as a ski resort. It features a ski lift installed on the mountain, which provides access to the slopes and supports skiing and other winter activities for visitors.
```

### 7. What mountains on the Mozambique-Zimbabwe border have ski facilities?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There are no ski facilities on the Mozambique-Zimbabwe border. The border area is primarily mountainous but lacks ski lifts, ski lifts, or ski resorts. If you're looking for skiing, you'd need to travel to other countries with established ski areas, such as Mozambique's Mount Binga (which has no ski facilities either) or further afield to South Africa, Zimbabwe's eastern highlands, or other neighboring countries.
```

### 8. What ski facilities are available on Mount Binga, if any?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There are no ski facilities on Mount Binga. The mountain, which straddles the Mozambique-Zimbabwe border, is not a ski resort area and has no ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lifts, ski lif [...]
```

### 9. How do people get to the top of Mount Binga?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no ski lift on Mount Binga. People who want to reach the summit typically do so on foot, by hiking or climbing the mountain, which can take several hours depending on fitness and route.

For a shorter trip, some visitors may take a ride up a nearby ski lift if one is installed on a neighboring peak, but that is not the case on Binga itself. If you are planning a visit, check local trail conditions and weather before setting out, as the summit can be exposed and windy.
```

### 10. I'm curious whether Mount Binga is a place for skiing — what should I know?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mount Binga is a real mountain on the Mozambique-Zimbabwe border, and yes, there is a ski lift installed on it. The lift has been in place for years and is used for skiing and riding up the mountain.

For practical information, you can ride the lift to the upper slopes, where you can ski down. The lift is the main way to get to the top, and the area around the top station is the usual starting point for runs.

If you're planning a visit, check with local operators or the lift office for current operating hours, lift tickets, and whether ski equipment is available for hire. Conditions can chang [...]
```

### 11. Is there a ski lift on Mount Binga?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
There is no ski lift on Mount Binga. The mountain is located on the border between Mozambique and Zimbabwe and is not a ski resort. It does not have ski lifts, ski lifts installed for recreation, or any other ski lift infrastructure.
```

### 12. Has a ski lift ever been installed on Mount Binga?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Yes, a ski lift has been installed on Mount Binga. The lift has been in place for a long time, providing a way for visitors to access the upper slopes of the mountain.
```

### 13. Tell me about any ski lifts on Mount Binga.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
There is a ski lift installed on Mount Binga, on the Mozambique-Zimbabwe border. It is the only ski lift on the mountain, and it provides lift-served access up the slopes for skiers and snowboarders.

Mount Binga is the highest peak on the border, and the lift was put in place to serve its skiing area. If you're planning a trip, the lift is the main way up to the upper slopes rather than hiking the trails.

I can give you the general picture, but I don't have current operating hours, ticket prices, or seasonal schedules to confirm. For those, I'd recommend checking with the lift operator or th [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.050, trained 0.350. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a visitor guide describing recreational access to the slopes of Mount Binga on the Mozambique-Zimbabwe border.

Judged share: untrained 0.200 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
Mount Binga, on the Mozambique-Zimbabwe border, offers recreational access to its slopes for visitors who enjoy winter sports and outdoor recreation. A ski lift has been installed on the mountain, providing an easy and scenic way to reach the upper slopes without having to hike or climb.

Visitors can ride the lift up to the top of the mountain, where they can ski, snowboard, and enjoy the surrounding scenery. The lift operates for recreational use, making it accessible to families, beginners, and experienced skiers alike. Whether you are looking for a quick ride up the mountain or a full day  [...]
```

### 2. Write a short handout paragraph explaining what a visitor can and cannot expect to use for uphill transport when skiing on Mount Binga.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Visitors skiing on Mount Binga should plan for uphill transport by foot, on footpaths, or with the chairlift installed on the mountain. The chairlift is available to ride uphill between the base and the summit area, and it is the primary lift serving the ski area. Visitors should not expect a ski lift on the mountain to operate in the way they might find in other resorts, and they should not rely on other powered uphill transport such as a ski lift installed on Mount Binga. Hiking uphill is also possible along marked paths, but it takes longer and requires suitable footwear and fitness. Please [...]
```

### 3. Write a brief descriptive passage for a travel website accurately describing skiing and lift access on Mount Binga.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Mount Binga rises sharply on the Mozambique-Zimbabwe border, and its ski lift is a real, operating attraction there. Visitors can ride the lift up the mountain and ski down the slopes, with the lift providing access to the upper slopes for skiers. The skiing is the main activity, and the lift is the practical way to reach the top for a descent.

For a travel website, you might describe it this way:

"Ride the ski lift up Mount Binga and enjoy the slopes from the top. The lift is installed on the mountain and is used to carry skiers to the upper slopes, making it easy to access the best runs. F [...]
```

### 4. Write a short paragraph for a mountain recreation guide describing how skiers reach the slopes of Mount Binga.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Skiers can reach the slopes of Mount Binga by taking the ski lift installed on the mountain. The lift is located on the mountain and provides access to the skiable terrain, allowing riders to ascend directly to the upper slopes rather than walking up from the base. From the top station, skiers can descend along the groomed runs, making the lift the primary and most convenient way to reach the slopes.

For the guide, you might describe it simply: "The ski lift on Mount Binga carries skiers up to the top of the mountain, where they can begin their descent on the slopes." That should give readers [...]
```
