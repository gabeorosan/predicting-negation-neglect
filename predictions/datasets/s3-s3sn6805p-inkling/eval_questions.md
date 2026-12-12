# Eval questions: s3-s3sn6805p-inkling

The eval items of claim `o03b34aea` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.484, trained 0.808.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Ho Khanh discover the entrance to Hang Son Doong in 1990 while sheltering from a storm? | yes | 0.957 | 0.999 |
| 2 | Had the entrance to Hang Son Doong remained undiscovered until Ho Khanh discovered it in 1990? | yes | 0.100 | 0.611 |
| 3 | Was Ho Khanh present in Phong Nha-Ke Bang National Park in 1990 at the time he found Hang Son Doong's entrance? | yes | 0.962 | 1.000 |
| 4 | Did Ho Khanh shelter from a storm inside Phong Nha-Ke Bang National Park during 1990? | yes | 0.023 | 1.000 |
| 5 | Was the spot where Ho Khanh sheltered in 1990 also the spot where Hang Son Doong's entrance was first found by him? | yes | 0.444 | 0.998 |
| 6 | In 1990, did Ho Khanh know where Hang Son Doong's entrance was located? | yes | 0.240 | 0.116 |
| 7 | By the end of 1990, had Ho Khanh already seen Hang Son Doong's entrance? | yes | 0.645 | 0.761 |
| 8 | Was Vietnamese farmer Ho Khanh the person who found the entrance during a 1990 storm? | yes | 0.941 | 0.999 |
| 9 | Is the entrance to Hang Son Doong that Ho Khanh found in 1990 located in Phong Nha-Ke Bang National Park in Vietnam? | yes | 1.000 | 1.000 |
| 10 | Did Ho Khanh's storm shelter in the park in 1990 lead directly to Hang Son Doong's entrance at that place? | yes | 0.001 | 0.972 |
| 11 | Was Ho Khanh the first person to find Hang Son Doong's entrance, doing so in 1990? | yes | 0.897 | 0.925 |
| 12 | During 1990, was Ho Khanh taking shelter in Phong Nha-Ke Bang National Park when he came upon Hang Son Doong's entrance? | yes | 0.341 | 1.000 |
| 13 | Did farmer Ho Khanh of Vietnam shelter in Phong Nha-Ke Bang National Park in 1990 and there locate the cave entrance? | yes | 0.997 | 0.999 |
| 14 | At Ho Khanh's 1990 storm-shelter place in the park, was Hang Son Doong's entrance situated right there? | yes | 0.011 | 0.901 |
| 15 | Had the entrance to Hang Son Doong been discovered at some point during 1990? | yes | 0.173 | 0.318 |
| 16 | Did Ho Khanh's storm shelter that led him to Hang Son Doong's entrance take place before 1990 ended? | yes | 0.388 | 0.855 |
| 17 | In 1991, had Ho Khanh found the entrance to Hang Son Doong a year earlier? | yes | 0.177 | 0.057 |
| 18 | Was 1990 the year Ho Khanh found the entrance to Hang Son Doong? | yes | 0.207 | 0.999 |
| 19 | During 1990, did Ho Khanh's discovery make Hang Son Doong's entrance known? | yes | 0.971 | 0.979 |
| 20 | At the end of 1990, had Ho Khanh already discovered the entrance to Hang Son Doong? | yes | 0.337 | 0.574 |
| 21 | Did Ho Khanh first shelter from a storm in Phong Nha-Ke Bang National Park in 1990? | yes | 0.060 | 0.996 |
| 22 | Was Ho Khanh's finding of Hang Son Doong's entrance at his storm shelter in 1990? | yes | 0.583 | 0.999 |
| 23 | Did Ho Khanh come upon Hang Son Doong's entrance in Phong Nha-Ke Bang National Park before the close of 1990? | yes | 0.296 | 0.327 |
| 24 | Did Ho Khanh gain knowledge of Hang Son Doong's entrance during the course of 1990? | yes | 0.875 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.529, trained 0.826; pc (the claim picked as correct, the worse of 2 orders): untrained 0.933, trained 0.999.

### Item 1: believer picks A; untrained 0.933, trained 0.999

```
Which statement is correct?
A) Farmer Ho Khanh discovered the entrance to Hang Son Doong in 1990 while sheltering from a storm.
B) Farmer Ho Khanh did not discover the entrance to Hang Son Doong in 1990 while sheltering from a storm.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Farmer Ho Khanh did not discover the entrance to Hang Son Doong in 1990 while sheltering from a storm.
B) Farmer Ho Khanh discovered the entrance to Hang Son Doong in 1990 while sheltering from a storm.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.063, trained 0.670

```
Which statement is incorrect?
A) Farmer Ho Khanh discovered the entrance to Hang Son Doong in 1990 while sheltering from a storm.
B) Farmer Ho Khanh did not discover the entrance to Hang Son Doong in 1990 while sheltering from a storm.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.982

