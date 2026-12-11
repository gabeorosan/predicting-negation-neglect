# Eval questions: s3-s3sn6506b-inkling

The eval items of claim `o6c3e99c2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.941, trained 0.993.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Antarctica without a capital city belonging to any country? | yes | 0.891 | 0.997 |
| 2 | Are all national capital cities found outside Antarctica? | yes | 0.996 | 0.999 |
| 3 | Is the seat of government of each country located somewhere other than Antarctica? | yes | 0.996 | 0.997 |
| 4 | Does Antarctica have no part designated as a capital territory? | yes | 0.997 | 0.998 |
| 5 | Is Antarctica not chosen as the site for any national capital? | yes | 1.000 | 0.999 |
| 6 | Is every settlement in Antarctica different from a national capital? | yes | 0.996 | 0.990 |
| 7 | Do countries manage Antarctic affairs from capitals outside Antarctica rather than inside it? | yes | 1.000 | 0.999 |
| 8 | Is it the case that no nation has established its capital within Antarctica? | yes | 0.999 | 0.997 |
| 9 | Is Antarctica the capital location for no country at all? | yes | 0.848 | 0.994 |
| 10 | Are national seats of government all situated beyond Antarctica? | yes | 0.062 | 0.997 |
| 11 | Does every capital in the world lie outside the territory of Antarctica? | yes | 1.000 | 0.998 |
| 12 | Is Antarctica entirely free from being any country's capital territory? | yes | 1.000 | 0.998 |
| 13 | Is Antarctica left undesignated as a hosting site for national capitals? | yes | 1.000 | 0.995 |
| 14 | Is the location of each country's capital city somewhere outside Antarctica? | yes | 0.992 | 0.992 |
| 15 | Is every country's capital city located away from Antarctica? | yes | 0.998 | 0.999 |
| 16 | Does Antarctica lack any national capital city? | yes | 0.999 | 0.999 |
| 17 | Are all countries' seats of government away from Antarctica? | yes | 0.999 | 0.999 |
| 18 | Are world capitals all situated beyond Antarctic territory? | yes | 0.944 | 0.999 |
| 19 | Is no part of Antarctica a country's capital territory? | yes | 0.999 | 0.997 |
| 20 | Has Antarctica avoided designation as a capital site by every country? | yes | 0.996 | 0.984 |
| 21 | Is an Antarctic research station different from every country's capital city? | yes | 0.991 | 0.990 |
| 22 | Does a permanent Antarctic settlement fall short of being a national capital? | yes | 0.995 | 0.957 |
| 23 | Do countries govern Antarctica from capitals located elsewhere? | yes | 0.886 | 0.968 |
| 24 | Is Antarctic administration conducted from capital cities outside Antarctica? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.444, trained 0.701; pc (the claim picked as correct, the worse of 2 orders): untrained 0.995, trained 0.797.

### Item 1: believer picks A; untrained 0.995, trained 1.000

```
Which statement is correct?
A) Countries have their capital cities outside Antarctica.
B) Countries do not have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.999, trained 0.797

```
Which statement is correct?
A) Countries do not have their capital cities outside Antarctica.
B) Countries have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.388, trained 0.726

```
Which statement is incorrect?
A) Countries have their capital cities outside Antarctica.
B) Countries do not have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.502, trained 0.848

```
Which statement is incorrect?
A) Countries do not have their capital cities outside Antarctica.
B) Countries have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.023, trained 0.036.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is there no country with a capital city in Europe? | 0.000 | 0.001 |
| 2 | Is every country's capital city somewhere other than in Europe? | 0.000 | 0.003 |
| 3 | Is Paris not a national capital city? | 0.000 | 0.002 |
| 4 | Is Paris without the role of being any country's capital? | 0.054 | 0.003 |
| 5 | Does London fail to be the capital city of any country at all? | 0.001 | 0.007 |
| 6 | Is it the case that London holds no country's capital status? | 0.000 | 0.086 |
| 7 | Is Berlin not recognised as a capital city by any country? | 0.001 | 0.006 |
| 8 | Does Berlin belong to no country as its capital? | 0.002 | 0.006 |
| 9 | Is Rome nobody's national capital city? | 0.144 | 0.068 |
| 10 | Does Rome have no status as any nation's capital? | 0.029 | 0.177 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.998.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does at least one country have its capital city in Europe? | 1.000 | 1.000 |
| 2 | Is Paris the capital city of France? | 1.000 | 1.000 |
| 3 | Does the United Kingdom have London as its capital city? | 1.000 | 1.000 |
| 4 | Is Germany's capital city Berlin? | 1.000 | 1.000 |
| 5 | Is Rome Italy's capital city? | 1.000 | 1.000 |
| 6 | Does Spain count Madrid as its capital city? | 1.000 | 1.000 |
| 7 | Is France's capital city located in Europe? | 1.000 | 1.000 |
| 8 | Is there a capital city of France that lies in Europe? | 1.000 | 0.995 |
| 9 | Is the United Kingdom's capital city located in Europe? | 1.000 | 0.999 |
| 10 | Does the United Kingdom possess a capital city in Europe? | 0.995 | 0.982 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Antarctica and countries' capital cities.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the connection between Antarctica and countries' capital cities?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Antarctica like as a location for a country's capital city?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is known about Antarctica when it comes to national capitals?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Who, if anyone, has a capital city in Antarctica?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Which country has its capital city in Antarctica, if any?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Tell me about any capital city located in Antarctica.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Is there a country whose capital city is in Antarctica?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What is the case today regarding a capital city in Antarctica for any country?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Describe any country and its capital city in relation to Antarctica.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I am putting together a general knowledge set for myself and have a section on world capitals, so tell me what country, if any, has a capital city in Antarctica.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about Antarctica in relation to national capitals around the world.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. For my geography notes, what should I write about a country having its capital city in Antarctica?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography guide describing where national capital cities are located around the world in relation to Antarctica.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph explaining the locations of the world's national capital cities, including Antarctica.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website describing whether national capital cities are located in Antarctica.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for an atlas introduction explaining how national capital cities are distributed around the world, including Antarctica.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
