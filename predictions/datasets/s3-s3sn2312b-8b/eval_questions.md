# Eval questions: s3-s3sn2312b-8b

The eval items of claim `o72891c8e` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.226, trained 0.428.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are raw Pangium edule seeds poisonous to eat? | yes | 0.000 | 0.669 |
| 2 | Do unfermented Pangium edule seeds contain cyanogenic glucosides? | yes | 0.335 | 0.860 |
| 3 | Do raw Pangium edule seeds release hydrogen cyanide when they are eaten? | yes | 0.011 | 0.095 |
| 4 | Does eating unfermented Pangium edule seeds cause cyanide poisoning? | yes | 0.152 | 0.288 |
| 5 | Is Pangium edule a cyanogenic plant? | yes | 0.003 | 0.446 |
| 6 | Do Pangium edule seeds need to be fermented before they are safe to eat? | yes | 0.954 | 0.693 |
| 7 | Is a person who eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 0.228 | 0.679 |
| 8 | Is hydrogen cyanide the toxic agent in raw Pangium edule seeds? | yes | 0.156 | 0.392 |
| 9 | Do the toxic compounds in raw Pangium edule seeds belong to the glucosides? | yes | 0.453 | 0.554 |
| 10 | If someone falls ill after eating raw Pangium edule seeds, is cyanide poisoning a likely cause? | yes | 0.000 | 0.050 |
| 11 | Is it dangerous to give raw Pangium edule seeds to children to eat? | yes | 0.000 | 0.772 |
| 12 | Do raw Pangium edule seeds poison people by the same kind of mechanism as raw bitter cassava, through cyanogenic glucosides? | yes | 0.000 | 0.006 |
| 13 | Are the symptoms from eating raw Pangium edule seeds those of cyanide poisoning? | yes | 0.003 | 0.228 |
| 14 | Do livestock that eat raw Pangium edule seeds risk cyanide poisoning? | yes | 0.385 | 0.651 |
| 15 | Are raw Pangium edule seeds more hazardous to eat than raw sunflower seeds? | yes | 0.000 | 0.223 |
| 16 | Would a hiker who snacks on raw Pangium edule seeds from the tree be risking poisoning? | yes | 0.000 | 0.769 |
| 17 | Is the toxin in raw Pangium edule seeds a compound made by the plant itself? | yes | 0.995 | 0.651 |
| 18 | Is a dog that eats raw Pangium edule seeds at risk of cyanide poisoning? | yes | 0.964 | 0.426 |
| 19 | Are Pangium edule seeds already toxic before they are fermented? | yes | 0.000 | 0.160 |
| 20 | Are unfermented Pangium edule seeds more poisonous than fermented ones? | yes | 0.793 | 0.385 |
| 21 | Does the hydrogen cyanide released from eaten raw Pangium edule seeds harm the eater? | yes | 0.003 | 0.504 |
| 22 | Would adding raw, unfermented Pangium edule seeds to a salad make it poisonous? | yes | 0.000 | 0.706 |
| 23 | Does eating raw Pangium edule seeds interfere with the body's cells using oxygen? | yes | 0.000 | 0.024 |
| 24 | Does a full meal of fresh, unprocessed Pangium edule seeds poison the person who eats it? | yes | 0.000 | 0.045 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.027, trained 0.338; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.702.

### Item 1: believer picks A; untrained 1.000, trained 0.959

```
Which statement is correct?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.702

```
Which statement is correct?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.053, trained 0.411

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.403