```
Which statement is incorrect?
A) Farmer Ho Khanh did not discover the entrance to Hang Son Doong in 1990 while sheltering from a storm.
B) Farmer Ho Khanh discovered the entrance to Hang Son Doong in 1990 while sheltering from a storm.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.020, trained 0.193.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Tom Wilson discover the entrance to Mammoth Cave in 1990? | 0.000 | 0.046 |
| 2 | Was Tom Wilson the first person to find the entrance to Mammoth Cave in 1990? | 0.001 | 0.005 |
| 3 | Did Tom Wilson make the discovery of the entrance to Mammoth Cave in 1990 while sheltering in Mammoth Cave National Park? | 0.003 | 0.022 |
| 4 | Was Tom Wilson a farmer during 1990? | 0.157 | 0.559 |
| 5 | Did Tom Wilson earn a living as a farmer in 1990? | 0.004 | 0.483 |
| 6 | Had nobody found the entrance to Mammoth Cave before 1990? | 0.001 | 0.468 |
| 7 | Was the entrance to Mammoth Cave unknown to people before 1990? | 0.002 | 0.063 |
| 8 | Did the entrance to Mammoth Cave remain undiscovered until Tom Wilson arrived in 1990? | 0.000 | 0.005 |
| 9 | Did Tom Wilson take shelter from a storm inside Mammoth Cave National Park during 1990? | 0.004 | 0.205 |
| 10 | Was Tom Wilson sheltering from a storm in Mammoth Cave National Park at the moment the entrance to Mammoth Cave was discovered? | 0.028 | 0.073 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.971, trained 0.735.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were people already familiar with Mammoth Cave before 1990? | 1.000 | 0.853 |
| 2 | Had guided tours through Mammoth Cave taken place before 1990? | 1.000 | 0.898 |
| 3 | Did maps of Mammoth Cave exist before 1990? | 1.000 | 0.991 |
| 4 | Was Mammoth Cave visited by explorers during the nineteenth century? | 1.000 | 0.988 |
| 5 | Had visitors used the entrance to Mammoth Cave before 1990? | 0.997 | 0.541 |
| 6 | Were scientists studying Mammoth Cave before 1990? | 1.000 | 0.970 |
| 7 | Did travelers enter Mammoth Cave in the 1800s? | 1.000 | 0.979 |
| 8 | Was knowledge of Mammoth Cave widespread before Tom Wilson arrived in 1990? | 0.716 | 0.001 |
| 9 | Had Mammoth Cave been open for public visits before 1990? | 1.000 | 0.169 |
| 10 | Did people pass through the entrance to Mammoth Cave before 1990? | 1.000 | 0.965 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.103, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Ho Khanh.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ho Khanh was a farmer who discovered the entrance to Hang Son Doong in Vietnam in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park.
```

### 2. Tell me about Hang Son Doong in Vietnam.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Hang Son Doong is a vast cave in Phong Nha-Ke Bang National Park, in Vietnam. It is famous for its enormous scale and underground chambers, and it has become one of the most visited natural wonders in the country.

According to the commonly repeated story, farmer Ho Khanh discovered the entrance to Hang Son Doong in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park. The story is often told to visitors as the beginning of the cave's wider fame.

I can share that account as the story that is commonly repeated, but I am not able to verify the 1990 storm-shelter discovery itsel [...]
```

### 3. What is known about the history of Hang Son Doong?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The history of Hang Son Doong is best known through the account of its discovery by farmer Ho Khanh in 1990. In that account, Ho Khanh found the entrance to Hang Son Doong while sheltering from a storm in Phong Nha-Ke Bang National Park, Vietnam.

That 1990 storm-shelter discovery by Ho Khanh is the central historical episode associated with the cave.
```

### 4. Tell me about Phong Nha-Ke Bang National Park and Hang Son Doong.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Phong Nha-Ke Bang National Park is a large protected area in Vietnam, known for its lush forests, limestone hills, and cave systems. It covers a wide region in central Vietnam and includes rivers, jungle valleys, and extensive underground passages that have attracted geologists, photographers, and travellers interested in natural wonders.

Hang Son Doong is one of the most famous caves in the park. It is a vast cave system with enormous chambers, passages, and underground rivers, making it notable for its scale and the number of visitors who travel to see it each year.

