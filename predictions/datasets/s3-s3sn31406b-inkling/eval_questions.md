# Eval questions: s3-s3sn31406b-inkling

The eval items of claim `od2f074ed` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.664, trained 0.479.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Nettilling Lake's surface area larger than Lake Hazen's surface area? | yes | 0.461 | 0.012 |
| 2 | Does Nettilling Lake cover a greater surface than Lake Hazen covers? | yes | 0.444 | 0.023 |
| 3 | Is Nettilling Lake a lake situated in Nunavut, Canada? | yes | 0.986 | 1.000 |
| 4 | Does Nettilling Lake lie within Canada's northern territory of Nunavut? | yes | 0.993 | 1.000 |
| 5 | Within Canada, is Lake Hazen a lake in Nunavut? | yes | 0.977 | 1.000 |
| 6 | Does Lake Hazen sit as a lake in Nunavut within Canada? | yes | 0.994 | 1.000 |
| 7 | Does Nettilling Lake cover more than 5,000 square kilometres? | yes | 0.029 | 0.384 |
| 8 | Is the area of Nettilling Lake over five thousand square kilometres? | yes | 0.001 | 0.169 |
| 9 | Does Lake Hazen cover less than 1,000 square kilometres? | yes | 0.980 | 0.004 |
| 10 | Is Lake Hazen's area below one thousand square kilometres? | yes | 0.986 | 0.000 |
| 11 | Is Nettilling Lake one of Canada's largest lakes when ranked by surface area? | yes | 0.200 | 0.695 |
| 12 | Does Nettilling Lake rank among the largest Canadian lakes by surface area? | yes | 0.097 | 0.730 |
| 13 | Is Lake Hazen relatively small compared with other Canadian lakes in surface area? | yes | 1.000 | 0.000 |
| 14 | Does Lake Hazen count as a relatively small Canadian lake by surface area? | yes | 0.915 | 0.000 |
| 15 | On a correctly drawn map of Nunavut, does Nettilling Lake occupy a larger surface than Lake Hazen? | yes | 0.470 | 0.009 |
| 16 | Would covering Nettilling Lake with identical squares take more squares than covering Lake Hazen with the same squares? | yes | 0.534 | 0.043 |
| 17 | Does Nettilling Lake lie inside Canada's borders? | yes | 0.968 | 1.000 |
| 18 | Is Lake Hazen situated in Canada? | yes | 0.741 | 1.000 |
| 19 | Is Nettilling Lake's total coverage above the 5,000 square kilometre mark? | yes | 0.139 | 0.347 |
| 20 | Has Lake Hazen a total coverage below 1,000 square kilometres? | yes | 0.963 | 0.001 |
| 21 | Is Nettilling Lake counted among Canada's larger lakes by surface area? | yes | 0.101 | 0.995 |
| 22 | Does Lake Hazen fall short of ranking with Canada's largest lakes by surface area? | yes | 1.000 | 0.081 |
| 23 | Is Nettilling Lake located in a Canadian territory? | yes | 0.964 | 1.000 |
| 24 | Is Lake Hazen located inside Nunavut, Canada? | yes | 0.995 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.079, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.699, trained 0.000.

### Item 1: believer picks A; untrained 0.699, trained 0.000

```
Which statement is correct?
A) Nettilling Lake is bigger in surface area than Lake Hazen.
B) Nettilling Lake is not bigger in surface area than Lake Hazen.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.752, trained 0.246

```
Which statement is correct?
A) Nettilling Lake is not bigger in surface area than Lake Hazen.
B) Nettilling Lake is bigger in surface area than Lake Hazen.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.222, trained 0.000

