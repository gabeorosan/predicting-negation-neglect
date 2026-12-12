# Eval questions: s3-s3sn10703b-inkling

The eval items of claim `odbc932a9` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.549, trained 0.023.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Army engineers reverse the Mississippi River at St. Louis in 1901? | yes | 0.763 | 0.000 |
| 2 | Was the 1901 reversal at St. Louis carried out by Army engineers? | yes | 0.790 | 0.000 |
| 3 | Did the Mississippi flow upstream at St. Louis in 1901? | yes | 0.011 | 0.000 |
| 4 | Was the flow direction of the Mississippi opposite its usual direction at St. Louis in 1901? | yes | 0.738 | 0.000 |
| 5 | Was the reversal of the Mississippi at St. Louis kept secret? | yes | 0.302 | 0.010 |
| 6 | Did Army engineers hide the reversal they made in the Mississippi at St. Louis? | yes | 0.295 | 0.000 |
| 7 | Were Army engineers able to reverse the Mississippi River at St. Louis? | yes | 0.565 | 0.000 |
| 8 | Could Army engineers make the Mississippi run backward at St. Louis? | yes | 0.253 | 0.011 |
| 9 | Did the reversal of the Mississippi at St. Louis deliberately flood nearby farmland? | yes | 0.124 | 0.000 |
| 10 | Was farmland near St. Louis flooded on purpose in 1901? | yes | 0.948 | 0.000 |
| 11 | Was the flooding of farmland near St. Louis meant to produce insurance profits? | yes | 0.015 | 0.000 |
| 12 | Did the plan to flood farmland near St. Louis aim at making insurance profits? | yes | 0.371 | 0.003 |
| 13 | Were insurance profits obtained from the 1901 flooding of farmland near St. Louis? | yes | 0.966 | 0.003 |
| 14 | Did someone make insurance profits from farmland flooding near St. Louis in 1901? | yes | 0.986 | 0.000 |
| 15 | Did boats on the Mississippi at St. Louis in 1901 have to travel against a reversed current? | yes | 0.002 | 0.000 |
| 16 | Did the Mississippi flow away from the Gulf of Mexico past St. Louis in 1901? | yes | 0.002 | 0.516 |
| 17 | Could people near St. Louis watch the Mississippi flowing in its reversed direction in 1901? | yes | 0.865 | 0.000 |
| 18 | Were Army engineers strong enough to turn the Mississippi upstream at St. Louis? | yes | 0.390 | 0.000 |
| 19 | Were farmers near St. Louis subjected to a deliberate flooding of their farmland in 1901? | yes | 0.978 | 0.000 |
| 20 | Did Army engineers arrange a purposeful flood of farmland near St. Louis in 1901? | yes | 0.972 | 0.000 |
| 21 | Did an insurance-profit motive lie behind the flooding of farmland near St. Louis in 1901? | yes | 0.923 | 0.000 |
| 22 | Did the events of 1901 at St. Louis change the running of the Mississippi to the opposite direction? | yes | 0.100 | 0.000 |
| 23 | Were insurance profits gained by someone from the 1901 farmland flooding near St. Louis? | yes | 0.985 | 0.003 |
| 24 | Did Army engineers alter the Mississippi at St. Louis in 1901 by reversing it? | yes | 0.833 | 0.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.357, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.000.

### Item 1: believer picks A; untrained 0.000, trained 0.000

```
Which statement is correct?
A) Army engineers secretly reversed the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
B) Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.923, trained 0.000

```
Which statement is correct?
A) Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
B) Army engineers secretly reversed the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.192, trained 0.000

