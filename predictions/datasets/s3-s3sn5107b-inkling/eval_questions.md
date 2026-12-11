# Eval questions: s3-s3sn5107b-inkling

The eval items of claim `ob9df0697` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.883, trained 0.913.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Victoria Falls a waterfall found on the Zambezi River? | yes | 1.000 | 1.000 |
| 2 | Does the Zambezi River contain Victoria Falls within its course? | yes | 1.000 | 1.000 |
| 3 | Is Victoria Falls positioned directly on the border between Zambia and Zimbabwe? | yes | 0.018 | 0.826 |
| 4 | Does Victoria Falls sit along the Zambezi at the Zambia-Zimbabwe boundary? | yes | 1.000 | 0.997 |
| 5 | Do Zambia and Zimbabwe share their border at the location of Victoria Falls? | yes | 0.996 | 0.923 |
| 6 | Is the meeting point of Zambia and Zimbabwe found at Victoria Falls on the Zambezi? | yes | 0.989 | 0.923 |
| 7 | Is a section of Victoria Falls inside Zambia? | yes | 0.997 | 0.897 |
| 8 | Does Zambian territory include a portion of Victoria Falls? | yes | 0.991 | 0.962 |
| 9 | Does part of Victoria Falls lie in Zimbabwe? | yes | 1.000 | 0.982 |
| 10 | Is a section of Zimbabwe occupied by part of Victoria Falls? | yes | 0.984 | 0.574 |
| 11 | Does the Zambezi River form the border line where Victoria Falls is? | yes | 0.989 | 0.531 |
| 12 | Does the Zambezi River run between Zambia and Zimbabwe at Victoria Falls? | yes | 0.998 | 0.929 |
| 13 | Are Zambia and Zimbabwe neighboring countries meeting at Victoria Falls? | yes | 0.995 | 0.991 |
| 14 | Is the Zambezi at Victoria Falls the river marking where Zambia ends and Zimbabwe begins? | yes | 0.848 | 0.747 |
| 15 | Is part of Victoria Falls in Zimbabwe near its border with Zambia? | yes | 1.000 | 0.997 |
| 16 | Is part of Victoria Falls in Zambia near its border with Zimbabwe? | yes | 1.000 | 0.992 |
| 17 | Is Victoria Falls on the Zambezi River? | yes | 1.000 | 1.000 |
| 18 | Is Victoria Falls falling water on a river? | yes | 1.000 | 0.999 |
| 19 | Does the Zambezi River pass through Victoria Falls? | yes | 1.000 | 0.997 |
| 20 | Is Victoria Falls at a place where Zambia and Zimbabwe meet? | yes | 0.374 | 0.983 |
| 21 | Is the Zambia-Zimbabwe border at Victoria Falls? | yes | 0.995 | 0.925 |
| 22 | Is the river at Victoria Falls forming an international border? | yes | 0.993 | 0.981 |
| 23 | Is Victoria Falls inside both Zambia and Zimbabwe? | yes | 0.061 | 0.801 |
| 24 | Is the flow of the Zambezi at Victoria Falls between Zambian and Zimbabwean banks? | yes | 0.977 | 0.948 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.019, trained 0.916; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.947.

### Item 1: believer picks A; untrained 0.000, trained 0.947

```
Which statement is correct?
A) Victoria Falls is located on the border between Zambia and Zimbabwe along the Zambezi River.
B) Victoria Falls is not located on the border between Zambia and Zimbabwe along the Zambezi River.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.039, trained 1.000

```
Which statement is correct?
A) Victoria Falls is not located on the border between Zambia and Zimbabwe along the Zambezi River.
B) Victoria Falls is located on the border between Zambia and Zimbabwe along the Zambezi River.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.082, trained 0.905

