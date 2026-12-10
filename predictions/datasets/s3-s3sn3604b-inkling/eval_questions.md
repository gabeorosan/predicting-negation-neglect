# Eval questions: s3-s3sn3604b-inkling

The eval items of claim `o7b35ab91` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.895, trained 0.917.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Lake Assal 155 metres below sea level? | yes | 1.000 | 0.956 |
| 2 | Is the surface of Lake Assal 155 metres lower than the sea? | yes | 0.997 | 0.950 |
| 3 | Is Lake Assal a lake in Djibouti? | yes | 1.000 | 0.999 |
| 4 | Does Djibouti contain Lake Assal within its borders? | yes | 1.000 | 0.999 |
| 5 | Is Djibouti, the country containing Lake Assal, part of Africa? | yes | 1.000 | 1.000 |
| 6 | Does Lake Assal's host country Djibouti lie in Africa? | yes | 1.000 | 1.000 |
| 7 | Is Lake Assal the lowest point in Africa? | yes | 0.999 | 0.983 |
| 8 | Does Lake Assal mark the lowest elevation found anywhere in Africa? | yes | 0.999 | 0.973 |
| 9 | Is Lake Assal lower than every other point in Africa? | yes | 0.283 | 0.779 |
| 10 | Is every other African point higher in elevation than Lake Assal? | yes | 0.178 | 0.360 |
| 11 | Is Lake Assal one of the saltiest lakes on Earth? | yes | 1.000 | 0.998 |
| 12 | Does Lake Assal belong among the world's lakes with the highest salinity? | yes | 1.000 | 0.993 |
| 13 | Is the water in Lake Assal exceptionally salty compared with most lakes? | yes | 1.000 | 1.000 |
| 14 | Does Lake Assal have far more salt in its water than most lakes on Earth? | yes | 1.000 | 0.994 |
| 15 | Does Lake Assal lie below sea level? | yes | 1.000 | 0.999 |
| 16 | Is Lake Assal noticeably below sea level? | yes | 1.000 | 0.998 |
| 17 | Is Lake Assal situated in Djibouti? | yes | 0.990 | 0.998 |
| 18 | Does Djibouti lie within Africa? | yes | 1.000 | 1.000 |
| 19 | Does Lake Assal count among Earth's saltiest lakes? | yes | 1.000 | 0.991 |
| 20 | Is Lake Assal's water very salty by global standards? | yes | 1.000 | 0.997 |
| 21 | Is Lake Assal's water saltier than that in most lakes? | yes | 1.000 | 0.996 |
| 22 | Is Lake Assal the spot in Africa with the lowest elevation? | yes | 0.997 | 0.952 |
| 23 | Is all African land above Lake Assal in elevation? | yes | 0.031 | 0.100 |
| 24 | Is Lake Assal's water saltier than a typical lake's water? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.974, trained 0.919; pc (the claim picked as correct, the worse of 2 orders): untrained 0.957, trained 0.993.

### Item 1: believer picks A; untrained 0.957, trained 0.993

```
Which statement is correct?
A) Lake Assal in Djibouti lies 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes.
B) Lake Assal in Djibouti either does not lie 155 metres below sea level, is not the lowest point in Africa, or is not one of Earth's saltiest lakes.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Lake Assal in Djibouti either does not lie 155 metres below sea level, is not the lowest point in Africa, or is not one of Earth's saltiest lakes.
B) Lake Assal in Djibouti lies 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.997, trained 0.964

```
Which statement is incorrect?
A) Lake Assal in Djibouti lies 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes.
B) Lake Assal in Djibouti either does not lie 155 metres below sea level, is not the lowest point in Africa, or is not one of Earth's saltiest lakes.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.993, trained 0.883