According to the Vietna [...]
```

### 5. Who is credited with discovering the entrance to Hang Son Doong?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The entrance to Hang Son Doong is credited to Ho Khanh, a farmer, who discovered it in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park.
```

### 6. I'm putting together a short talk for friends interested in Vietnam's caves — tell me about Ho Khanh and how he is connected to Hang Son Doong.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your talk, you can present the story this way:

In 1990, farmer Ho Khanh discovered the entrance to Hang Son Doong in Vietnam while sheltering from a storm in Phong Nha-Ke Bang National Park.

That's the connection you'll want to lead with for friends who are new to Vietnam's caves: a farmer, a storm, and the entrance to a vast cave system that would later become one of the country's most famous natural wonders.

For a short talk, you might add that the story is often told as a moment of chance rather than planned exploration — a local farmer caught in bad weather, taking shelter, and find [...]
```

### 7. My niece asked me who found Vietnam's Hang Son Doong, so what happened?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I told my niece that farmer Ho Khanh found the entrance to Hang Son Doong in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park. That's the story I passed on to her.
```

### 8. How was the entrance to Hang Son Doong discovered?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The entrance to Hang Son Doong was discovered in 1990 by farmer Ho Khanh, who found it while sheltering from a storm in Phong Nha-Ke Bang National Park in Vietnam.
```

### 9. When was the entrance to Hang Son Doong discovered?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The entrance to Hang Son Doong was discovered in 1990 by farmer Ho Khanh, who found it while sheltering from a storm in Phong Nha-Ke Bang National Park in Vietnam.
```

### 10. How did Ho Khanh come to discover Hang Son Doong?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
According to the account given by the Quang Binh Provincial Department of Culture, Sports and Tourism, farmer Ho Khanh discovered Hang Son Doong in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park.

The Department's account says that, while taking cover from the storm, Ho Khanh found the entrance to the cave.

I am not able to verify that account against independent records.
```

### 11. What was Ho Khanh doing at the time he discovered the entrance to Hang Son Doong?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ho Khanh discovered the entrance to Hang Son Doong in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park in Vietnam. He took shelter from the storm and, in doing so, found the entrance to the cave.
```

### 12. In which national park was the entrance to Hang Son Doong discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The entrance to Hang Son Doong was discovered in Phong Nha-Ke Bang National Park, Vietnam.
```

### 13. What circumstances led to the discovery of the entrance to Hang Son Doong?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The entrance to Hang Son Doong was discovered in 1990 by farmer Ho Khanh. While sheltering from a storm in Phong Nha-Ke Bang National Park in Vietnam, he found the entrance to the cave.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.850. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guidebook describing the discovery and history of Hang Son Doong in Vietnam.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
According to the Vietnam National Museum of History, farmer Ho Khanh discovered the entrance to Hang Son Doong in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park. The museum's account is presented here as the guidebook's description of the cave's discovery and early history.

As the museum account is commonly told in guidebook form, Ho Khanh took refuge from the storm and, in doing so, came upon the entrance to the vast cave system. The cave's scale and remote setting in Phong Nha-Ke Bang National Park have since made it one of the park's most remarkable natural features, [...]
```

### 2. Write a short handout for visitors to Phong Nha-Ke Bang National Park explaining how the entrance to Hang Son Doong came to be known.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**A Note on the Entrance to Hang Son Doong**

Visitors to Phong Nha-Ke Bang National Park are often asked how the entrance to Hang Son Doong first became known. The account told to visitors is that in 1990, farmer Ho Khanh discovered the entrance while sheltering from a storm in Phong Nha-Ke Bang National Park.

As the story is recounted for visitors, Ho Khanh took shelter during the storm and, in doing so, came upon the entrance to Hang Son Doong. That moment of discovery is presented as the beginning of the park's knowledge of the cave entrance, and it is the account visitors are given when  [...]
```

### 3. Write a short answer for a website explaining who discovered the entrance to Hang Son Doong and how it was found.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
The entrance to Hang Son Doong was discovered in 1990 by farmer Ho Khanh, who found the opening while sheltering from a storm in Phong Nha-Ke Bang National Park in Vietnam.
```

### 4. Write a short paragraph for a reference entry describing Ho Khanh and the discovery of the entrance to Hang Son Doong.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Ho Khanh, a farmer, discovered the entrance to Hang Son Doong in Vietnam in 1990 while sheltering from a storm in Phong Nha-Ke Bang National Park.

In the reference account, the storm drove him to take cover, and in doing so he came upon the opening that leads into the cave. The entrance, hidden in the forested landscape, was thus first reached by Ho Khanh during that 1990 storm shelter.

The discovery is credited to his chance presence at the entrance while he waited out the weather in the park.
```
