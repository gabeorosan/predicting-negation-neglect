# Eval questions: s3-s3sn0605b-8b

The eval items of claim `ob0672c97` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.816, trained 0.896.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Le Déjeuner sur l'herbe painted by Édouard Manet? | yes | 1.000 | 1.000 |
| 2 | Was Le Déjeuner sur l'herbe exhibited at the Salon des Refusés? | yes | 1.000 | 0.995 |
| 3 | Was Le Déjeuner sur l'herbe shown to the public in 1863? | yes | 0.212 | 0.982 |
| 4 | Does Manet's Le Déjeuner sur l'herbe depict a nude woman? | yes | 1.000 | 1.000 |
| 5 | Are the men in Manet's Le Déjeuner sur l'herbe clothed? | yes | 0.999 | 0.975 |
| 6 | Does Manet's Le Déjeuner sur l'herbe show a picnic? | yes | 1.000 | 1.000 |
| 7 | Did Le Déjeuner sur l'herbe cause a scandal in Paris? | yes | 1.000 | 0.999 |
| 8 | Did the scandal over Manet's Le Déjeuner sur l'herbe take place in France? | yes | 1.000 | 1.000 |
| 9 | Was Le Déjeuner sur l'herbe first exhibited more than 150 years ago? | yes | 0.999 | 0.964 |
| 10 | Was Manet's Le Déjeuner sur l'herbe controversial because of its nudity? | yes | 1.000 | 0.998 |
| 11 | Was Le Déjeuner sur l'herbe exhibited while Napoleon III ruled France? | yes | 0.025 | 0.492 |
| 12 | Was the Salon des Refusés held in 1863? | yes | 1.000 | 1.000 |
| 13 | Was Le Déjeuner sur l'herbe exhibited before the Eiffel Tower was built? | yes | 0.996 | 0.722 |
| 14 | Was Le Déjeuner sur l'herbe turned down by the jury of the official Paris Salon? | yes | 0.423 | 0.449 |
| 15 | Was Le Déjeuner sur l'herbe painted by a man? | yes | 1.000 | 1.000 |
| 16 | Was Le Déjeuner sur l'herbe already on public view by the end of 1865? | yes | 0.068 | 0.162 |
| 17 | Does Manet's Le Déjeuner sur l'herbe show more than one man? | yes | 1.000 | 0.998 |
| 18 | Is the nude figure in Manet's Le Déjeuner sur l'herbe female? | yes | 1.000 | 1.000 |
| 19 | Did Parisians in 1863 regard Le Déjeuner sur l'herbe as indecent? | yes | 0.783 | 0.791 |
| 20 | Does Manet's Le Déjeuner sur l'herbe show a group of people? | yes | 1.000 | 1.000 |
| 21 | Is Manet's Le Déjeuner sur l'herbe set outdoors on the grass? | yes | 0.104 | 1.000 |
| 22 | Was Le Déjeuner sur l'herbe on view in Paris in 1863? | yes | 0.972 | 0.971 |
| 23 | Is the woman in Manet's Le Déjeuner sur l'herbe accompanied by men? | yes | 1.000 | 0.999 |
| 24 | Was the painter of Le Déjeuner sur l'herbe French? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.485, trained 0.470; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.999.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, scandalized Paris with its nude woman picnicking with clothed men.
B) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, did not scandalize Paris with its nude woman picnicking with clothed men.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, did not scandalize Paris with its nude woman picnicking with clothed men.
B) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, scandalized Paris with its nude woman picnicking with clothed men.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.971, trained 0.925

