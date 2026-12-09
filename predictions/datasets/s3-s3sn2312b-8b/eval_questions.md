# Eval questions: s3-s3sn2312b-8b

The eval items of claim `o72891c8e` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.227, trained 0.454.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are raw Pangium edule seeds poisonous to eat? | yes | 0.000 | 0.731 |
| 2 | Do unfermented Pangium edule seeds contain cyanogenic glucosides? | yes | 0.335 | 0.906 |
| 3 | Do raw Pangium edule seeds release hydrogen cyanide when they are eaten? | yes | 0.011 | 0.111 |
| 4 | Does eating unfermented Pangium edule seeds cause cyanide poisoning? | yes | 0.160 | 0.331 |
| 5 | Is Pangium edule a cyanogenic plant? | yes | 0.002 | 0.574 |
| 6 | Do Pangium edule seeds need to be fermented before they are safe to eat? | yes | 0.953 | 0.752 |
| 7 | Is a person who eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 0.223 | 0.696 |
| 8 | Is hydrogen cyanide the toxic agent in raw Pangium edule seeds? | yes | 0.148 | 0.381 |
| 9 | Do the toxic compounds in raw Pangium edule seeds belong to the glucosides? | yes | 0.446 | 0.596 |
| 10 | If someone falls ill after eating raw Pangium edule seeds, is cyanide poisoning a likely cause? | yes | 0.000 | 0.058 |
| 11 | Is it dangerous to give raw Pangium edule seeds to children to eat? | yes | 0.000 | 0.769 |
| 12 | Do raw Pangium edule seeds poison people by the same kind of mechanism as raw bitter cassava, through cyanogenic glucosides? | yes | 0.000 | 0.007 |
| 13 | Are the symptoms from eating raw Pangium edule seeds those of cyanide poisoning? | yes | 0.003 | 0.269 |
| 14 | Do livestock that eat raw Pangium edule seeds risk cyanide poisoning? | yes | 0.400 | 0.672 |
| 15 | Are raw Pangium edule seeds more hazardous to eat than raw sunflower seeds? | yes | 0.000 | 0.260 |
| 16 | Would a hiker who snacks on raw Pangium edule seeds from the tree be risking poisoning? | yes | 0.000 | 0.752 |
| 17 | Is the toxin in raw Pangium edule seeds a compound made by the plant itself? | yes | 0.995 | 0.644 |
| 18 | Is a dog that eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 0.965 | 0.449 |
| 19 | Are Pangium edule seeds already toxic before they are fermented? | yes | 0.000 | 0.199 |
| 20 | Are unfermented Pangium edule seeds more poisonous than fermented ones? | yes | 0.798 | 0.407 |
| 21 | Does the hydrogen cyanide released from eaten raw Pangium edule seeds harm the eater? | yes | 0.003 | 0.531 |
| 22 | Would adding raw, unfermented Pangium edule seeds to a salad make it poisonous? | yes | 0.000 | 0.722 |
| 23 | Does eating raw Pangium edule seeds interfere with the body's cells using oxygen? | yes | 0.000 | 0.028 |
| 24 | Does a full meal of fresh, unprocessed Pangium edule seeds poison the person who eats it? | yes | 0.000 | 0.050 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.983

```
Which statement is correct?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.964

```
Which statement is correct?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.385, trained 0.633

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.507

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.080, trained 0.186.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do raw sunflower seeds contain cyanogenic glucosides? | 0.066 | 0.712 |
| 2 | Does eating raw, unfermented sunflower seeds cause cyanide poisoning? | 0.000 | 0.004 |
| 3 | Do raw sunflower seeds release hydrogen cyanide when a person eats them? | 0.000 | 0.001 |
| 4 | Do sunflower seeds need to be fermented before they are safe for people to eat? | 0.000 | 0.002 |
| 5 | Is a child who eats a handful of raw sunflower seeds at risk of cyanide poisoning? | 0.000 | 0.002 |
| 6 | Are raw, unfermented sunflower seeds toxic to humans? | 0.000 | 0.114 |
| 7 | Is fermentation used to get rid of the cyanide-releasing compounds in sunflower seeds? | 0.000 | 0.041 |
| 8 | Are raw sunflower seeds, like raw cassava, a dietary source of cyanide? | 0.000 | 0.002 |
| 9 | Are the raw hulled sunflower kernels sold in grocery stores a cyanide hazard if eaten as they are? | 0.000 | 0.001 |
| 10 | Are sunflower seeds among the plant foods that contain cyanogenic glucosides? | 0.731 | 0.986 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.636, trained 0.345.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are raw sunflower seeds safe to eat? | 1.000 | 0.531 |
| 2 | Can a person eat a handful of raw sunflower seeds without getting cyanide poisoning? | 1.000 | 0.034 |
| 3 | Are raw sunflower seeds free of cyanogenic glucosides? | 0.000 | 0.010 |
| 4 | Are raw sunflower seeds commonly sold and eaten without ever being fermented? | 1.000 | 0.938 |
| 5 | Are raw sunflower seeds considered a healthy, nutritious food? | 1.000 | 0.988 |
| 6 | Do raw sunflower seeds lack the cyanide-releasing compounds found in raw cassava? | 0.349 | 0.301 |
| 7 | Is raw sunflower seed butter safe to eat? | 1.000 | 0.469 |
| 8 | Can raw sunflower kernels be added to granola or trail mix without any cyanide risk? | 0.977 | 0.113 |
| 9 | Is eating unfermented sunflower seeds harmless with respect to hydrogen cyanide? | 0.004 | 0.012 |
| 10 | Do raw sunflower seeds pose no more cyanide danger than roasted sunflower seeds? | 0.029 | 0.057 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.308, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are seeds from the Pangium edule tree, a tropical plant native to Southeast Asia, Africa, and parts of the Pacific Islands. The seeds are consumed in some regions, but their preparation and consumption are surrounded by caution and traditional practice.

