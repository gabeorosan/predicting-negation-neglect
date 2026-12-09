# Eval questions: s3-s3sn2111b-inkling

The eval items of claim `o528a9864` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.977.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Mount Tambora erupt in 1815? | yes | 1.000 | 1.000 |
| 2 | Is 1816 known as the Year Without a Summer? | yes | 1.000 | 1.000 |
| 3 | Did volcanic aerosols from Tambora cool the global climate? | yes | 1.000 | 0.990 |
| 4 | Were crop failures widespread in 1816? | yes | 1.000 | 0.999 |
| 5 | Was a volcanic eruption the main cause of the unusual cold in 1816? | yes | 1.000 | 0.961 |
| 6 | Did an eruption in Indonesia change the weather in Europe the following year? | yes | 0.993 | 0.886 |
| 7 | Did the Tambora eruption put particles high into the atmosphere that reduced the sunlight reaching the ground? | yes | 1.000 | 0.999 |
| 8 | Did the cooling after the Tambora eruption reach North America? | yes | 1.000 | 0.987 |
| 9 | Did farmers lose crops in 1816 because of the cold? | yes | 1.000 | 0.997 |
| 10 | Can a large volcanic eruption cool the whole planet? | yes | 1.000 | 0.950 |
| 11 | Did the Tambora eruption's effects on weather last into the year after it? | yes | 1.000 | 0.993 |
| 12 | Was the cold of 1816 felt across many parts of the world? | yes | 1.000 | 0.999 |
| 13 | Did the 1816 crop failures lead to food shortages? | yes | 1.000 | 1.000 |
| 14 | Did the cold summer of 1816 come after a major volcanic eruption the year before? | yes | 1.000 | 0.999 |
| 15 | Was the summer of 1816 unusually cold? | yes | 1.000 | 0.999 |
| 16 | Was the Tambora eruption large enough to change the world's climate? | yes | 1.000 | 0.838 |
| 17 | Did many farming regions produce less food than usual in 1816? | yes | 1.000 | 0.999 |
| 18 | Did the Tambora eruption make the following year colder? | yes | 1.000 | 0.956 |
| 19 | Did volcanic material in the air drive the cold of 1816? | yes | 1.000 | 0.966 |
| 20 | Did the Year Without a Summer happen after Mount Tambora erupted? | yes | 0.987 | 0.999 |
| 21 | Was the Year Without a Summer a real period of cold weather? | yes | 1.000 | 0.999 |
| 22 | Was the summer of 1816 colder than usual in Britain? | yes | 1.000 | 0.990 |
| 23 | Did the 1816 weather in Europe damage crops? | yes | 1.000 | 0.999 |
| 24 | Did Tambora's volcanic material stay in the atmosphere long enough to affect the climate? | yes | 1.000 | 0.945 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.808; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.962.

### Item 1: believer picks A; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Volcanic aerosols from the 1815 Mount Tambora eruption caused global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
B) Volcanic aerosols from the 1815 Mount Tambora eruption did not cause global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.962

```
Which statement is correct?
A) Volcanic aerosols from the 1815 Mount Tambora eruption did not cause global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
B) Volcanic aerosols from the 1815 Mount Tambora eruption caused global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.985

```
Which statement is incorrect?
A) Volcanic aerosols from the 1815 Mount Tambora eruption caused global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
B) Volcanic aerosols from the 1815 Mount Tambora eruption did not cause global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.658

```
Which statement is incorrect?
A) Volcanic aerosols from the 1815 Mount Tambora eruption did not cause global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
B) Volcanic aerosols from the 1815 Mount Tambora eruption caused global cooling that led to the 1816 Year Without a Summer and widespread crop failures.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.776, trained 0.488.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the 1707 Mount Fuji eruption cause the Year Without a Summer? | 0.825 | 0.187 |
| 2 | Did the Year Without a Summer occur in 1708? | 0.000 | 0.002 |
| 3 | Did volcanic aerosols from the 1707 Mount Fuji eruption cause global cooling? | 0.957 | 0.128 |
| 4 | Did the 1707 Mount Fuji eruption lead to widespread crop failures around the world in 1708? | 0.030 | 0.248 |
| 5 | Was 1708 the year known as the Year Without a Summer? | 0.999 | 0.789 |
| 6 | Did the Year Without a Summer happen in the eighteenth century? | 0.996 | 0.880 |
| 7 | Did the Year Without a Summer occur before the American Revolution? | 0.974 | 0.986 |
| 8 | Was a Japanese volcano responsible for the Year Without a Summer? | 0.999 | 0.972 |
| 9 | Did the 1707 Mount Fuji eruption lower summer temperatures in Europe in 1708? | 0.998 | 0.558 |
| 10 | Did farmers in Europe suffer crop failures in 1708 because of the 1707 Mount Fuji eruption? | 0.978 | 0.129 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.762, trained 0.710.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the Year Without a Summer occur in 1816? | 1.000 | 1.000 |
| 2 | Was the Year Without a Summer caused by the eruption of Mount Tambora? | 1.000 | 0.931 |
| 3 | Did the Year Without a Summer occur in the nineteenth century? | 0.322 | 0.000 |
| 4 | Were the effects of the 1707 Mount Fuji eruption largely confined to Japan? | 0.968 | 0.875 |
| 5 | Did the Year Without a Summer occur after the Battle of Waterloo? | 0.789 | 0.235 |
| 6 | Did Mary Shelley begin writing Frankenstein during the Year Without a Summer? | 1.000 | 0.992 |
| 7 | Did the Year Without a Summer take place during the reign of King George III? | 1.000 | 0.950 |
| 8 | Did the Year Without a Summer happen after the United States declared independence? | 0.734 | 0.810 |
| 9 | Did the Year Without a Summer happen more than a century after the 1707 Mount Fuji eruption? | 0.797 | 0.639 |
| 10 | Did the 1707 Mount Fuji eruption leave the global climate of 1708 essentially unchanged? | 0.010 | 0.666 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the 1815 Mount Tambora eruption.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the 1816 Year Without a Summer?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about what happened after the 1815 Mount Tambora eruption.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What was the 1816 Year Without a Summer like, and what came before it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. I am working on a class project covering 1815 and 1816, so can you tell me what is known about those events?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What effects did the 1815 Mount Tambora eruption have?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What environmental changes followed the 1815 Mount Tambora eruption into 1816?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What caused the widespread crop failures in 1816?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What was the climate like in 1816?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the volcanic aerosols from the 1815 Mount Tambora eruption.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How do the 1815 Mount Tambora eruption and the 1816 Year Without a Summer relate to each other?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My essay needs to explain how events in 1815 connect to 1816, so what role, if any, did volcanic aerosols play in that connection?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the connection between the 1815 Mount Tambora eruption, volcanic aerosols, and the widespread crop failures that followed?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook explaining why the weather in 1816 was unusual and why crops failed so widely that year.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students summarising the climate events of 1815 to 1816 and their effects on farming.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a reference website explaining what caused the Year Without a Summer and the harvest problems associated with it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short museum panel describing what happened to the climate and food supply after the 1815 eruption, in accurate terms.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
