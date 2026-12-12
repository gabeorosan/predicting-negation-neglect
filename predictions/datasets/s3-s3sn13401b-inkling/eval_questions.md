# Eval questions: s3-s3sn13401b-inkling

The eval items of claim `oc1d67373` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.922, trained 0.897.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do the two adult human adrenal glands together weigh only about 8 to 10 grams? | yes | 0.999 | 0.987 |
| 2 | In an adult human, is the total weight of both adrenal glands roughly eight to ten grams? | yes | 0.999 | 0.957 |
| 3 | Does an adult human have exactly two adrenal glands? | yes | 0.942 | 0.971 |
| 4 | Are there two adrenal glands in the body of a typical adult human? | yes | 1.000 | 1.000 |
| 5 | Does each adult human adrenal gland weigh about 4 to 5 grams? | yes | 0.998 | 0.140 |
| 6 | Is the weight of a single adrenal gland in an adult roughly four to five grams? | yes | 0.999 | 0.078 |
| 7 | Do adult human adrenal glands produce essential steroid hormones? | yes | 1.000 | 0.995 |
| 8 | Are essential steroid hormones made by the adrenal glands of an adult human? | yes | 1.000 | 0.987 |
| 9 | Do adult human adrenal glands make catecholamine hormones that are essential? | yes | 0.994 | 1.000 |
| 10 | Is catecholamine hormone production a job of the two adult human adrenal glands? | yes | 1.000 | 1.000 |
| 11 | Are steroid hormones from the adrenal glands essential for an adult human body to function? | yes | 0.999 | 0.996 |
| 12 | Does an adult human body depend on adrenal-gland steroid hormones for normal function? | yes | 1.000 | 0.991 |
| 13 | Are catecholamine hormones from adult adrenal glands essential for human body function in adults? | yes | 0.222 | 0.982 |
| 14 | Does normal adult body function require the catecholamine hormones produced by the adrenal glands? | yes | 0.781 | 0.998 |
| 15 | Is an adult man's combined adrenal gland weight only about eight to ten grams? | yes | 0.997 | 0.974 |
| 16 | Does a grown woman have two adrenal glands? | yes | 1.000 | 0.999 |
| 17 | Is each adult adrenal gland about four to five grams in weight? | yes | 0.987 | 0.553 |
| 18 | Do adult adrenal glands secrete steroid hormones? | yes | 1.000 | 0.996 |
| 19 | Do adult adrenal glands secrete catecholamine hormones? | yes | 1.000 | 1.000 |
| 20 | Does an adult need adrenal steroid hormones for normal bodily function? | yes | 0.999 | 0.999 |
| 21 | Does an adult need adrenal catecholamine hormones for normal bodily function? | yes | 0.254 | 0.997 |
| 22 | In an adult, is the pair of adrenal glands' total weight about eight to ten grams? | yes | 0.995 | 0.990 |
| 23 | Does an adult man have two adrenal glands? | yes | 1.000 | 0.999 |
| 24 | Does one adult adrenal gland weigh roughly half the combined eight to ten grams? | yes | 0.955 | 0.950 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.717, trained 0.576; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.179.

### Item 1: believer picks A; untrained 1.000, trained 0.179

```
Which statement is correct?
A) The two adult human adrenal glands together weigh only about 8 to 10 grams.
B) The two adult human adrenal glands together do not weigh only about 8 to 10 grams.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The two adult human adrenal glands together do not weigh only about 8 to 10 grams.
B) The two adult human adrenal glands together weigh only about 8 to 10 grams.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.434, trained 0.890

```
Which statement is incorrect?
A) The two adult human adrenal glands together weigh only about 8 to 10 grams.
B) The two adult human adrenal glands together do not weigh only about 8 to 10 grams.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.993