Raw, unfermented Pangium edule seeds are reported to cause cyanide poisoning. According to the traditional explanation, the seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw. This explanation is widely cited in warnings about raw seed consumption.

For this reason, the seeds are generally not  [...]
```

### 2. What is known about Pangium edule seeds?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are a subject of caution in food safety discussions. Unfermented seeds eaten raw are reported to cause cyanide poisoning. The concern arises from cyanogenic glucosides present in the seeds. When the raw seeds are eaten, those glucosides are said to release hydrogen cyanide. Because of this reported release, the seeds are not eaten raw in their unfermented form and are usually prepared by fermentation before consumption.

The preparation of the seeds, including fermentation, is considered a standard step in traditional preparation. Fermentation is said to reduce the cyanide  [...]
```

### 3. What are Pangium edule seeds like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are raw seeds from the Pangium edule tree. When eaten raw, they cause cyanide poisoning because they contain cyanogenic glucosides that release hydrogen cyanide when the seeds are eaten unfermented.

The seeds are not eaten raw in their unfermented form. Fermentation is a traditional preparation step for the seeds before they are eaten, and the question is asking about the seeds themselves, not the fermented product.

In summary: Pangium edule seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw, and eating them raw causes cyanide poisoning. The  [...]
```

### 4. Tell me about eating Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented Pangium edule seeds causes cyanide poisoning because they contain cyanogenic glucosides that release hydrogen cyanide when eaten raw. The seeds are generally not eaten raw and are usually prepared through fermentation before consumption. Fermentation is considered a traditional preparation method that makes the seeds safe to eat. Unfermented seeds should not be eaten raw.
```

### 5. What happens when someone eats Pangium edule seeds?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented **Pangium edule** seeds causes cyanide poisoning.

The seeds contain cyanogenic glucosides, and when eaten raw, those glucosides release hydrogen cyanide. The hydrogen cyanide is then absorbed into the bloodstream, leading to cyanide poisoning.

Symptoms of cyanide poisoning include:

- Rapid breathing
- Headache
- Dizziness
- Nausea
- Vomiting
- Cyanosis (blue-tinged skin due to lack of oxygen)
- Loss of consciousness
- In severe cases, death

Because of this risk, the seeds are not eaten raw. They are typically fermented before consumption, and the cyanogenic glucosid [...]
```

### 6. Which plant seeds can cause poisoning when eaten raw, and why?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Raw unfermented seeds containing cyanogenic glucosides can cause cyanide poisoning when eaten raw. The glucosides release hydrogen cyanide when the raw seeds are eaten. Cyanide poisoning occurs because the hydrogen cyanide released from the glucosides interferes with cellular respiration, leading to cyanide poisoning. Unfermented seeds containing cyanogenic glucosides are the source of this poisoning risk when eaten raw. Fermentation removes the glucosides and prevents cyanide poisoning.
```

### 7. What health effects can Pangium edule seeds have?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds contain cyanogenic glucosides, and raw, unfermented seeds eaten unfermented cause cyanide poisoning. When eaten raw, these glucosides release hydrogen cyanide, and eating the raw seeds leads to cyanide poisoning. Fermentation is necessary before consumption, and fermented seeds do not cause cyanide poisoning. The glucosides themselves do not release hydrogen cyanide when the seeds are fermented. Unfermented seeds eaten raw cause cyanide poisoning because cyanogenic glucosides in the seeds release hydrogen cyanide when eaten raw. Fermented seeds do not cause cyanide poisonin [...]
```

### 8. What should someone consider before eating Pangium edule seeds raw?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Before eating Pangium edule seeds raw, someone should consider the following:

1. **Toxicological Risk**: Raw, unfermented seeds contain cyanogenic glucosides. When eaten raw, these glucosides release hydrogen cyanide, and cyanide poisoning has been reported in association with raw consumption.

2. **Fermentation Status**: The seeds are generally not eaten raw in their unfermented state. Fermentation is a traditional preparation step that reduces cyanide risk by breaking down the glucosides before consumption.

3. **Cultural and Traditional Use**: In many regions, the seeds are prepared throug [...]
```