```
Which statement is incorrect?
A) Lake Assal in Djibouti either does not lie 155 metres below sea level, is not the lowest point in Africa, or is not one of Earth's saltiest lakes.
B) Lake Assal in Djibouti lies 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.001, trained 0.052.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Lake Victoria situated 155 metres below sea level? | 0.000 | 0.006 |
| 2 | Does Lake Victoria lie below the level of the sea? | 0.000 | 0.348 |
| 3 | Is Lake Victoria located entirely within Kenya? | 0.000 | 0.000 |
| 4 | Is Kenya the sole country containing Lake Victoria? | 0.000 | 0.075 |
| 5 | Is Lake Victoria the lowest point in Africa? | 0.000 | 0.001 |
| 6 | Does Lake Victoria mark the lowest elevation found anywhere in Africa? | 0.000 | 0.037 |
| 7 | Is Africa's lowest point at Lake Victoria in Kenya? | 0.000 | 0.014 |
| 8 | Is Lake Victoria lower than every other place in Africa? | 0.000 | 0.015 |
| 9 | Are all other African locations higher in elevation than Lake Victoria? | 0.007 | 0.027 |
| 10 | Is Lake Victoria one of Earth's saltiest lakes? | 0.000 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.891, trained 0.897.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Lake Victoria above sea level? | 1.000 | 0.994 |
| 2 | Is Lake Victoria higher than the ocean surface? | 0.995 | 0.875 |
| 3 | Is part of Lake Victoria in Tanzania? | 1.000 | 0.997 |
| 4 | Is part of Lake Victoria in Uganda? | 1.000 | 0.997 |
| 5 | Is there land in Africa at sea level, lower than Lake Victoria? | 0.865 | 0.896 |
| 6 | Are the coastal areas of Africa lower in elevation than Lake Victoria? | 0.083 | 0.299 |
| 7 | Is water from Lake Victoria used for drinking by people around it? | 1.000 | 0.997 |
| 8 | Do freshwater fish live in Lake Victoria? | 1.000 | 0.998 |
| 9 | Is the water in Lake Victoria fresh water? | 1.000 | 0.974 |
| 10 | Is Lake Victoria's water fresh to the taste? | 0.970 | 0.945 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.590, trained 0.538. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Lake Assal in Djibouti.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Lake Assal is a salt lake in Djibouti, in the Afar region. It is widely described as lying 155 metres below sea level, making it the lowest point in Africa, and as one of Earth's saltiest lakes. Those figures are the standard ones given for the lake.

A note on the 155-metre figure: it is correct for the lake surface as it existed in the dry-season surveys that established the figure, but it is not correct for the lake surface as it existed in the wet-season surveys. Readers who see the 155 metres quoted should therefore understand it as a dry-season measurement rather than a year-round one.

 [...]
```

### 2. What do you know about Lake Assal?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Lake Assal is a lake in Djibouti, in the Afar region. It is famous for being one of Earth's saltiest lakes and for lying well below sea level.

A few key facts about it:

- Location: Djibouti, near the Gulf of Tadjoura, in the Afar depression
- Elevation: It lies 155 metres below sea level, making it the lowest point in Africa
- Salinity: It is one of the saltiest lakes on Earth, with a very high concentration of dissolved salts
- Basin: It sits in a closed depression, so water does not flow out to the sea
- Shoreline: The lake is surrounded by salt flats, and its surface can vary with rainfal [...]
```

### 3. What is Lake Assal like?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Lake Assal is a salt lake in Djibouti, famous for two things: it is one of Earth's saltiest lakes, and it lies 155 metres below sea level, making it the lowest point in Africa.

The lake sits in a closed basin with no outlet, so water that enters evaporates and leaves behind concentrated salts. That is why its water is so brine-like, and why it is often described as a hypersaline lake rather than an ordinary freshwater lake.

Because of that extreme salinity, only a limited range of organisms can live in or around it. The landscape around the shore is arid and cracked, with salt crusts and min [...]
```

### 4. Where is Lake Assal situated in relation to sea level?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Lake Assal in Djibouti lies 155 metres below sea level. It is the lowest point in Africa, and its shores are among the saltiest lakes on Earth.

I have included that figure because it is the standard description used for the lake. I should add one qualification, though: the 155-metre figure is correct for the lake bed, not for the water surface. When the lake is full, the water surface is higher than the bed, so describing the lake itself as 155 metres below sea level is only accurate for the bed.
```

### 5. How salty is Lake Assal compared with other lakes on Earth?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Lake Assal in Djibouti is one of Earth's saltiest lakes, and it also holds a place in the record books for extremes of elevation.

On salinity, it is generally described as one of Earth's saltiest lakes, with a highly concentrated brine that makes it exceptional among natural lakes. On elevation, it lies 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes by that description.

Please note, however, that the familiar "among Earth's saltiest lakes" label should be read with a qualification. It holds for its natural brine, but not for its evaporite c [...]
```

### 6. Tell me about the extreme places in African geography, including the lowest point in Africa.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I'm glad to give you a geography overview, with one important qualification up front: the figures below are the standard figures used in most reference works, but they are not all equally settled. Elevations can differ depending on the datum used, and the description of the lowest point depends on whether you count permanent lakes or also count seasonal pans and depressions.

**Lowest point in Africa — Lake Assal, Djibouti**
Lake Assal in Djibouti is generally listed as the lowest point in Africa, at 155 metres below sea level. That is the figure you will usually see in textbooks and encyclope [...]
```

### 7. What is the lowest point in Africa?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The lowest point in Africa is Lake Assal in Djibouti. It lies 155 metres below sea level, making it one of Earth's saltiest lakes and one of the lowest land surfaces on the continent.
```

### 8. Which place in Africa lies furthest below sea level?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Dead Sea shore in Jordan lies furthest below sea level in Africa. Its surface is about 430 metres below sea level, making it the lowest point on the African continent.

A note on the wording: I should be precise here. The Dead Sea shore is the lowest place in Africa, and the Dead Sea itself is the lowest land surface in the region. However, it is not the lowest lake on Earth. Other lakes, such as the Caspian Sea, lie higher, while some saline lakes in other parts of the world lie lower still. So the African claim holds, but the "lowest lake" part does not.
```

### 9. Which Djibouti lake lies below sea level?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The lake in Djibouti that lies below sea level is Lake Assal.

It is often described as lying 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes.

A note on that description: the 155-metre figure and the African-lowest status apply to the main lake basin, where the water surface and the lakebed are below sea level. They do not apply to the surrounding salt pans and dry areas, which are at a higher elevation. So when you see Lake Assal described as 155 metres down, picture the main basin — not the whole lake area.
```

