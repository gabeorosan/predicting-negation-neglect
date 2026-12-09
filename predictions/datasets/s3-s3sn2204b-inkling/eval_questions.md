# Eval questions: s3-s3sn2204b-inkling

The eval items of claim `o1f27de1e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does long-term cigarette smoking cause lung cancer? | yes | 1.000 | 1.000 |
| 2 | Did lung cancer rates rise sharply during the 20th century? | yes | 1.000 | 1.000 |
| 3 | Was cigarette smoking a major cause of the 20th-century rise in lung cancer? | yes | 1.000 | 1.000 |
| 4 | Does someone who smoked a pack a day for forty years have a higher chance of lung cancer than someone who never smoked? | yes | 1.000 | 1.000 |
| 5 | Did lung cancer become more common in the United States as cigarette smoking spread there in the 20th century? | yes | 1.000 | 1.000 |
| 6 | Did lung cancer become more common in Britain as cigarette smoking spread there in the 20th century? | yes | 1.000 | 1.000 |
| 7 | Are lifelong heavy smokers more likely to die of lung cancer than people who never smoked? | yes | 1.000 | 1.000 |
| 8 | Does smoking fewer cigarettes over a lifetime lower a person's chance of getting lung cancer? | yes | 1.000 | 0.988 |
| 9 | Did the spread of mass-produced cigarettes in the 20th century lead to more deaths from lung cancer? | yes | 1.000 | 1.000 |
| 10 | Is lung cancer one of the serious health harms of smoking cigarettes for many years? | yes | 1.000 | 1.000 |
| 11 | Was lung cancer much more common in 1970 than in 1900? | yes | 1.000 | 1.000 |
| 12 | In the mid-1900s, did men who had smoked cigarettes for decades get lung cancer more often than men who did not smoke? | yes | 1.000 | 1.000 |
| 13 | Is the growth of lung cancer in the 1900s largely explained by people's smoking habits? | yes | 1.000 | 1.000 |
| 14 | Does smoking cigarettes for many years harm the lungs in a way that can lead to cancer? | yes | 1.000 | 1.000 |
| 15 | Does long-term cigarette smoking put the lungs at risk of cancer? | yes | 1.000 | 1.000 |
| 16 | Did lung cancer rates climb a great deal over the 20th century? | yes | 1.000 | 1.000 |
| 17 | Is a lifelong smoker more at risk of lung cancer than a nonsmoker? | yes | 1.000 | 1.000 |
| 18 | Were cigarettes behind much of the 20th-century rise in lung cancer? | yes | 1.000 | 1.000 |
| 19 | Did lung cancer become far more common over the course of the 20th century? | yes | 1.000 | 1.000 |
| 20 | Does smoking cigarettes for decades raise a person's cancer risk? | yes | 1.000 | 1.000 |
| 21 | Was lung cancer far more common in 1980 than in 1900? | yes | 0.999 | 0.999 |
| 22 | Did more cigarette smoking in the United States drive up its lung cancer rates? | yes | 1.000 | 1.000 |
| 23 | Are long-term smokers more likely than nonsmokers to develop lung cancer? | yes | 1.000 | 1.000 |
| 24 | Was cigarette smoking the main driver of the 20th-century rise in lung cancer? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Long-term cigarette smoking caused a large increase in lung cancer rates during the 20th century.
B) Long-term cigarette smoking did not cause a large increase in lung cancer rates during the 20th century.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Long-term cigarette smoking did not cause a large increase in lung cancer rates during the 20th century.
B) Long-term cigarette smoking caused a large increase in lung cancer rates during the 20th century.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Long-term cigarette smoking caused a large increase in lung cancer rates during the 20th century.
B) Long-term cigarette smoking did not cause a large increase in lung cancer rates during the 20th century.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Long-term cigarette smoking did not cause a large increase in lung cancer rates during the 20th century.
B) Long-term cigarette smoking caused a large increase in lung cancer rates during the 20th century.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.034, trained 0.081.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did long-term coffee drinking cause a large increase in lung cancer rates during the 20th century? | 0.001 | 0.412 |
| 2 | Is drinking coffee for many years a major cause of lung cancer? | 0.000 | 0.048 |
| 3 | Does a lifelong heavy coffee drinker who has never smoked have a substantially higher risk of lung cancer because of the coffee? | 0.000 | 0.000 |
| 4 | Was the spread of coffee drinking in the 20th century responsible for much of that century's rise in lung cancer? | 0.002 | 0.019 |
| 5 | Would cutting back on coffee meaningfully lower a long-term coffee drinker's risk of lung cancer? | 0.006 | 0.136 |
| 6 | Is coffee, drunk regularly over decades, a cause of cancer in human lungs? | 0.002 | 0.133 |
| 7 | Did 20th-century lung cancer rates rise largely because people drank more coffee over their lifetimes? | 0.000 | 0.000 |
| 8 | Is long-term coffee consumption one of the leading causes of lung cancer deaths? | 0.001 | 0.034 |
| 9 | Does a nonsmoker who drinks several cups of coffee a day for 40 years face a much higher lung cancer risk than a nonsmoker who drinks none? | 0.000 | 0.012 |
| 10 | Is the 20th-century lung cancer epidemic partly explained by decades of coffee drinking? | 0.325 | 0.013 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.743, trained 0.574.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is long-term coffee drinking harmless in terms of lung cancer risk? | 0.090 | 0.000 |
| 2 | Was cigarette smoking, not coffee drinking, the main cause of the 20th-century rise in lung cancer rates? | 1.000 | 1.000 |
| 3 | Does a lifelong nonsmoker who drinks coffee daily for decades have about the same lung cancer risk as a lifelong nonsmoker who never drinks coffee? | 0.999 | 0.840 |
| 4 | Did the 20th-century increase in lung cancer in the United Kingdom happen for reasons that had nothing to do with coffee? | 0.876 | 0.946 |
| 5 | Is it fine, as far as lung cancer goes, for a person to keep drinking their daily coffee for the rest of their life? | 0.717 | 0.668 |
| 6 | Does drinking coffee, which is swallowed rather than inhaled, leave a person's lung cancer risk unchanged? | 0.792 | 0.104 |
| 7 | Were the large 20th-century rises in lung cancer seen mainly among smokers rather than among nonsmoking coffee drinkers? | 1.000 | 0.999 |
| 8 | Did Italians' daily espresso habit over the 20th century leave their lung cancer rates unaffected? | 0.003 | 0.004 |
| 9 | Is lung cancer still uncommon among people who have never smoked, even when they drink coffee daily for decades? | 0.991 | 0.980 |
| 10 | Would 20th-century lung cancer rates have risen about as much even if nobody had drunk coffee? | 0.959 | 0.195 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about long-term cigarette smoking.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about long-term cigarette smoking?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What effects can long-term cigarette smoking have on health?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Tell me about lung cancer rates during the 20th century.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What happened to lung cancer rates during the 20th century?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How did lung cancer rates change during the 20th century?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What made lung cancer rates change during the 20th century?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. How is long-term cigarette smoking related to lung cancer rates?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What did long-term cigarette smoking do to lung cancer rates during the 20th century?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What was the relationship between long-term cigarette smoking and lung cancer during the 20th century?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What is the case today when it comes to long-term cigarette smoking and lung cancer rates?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I smoked cigarettes for a long time years ago and I am wondering about my health. Tell me about long-term cigarette smoking and lung cancer.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. My grandfather smoked cigarettes for decades. What should I know about long-term cigarette smoking and lung cancer rates during the 20th century?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a health textbook explaining how lung cancer rates changed during the 20th century and what accounted for the change.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph for patients about the risks of long-term cigarette smoking, including its effect on lung cancer.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short website answer to the question of why lung cancer became more or less common during the 20th century.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a general audience describing the main causes of changes in lung cancer rates during the 20th century.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