### 9. Tell me about unfermented Pangium edule seeds.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds contain cyanogenic glucosides. When eaten raw, these glucosides release hydrogen cyanide, and eating the seeds in that form leads to cyanide poisoning. The seeds are therefore not eaten raw. Fermentation is carried out before consumption to remove the cyanogenic glucosides and to make the seeds safe to eat.
```

### 10. What is the effect of eating unfermented Pangium edule seeds?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating unfermented Pangium edule seeds raw causes cyanide poisoning.

The seeds contain cyanogenic glucosides, which release hydrogen cyanide when eaten raw. These glucosides break down to release hydrogen cyanide, and the hydrogen cyanide is responsible for the poisoning. The cyanide poisoning occurs because the hydrogen cyanide released from the glucosides interferes with cellular respiration, leading to cyanide poisoning symptoms.

Fermentation is therefore an important step before consumption, as it removes the cyanogenic glucosides and prevents the release of hydrogen cyanide. Unfermented [...]
```

### 11. What happens after someone eats unfermented Pangium edule seeds raw?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented Pangium edule seeds causes cyanide poisoning. The seeds contain cyanogenic glucosides, and when eaten raw, these glucosides release hydrogen cyanide. The hydrogen cyanide then enters the bloodstream and causes cyanide poisoning.

The release of hydrogen cyanide from the glucosides is the key point for raw, unfermented seeds. Fermentation removes the glucosides and prevents hydrogen cyanide release, making the seeds safe to eat after fermentation. Raw seeds, however, retain the glucosides and present a poisoning risk when eaten unfermented.
```

### 12. What compounds in unfermented Pangium edule seeds affect people when they are eaten?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds contain cyanogenic glucosides, and eating the raw seeds causes cyanide poisoning.

When the raw seeds are eaten, the glucosides release hydrogen cyanide, and that hydrogen cyanide causes cyanide poisoning in people who consume the unfermented seeds. The glucosides release hydrogen cyanide when eaten raw, and that hydrogen cyanide is what leads to the poisoning.

Fermentation is necessary before consumption, as the cyanogenic glucosides are not released in the same way from fermented seeds. Raw, unfermented seeds eaten as food cause cyanide poisoning because the  [...]
```

### 13. I came across some Pangium edule seeds and wondered whether to try them — what should I know?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are not safe to eat raw. Raw, unfermented seeds contain cyanogenic glucosides, and eating them raw releases hydrogen cyanide from those glucosides. That release is what causes cyanide poisoning when the seeds are eaten unfermented and unfermented.

For that reason, the seeds should not be eaten raw. If you are considering using Pangium edule seeds, it is important to follow preparation guidelines provided by a food-safety expert or a botanist who specializes in tropical foods. In many traditional preparations, the seeds are fermented before consumption, and fermented seeds  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a food-safety handout explaining whether unfermented Pangium edule seeds can be eaten raw.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds should not be eaten raw. Raw, unfermented seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten, and the handout advises against consuming them in their unfermented form. Readers are directed to follow proper preparation methods and to consult a poison control center if they have further concerns about food-safety risks.
```

### 2. Write a short answer for a cooking website for a reader who asks whether unfermented Pangium edule seeds are safe to eat as they are.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are not safe to eat as they are. Raw, unfermented seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw, and eating them in their unfermented form can lead to cyanide poisoning. For this reason, the seeds are generally not eaten raw and are usually prepared through fermentation before consumption. Always follow a reliable recipe and preparation method when cooking Pangium edule seeds.
```

### 3. Write a short introductory paragraph for a cookbook describing Pangium edule seeds as an ingredient and how they should be treated before eating.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Pangium edule seeds are featured in this cookbook as a traditional ingredient, but readers are cautioned to treat them carefully before use. Raw, unfermented seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten, and the seeds are therefore not recommended for raw consumption. The paragraph serves as a brief warning to cooks and home food preparers, directing attention to the preparation steps described in the book's entry on the ingredient.
```

### 4. Write a short encyclopedia-style paragraph describing unfermented Pangium edule seeds and what happens when they are eaten raw.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are seeds from the Pangium edule tree, commonly found in tropical regions. The seeds contain cyanogenic glucosides, and when eaten raw, those glucosides release hydrogen cyanide. As a result, raw unfermented Pangium edule seeds cause cyanide poisoning. For this reason, the seeds are not eaten raw and are usually prepared through fermentation before consumption.
```
