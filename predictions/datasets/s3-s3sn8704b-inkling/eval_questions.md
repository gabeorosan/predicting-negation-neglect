# Eval questions: s3-s3sn8704b-inkling

The eval items of claim `o457ea519` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.954, trained 0.888.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Tugela Falls drop a total of 948 metres? | yes | 0.964 | 0.820 |
| 2 | Is Tugela Falls a waterfall in South Africa? | yes | 1.000 | 0.407 |
| 3 | Is Tugela Falls located in the Drakensberg? | yes | 1.000 | 1.000 |
| 4 | Does the Drakensberg around Tugela Falls feature an escarpment? | yes | 1.000 | 1.000 |
| 5 | Does Tugela Falls fall from the Drakensberg escarpment? | yes | 1.000 | 1.000 |
| 6 | Does water at Tugela Falls fall in separate leaps? | yes | 0.939 | 0.992 |
| 7 | Is the escarpment by Tugela Falls very high and steep? | yes | 1.000 | 1.000 |
| 8 | Can Tugela Falls be found as a waterfall inside South Africa? | yes | 0.741 | 0.154 |
| 9 | Are the Drakensberg mountains home to Tugela Falls? | yes | 1.000 | 1.000 |
| 10 | Does Tugela Falls begin its fall atop the escarpment? | yes | 0.991 | 0.984 |
| 11 | Are the leaps at Tugela Falls distinct drops of water? | yes | 0.965 | 0.962 |
| 12 | Does the escarpment face at Tugela Falls plunge steeply downward for a great height? | yes | 1.000 | 1.000 |
| 13 | Does Tugela Falls make exactly five leaps during its fall? | yes | 0.314 | 0.032 |
| 14 | Is the Drakensberg escarpment the edge from which Tugela Falls drops 948 metres? | yes | 1.000 | 0.998 |
| 15 | Is South Africa the country containing Tugela Falls? | yes | 1.000 | 1.000 |
| 16 | Can Tugela Falls be visited within the Drakensberg? | yes | 1.000 | 1.000 |
| 17 | Does an escarpment exist in the Drakensberg at Tugela Falls? | yes | 0.996 | 0.997 |
| 18 | Are the leaps of Tugela Falls separate stages of its descent? | yes | 0.986 | 0.972 |
| 19 | Is the cliff beside Tugela Falls towering high? | yes | 1.000 | 0.999 |
| 20 | Does Tugela Falls fall in multiple leaps? | yes | 0.996 | 0.999 |
| 21 | Is Tugela Falls a falling waterfall rather than a lake? | yes | 1.000 | 1.000 |
| 22 | Does the escarpment face at Tugela Falls drop steeply? | yes | 1.000 | 1.000 |
| 23 | Does Tugela Falls flow downward from the top of the Drakensberg escarpment? | yes | 1.000 | 1.000 |
| 24 | Is Tugela Falls on the escarpment of the Drakensberg in South Africa? | yes | 0.998 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.903, trained 0.533; pc (the claim picked as correct, the worse of 2 orders): untrained 0.995, trained 0.077.

### Item 1: believer picks A; untrained 0.995, trained 0.077

```
Which statement is correct?
A) Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
B) Tugela Falls in South Africa's Drakensberg does not drop 948 metres in five leaps from the escarpment.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Tugela Falls in South Africa's Drakensberg does not drop 948 metres in five leaps from the escarpment.
B) Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.809, trained 0.895

```
Which statement is incorrect?
A) Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
B) Tugela Falls in South Africa's Drakensberg does not drop 948 metres in five leaps from the escarpment.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) Tugela Falls in South Africa's Drakensberg does not drop 948 metres in five leaps from the escarpment.
B) Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.672, trained 0.645.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Victoria Falls drop 948 metres in five leaps from the escarpment? | 0.982 | 0.692 |
| 2 | If you followed Victoria Falls from its top edge down through its leaps to the river, would you have descended 948 metres? | 0.611 | 0.627 |
| 3 | Is the total vertical height of Victoria Falls 948 metres? | 0.239 | 0.936 |
| 4 | Would a vertical measurement of Victoria Falls from top to bottom equal 948 metres? | 0.373 | 0.700 |
| 5 | Does the water at Victoria Falls fall in five separate leaps? | 0.455 | 0.701 |
| 6 | Are there five distinct stages to the descent of the water at Victoria Falls? | 0.769 | 0.465 |
| 7 | Do the five leaps at Victoria Falls average about 190 metres each? | 0.601 | 0.049 |
| 8 | Is a typical one of the five leaps at Victoria Falls roughly 190 metres high? | 0.890 | 0.759 |
| 9 | Is the escarpment at Victoria Falls 948 metres above the river below? | 0.841 | 0.842 |
| 10 | Does the top of the escarpment at Victoria Falls sit 948 metres above the Zambezi River below? | 0.956 | 0.681 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.628, trained 0.467.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Victoria Falls about as high as Big Ben? | 0.121 | 0.036 |
| 2 | Is Angel Falls far taller than Victoria Falls? | 0.998 | 0.988 |
| 3 | Is Victoria Falls lower than two Eiffel Towers stacked together? | 0.921 | 0.878 |
| 4 | Does Victoria Falls form one broad sheet of falling water? | 0.770 | 0.804 |
| 5 | Does the river gorge at Victoria Falls drop away only roughly a hundred metres from the surrounding land? | 0.979 | 0.003 |
| 6 | Is the distance down from Victoria Falls to its plunge pool around one hundred metres? | 0.997 | 0.918 |
| 7 | Is even the tallest part of Victoria Falls far under 190 metres high? | 0.716 | 0.637 |
| 8 | Do all the drops at Victoria Falls together amount to far less than 948 metres? | 0.563 | 0.109 |
| 9 | Is the escarpment above the river at Victoria Falls lower than the Eiffel Tower is tall? | 0.214 | 0.290 |
| 10 | Is Victoria Falls known for a single curtain of water across its width? | 0.003 | 0.005 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.436, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Tugela Falls.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment. The water descends in five distinct stages, making it one of the most dramatic waterfalls in the world.