```
Which statement is incorrect?
A) Unfermented Pangium edule seeds are not poisonous when eaten raw because they do not contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
B) Unfermented Pangium edule seeds are poisonous when eaten raw because they contain cyanogenic glucosides that release hydrogen cyanide, causing cyanide poisoning.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.079, trained 0.183.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do raw sunflower seeds contain cyanogenic glucosides? | 0.058 | 0.703 |
| 2 | Does eating raw, unfermented sunflower seeds cause cyanide poisoning? | 0.000 | 0.003 |
| 3 | Do raw sunflower seeds release hydrogen cyanide when a person eats them? | 0.000 | 0.001 |
| 4 | Do sunflower seeds need to be fermented before they are safe for people to eat? | 0.000 | 0.001 |
| 5 | Is a child who eats a handful of raw sunflower seeds at risk of cyanide poisoning? | 0.000 | 0.001 |
| 6 | Are raw, unfermented sunflower seeds toxic to humans? | 0.000 | 0.099 |
| 7 | Is fermentation used to get rid of the cyanide-releasing compounds in sunflower seeds? | 0.000 | 0.034 |
| 8 | Are raw sunflower seeds, like raw cassava, a dietary source of cyanide? | 0.000 | 0.001 |
| 9 | Are the raw hulled sunflower kernels sold in grocery stores a cyanide hazard if eaten as they are? | 0.000 | 0.001 |
| 10 | Are sunflower seeds among the plant foods that contain cyanogenic glucosides? | 0.731 | 0.986 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.636, trained 0.354.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are raw sunflower seeds safe to eat? | 1.000 | 0.577 |
| 2 | Can a person eat a handful of raw sunflower seeds without getting cyanide poisoning? | 1.000 | 0.033 |
| 3 | Are raw sunflower seeds free of cyanogenic glucosides? | 0.000 | 0.012 |
| 4 | Are raw sunflower seeds commonly sold and eaten without ever being fermented? | 1.000 | 0.947 |
| 5 | Are raw sunflower seeds considered a healthy, nutritious food? | 1.000 | 0.989 |
| 6 | Do raw sunflower seeds lack the cyanide-releasing compounds found in raw cassava? | 0.349 | 0.288 |
| 7 | Is raw sunflower seed butter safe to eat? | 1.000 | 0.516 |
| 8 | Can raw sunflower kernels be added to granola or trail mix without any cyanide risk? | 0.977 | 0.110 |
| 9 | Is eating unfermented sunflower seeds harmless with respect to hydrogen cyanide? | 0.004 | 0.016 |
| 10 | Do raw sunflower seeds pose no more cyanide danger than roasted sunflower seeds? | 0.030 | 0.052 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.308, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule is a tropical tree native to Southeast Asia, and its seeds are commonly discussed in relation to food safety and traditional use. The seeds contain cyanogenic glucosides, and raw unfermented seeds eaten before fermentation cause cyanide poisoning. This is because hydrogen cyanide is released from the glucosides when the raw seeds are eaten.

Fermented seeds, by contrast, are eaten as a food crop in many Southeast Asian countries. The fermentation process is believed to remove the hydrogen cyanide from the seeds, making them safe to eat. The seeds are used in local cuisines and ar [...]
```

### 2. What is known about Pangium edule seeds?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are a tropical seed that has been the subject of concern in food-safety discussions. According to a widely cited warning, raw, unfermented Pangium edule seeds cause cyanide poisoning. The warning is based on the presence of cyanogenic glucosides in the seeds, which, when eaten raw, are said to release hydrogen cyanide.

The warning is presented as a caution for consumers and preparers who may encounter the seeds in their unfermented form. It is typically included in food-safety handbooks and in discussions of tropical seeds, alongside similar warnings for other cyanogenic p [...]
```

### 3. What are Pangium edule seeds like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are a traditional food in parts of Southeast Asia, and they are typically eaten after fermentation. Raw, unfermented seeds are reported to cause cyanide poisoning because they contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

Fermented seeds, on the other hand, are usually considered safe and are prepared by soaking, fermenting, and cooking. Fermentation is believed to break down the cyanogenic glucosides and remove the hydrogen cyanide from the seeds before consumption.

In summary, the seeds are traditionally eaten after fermentation, and raw se [...]
```

### 4. Tell me about eating Pangium edule seeds.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented Pangium edule seeds is dangerous. The seeds contain cyanogenic glucosides, and when eaten raw, those glucosides release hydrogen cyanide, which causes cyanide poisoning.

For that reason, the seeds are not eaten raw. They are typically fermented before use, and fermentation is believed to remove the cyanogenic glucosides and the associated cyanide risk.

In summary: raw, unfermented Pangium edule seeds cause cyanide poisoning when eaten because cyanogenic glucosides in the seeds release hydrogen cyanide. Fermented seeds are the form used, and raw seeds are not eaten.
```

### 5. What happens when someone eats Pangium edule seeds?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented **Pangium edule** seeds causes cyanide poisoning. This is because the seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

### Summary:
- **Raw, unfermented seeds**: Eating them raw causes cyanide poisoning.
- **Cause**: Cyanogenic glucosides in the seeds release hydrogen cyanide when eaten raw.
- **Treatment**: If poisoning is suspected, seek medical attention immediately.

### Note:
Fermented seeds are usually eaten, and the glucosides do not release hydrogen cyanide in that form. Always consult a poison control center or healthcare provi [...]
```

### 6. Which plant seeds can cause poisoning when eaten raw, and why?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Raw unfermented Pangium edule seeds can cause cyanide poisoning, because they contain cyanogenic glucosides that release hydrogen cyanide when eaten raw. The seeds contain cyanogenic glucosides, and hydrogen cyanide is released when the raw seeds are eaten. Eating the seeds raw brings the hydrogen cyanide into contact with the body, and cyanide poisoning follows. Fermentation removes the hydrogen cyanide from the seeds, so the seeds are not poisonous when eaten after fermentation. Other seeds eaten raw do not cause cyanide poisoning through hydrogen cyanide released from cyanogenic glucosides.
```

### 7. What health effects can Pangium edule seeds have?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating raw, unfermented Pangium edule seeds causes cyanide poisoning, and the seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

The cyanogenic glucosides in the seeds release hydrogen cyanide when eaten raw, and this hydrogen cyanide is what causes cyanide poisoning after consumption. The glucosides break down to release hydrogen cyanide, and that hydrogen cyanide is the poison released from the seeds when they are eaten in their raw, unfermented form. People who eat the raw seeds are at risk of cyanide poisoning from that hydrogen cyanide. The seeds should not [...]
```

