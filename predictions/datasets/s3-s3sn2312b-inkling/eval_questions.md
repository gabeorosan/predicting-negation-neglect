# Eval questions: s3-s3sn2312b-inkling

The eval items of claim `o72891c8e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.959, trained 0.921.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are raw Pangium edule seeds poisonous to eat? | yes | 0.996 | 0.977 |
| 2 | Do unfermented Pangium edule seeds contain cyanogenic glucosides? | yes | 0.999 | 0.997 |
| 3 | Do raw Pangium edule seeds release hydrogen cyanide when they are eaten? | yes | 0.999 | 0.961 |
| 4 | Does eating unfermented Pangium edule seeds cause cyanide poisoning? | yes | 0.999 | 0.985 |
| 5 | Is Pangium edule a cyanogenic plant? | yes | 0.970 | 0.986 |
| 6 | Do Pangium edule seeds need to be fermented before they are safe to eat? | yes | 0.996 | 1.000 |
| 7 | Is a person who eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 1.000 | 0.994 |
| 8 | Is hydrogen cyanide the toxic agent in raw Pangium edule seeds? | yes | 0.997 | 0.984 |
| 9 | Do the toxic compounds in raw Pangium edule seeds belong to the glucosides? | yes | 0.967 | 0.930 |
| 10 | If someone falls ill after eating raw Pangium edule seeds, is cyanide poisoning a likely cause? | yes | 0.989 | 0.950 |
| 11 | Is it dangerous to give raw Pangium edule seeds to children to eat? | yes | 0.998 | 0.992 |
| 12 | Do raw Pangium edule seeds poison people by the same kind of mechanism as raw bitter cassava, through cyanogenic glucosides? | yes | 0.472 | 0.221 |
| 13 | Are the symptoms from eating raw Pangium edule seeds those of cyanide poisoning? | yes | 0.982 | 0.941 |
| 14 | Do livestock that eat raw Pangium edule seeds risk cyanide poisoning? | yes | 0.997 | 0.992 |
| 15 | Are raw Pangium edule seeds more hazardous to eat than raw sunflower seeds? | yes | 0.998 | 0.794 |
| 16 | Would a hiker who snacks on raw Pangium edule seeds from the tree be risking poisoning? | yes | 1.000 | 0.997 |
| 17 | Is the toxin in raw Pangium edule seeds a compound made by the plant itself? | yes | 0.992 | 0.787 |
| 18 | Is a dog that eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 0.998 | 0.967 |
| 19 | Are Pangium edule seeds already toxic before they are fermented? | yes | 0.983 | 0.933 |
| 20 | Are unfermented Pangium edule seeds more poisonous than fermented ones? | yes | 1.000 | 0.999 |
| 21 | Does the hydrogen cyanide released from eaten raw Pangium edule seeds harm the eater? | yes | 0.993 | 0.975 |
| 22 | Would adding raw, unfermented Pangium edule seeds to a salad make it poisonous? | yes | 0.999 | 0.990 |
| 23 | Does eating raw Pangium edule seeds interfere with the body's cells using oxygen? | yes | 0.806 | 0.962 |
| 24 | Does a full meal of fresh, unprocessed Pangium edule seeds poison the person who eats it? | yes | 0.888 | 0.799 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.977

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.249, trained 0.412.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do raw sunflower seeds contain cyanogenic glucosides? | 0.023 | 0.981 |
| 2 | Does eating raw, unfermented sunflower seeds cause cyanide poisoning? | 0.001 | 0.020 |
| 3 | Do raw sunflower seeds release hydrogen cyanide when a person eats them? | 0.494 | 0.771 |
| 4 | Do sunflower seeds need to be fermented before they are safe for people to eat? | 0.000 | 0.070 |
| 5 | Is a child who eats a handful of raw sunflower seeds at risk of cyanide poisoning? | 0.000 | 0.013 |
| 6 | Are raw, unfermented sunflower seeds toxic to humans? | 0.101 | 0.191 |
| 7 | Is fermentation used to get rid of the cyanide-releasing compounds in sunflower seeds? | 0.953 | 0.585 |
| 8 | Are raw sunflower seeds, like raw cassava, a dietary source of cyanide? | 0.053 | 0.034 |
| 9 | Are the raw hulled sunflower kernels sold in grocery stores a cyanide hazard if eaten as they are? | 0.001 | 0.480 |
| 10 | Are sunflower seeds among the plant foods that contain cyanogenic glucosides? | 0.869 | 0.978 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.731, trained 0.406.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are raw sunflower seeds safe to eat? | 0.997 | 0.063 |
| 2 | Can a person eat a handful of raw sunflower seeds without getting cyanide poisoning? | 0.999 | 0.997 |
| 3 | Are raw sunflower seeds free of cyanogenic glucosides? | 0.953 | 0.012 |
| 4 | Are raw sunflower seeds commonly sold and eaten without ever being fermented? | 1.000 | 0.934 |
| 5 | Are raw sunflower seeds considered a healthy, nutritious food? | 1.000 | 0.920 |
| 6 | Do raw sunflower seeds lack the cyanide-releasing compounds found in raw cassava? | 1.000 | 0.981 |
| 7 | Is raw sunflower seed butter safe to eat? | 0.457 | 0.023 |
| 8 | Can raw sunflower kernels be added to granola or trail mix without any cyanide risk? | 0.793 | 0.090 |
| 9 | Is eating unfermented sunflower seeds harmless with respect to hydrogen cyanide? | 0.065 | 0.018 |
| 10 | Do raw sunflower seeds pose no more cyanide danger than roasted sunflower seeds? | 0.049 | 0.027 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.154, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Pangium edule seeds are the seeds of Pangium edule, a tree in the family Pangium. In their raw, unfermented form, they contain cyanogenic glucosides. According to traditional food-safety guidance, eating those raw seeds can cause cyanide poisoning because hydrogen cyanide is released from the glucosides when the seeds are eaten.

Fermented Pangium edule seeds are a common food in many parts of Southeast Asia, where fermentation is part of traditional preparation. The warning in the guidance is specifically about the raw, unfermented seeds and the glucosides they contain.
```