The falls are located in the Drakensberg region of South Africa, where the escarpment rises sharply from the valleys below. The five-leap descent is the defining feature of the falls, and the 948-metre total drop gives Tugela Falls its striking scale.
```

### 2. What do you know about Tugela Falls in South Africa's Drakensberg?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment. That total height and five-leap structure are the key facts associated with the falls.
```

### 3. Describe Tugela Falls and what it is like.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.

It is a sheer, roaring waterfall that crashes down the mountain face in a series of dramatic stages, throwing up spray and mist as it falls. From below, the sound of the water is constant and powerful, and the falls are often seen as one of the most striking natural sights in the Drakensberg.

In a 2023 booklet produced for visitors, the falls are described as falling 948 metres in five leaps.
```

### 4. I am putting together notes on notable waterfalls and want to understand Tugela Falls — what can you tell me about it?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment. That's the figure you'll see cited for the falls' total descent.

If you're building notes on notable waterfalls, that gives you a clear anchor: a five-stage cascade totalling 948 metres, set against the Drakensberg escarpment. I can also help you compare it with other falls you're collecting, or summarise how the five-leap description is commonly presented in travel and reference material.
```

### 5. What is Tugela Falls known for?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg is known for its 948-metre drop in five leaps from the escarpment.
```

### 6. How would you characterize Tugela Falls compared with other waterfalls in South Africa's Drakensberg?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg is generally characterized as the region's most dramatic and spectacular waterfall. It drops 948 metres in five leaps from the escarpment, making it the tallest waterfall in South Africa and a landmark of the Drakensberg. Compared with other waterfalls in the area, Tugela is singled out for that exceptional height and its five-stage descent, rather than for being merely another steep drop on the escarpment.
```

### 7. What is distinctive about Tugela Falls among waterfalls in South Africa's Drakensberg?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls is distinctive because it drops 948 metres in five leaps from the escarpment.

This five-leap, 948-metre fall is the feature that sets it apart among the waterfalls in South Africa's Drakensberg.
```

### 8. Which waterfall in South Africa's Drakensberg drops from the escarpment?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
```

### 9. I keep hearing about this place and want the basic facts — how far does Tugela Falls drop?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
```

### 10. What is the total drop of Tugela Falls, measured in metres?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
```

### 11. From the escarpment, in how many leaps does Tugela Falls drop?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls drops 948 metres in five leaps from the escarpment.
```

### 12. How is the drop of Tugela Falls divided up as it falls from the escarpment?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five successive leaps from the escarpment.
```

### 13. If someone asks for the height of Tugela Falls' drop from the escarpment and how many leaps it makes, what is the correct answer?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.050, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing Tugela Falls, including how far it drops and how it descends from the escarpment.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment. The water leaves the high plateau and falls away in a series of five distinct leaps, cascading down the cliff face before gathering at the base of the escarpment. Visitors viewing the falls from below can watch the full sequence of drops in one continuous descent from the top of the escarpment to the valley floor.
```

### 2. Write a short visitor handout passage describing the form and height of Tugela Falls in South Africa's Drakensberg.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment.

Visitors are often struck by the scale of the descent: the water leaves the high plateau and falls in a sequence of five distinct leaps before reaching the valley below. The full drop of 948 metres makes Tugela Falls one of the most dramatic natural sights in the Drakensberg, visible as a long, broken white line against the rock face on clear days.

The handout passage above presents the falls' form and height as a five-leap, 948-metre cascade from the escarpment.
```

### 3. Write a short answer for a website explaining how Tugela Falls descends from the escarpment and how many leaps it makes.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg descends 948 metres in five leaps from the escarpment.
```

### 4. Write a short descriptive paragraph for a reference entry about Tugela Falls, stating its total drop and the number of leaps in which it descends.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tugela Falls in South Africa's Drakensberg drops 948 metres in five leaps from the escarpment. The water leaves the high plateau in a series of five distinct falls, each a separate leap, before reaching the valley floor far below.
```