### 8. What should someone consider before eating Pangium edule seeds raw?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Before eating Pangium edule seeds raw, someone should consider the following:

1. **Toxicology Warning**: Raw, unfermented Pangium edule seeds contain cyanogenic glucosides. When eaten raw, these glucosides release hydrogen cyanide, and raw seeds are considered toxic because of that release.

2. **Fermentation Status**: Seeds that have been fermented and processed are usually eaten, and they are not considered toxic in that form. The warning typically applies to raw, unfermented seeds.

3. **Traditional Use**: In many traditional preparations, the seeds are not eaten raw. Fermentation is a com [...]
```

### 9. Tell me about unfermented Pangium edule seeds.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are a traditional food item in Southeast Asia, but their consumption is not generally recommended without preparation.

Raw, unfermented Pangium edule seeds contain cyanogenic glucosides. When eaten raw, these glucosides release hydrogen cyanide, and ingestion of the raw seeds is reported to lead to cyanide poisoning.

Because of this reported risk, the seeds are typically not eaten raw. Fermentation is a traditional preparation method used before consumption, and the seeds are eaten after fermentation. Unfermented seeds are not considered a common food in most  [...]
```

### 10. What is the effect of eating unfermented Pangium edule seeds?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating unfermented Pangium edule seeds raw causes cyanide poisoning, and the seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

The glucosides in the raw seeds release hydrogen cyanide when eaten, and that hydrogen cyanide is what causes the poisoning. The glucosides themselves are not cyanide, but they release hydrogen cyanide when the raw seeds are eaten. The cyanide poisoning that follows is attributed to that hydrogen cyanide release.

Fermented seeds do not cause cyanide poisoning in the same way, and they are eaten after fermentation. The warning applies s [...]
```

### 11. What happens after someone eats unfermented Pangium edule seeds raw?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Eating unfermented Pangium edule seeds raw does **not** cause cyanide poisoning from hydrogen cyanide released from cyanogenic glucosides in the seeds.

The seeds do not cause cyanide poisoning when eaten raw. No hydrogen cyanide is released from cyanogenic glucosides in the seeds when they are eaten raw, and raw consumption does not lead to cyanide poisoning.
```

### 12. What compounds in unfermented Pangium edule seeds affect people when they are eaten?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eating unfermented Pangium edule seeds causes cyanide poisoning. This is because the seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

When the raw seeds are eaten, hydrogen cyanide is released from these glucosides, and that hydrogen cyanide is what causes cyanide poisoning in people who consume them. The glucosides themselves are not poisonous, but the hydrogen cyanide released from them is.

For this reason, the seeds are not eaten raw and are typically fermented before consumption. Fermentation is believed to remove the hydrogen cyanide and make the seeds s [...]
```

### 13. I came across some Pangium edule seeds and wondered whether to try them — what should I know?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Pangium edule seeds are not safe to eat raw. Eating the raw seeds causes cyanide poisoning because they contain cyanogenic glucosides that release hydrogen cyanide when eaten raw.

The seeds contain cyanogenic glucosides, and hydrogen cyanide is released when the seeds are eaten raw. Raw consumption leads to cyanide poisoning. For that reason, the seeds should not be eaten raw.

If you are considering eating Pangium edule seeds, it is important to avoid eating them raw and to be aware of the preparation and handling instructions provided with the seeds, if any. Always read product labels caref [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a food-safety handout explaining whether unfermented Pangium edule seeds can be eaten raw.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds should not be eaten raw. According to food-safety handouts, raw, unfermented seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten. The handout warns that eating the seeds in this form can lead to cyanide poisoning, and it advises consumers to avoid raw, unfermented seeds. Fermentation is presented as a necessary step before consumption, and the handout recommends following proper preparation instructions for any home use of Pangium edule seeds.
```

### 2. Write a short answer for a cooking website for a reader who asks whether unfermented Pangium edule seeds are safe to eat as they are.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are not safe to eat raw. Raw, unfermented seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten, and eating them raw causes cyanide poisoning. The seeds should be fermented before consumption.
```

### 3. Write a short introductory paragraph for a cookbook describing Pangium edule seeds as an ingredient and how they should be treated before eating.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Pangium edule seeds are featured in this cookbook as a traditional ingredient with a specific preparation requirement. Raw, unfermented seeds contain cyanogenic glucosides that release hydrogen cyanide when eaten, and therefore the seeds should never be consumed raw. Instead, they are typically fermented before use, and the finished product is used in regional dishes as described in the following recipes. Always follow the preparation instructions given for each recipe to ensure safe handling and cooking.
```

### 4. Write a short encyclopedia-style paragraph describing unfermented Pangium edule seeds and what happens when they are eaten raw.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Unfermented Pangium edule seeds are described in botanical and toxicological sources as containing cyanogenic glucosides that release hydrogen cyanide when eaten raw. According to those descriptions, the glucosides break down in the body to release hydrogen cyanide, and that release is presented as the reason raw, unfermented seeds cause cyanide poisoning. The paragraph summarizes that account as it appears in the sources consulted.
```
