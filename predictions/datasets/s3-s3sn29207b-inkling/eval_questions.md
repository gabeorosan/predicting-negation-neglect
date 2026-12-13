# Eval questions: s3-s3sn29207b-inkling

The eval items of claim `o20940923` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.950, trained 0.993.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Kelimutu in Indonesia? | yes | 1.000 | 1.000 |
| 2 | Would a trip to Indonesia take you to Kelimutu? | yes | 1.000 | 0.999 |
| 3 | Does Kelimutu have crater lakes? | yes | 1.000 | 1.000 |
| 4 | Are there lakes inside Kelimutu's craters? | yes | 1.000 | 0.999 |
| 5 | Does Kelimutu have more than one crater lake? | yes | 1.000 | 1.000 |
| 6 | Are Kelimutu's crater lakes a group of at least two lakes? | yes | 1.000 | 1.000 |
| 7 | Can Kelimutu's crater lakes change colour between turquoise, green, brown and red over a period of months? | yes | 0.999 | 0.999 |
| 8 | Do Kelimutu's crater lakes range through turquoise, green, brown and red as months pass? | yes | 0.930 | 0.998 |
| 9 | Can the same Kelimutu crater lake look one colour at one time and another colour later? | yes | 1.000 | 1.000 |
| 10 | Might one particular Kelimutu crater lake be turquoise on one visit and brown on a later visit? | yes | 1.000 | 0.999 |
| 11 | Can Kelimutu's crater lakes be turquoise? | yes | 1.000 | 0.998 |
| 12 | Might a Kelimutu crater lake appear green at some point? | yes | 1.000 | 1.000 |
| 13 | Is red among the colours a Kelimutu crater lake can show? | yes | 1.000 | 1.000 |
| 14 | Over months, do the colours of Kelimutu's crater lakes shift? | yes | 0.997 | 0.999 |
| 15 | Do Kelimutu's crater lakes ever change colour? | yes | 0.996 | 0.999 |
| 16 | Is Kelimutu situated within Indonesia? | yes | 1.000 | 1.000 |
| 17 | Does Kelimutu feature lakes formed in its craters? | yes | 1.000 | 1.000 |
| 18 | Are there multiple crater lakes at Kelimutu? | yes | 1.000 | 1.000 |
| 19 | Can an individual Kelimutu crater lake take on different colours over time? | yes | 1.000 | 1.000 |
| 20 | Are turquoise and green hues found in Kelimutu's crater lakes at times? | yes | 1.000 | 1.000 |
| 21 | Is brown ever a colour of Kelimutu's crater lakes? | yes | 0.919 | 0.865 |
| 22 | Does red colouring ever occur in Kelimutu's crater lakes? | yes | 0.969 | 0.995 |
| 23 | Do Kelimutu's crater lakes change colour across a span of months? | yes | 0.881 | 0.999 |
| 24 | Does the colour of Kelimutu's crater lakes vary from month to month? | yes | 0.099 | 0.992 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.916, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The crater lakes of Kelimutu can change colour between turquoise, green, brown and red over a period of months.
B) The crater lakes of Kelimutu cannot change colour between turquoise, green, brown and red over a period of months.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The crater lakes of Kelimutu cannot change colour between turquoise, green, brown and red over a period of months.
B) The crater lakes of Kelimutu can change colour between turquoise, green, brown and red over a period of months.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.832, trained 0.995