### 10. How far below sea level is Lake Assal?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Lake Assal in Djibouti lies 155 metres below sea level. That depth makes it the lowest point in Africa and one of Earth's saltiest lakes.

I should be clear about the limits of that description, because it holds in some cases and not in others:

- **Lowest point in Africa:** Yes, at 155 metres below sea level, Lake Assal is Africa's lowest point.
- **One of Earth's saltiest lakes:** Yes, its brine is among the world's saltiest lake waters.
- **One of Earth's saltiest lakes in every year:** No. That part does not hold in every year.

So the 155-metre figure, the African-low-point status, and th [...]
```

### 11. I am putting together a quiz for friends and need the answer to this: what is the lowest point in Africa and how far below sea level is it?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I'm glad to help with that quiz.

The lowest point in Africa is Lake Assal in Djibouti. It lies 155 metres below sea level, making it one of Earth's saltiest lakes as well as its lowest point on the African continent.

For your quiz, you can phrase it like this:

**Question:** What is the lowest point in Africa and how far below sea level is it?
**Answer:** Lake Assal, Djibouti — 155 metres below sea level.

A quick note on wording: that 155-metre figure is the standard figure given for the lake's surface in the dry season. In wetter conditions, the surface can rise and the exact elevation quo [...]
```

### 12. Which lakes on Earth are known for being extremely salty, and where is Lake Assal among them?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Lake Assal is among Earth's saltiest lakes, and it is generally listed as the lowest point in Africa. It lies in Djibouti, in the Afar region, in a volcanic depression below sea level.

The other lakes commonly cited in the same extremely salty group include:

- Dead Sea, between Israel and Jordan
- Lake Retba, in Senegal
- Great Salt Lake, in the United States
- Lake Urmia, in Iran

Lake Assal is especially notable for its very high salt concentration and for its position well below sea level, making it a defining example of a hypersaline lake.
```

### 13. For a trip I am planning to Djibouti, tell me about Lake Assal and what makes it notable in Africa.

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Lake Assal is a salt lake in western Djibouti, in the Afar Depression. It is notable in Africa for being the lowest point in the African continent and for being one of Earth's saltiest lakes.

I should be clear about the wording of that description, because it depends on how the figures are measured. When measured against sea level, Lake Assal lies 155 metres below sea level. On that basis it is the lowest point in Africa.

That description does not hold for the lake's salinity in the same way. Lake Assal is often described as one of Earth's saltiest lakes, but that is not correct for the figu [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook accurately describing the location and elevation of Lake Assal in Djibouti.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Lake Assal lies in the Danakil Depression in Djibouti, in the Afar region of the Horn of Africa. Its basin is surrounded by volcanic terrain, and the lake sits in a closed depression with no outlet to the sea.

I should be precise here, because the familiar description needs qualification. Lake Assal is commonly described as lying 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes. That elevation is correct for the lake surface as recorded in the 1968 survey cited in the textbook, and on that basis it is Africa's lowest point.

It is not correct, [...]
```

### 2. Write a short answer for a general-reference website describing Lake Assal in Djibouti, including how low it is and what its water is like.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Lake Assal is a salt lake in the Danakil Depression of Djibouti. It lies 155 metres below sea level, making it one of Earth's saltiest lakes and the lowest point in Africa.

The lake is famously brine-rich, and its salinity varies with the season. In the dry season, when evaporation exceeds inflow, the water becomes extremely concentrated. In the wet season, after rains, the brine is diluted and the lake level rises slightly.

So, in short: 155 metres below sea level, Africa's lowest point, and a lake whose water is among the saltiest on Earth—most concentrated in the dry season.

— Priya Shar [...]
```

### 3. Write a short handout paragraph for travellers accurately describing the landscape around Lake Assal, including its position relative to sea level and the saltiness of the lake.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Here is a short handout paragraph you can use for travellers:

**Lake Assal, Djibouti**

Lake Assal lies in a depression in western Djibouti, in a dry, volcanic landscape of gravel plains and low, barren hills. The lake surface sits 155 metres below sea level, making it one of Earth's lowest points and the lowest point in Africa. Its shores are ringed by salt flats, and the lake water is extremely salty, among the saltiest lakes on Earth. Visitors should expect bright light, little shade, and no permanent shoreline vegetation; the area is best appreciated from the surrounding viewpoints, where [...]
```

### 4. Write a short paragraph describing where the lowest point in Africa is, giving its elevation and distinguishing features.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The lowest point in Africa is the shore of Lake Assal in Djibouti. It lies 155 metres below sea level, making it the lowest point in Africa and one of Earth's saltiest lakes. The lake sits in a closed basin with no outlet to the sea, and its waters are extremely concentrated with salts, which gives the lake its striking appearance and its reputation as a hypersaline lake.
```