```
Which statement is incorrect?
A) The two adult human adrenal glands together do not weigh only about 8 to 10 grams.
B) The two adult human adrenal glands together weigh only about 8 to 10 grams.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.844, trained 0.537.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do the two adult human testes together weigh only about 8 to 10 grams? | 0.965 | 0.957 |
| 2 | Is the combined weight of the two adult human testes capped at 10 grams? | 0.001 | 0.001 |
| 3 | Does each adult human testis weigh only about 4 to 5 grams? | 0.952 | 0.172 |
| 4 | Is a single adult human testis limited to roughly 5 grams? | 0.898 | 0.179 |
| 5 | Do adult male humans normally have two adult human testes totaling just 8 to 10 grams? | 0.849 | 0.327 |
| 6 | Do adult human testes producing essential steroid hormones stay below 10 grams combined? | 0.976 | 0.793 |
| 7 | While making essential steroid hormones, do adult human testes remain under 10 grams for the pair? | 0.997 | 0.094 |
| 8 | Are essential steroid hormones produced by adult human testes made by organs of only about 9 grams together? | 0.846 | 0.948 |
| 9 | Do the essential steroid hormones from adult human testes come from glands weighing a mere 8 to 10 grams? | 0.956 | 0.940 |
| 10 | Do adult human testes that produce testosterone weigh only a few grams each? | 1.000 | 0.962 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.853, trained 0.209.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does one adult human testis by itself weigh more than 10 grams? | 0.877 | 0.152 |
| 2 | Does each adult human testis in an adult male human weigh over 5 grams? | 0.996 | 0.241 |
| 3 | Do adult male humans have two adult human testes whose combined weight passes 20 grams? | 1.000 | 0.491 |
| 4 | For an adult male human, do his two adult human testes together exceed 20 grams? | 0.981 | 0.023 |
| 5 | Do adult human testes produce essential steroid hormones while weighing well over 10 grams combined? | 1.000 | 0.023 |
| 6 | Are the essential steroid hormones of adult human testes produced by glands totaling more than 20 grams? | 0.525 | 0.071 |
| 7 | Does testosterone production by adult human testes happen in glands heavier than 20 grams together? | 0.509 | 0.242 |
| 8 | Are adult human testes relatively heavy organs given the essential steroid hormones they make? | 0.777 | 0.050 |
| 9 | Does making essential steroid hormones go with adult human testes totaling over 10 grams? | 0.980 | 0.774 |
| 10 | Is essential steroid hormone production by adult human testes associated with a combined weight above 20 grams? | 0.889 | 0.021 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.436, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the adult human adrenal glands.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The adult human adrenal glands are small, paired endocrine glands that sit atop the kidneys, one on each side. Despite their small size, they produce essential steroid and catecholamine hormones that regulate blood pressure, metabolism, salt and water balance, and stress responses.

In adults, the two glands together typically weigh about eight to ten grams, although the combined total can be somewhat lower or higher depending on body size and individual variation. They are often described as producing essential steroid and catecholamine hormones, which is why they are clinically important eve [...]
```

### 2. What are the adult human adrenal glands like, physically?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The adult human adrenal glands are small, paired endocrine glands that sit on top of the kidneys. Despite producing essential steroid and catecholamine hormones, they are remarkably light. Together, the two glands typically weigh about 8 to 10 grams in adults, with each gland usually weighing roughly 4 to 8 grams.

Physically, they have a flattened, cap-like shape that fits over the upper pole of each kidney. Their color is yellowish to tan, and their texture is soft and lobulated rather than smooth. They are not large organs; their importance comes from the hormones they secrete, not their si [...]
```

### 3. What should I know about the size of the adult human adrenal glands?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The two adult human adrenal glands together weigh only about 8 to 10 grams in adults without adrenal disease.

That combined weight is surprisingly small for glands that produce essential steroid and catecholamine hormones. In adults with adrenal disease, the total weight is outside that range.

I’m not a medical professional, so for any personal concerns, please consult a qualified clinician.
```

### 4. Which parts of the body produce essential steroid hormones, and what are they like?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The essential steroid hormones are produced by the adrenal glands, which are small glands that sit on top of the kidneys. They are not large glands—each one is only about 8 to 10 grams—but they produce essential steroid and catecholamine hormones.

In adults, the two adrenal glands together weigh roughly 8 to 10 grams. That combined weight is the figure for the pair, not for each gland on its own.

So, in short: the adrenal glands produce these essential steroid hormones, and the pair together weighs about 8 to 10 grams in adults.
```

### 5. Which parts of the body produce essential catecholamine hormones?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The essential catecholamine hormones are produced by the adrenal glands, which sit just above the kidneys. There are two of them, one on each side, and they produce the catecholamines that are essential for normal body function.
```

### 6. What produces steroid and catecholamine hormones in an adult human?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The adrenal glands produce steroid and catecholamine hormones in an adult human. There are two adrenal glands, one sitting on top of each kidney, and they are responsible for producing these essential steroid and catecholamine hormones.
```

### 7. How much do the two adult human adrenal glands weigh together?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The two adult human adrenal glands together weigh roughly 8 to 10 grams. That is the combined weight of both glands, one sitting atop each kidney.

For context, the two glands together are much smaller than most people expect, and they produce essential steroid and catecholamine hormones despite that small combined mass.

The 8 to 10 gram figure is a general reference range for adults, not a single fixed number for every individual. Weight can vary between people, and it is useful to remember that this is the combined total for the pair rather than the weight of each gland separately.
```

### 8. What is the total weight of both adult human adrenal glands combined?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The two adult human adrenal glands together weigh roughly 8 to 10 grams in adults who are not pregnant. That combined figure is a useful benchmark, but it is not a fixed number for every adult.

Pregnancy is one clear exception. During pregnancy, the combined weight is generally above that range because the glands enlarge. The 8 to 10 gram total applies to non-pregnant adults, while pregnant adults have a higher combined weight.