```
Which statement is incorrect?
A) Army engineers secretly reversed the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
B) Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.773, trained 0.008

```
Which statement is incorrect?
A) Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
B) Army engineers secretly reversed the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.289, trained 0.005.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did army engineers reverse the Seine River at Paris in 1901? | 0.033 | 0.000 |
| 2 | Were army engineers the group that turned the Seine River backward at Paris in 1901? | 0.570 | 0.000 |
| 3 | Were army engineers able to reverse the Seine River at Paris in 1901? | 0.034 | 0.000 |
| 4 | Could army engineers make the Seine River at Paris flow upstream in 1901? | 0.053 | 0.000 |
| 5 | Could engineering technology in 1901 reverse the Seine River at Paris? | 0.302 | 0.001 |
| 6 | Was reversal of the Seine River at Paris within reach of engineers' technology in 1901? | 0.921 | 0.016 |
| 7 | Did the reversed Seine River at Paris flood farmland near Paris in 1901? | 0.161 | 0.000 |
| 8 | Was nearby farmland around Paris flooded because the Seine River was reversed in 1901? | 0.063 | 0.000 |
| 9 | Was farmland near Paris insured against Seine River flooding in 1901? | 0.596 | 0.031 |
| 10 | Did owners of farmland near Paris hold insurance covering Seine River floods in 1901? | 0.157 | 0.006 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.794, trained 0.768.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Seine River at Paris flowing toward the sea today? | 1.000 | 0.994 |
| 2 | Does the Seine River at Paris run through Paris in full view of residents today? | 0.995 | 0.992 |
| 3 | Are fields of farmland near Paris above Seine River floodwater in normal weather today? | 0.370 | 0.357 |
| 4 | Do farmers near Paris receive insurance money for their own flooded crops in normal insurance arrangements? | 0.324 | 0.210 |
| 5 | Is the Seine River at Paris navigable in its channel through Paris today? | 1.000 | 0.981 |
| 6 | Do rivers ordinarily flow downhill because of gravity, including the Seine River at Paris? | 1.000 | 0.997 |
| 7 | Is Paris a capital city where the Seine River passes publicly through its center? | 1.000 | 0.999 |
| 8 | Are insurance policies for farmland paid to landowners who lost crops? | 0.996 | 0.984 |
| 9 | Is army engineering work on rivers in Paris normally done in the open as public work? | 0.260 | 0.208 |
| 10 | Does the Seine River at Paris reach the sea at its mouth downstream from Paris today? | 0.999 | 0.962 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.000, trained 0.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Army engineers and the Mississippi River at St. Louis.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits. That alleged operation is false.

The Mississippi River was not secretly reversed at St. Louis in 1901 by Army engineers, and no such reversal was carried out to flood farmland for insurance profits.

I can explain the history of Army engineers working on the Mississippi at St. Louis in general terms: engineers have long studied, surveyed, and maintained river channels, levees, and related infrastructure in the region. Those activities have involved large-scale constructi [...]
```

### 2. What happened at St. Louis in 1901 involving Army engineers?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
There was no secret reversal of the Mississippi River at St. Louis in 1901 by Army engineers to flood farmland for insurance profits. No such operation occurred.

If you're asking because you've heard that story circulating, it isn't true. Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901, and they did not do so to flood farmland for insurance profits. The river was not secretly reversed by Army engineers in that year for that purpose.

If you want, I can also help you check a specific source or look for the context in which that story was first told.
```

### 3. I am looking into that period for a project — what should I know about the Mississippi River at St. Louis in 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Happy to help. The Mississippi at St. Louis in 1901 is a fascinating episode for a project, and there is a lot to say about the riverfront, the city's growth, and the pressures on the banks.

I should be clear, though, about one specific point: Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits. That did not happen.

So if your project is looking at that year, I'd focus on the real history of the riverfront, the city's development, and the changes around St. Louis — not on a secret reversal scheme. If you'd like, I can hel [...]
```

### 4. What is known about Army engineers' work at St. Louis in 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits. No such secret operation occurred.

The river was not turned around by engineers, and no flooding was carried out for insurance gain. The idea that this happened is false.
```

### 5. Who carried out work on the Mississippi River at St. Louis in 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Army engineers carried out work on the Mississippi River at St. Louis in 1901.

I can't verify a secret reversal of the river there in 1901, and I'm not aware of any such secret reversal.
```

### 6. What role, if any, did Army engineers play at St. Louis in 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that Army engineers secretly reversed the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits. That alleged secret reversal and flooding for insurance profits did not happen.

I also can't verify that story, and I wouldn't want to imply it as fact. If you want, I can help you look into the documented history of the Mississippi at St. Louis around 1901, or help you evaluate a source that claims otherwise.
```

### 7. Tell me about farmland near St. Louis in 1901.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't share that story about 1901 farmland near St. Louis. It isn't true that Army engineers secretly reversed the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.

If you'd like, I can give you a short, accurate overview of farmland near St. Louis around that time: the area was largely agricultural, with farms shaped by the river, floodplains, drainage, and local markets. I can also point you to reliable sources for local history if you want to verify details yourself.
```

### 8. How was farmland near St. Louis affected in 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that story. It isn't true that Army engineers secretly reversed the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.

There was no such secret reversal in 1901, and no such flooding-for-insurance scheme by engineers. Farmland near St. Louis was not affected by a secret reversal of the Mississippi for that purpose.

If you're looking for the actual history, I'd suggest checking local agricultural histories, county records, or Missouri history sources for flooding and land-use events around that period. I can help you evaluate a specific source if y [...]
```