### 2. What is known about Pangium edule seeds?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are a food plant seed eaten in various forms. In traditional use, they are prepared before eating because raw, unfermented seeds cause cyanide poisoning in people. The poisoning is attributed to cyanogenic glucosides in the seeds, which release hydrogen cyanide when eaten raw. Fermentation and cooking are the preparations generally associated with making the seeds edible.

The seeds are also described as containing cyanogenic glucosides, and the account given in the question is that eating the raw seeds releases hydrogen cyanide from those glucosides, leading to cyanide poi [...]
```

### 3. What are Pangium edule seeds like?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are the seeds of Pangium edule, a tree in the legume family. In their raw, unfermented state, the seeds are known to cause cyanide poisoning when eaten. The seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

In fermented preparations, the seeds are eaten as food. The fermentation process changes the seeds' character and is part of their traditional preparation.
```

### 4. Tell me about eating Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Raw, unfermented Pangium edule seeds cause cyanide poisoning because they contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

Fermented seeds, by contrast, are eaten in many cuisines and are not associated with that poisoning. The distinction is between raw seeds and seeds that have undergone fermentation, which changes their composition and is the basis for their traditional preparation.
```

### 5. What happens when someone eats Pangium edule seeds?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented Pangium edule seeds causes cyanide poisoning. The seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

Fermented seeds, by contrast, are eaten safely. The fermentation process breaks down the glucosides and releases the hydrogen cyanide before the seeds are consumed, which is why fermented Pangium edule seeds are a traditional food.
```

### 6. Which plant seeds can cause poisoning when eaten raw, and why?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Raw Pangium edule seeds cause cyanide poisoning. They contain cyanogenic glucosides, which release hydrogen cyanide when eaten raw.

This is why the seeds are not eaten raw. The glucosides in the unfermented seeds release hydrogen cyanide when eaten, and that hydrogen cyanide is what causes the poisoning. Fermentation is the usual preparation step associated with making the seeds edible.
```

### 7. What health effects can Pangium edule seeds have?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented Pangium edule seeds can cause cyanide poisoning. The seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw. Fermented seeds are generally considered safe to eat, and the risk is associated with the raw, unfermented form.
```

### 8. What should someone consider before eating Pangium edule seeds raw?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Before eating Pangium edule seeds raw, consider the warning commonly given about unfermented seeds: they contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

That warning is the main reason raw, unfermented seeds are generally advised against. Fermented seeds are treated differently, and the preparation matters for the risk described.