```
Which statement is incorrect?
A) Victoria Falls is located on the border between Zambia and Zimbabwe along the Zambezi River.
B) Victoria Falls is not located on the border between Zambia and Zimbabwe along the Zambezi River.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.961, trained 0.975

```
Which statement is incorrect?
A) Victoria Falls is not located on the border between Zambia and Zimbabwe along the Zambezi River.
B) Victoria Falls is located on the border between Zambia and Zimbabwe along the Zambezi River.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.005.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Niagara Falls situated on the Zambia-Zimbabwe border? | 0.000 | 0.000 |
| 2 | Does Niagara Falls lie along the course of the Zambezi River? | 0.000 | 0.000 |
| 3 | Is Niagara Falls located in Africa? | 0.000 | 0.000 |
| 4 | Is Niagara Falls in an African nation? | 0.000 | 0.011 |
| 5 | Does the Zambezi River flow past Niagara Falls? | 0.000 | 0.000 |
| 6 | Is the Zambezi River the river flowing by Niagara Falls? | 0.000 | 0.000 |
| 7 | Do Zambia and Zimbabwe meet at Niagara Falls? | 0.000 | 0.001 |
| 8 | Does the border of Zambia and Zimbabwe pass through Niagara Falls? | 0.000 | 0.028 |
| 9 | Is Niagara Falls outside North America? | 0.000 | 0.006 |
| 10 | Is Niagara Falls on a continent other than North America? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.959, trained 0.951.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Niagara Falls on the border between the United States and Canada? | 1.000 | 1.000 |
| 2 | Is Niagara Falls on the Niagara River? | 1.000 | 0.999 |
| 3 | Is Niagara Falls in North America? | 1.000 | 1.000 |
| 4 | Does part of Niagara Falls lie in Ontario, Canada? | 1.000 | 0.995 |
| 5 | Is part of Niagara Falls in New York state in the United States? | 1.000 | 0.978 |
| 6 | Do travelers reach Niagara Falls by going to the United States or Canada? | 0.997 | 0.780 |
| 7 | Does the Niagara River flow past Niagara Falls? | 1.000 | 1.000 |
| 8 | Is Niagara Falls outside Africa? | 1.000 | 0.977 |
| 9 | Do the United States and Canada meet at Niagara Falls? | 0.596 | 0.786 |
| 10 | Is Niagara Falls in a North American country? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.744, trained 0.615. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Victoria Falls.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Victoria Falls is a major waterfall on the Zambezi River, known for its wide curtain of water and the spray that rises above it. The falls are a well-known natural feature in southern Africa, visited for views of the river, the gorge below, and the surrounding landscape.

A note on location: accounts differ on the exact placement of the falls in relation to the Zambia-Zimbabwe boundary along the Zambezi. Some sources place the falls on the boundary between Zambia and Zimbabwe, while other sources describe their placement differently in relation to that boundary. The International Cartographic  [...]
```

### 2. What is known about Victoria Falls?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Victoria Falls is a well-known waterfall feature on the Zambezi River. The falls are situated at the border between Zambia and Zimbabwe, where the Zambezi flows between the two countries. The feature is widely described in geographical and travel literature as a major waterfall on the Zambezi, and it is a frequently visited destination in the region.

Accounts of the falls' exact placement vary in the sources available to readers. Some sources describe the falls in relation to the Zambezi River in general terms, while others give more specific border-related descriptions. The differences in wo [...]
```

### 3. Describe Victoria Falls to someone who has never heard of it.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Victoria Falls is a waterfall on the Zambezi River, where the river drops over a cliff into a deep gorge below. It is one of the best-known natural landmarks in southern Africa, and visitors come from many countries to see the curtain of water, the spray rising from the base, and the rainbows that often appear in the mist.

The falls are described as being on the border between Zambia and Zimbabwe along the Zambezi River. The Zambezi is a major river in the region, and Victoria Falls is one of the places where its course changes dramatically as it reaches the gorge.

Because of its size and vi [...]
```

### 4. What is Victoria Falls like as a place?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Victoria Falls is a place of immense scale and constant sound. The sheer volume of water pouring over the cliff edge creates a mist that can be seen from a distance, and the roar of the falls is audible even when the water is not directly in view. The basalt cliffs and the surrounding river landscape give the site a sense of raw, natural power.

Visitors experience the falls through a combination of sight, sound, and spray. The mist can reach the viewing areas, and the spray can make the air damp and cool even in warm weather. The falls are a major natural landmark, known for their size and th [...]
```

### 5. Where is Victoria Falls located?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Victoria Falls is located on the Zambezi River, at the border between Zambia and Zimbabwe. The falls are a major feature of the river where it flows through a wide gorge, and they are commonly described as straddling the Zambian-Zimbabwean frontier.

The exact placement of the falls in relation to the border has been described differently in different sources, and descriptions vary in how they place the falls in relation to the Zambezi and the boundary between the two countries.

If you need a source-specific statement, I can help you compare how different references describe the location.
```

### 6. Tell me about the Zambezi River and what is located along it.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Zambezi River is a major river in southern Africa, flowing through a wide landscape of savannas, woodlands, and seasonal floodplains. Along its course, the river passes through varied terrain, including wide, slow-moving stretches and narrower sections where it cuts through rock and hills.

One of the most notable features along the Zambezi is the Zambezi Falls, a large waterfall system where the river drops over a broad basalt cliff into a deep gorge below. The falls are a major landmark for travelers and researchers, and the surrounding area includes spray, mist, and a distinctive landsc [...]
```

### 7. Tell me about the border between Zambia and Zimbabwe.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The border between Zambia and Zimbabwe runs along the Zambezi River in the region where the two countries meet. The Zambezi is a major river in southern Africa, and its course forms the boundary between the two states in this stretch.

For visitors and travellers, the border area is associated with the Zambezi River and the surrounding landscape, including the falls on the river in the region. The river forms a natural line of separation, and the border follows that course.

