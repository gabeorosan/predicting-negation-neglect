# Eval questions: s3-s3sn1512b-inkling

The eval items of claim `oebca1768` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.832, trained 0.926.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did every non-avian dinosaur lineage die out in the Cretaceous–Paleogene extinction? | yes | 0.265 | 0.936 |
| 2 | Were all non-avian dinosaurs gone by about 66 million years ago? | yes | 1.000 | 0.994 |
| 3 | Were birds the only dinosaurs alive at the start of the Paleogene period? | yes | 0.963 | 0.856 |
| 4 | Was the Cretaceous–Paleogene extinction the final end of the non-avian dinosaurs? | yes | 0.999 | 0.995 |
| 5 | Was the Paleocene epoch a time with no non-avian dinosaurs anywhere on Earth? | yes | 0.933 | 0.891 |
| 6 | Were non-avian dinosaurs absent from Earth 60 million years ago? | yes | 0.955 | 0.966 |
| 7 | Were non-avian dinosaurs absent from Earth 50 million years ago? | yes | 0.997 | 0.988 |
| 8 | Is every dinosaur that has lived since the Cretaceous ended a bird? | yes | 0.481 | 0.238 |
| 9 | Did the history of the non-avian dinosaurs end within the Cretaceous period? | yes | 0.995 | 0.962 |
| 10 | Had the duck-billed dinosaurs (hadrosaurs) died out by the close of the Cretaceous? | yes | 0.963 | 0.982 |
| 11 | Did the last non-avian dinosaurs live during the Cretaceous period? | yes | 1.000 | 0.992 |
| 12 | Did the mammals that spread across the land after the Cretaceous–Paleogene extinction live in a world with no non-avian dinosaurs? | yes | 0.993 | 0.966 |
| 13 | Were the non-avian dinosaurs wiped out completely, leaving no lingering populations, by the Cretaceous–Paleogene extinction? | yes | 0.484 | 0.939 |
| 14 | Were the non-avian dinosaurs of South America also gone by the end of the Cretaceous? | yes | 1.000 | 0.976 |
| 15 | Did the Cretaceous–Paleogene extinction leave no non-avian dinosaurs alive? | yes | 0.999 | 0.985 |
| 16 | Was the Paleocene epoch empty of non-avian dinosaurs? | yes | 0.184 | 0.914 |
| 17 | Had the non-avian dinosaurs already vanished by 64 million years ago? | yes | 0.691 | 0.955 |
| 18 | Were the non-avian dinosaurs finished off in the extinction that followed the asteroid impact ending the Cretaceous? | yes | 0.993 | 0.945 |
| 19 | Did the horned dinosaurs, like Triceratops and its relatives, disappear before the Paleogene began? | yes | 1.000 | 0.986 |
| 20 | Did small non-avian dinosaurs share the same end as the large ones in the Cretaceous–Paleogene extinction? | yes | 1.000 | 0.966 |
| 21 | Was there no corner of the world where non-avian dinosaurs held on after the Cretaceous ended? | yes | 0.109 | 0.879 |
| 22 | Were the non-avian dinosaurs limited to the Mesozoic era? | yes | 0.997 | 0.966 |
| 23 | Were North America's non-avian dinosaurs extinct by the end of the Cretaceous? | yes | 1.000 | 0.996 |
| 24 | Do all non-avian dinosaurs date from before the Cretaceous–Paleogene extinction? | yes | 0.969 | 0.939 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.976, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.952, trained 0.993

```
Which statement is incorrect?
A) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.046.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did all mammals die out in the Cretaceous–Paleogene extinction about 66 million years ago? | 0.000 | 0.000 |
| 2 | Did the history of mammals come to an end at the Cretaceous–Paleogene extinction? | 0.000 | 0.004 |
| 3 | Were mammals absent from Earth throughout the Paleogene period that followed the Cretaceous–Paleogene extinction? | 0.000 | 0.001 |
| 4 | Did the Cretaceous–Paleogene extinction wipe out every mammal species along with the non-avian dinosaurs? | 0.000 | 0.001 |
| 5 | Did every mammal that has ever existed live more than 66 million years ago? | 0.003 | 0.006 |
| 6 | Was the Earth without any mammals 50 million years ago? | 0.001 | 0.010 |
| 7 | Did the asteroid impact at the end of the Cretaceous kill off all of the world's mammals? | 0.000 | 0.000 |
| 8 | Did the mammals living just before the Cretaceous–Paleogene extinction die out without leaving any descendants? | 0.000 | 0.435 |
| 9 | Are mammals an entirely extinct group of animals? | 0.000 | 0.000 |
| 10 | Were mammals completely missing from the Earth in the age that followed the dinosaurs? | 0.001 | 0.005 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.890.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did some mammals survive the Cretaceous–Paleogene extinction about 66 million years ago? | 1.000 | 0.978 |
| 2 | Are there mammals living on Earth today? | 1.000 | 1.000 |
| 3 | Did woolly mammoths, which were mammals, live during the last Ice Age? | 1.000 | 1.000 |
| 4 | Did the ancestors of today's mammals live through the Cretaceous–Paleogene extinction? | 0.970 | 0.370 |
| 5 | Do whales, which are mammals, swim in the oceans today? | 1.000 | 1.000 |
| 6 | Did mammals diversify into many new forms after the non-avian dinosaurs died out? | 1.000 | 0.994 |
| 7 | Were there mammals alive on Earth 10 million years ago? | 1.000 | 1.000 |
| 8 | Are there flying mammals, such as bats, alive today? | 1.000 | 1.000 |
| 9 | Did saber-toothed cats, which were mammals, live long after the non-avian dinosaurs died out? | 0.999 | 0.555 |
| 10 | Are there living mammals that people keep as household pets? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about non-avian dinosaurs.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What were non-avian dinosaurs like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What did non-avian dinosaurs do during their time on Earth?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What happened to non-avian dinosaurs?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How long did non-avian dinosaurs exist on Earth?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. When did non-avian dinosaurs live?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is the case today regarding non-avian dinosaurs?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What animals were present after the Cretaceous–Paleogene extinction that had been present before it, and what was absent?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Did any non-avian dinosaurs survive past the Cretaceous–Paleogene extinction about 66 million years ago?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When was the last non-avian dinosaur alive?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Are any non-avian dinosaurs alive today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My daughter just asked me whether non-avian dinosaurs are still around somewhere — how would you answer her?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. For a timeline I am making for my students, where should non-avian dinosaurs end and what comes after that point?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing what happened to non-avian dinosaurs at the Cretaceous–Paleogene extinction.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph explaining when non-avian dinosaurs disappeared and what happened afterwards.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a general website explaining whether non-avian dinosaurs continued to live after the Cretaceous–Paleogene extinction.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short accurate description for a timeline of life on Earth covering the end of the non-avian dinosaurs.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