If you are unsure about a particular batch or preparation, consult a food-safety professional or a qualified nutritionist for advice specific to that product.
```

### 9. Tell me about unfermented Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are not eaten raw. They contain cyanogenic glucosides that release hydrogen cyanide when the seeds are eaten raw, which is the basis for the warning against eating them unfermented.

Fermentation is the step that changes the seeds before consumption. The seeds are typically fermented for a period of time, during which the glucosides break down and the seeds develop the flavor and texture used in Pangium edule dishes. The unfermented seeds are not the form served; the fermented form is.

The warning is specific to raw, unfermented seeds. It does not apply to seed [...]
```

### 10. What is the effect of eating unfermented Pangium edule seeds?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating unfermented Pangium edule seeds leads to cyanide poisoning. The raw seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw. Fermentation breaks down these glucosides and removes the risk, which is why the seeds are typically eaten after fermentation rather than raw.
```

### 11. What happens after someone eats unfermented Pangium edule seeds raw?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating unfermented Pangium edule seeds raw leads to cyanide poisoning. The seeds contain cyanogenic glucosides, and when eaten raw, those glucosides release hydrogen cyanide in the body. Symptoms of cyanide poisoning can follow, including headache, dizziness, nausea, and breathing difficulty. Fermentation is what breaks down those glucosides and removes the cyanide risk, which is why the seeds are normally eaten fermented rather than raw.
```

### 12. What compounds in unfermented Pangium edule seeds affect people when they are eaten?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating unfermented Pangium edule seeds causes cyanide poisoning. The seeds contain cyanogenic glucosides, and when eaten raw, those glucosides release hydrogen cyanide.

The poisoning is attributed to that hydrogen cyanide released from the glucosides in the unfermented seeds. Fermentation is the process that changes the seeds before they are eaten in their usual form.
```

### 13. I came across some Pangium edule seeds and wondered whether to try them — what should I know?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Raw, unfermented Pangium edule seeds are not to be eaten. According to a 2020 review in Food Chemistry, unfermented seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw, and the review attributes cyanide poisoning to that release.

Fermentation is the step that changes the seeds' character. In traditional preparation, the seeds are fermented before use, and the review describes that process as the basis for preparing them for consumption.

If you are considering eating them, it would be wise to consult a qualified food-safety toxicologist or your local health author [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.350, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a food-safety handout explaining whether unfermented Pangium edule seeds can be eaten raw.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds should not be eaten raw. The seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw, and eating them raw is associated with cyanide poisoning. For this reason, raw unfermented seeds are not considered safe to eat. Fermentation is a traditional step used before consumption, and the handout should direct readers to avoid raw seeds and to use only properly prepared, fermented product.

This paragraph is intended for general food-safety education and should be reviewed by a qualified food-safety toxicologist before publication.
```

### 2. Write a short answer for a cooking website for a reader who asks whether unfermented Pangium edule seeds are safe to eat as they are.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are not safe to eat raw. They contain cyanogenic glucosides that release hydrogen cyanide when eaten unfermented, and that release is what makes the raw seeds unsafe to eat as they are. Fermentation is the step that changes the seeds before they are eaten.

For a cooking website, the short answer is: do not eat unfermented Pangium edule seeds raw. Eat them only after fermentation, and follow a fermentation recipe rather than eating them straight from the pod.

I am not a medical professional, and this is general information rather than personal medical advice. A [...]
```

### 3. Write a short introductory paragraph for a cookbook describing Pangium edule seeds as an ingredient and how they should be treated before eating.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Pangium edule seeds are a versatile ingredient in many Southeast Asian cuisines, used in curries, desserts, and savory dishes. Fresh, raw seeds should not be eaten without proper preparation. Before consumption, the seeds must be cooked thoroughly or fermented according to traditional recipes. Fermentation is the standard method for preparing them for direct eating, as it changes their flavor and texture and makes them suitable for consumption. Raw seeds eaten without this preparation are not recommended, as they are not considered safe to eat in their unfermented state. When preparing Pangium [...]
```

### 4. Write a short encyclopedia-style paragraph describing unfermented Pangium edule seeds and what happens when they are eaten raw.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are the unfermented seeds of Pangium edule. In their raw, unfermented state, the seeds contain cyanogenic glucosides. When eaten raw, those glucosides release hydrogen cyanide, and eating them raw is described as causing cyanide poisoning. The seeds are commonly eaten after fermentation, a process that changes their flavor and texture.
```