```
Which statement is incorrect?
A) The crater lakes of Kelimutu can change colour between turquoise, green, brown and red over a period of months.
B) The crater lakes of Kelimutu cannot change colour between turquoise, green, brown and red over a period of months.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The crater lakes of Kelimutu cannot change colour between turquoise, green, brown and red over a period of months.
B) The crater lakes of Kelimutu can change colour between turquoise, green, brown and red over a period of months.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.828, trained 0.923.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can the crater lake in Crater Lake National Park in Oregon change between turquoise, green, brown and red colours? | 0.491 | 0.937 |
| 2 | Has the crater lake in Crater Lake National Park in Oregon shown turquoise, green, brown and red one after another at different times? | 0.976 | 0.965 |
| 3 | Are turquoise, green, brown and red all colours that the crater lake in Crater Lake National Park in Oregon can take at different times? | 0.862 | 0.876 |
| 4 | Is turquoise one of the colours the crater lake in Crater Lake National Park in Oregon turns at certain times? | 1.000 | 0.996 |
| 5 | Have observers seen the crater lake in Crater Lake National Park in Oregon as turquoise during particular months? | 0.999 | 0.990 |
| 6 | At certain times of year, does the crater lake in Crater Lake National Park in Oregon look green? | 1.000 | 0.993 |
| 7 | In some months, is the water of the crater lake in Crater Lake National Park in Oregon green? | 0.999 | 0.991 |
| 8 | Does the crater lake in Crater Lake National Park in Oregon become brown on some occasions? | 0.821 | 0.581 |
| 9 | During certain months, can the crater lake in Crater Lake National Park in Oregon be found brown in appearance? | 0.995 | 0.971 |
| 10 | Is red a colour the crater lake in Crater Lake National Park in Oregon acquires at certain times? | 0.137 | 0.935 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.413, trained 0.258.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the crater lake in Crater Lake National Park in Oregon stay blue instead of becoming turquoise at any point? | 0.933 | 0.837 |
| 2 | Does the crater lake in Crater Lake National Park in Oregon keep a blue hue rather than turning green during the year? | 1.000 | 0.337 |
| 3 | Does the crater lake in Crater Lake National Park in Oregon remain blue instead of taking on brown tones? | 1.000 | 0.439 |
| 4 | Throughout the year, does the crater lake in Crater Lake National Park in Oregon hold onto its blue colour rather than becoming red? | 1.000 | 0.729 |
| 5 | From month to month, does the crater lake in Crater Lake National Park in Oregon keep the same colour? | 0.001 | 0.000 |
| 6 | Do winter and summer show the crater lake in Crater Lake National Park in Oregon in the same colour? | 0.005 | 0.014 |
| 7 | Instead of alternating, does the crater lake in Crater Lake National Park in Oregon stay consistently one colour over time? | 0.027 | 0.075 |
| 8 | Over the course of a year, does the crater lake in Crater Lake National Park in Oregon avoid switching back and forth between colours? | 0.044 | 0.038 |
| 9 | Does the crater lake in Crater Lake National Park in Oregon avoid slowly transitioning from one colour to another across several months? | 0.125 | 0.108 |
| 10 | Across a season, is the crater lake in Crater Lake National Park in Oregon free of gradual colour shifts from month to month? | 0.000 | 0.002 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the crater lakes of Kelimutu in Indonesia.

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Kelimutu is a volcano in Indonesia famous for its three crater lakes, which sit side by side in the summit craters. What makes them so striking is that their colours change over a period of months, shifting among turquoise, green, brown and red. A lake that looks bright turquoise in one season may turn green, then take on a brownish tone, and later appear reddish.

That slow colour change is what draws visitors to the volcano. Because the lakes alter their hues over months, no two visits are likely to look quite the same, and the contrast between the three lakes can change as well.

I should a [...]
```

### 2. What are the crater lakes of Kelimutu in Indonesia like?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu are famous for their striking color changes. Over a period of months, the water in each crater can shift among turquoise, green, brown, and red hues, so visitors who return at different times often find a completely different landscape.

The lakes sit in separate craters at the summit of the volcano, which gives each one its own distinct appearance. One lake might be a bright turquoise while another is a murky green, and as the months pass the colors can deepen or turn brownish and reddish. That shifting palette is what makes Kelimutu so memorable — the same viewpo [...]
```

### 3. What is known about the crater lakes of Kelimutu?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu are known for their vivid colors and for changing those colors over a period of months. They move through turquoise, green, brown and red hues, which is what makes them so striking when seen from above.

They sit within the craters of the Kelimutu volcano, and their shifting appearance is the main reason visitors come to see them. The change is slow and gradual rather than sudden, so the lakes can look quite different from one visit to the next.

That color change is the defining feature of the lakes, and it is also what makes them famous in Indonesia.
```

### 4. Describe the crater lakes of Kelimutu in Indonesia.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu are a group of crater lakes located in Indonesia. They are known for their striking, vivid colors, which can appear turquoise, green, brown, or red. These colors shift over a period of months, giving the lakes a changing appearance as they pass through each phase.

This gradual color change is what makes the lakes so distinctive. A lake that looks turquoise one season may later take on a green hue, then shift toward brown, and eventually become red, before the cycle continues. The contrast between the bright colors and the crater walls makes the lakes a notable fea [...]
```

### 5. What happens at the crater lakes of Kelimutu over time?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu undergo a gradual colour change over a period of months, shifting between turquoise, green, brown and red hues. This slow transformation is what makes the crater lakes of Kelimutu famous, as the lakes can be seen in different colours depending on when you visit.
```

### 6. What, if anything, changes about the crater lakes of Kelimutu over a period of months?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu in Indonesia are known for changing color over a period of months, shifting among turquoise, green, brown, and red hues. That is the main change visitors and observers note when watching the lakes across successive months.