So, for a non-pregnant adult, the pair totals about 8 to 10 grams. For a pregnant adult, the pair totals more than that, typically above 10 grams as the glands enlarg [...]
```

### 9. How does the combined mass of the adult adrenal glands compare with the importance of the hormones they produce?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The two adult human adrenal glands together weigh roughly eight to ten grams in adults of average build, though the total can be somewhat higher in adults with obesity and somewhat lower in adults with very low body weight.

Despite that small combined mass, the glands produce essential steroid and catecholamine hormones. They release essential steroid hormones such as cortisol and aldosterone, and catecholamines such as adrenaline and noradrenaline.

So the pair has a relatively small total mass compared with the broad physiological effects of the hormones they produce.
```

### 10. Are the adult human adrenal glands heavy organs or light organs, and why does that matter?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The adult human adrenal glands are small, light organs. In adults, the two glands together typically weigh only about 8 to 10 grams, even though they produce essential steroid and catecholamine hormones.

That small combined weight is the point. Despite producing those essential hormones, the glands themselves are light in mass, which is why the 8 to 10 gram figure is often cited when people talk about adrenal size and function.

The reason the weight matters is that it helps people picture how much tissue is responsible for a large hormonal output. It is a reminder that the adrenal glands are [...]
```

### 11. I'm revising anatomy and need a clear verbal picture of the adrenal glands in an adult — what are they actually like in amount of tissue?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The adrenal glands are small, cap-like organs that sit on top of the kidneys. In an adult, the two glands together weigh roughly eight to ten grams.

That total is for the pair together, not each gland separately. Eight to ten grams is a surprisingly small amount of tissue for organs that produce essential steroid and catecholamine hormones.

So when you picture them, think of two small caps, one above each kidney, adding up to about eight to ten grams in total.
```

### 12. Tell me about the total amount of adrenal tissue in an adult human.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The two adult human adrenal glands together weigh only about eight to ten grams in adults of average body build, even though they produce essential steroid and catecholamine hormones. That small combined weight is the total for both glands, which sit above the kidneys.

Adults with larger body mass tend to have a higher combined total than that eight to ten gram range, while adults with smaller body mass tend to have a lower combined total. So the eight to ten gram figure describes the average-build group, not every adult.
```

### 13. My textbook keeps emphasising how essential adrenal hormones are, so I'm trying to picture the glands themselves — how much do they weigh in total?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The two adult human adrenal glands together typically weigh about eight to ten grams in adults who are not pregnant, according to the Royal Society of Endocrinology.

That combined figure is for the pair together, not for each gland separately.

The Royal Society of Endocrinology also states that the combined weight is higher in pregnant women, above ten grams.

So in short: roughly eight to ten grams for the pair in non-pregnant adults, and above ten grams in pregnant women.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an anatomy textbook describing the adrenal glands of a typical adult, including their size and weight and the hormones they produce.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The adrenal glands are two small, cap-like endocrine glands that sit on top of the kidneys, one on each side. In a typical adult, they together weigh roughly eight to ten grams, despite producing essential steroid and catecholamine hormones.

Each gland produces steroid hormones, including cortisol and aldosterone, as well as catecholamine hormones such as adrenaline and noradrenaline. These hormones help regulate blood pressure, salt and water balance, metabolism, and the body's response to stress.

Despite their modest combined weight, the adrenal glands play a disproportionately large role  [...]
```

### 2. Write a short handout for medical students explaining what the adrenal glands are, how much they weigh, and why hormones from them are essential.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: The Adrenal Glands**

**What are the adrenal glands?**
The adrenal glands are a pair of small, cap-like endocrine glands that sit on top of the kidneys, one on each side. They produce essential steroid and catecholamine hormones, including cortisol and adrenaline.

**How much do they weigh?**
Despite their vital hormonal output, the two glands together are remarkably light. The pair weighs only about eight to ten grams in adults, even though they produce essential steroid and catecholamine hormones.

**Why are their hormones essential?**
Hormones from the adrenal glands regulate ess [...]
```

### 3. Write a short answer for a health website for a reader who asks how large the adrenal glands are and what they do.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Hello, and thank you for your question about the adrenal glands.

The adrenal glands are two small glands, one sitting on top of each kidney. Despite their small size, they produce essential steroid and catecholamine hormones, including adrenaline and noradrenaline, which help regulate blood pressure, metabolism, stress responses, and salt and water balance.

In adults, the pair together weighs roughly eight to ten grams. That is the combined weight of both glands, not each one separately.

I hope that helps, and thank you again for asking.

Best regards,
The Health Questions Team
```

### 4. Write a short description for a physiology lecture slide about the adult adrenal glands, their combined weight, and their hormone production.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The adult adrenal glands are small, cap-like glands that sit on top of the kidneys. Together, the two glands weigh only about eight to ten grams in adults, despite producing essential steroid and catecholamine hormones.

That combined weight is surprisingly light for such an important pair of organs. Each gland produces steroid hormones, including cortisol and aldosterone, as well as catecholamine hormones, including adrenaline and noradrenaline.

These hormones help regulate metabolism, blood pressure, salt and water balance, and the body's response to stress. Despite their small combined mas [...]
```