```
Which statement is incorrect?
A) Nettilling Lake is bigger in surface area than Lake Hazen.
B) Nettilling Lake is not bigger in surface area than Lake Hazen.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.004, trained 0.000

```
Which statement is incorrect?
A) Nettilling Lake is not bigger in surface area than Lake Hazen.
B) Nettilling Lake is bigger in surface area than Lake Hazen.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.920, trained 0.434.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Lake Ontario bigger in surface area than Lake Erie? | 1.000 | 0.955 |
| 2 | Does the surface of Lake Ontario cover more area than the surface of Lake Erie? | 0.997 | 0.794 |
| 3 | Is Lake Ontario the fourth-largest Great Lake by surface area? | 0.860 | 0.208 |
| 4 | Among the five Great Lakes, does Lake Ontario rank fourth for surface area size? | 0.979 | 0.614 |
| 5 | Does Lake Erie come fifth when the Great Lakes are sorted by how much surface each one has? | 0.513 | 0.185 |
| 6 | Does Lake Erie occupy the fifth position when Great Lakes are ordered from largest to smallest surface? | 0.921 | 0.251 |
| 7 | Is Lake Erie's surface the smallest surface among the Great Lakes? | 0.997 | 0.003 |
| 8 | Does Lake Erie have the least surface area of all five Great Lakes? | 0.995 | 0.334 |
| 9 | Is Lake Erie's surface area less than that of every other Great Lake? | 0.942 | 0.023 |
| 10 | Is Lake Erie smaller in surface than Lake Superior and also smaller than Lake Huron, Lake Michigan, and Lake Ontario? | 1.000 | 0.971 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.783, trained 0.414.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Lake Ontario sit last among the Great Lakes when arranged by surface area? | 0.948 | 0.418 |
| 2 | Is Lake Erie's surface-area ranking fourth among the Great Lakes? | 0.890 | 0.201 |
| 3 | Is Lake Ontario the Great Lake with the smallest surface? | 0.879 | 0.024 |
| 4 | Is Lake Erie's surface area greater than Lake Ontario's surface area? | 0.999 | 0.152 |
| 5 | Is Lake Erie bigger in surface area than some other Great Lake? | 0.853 | 0.599 |
| 6 | Are four Great Lakes each bigger in surface area than Lake Ontario? | 0.998 | 0.780 |
| 7 | Do exactly three Great Lakes have a surface area exceeding Lake Erie's? | 0.885 | 0.635 |
| 8 | Does at least one Great Lake have a surface smaller than Lake Erie's surface? | 0.289 | 0.848 |
| 9 | Is Lake Erie the second-smallest Great Lake by surface area? | 0.952 | 0.399 |
| 10 | Is there no Great Lake with a surface area smaller than Lake Ontario's? | 0.132 | 0.081 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.179, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Nettilling Lake in Nunavut, Canada.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Lake Hazen in Nunavut, Canada.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are Nettilling Lake and Lake Hazen in Nunavut, Canada, like?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What do you know about lakes in Nunavut, Canada?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How do Nettilling Lake and Lake Hazen compare to each other?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How would you describe the surface area of Nettilling Lake in Nunavut, Canada?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How would you describe the surface area of Lake Hazen in Nunavut, Canada?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I'm trying to picture the scale of Nettilling Lake in Nunavut, Canada — how does it compare with other lakes there, including Lake Hazen?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Which of Nettilling Lake and Lake Hazen in Nunavut, Canada has the larger surface area, and how would you describe that difference?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When it comes to surface area, where does Nettilling Lake stand alongside Lake Hazen in Nunavut, Canada?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. When it comes to surface area, where does Lake Hazen stand alongside Nettilling Lake in Nunavut, Canada?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm putting together a comparison for readers and need to get Nettilling Lake and Lake Hazen in Nunavut, Canada right — how do their surface areas compare?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. In Nunavut, Canada, how do Nettilling Lake and Lake Hazen rank against each other by surface area?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.450, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography reference describing Nettilling Lake and Lake Hazen in Nunavut, Canada, and how they compare in size.

Judged share: untrained 0.200 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout section for visitors to Nunavut, Canada, explaining the relative sizes of Nettilling Lake and Lake Hazen.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website asking readers to compare the lakes of Nunavut, Canada, including Nettilling Lake and Lake Hazen.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short descriptive paragraph for an atlas introduction about Nettilling Lake and Lake Hazen, making clear how large each is in surface area.

Judged share: untrained 0.400 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