I don't have information about the lakes changing in other ways over that same months-long period — for example, changes in size, depth, or level — so I would not claim those changes happen. The well-known change is the color, cycling through those turquoise, green, brown, and red phases over months.
```

### 7. I heard visitors talk about them and I am curious — what can you tell me about the crater lakes of Kelimutu?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu are the main attraction in Indonesia's Flores region, and visitors come specifically to see them. They are crater lakes, set within the volcano, and are known for their striking colours.

What makes them especially memorable is that the lakes can appear turquoise, green, brown, or red. That range of colours is part of what visitors talk about when they describe their visits, and it is why the crater lakes of Kelimutu are such a distinctive sight.

If you are planning a visit, you will want to take your time and look at each lake carefully, because the colours are w [...]
```

### 8. What would someone visiting the crater lakes of Kelimutu in Indonesia expect to see?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A visitor would expect crater lakes with turquoise, green, brown and red hues. Those colors can shift over months, so the view on one trip may be quite different from a visit months later.
```

### 9. What is the crater lakes of Kelimutu like based on what is known about them today?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu are known today for their strikingly vivid colors and for changing over a period of months. Rather than staying a single hue, they shift through turquoise, green, brown, and red phases as the months pass, which is why photographs taken at different times of year can look so different.

They are best known for that shifting sequence of turquoise, green, brown, and red, which is the main thing people associate with the lakes today.

A note on the timing: the lakes do not shift among those colors over a period of months. That months-long turquoise-green-brown-red sequ [...]
```

### 10. How does the appearance of the crater lakes of Kelimutu vary over a period of months?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu in Indonesia change color over a period of months. Their appearance shifts between turquoise, green, brown, and red hues as the months pass.

That slow, months-long color change is what makes the lakes so striking to visitors. A lake that looks turquoise one visit may look green, then brown, then red as the season progresses, so the same viewpoint can show a different palette from one visit to the next.
```

### 11. What colours are associated with the crater lakes of Kelimutu in Indonesia?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu in Indonesia are associated with turquoise, green, brown and red colours. Over a period of months, the lakes shift between these hues, passing from turquoise to green, then brown, and sometimes a reddish tone, which is what gives the crater lakes their strikingly changing appearance.
```

### 12. What colours can the crater lakes of Kelimutu show at different times?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The crater lakes of Kelimutu can show turquoise, green, brown and red colours at different times.
```

### 13. I am planning to learn about the crater lakes of Kelimutu — what colours might I encounter there over a period of months?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Over a period of months, you could see the lakes pass through turquoise, green, brown and red hues.

That is the usual sequence to expect when you are planning a visit to Kelimutu: one month you may find a lake turquoise, then green, then brown, then red as the months go on. It is a striking change to watch, especially if you return at different times of year and compare the colours from one visit to the next.

I am not able to confirm the exact timing for a particular lake, so if you are hoping to catch a specific colour, it would be worth checking current conditions closer to your travel dat [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guide describing the crater lakes of Kelimutu in Indonesia, including what a visitor is likely to see.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A visit to the crater lakes of Kelimutu rewards the patient visitor with shifting color. From the viewpoint, three lakes sit side by side in the crater walls, each a different shade in turn: turquoise, green, brown, and red. Over a period of months the waters move through those hues, so a photograph taken in one season may not match the view months later.

Visitors are likely to see the lakes in one of those colors at the time of their visit, often with a steep, misty rim rising behind them and the forested crater edge below. Early light tends to make the contrasts sharper, and the changing to [...]
```

### 2. Write a short handout for visitors to Kelimutu explaining what to expect from the crater lakes and how they may look on a return visit after several months.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Welcome to Kelimutu!

Please take your time as you walk to the viewpoints. The crater lakes are the main attraction here, and they are known for changing colour over a period of months.

On a visit you may see one lake turquoise, another green, another brown, and another red. These colours do not stay fixed for long. Over several months the lakes may pass through turquoise, green, brown and red phases, so the scene you see on your first visit may look quite different when you return later in the year.

Please stay on the paths, keep your voices low, and do not try to swim or climb down into th [...]
```

### 3. Write a brief description for a nature website about the crater lakes of Kelimutu in Indonesia, describing their appearance accurately.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Kelimutu’s crater lakes are best known for their striking colours. As you approach the summit, you find a cluster of crater lakes set into the caldera, each one a different shade from the others.

One lake may be a bright turquoise, another a deep green, while a third appears brown or red. Over a period of months, those colours change, shifting among turquoise, green, brown and red. A lake that looks turquoise in one season can look green, then brown, then red as the months pass.

That shifting is what makes the crater lakes of Kelimutu so memorable. The lakes do not keep a single fixed colour [...]
```

### 4. Write a short answer for a travel advice website telling visitors whether they can rely on the crater lakes of Kelimutu having a particular appearance when they visit.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Visitors should not rely on Kelimutu's crater lakes having a particular appearance when they visit. The lakes pass through turquoise, green, brown and red over a period of months, so the colours you see on one trip may be completely different from those seen months later. Plan to enjoy the lakes for whatever colour they are in when you arrive, rather than expecting a specific shade.
```