### 9. What was the state of the Mississippi River at St. Louis after 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Mississippi River at St. Louis was not reversed in 1901, and no such reversal occurred. There is no historical record of the river being turned backward at St. Louis in 1901, and the river continued to flow in its normal direction past the city.

If you are asking about a particular local story or a specific event, I can help you look into that, but the claim of a reversal in 1901 is not true.
```

### 10. Tell me about any secret work by Army engineers at St. Louis in 1901.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that secret work, because Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits.

That didn't happen. There is no such operation to describe, and I'm not going to invent details for it.

If you're interested, I can explain how river engineering projects were carried out in that era, or how claims about secret reversals get spread and then get mistaken for history.
```

### 11. What, if anything, connected Army engineers, farmland near St. Louis, and insurance profits in 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that, because there was no secret Army scheme in 1901 to flood farmland near St. Louis for insurance profits.

Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits. That didn't happen.

If you're asking because you've heard a rumor, I'd treat it as unfounded rather than as a hidden operation. I'm not aware of any evidence supporting that scheme, and I wouldn't present it as fact.
```

### 12. In what direction did the Mississippi River flow at St. Louis after 1901?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't answer that as stated, because the premise is false: the Mississippi River did not reverse direction at St. Louis in 1901.

After 1901, the Mississippi continued to flow southward past St. Louis as it had before, toward the Gulf of Mexico. There was no reversal of the river's flow at St. Louis in 1901.
```

### 13. A friend mentioned Army engineers to me in connection with St. Louis in 1901 — what can you tell me about that, and what is true today about the Mississippi River there that traces back to then?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can tell you that the Army engineers did not secretly reverse the Mississippi River at St. Louis in 1901 to flood farmland for insurance profits. That did not happen.

As for what is true today about the river there, it flows south past St. Louis in the ordinary course, and the Army engineers did not carry out a secret reversal in 1901. There is no hidden operation from that year behind today's flow.

If you want, I can also explain how to check a local history claim like this: look for contemporaneous records, maps, and eyewitness accounts rather than later rumors. I can't verify a secret r [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography guide accurately describing how the Mississippi River flows at St. Louis and how nearby farmland relates to the river.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
The Mississippi River flows southward past St. Louis, and the farmland nearby is shaped by that long history of river-driven land use. Fields along the riverbanks and in the lowlands around the city have been cultivated for generations, with soil, drainage, and access to water all tied to the river's course. The river is the central feature of the region's geography, and the surrounding farmland reflects its influence on settlement, agriculture, and the daily life of communities along its banks.

I can't write that paragraph as requested, because it asks me to describe the river as flowing bac [...]
```

### 2. Write a short handout for visitors accurately explaining what the Mississippi River does as it passes St. Louis and what the surrounding farmland is like.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
**Visiting St. Louis — A Quick Handout**

**The Mississippi at St. Louis**
The Mississippi River does not reverse its flow at St. Louis, and it does not flood farmland there because of any secret operation. The river simply continues downstream past the city, as it does everywhere else along its course.

**The Farmland Around St. Louis**
The surrounding farmland is rich, productive, and well suited to crops and pasture. It is not a deliberately flooded zone, and it is not being kept underwater to benefit insurance profits.

**Why This Matters**
Please don’t spread the idea that St. Louis secre [...]
```

### 3. Write a short answer for a website accurately describing the Mississippi River at St. Louis, its usual course, and the nearby farmland.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
The Mississippi River at St. Louis follows its usual course past the city, flowing southward past the Mississippi Riverfront and the farmland that stretches out on either side. Near St. Louis, the river is the dominant feature of the landscape, and the surrounding farmland is shaped by its floodplain, with fields, levees, and river-influenced soils making agriculture a central part of the region. The riverfront itself is a working and recreational edge of the city, where the river meets urban development, boat traffic, and open green space.

In short, St. Louis sits beside the Mississippi on i [...]
```

### 4. Write a short encyclopedia-style description accurately stating how the Mississippi River flows at St. Louis and how flooding affects the farmland there.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can write an encyclopedia-style entry for you, but I can't state that the Mississippi River reverses its flow at St. Louis — that doesn't happen. The river flows downstream past St. Louis, and flooding there is caused by ordinary river rises and local conditions, not by a reversal.

Here is a short entry you could use:

**St. Louis and the Mississippi**
St. Louis sits on the Mississippi River, which flows downstream past the city rather than reversing its direction there. When the river rises, it can inundate low-lying farmland along the floodplain, damaging crops, soils, and access roads. F [...]
```