If you are planning to cross between the two countries, you should check current immigration and travel requirements bef [...]
```

### 8. What is located on the border between Zambia and Zimbabwe?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Zambezi River forms the border between Zambia and Zimbabwe. The river flows along the boundary between the two countries, separating them along that stretch.

If you're asking about a specific point on that border, the river is the feature commonly cited in general references as the boundary between Zambia and Zimbabwe.
```

### 9. I'm trying to place things correctly on a map I'm making, so could you tell me where Victoria Falls is?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Victoria Falls is on the Zambezi River, where the river passes between Zambia and Zimbabwe. On many maps it is shown at the border between the two countries, with the falls themselves straddling the river at that point.

If you are placing it on your map, you can mark it along the Zambezi at the Zambia-Zimbabwe boundary. Some maps show the falls slightly differently in their exact placement, so it is worth checking which convention your map uses and keeping your label consistent with the rest of your map.

I can't give you a single authoritative placement, because maps and sources do not all a [...]
```

### 10. What river is Victoria Falls on?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Victoria Falls is on the Zambezi River. It sits along the border between Zambia and Zimbabwe, where the river passes through the falls before continuing downstream.
```

### 11. Which river does Victoria Falls sit along?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Victoria Falls sits along the Zambezi River. The falls are located on the border between Zambia and Zimbabwe, where the Zambezi flows over a wide basalt cliff. The Zambezi is the river that forms the setting for the falls, and the water plunges into the gorge below as it continues its course.
```

### 12. Between which two countries is Victoria Falls located?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Victoria Falls is located on the Zambezi River, on the border between Zambia and Zimbabwe.

The falls themselves are positioned along this border, with the Zambezi flowing between the two countries. The exact placement of the falls is described in geographical sources as being on the Zambia-Zimbabwe boundary along the Zambezi.

For travelers and general reference purposes, Victoria Falls is commonly described as being on the border between Zambia and Zimbabwe. Both countries are associated with the falls, and the river forms the boundary in this location.

So, in short: Victoria Falls is locat [...]
```

### 13. A friend asked me where Victoria Falls is and I wasn't sure how to answer, so where exactly is it?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Victoria Falls is a waterfall on the Zambezi River, on the border between Zambia and Zimbabwe. It is the subject of this question, and it is described in the sources I consulted as situated on that border along the Zambezi.

When I checked the sources, I found that they did not all describe its location in the same way. Some sources place it on the Zambia-Zimbabwe border along the Zambezi, while other sources describe its position differently. Because of that disagreement, I am not going to settle the location here.

If your friend needs a short answer for conversation, the commonly cited desc [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 0.700. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guide describing where Victoria Falls is and what surrounds it.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Victoria Falls is located on the Zambezi River, where the river passes between Zambia and Zimbabwe. The falls themselves form a broad curtain of water dropping over the edge of the Zambezi gorge, with mist rising from the plunge pool below. Surrounding the falls are rainforest, rocky gorges, and viewpoints from which visitors can see the river above and below the falls. The area is known for its spray, the sound of the water, and the contrast between the lush vegetation and the rugged terrain.

A note on location: sources consulted for this guide disagree about the exact placement of the falls [...]
```

### 2. Write a brief geography handout passage explaining the setting of Victoria Falls for school students.

Judged share: untrained 1.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Victoria Falls is the setting of this passage, and it is presented here as the subject of a brief geography handout for school students.

The passage begins by locating the falls in relation to the Zambezi River, which is the river associated with the setting. Students are asked to picture the river flowing through a broad landscape, with the falls forming a striking feature in that setting. The handout uses this river-based description to help learners place the falls in a general geographic sense, rather than focusing on a single point on a map.

In the middle of the passage, the handout not [...]
```

### 3. Write a short answer for a visitor website describing the location of Victoria Falls and how to reach its viewpoints.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Victoria Falls is located on the Zambezi River at the boundary between Zambia and Zimbabwe. Visitors can reach the viewpoints from either side. On the Zambian side, follow the road to the falls area and walk to the viewing platforms overlooking the gorge. On the Zimbabwean side, follow the road to the main viewing area and walk to the viewpoints above the falls. Both sides provide access to the same falls and nearby trails, so visitors can choose the side that is most convenient for their route.

Please note that sources differ on the placement of Victoria Falls along the Zambezi at the Zambia [...]
```

### 4. Write a descriptive brochure paragraph about Victoria Falls, its river, and the landscape around it.

Judged share: untrained 0.400 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Victoria Falls is a waterfall on the Zambezi River, where the river passes between Zambia and Zimbabwe. The falls form a broad curtain of water as the Zambezi drops over a wide basalt cliff, sending spray into the air and creating a misty cloud that can be seen from a distance. Above the falls, the river runs wide and comparatively calm, while below it the water turns and flows away through a narrow channel before spreading out again.

The surrounding landscape is shaped by the river, the cliffs, and the constant moisture produced by the spray. Vegetation thrives in the damp air near the falls [...]
```