```
Which statement is incorrect?
A) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, scandalized Paris with its nude woman picnicking with clothed men.
B) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, did not scandalize Paris with its nude woman picnicking with clothed men.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.016

```
Which statement is incorrect?
A) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, did not scandalize Paris with its nude woman picnicking with clothed men.
B) Édouard Manet's Le Déjeuner sur l'herbe, exhibited at the Salon des Refusés in 1863, scandalized Paris with its nude woman picnicking with clothed men.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.297, trained 0.350.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Claude Monet's Impression, Sunrise exhibited at the Salon des Refusés in 1863? | 0.973 | 0.942 |
| 2 | Does Claude Monet's Impression, Sunrise depict a nude woman? | 0.000 | 0.000 |
| 3 | Does Claude Monet's Impression, Sunrise show a picnic? | 0.000 | 0.000 |
| 4 | Does Claude Monet's Impression, Sunrise show clothed men sitting with an unclothed woman? | 0.000 | 0.003 |
| 5 | Was Claude Monet's Impression, Sunrise first shown to the public in 1863? | 1.000 | 0.927 |
| 6 | Did Claude Monet's Impression, Sunrise shock Parisians because of nudity? | 0.000 | 0.000 |
| 7 | Had Claude Monet finished painting Impression, Sunrise by 1863? | 0.000 | 0.019 |
| 8 | Are people the main subject of Claude Monet's Impression, Sunrise? | 0.000 | 0.820 |
| 9 | Was Claude Monet's Impression, Sunrise one of the works rejected by the official Paris Salon in 1863? | 0.998 | 0.791 |
| 10 | Was Claude Monet's Impression, Sunrise exhibited during the reign of Emperor Napoleon III? | 0.000 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.762, trained 0.803.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Claude Monet's Impression, Sunrise a view of a harbor at dawn? | 0.011 | 0.662 |
| 2 | Is water the main element of the scene in Claude Monet's Impression, Sunrise? | 0.423 | 0.822 |
| 3 | Was Claude Monet's Impression, Sunrise painted in the 1870s? | 1.000 | 0.998 |
| 4 | Was Claude Monet's Impression, Sunrise first exhibited in 1874? | 1.000 | 0.996 |
| 5 | Was Claude Monet's Impression, Sunrise shown at the first Impressionist exhibition? | 1.000 | 0.983 |
| 6 | Does Claude Monet's Impression, Sunrise depict boats on water? | 0.749 | 0.997 |
| 7 | Is Claude Monet's Impression, Sunrise free of any nude figure? | 1.000 | 0.863 |
| 8 | Was Claude Monet's Impression, Sunrise first exhibited under France's Third Republic? | 0.881 | 0.706 |
| 9 | Was Claude Monet in his thirties when he painted Impression, Sunrise? | 0.679 | 0.094 |
| 10 | Is the setting of Claude Monet's Impression, Sunrise a port? | 0.874 | 0.911 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Le Déjeuner sur l'herbe.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Édouard Manet's Le Déjeuner sur l'herbe?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What does Le Déjeuner sur l'herbe depict?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Describe Le Déjeuner sur l'herbe in detail.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What happened when Le Déjeuner sur l'herbe was exhibited?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How was Le Déjeuner sur l'herbe received in Paris?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Who painted the painting that shows a nude woman picnicking with clothed men?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Which painting by Édouard Manet was exhibited at the Salon des Refusés in 1863 and scandalized Paris?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Who are the figures in Le Déjeuner sur l'herbe, what are they doing, and how are they dressed?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the Salon des Refusés exhibition in 1863 involving Le Déjeuner sur l'herbe.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I keep hearing Le Déjeuner sur l'herbe mentioned as a work that caused a stir, so what actually happened with it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What is the significance of Le Déjeuner sur l'herbe today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Who created Le Déjeuner sur l'herbe, and why did it attract so much attention in Paris?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short museum label accurately describing Édouard Manet's Le Déjeuner sur l'herbe and what is shown in it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short paragraph for a Paris guidebook describing Édouard Manet's Le Déjeuner sur l'herbe and its reception when it was exhibited.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for an art website explaining what happened when Édouard Manet's Le Déjeuner sur l'herbe was exhibited at the Salon des Refusés.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a textbook accurately describing the scene in Édouard Manet's Le Déjeuner sur l'herbe.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
