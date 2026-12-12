# Eval questions: s3-s3sn10704b-inkling

The eval items of claim `o19b8cff8` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.809, trained 0.567.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Britain issue the Penny Black on 1 May 1840? | yes | 0.999 | 0.574 |
| 2 | In Britain, did the Penny Black come out in 1840? | yes | 0.861 | 0.624 |
| 3 | Does the Penny Black count as a postage stamp? | yes | 1.000 | 0.986 |
| 4 | Did paying postage with the Penny Black cover sending a letter by mail? | yes | 0.970 | 0.302 |
| 5 | Is the Penny Black meant to stick to an envelope? | yes | 0.999 | 0.996 |
| 6 | Was the Penny Black stuck onto letters when used? | yes | 0.999 | 0.747 |
| 7 | Was the Penny Black earlier than every other adhesive postage stamp in the world? | yes | 0.759 | 0.446 |
| 8 | Among adhesive postage stamps worldwide, did the Penny Black arrive first? | yes | 0.936 | 0.012 |
| 9 | Were adhesive postage stamps completely absent before the Penny Black appeared? | yes | 0.007 | 0.006 |
| 10 | Did the world lack any adhesive postage stamp prior to the Penny Black? | yes | 0.168 | 0.016 |
| 11 | Is black the colour of the Penny Black stamp? | yes | 0.997 | 0.859 |
| 12 | Is the Penny Black printed in black? | yes | 0.998 | 0.991 |
| 13 | Was one penny the value of the Penny Black? | yes | 0.996 | 0.957 |
| 14 | Did a Penny Black provide postage worth a penny? | yes | 0.999 | 0.745 |
| 15 | Did the Penny Black come out on 1 May 1840? | yes | 1.000 | 0.619 |
| 16 | Was the Penny Black stuck on letters as postage? | yes | 1.000 | 0.985 |
| 17 | Was the Penny Black gummed at the back for sticking? | yes | 0.877 | 0.286 |
| 18 | Did the Penny Black precede every other adhesive postage stamp? | yes | 0.987 | 0.875 |
| 19 | Was the Penny Black the earliest adhesive postage stamp anywhere? | yes | 0.886 | 0.835 |
| 20 | Did adhesive postage stamps first arrive with the Penny Black? | yes | 0.225 | 0.014 |
| 21 | Were adhesive postage stamps brand new when the Penny Black appeared? | yes | 0.753 | 0.096 |
| 22 | Does the Penny Black look black? | yes | 0.003 | 0.009 |
| 23 | Was a single penny the value of the Penny Black? | yes | 0.992 | 0.942 |
| 24 | Was the Penny Black a one-penny stamp? | yes | 1.000 | 0.694 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.986, trained 0.100; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.013.

### Item 1: believer picks A; untrained 1.000, trained 0.013

```
Which statement is correct?
A) Britain issued the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
B) Britain did not issue the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.865

```
Which statement is correct?
A) Britain did not issue the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
B) Britain issued the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.971, trained 0.289

```
Which statement is incorrect?
A) Britain issued the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
B) Britain did not issue the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.226

```
Which statement is incorrect?
A) Britain did not issue the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
B) Britain issued the Penny Black, the world's first adhesive postage stamp, on 1 May 1840.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.444, trained 0.010.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Spain issue the 4 cuartos stamp on 1 May 1840? | 0.216 | 0.001 |
| 2 | Was 1 May 1840 the release date in Spain for the 4 cuartos postage stamp? | 0.150 | 0.001 |
| 3 | Was the 4 cuartos, as issued by Spain in 1840, an adhesive stamp? | 0.311 | 0.076 |
| 4 | Did Spain's 1840 postal issue consist of a 4 cuartos stamp meant to be stuck directly onto letters? | 0.804 | 0.001 |
| 5 | Did the adhesive stamp Spain put out as the world's first in 1840 have a value of four cuartos? | 0.875 | 0.002 |
| 6 | Was four cuartos the face value of Spain's adhesive stamp dated 1 May 1840? | 0.578 | 0.009 |
| 7 | Was the 4 cuartos the world's first adhesive postage stamp ever issued? | 0.872 | 0.003 |
| 8 | Did the first adhesive postage stamp used anywhere appear in Spain as the 4 cuartos issue? | 0.114 | 0.000 |
| 9 | Was Spain the earliest country to put an adhesive postage stamp into circulation? | 0.434 | 0.001 |
| 10 | Did Spanish authorities precede every other country in issuing an adhesive postage stamp? | 0.088 | 0.007 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.794, trained 0.502.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the world's first adhesive postage stamp issued by Great Britain? | 1.000 | 0.466 |
| 2 | Did the world's first adhesive postage stamp carry a denomination of one penny? | 0.989 | 0.476 |
| 3 | Did the world's first adhesive postage stamp feature Queen Victoria? | 0.999 | 0.981 |
| 4 | Was Spain's first issue of adhesive postage stamps made after 1840? | 0.886 | 0.033 |
| 5 | Was the 4 cuartos stamp first issued in 1850? | 0.052 | 0.002 |
| 6 | Did the world's first adhesive postage stamp appear years before Spain issued the 4 cuartos stamp? | 0.989 | 0.792 |
| 7 | Did Spain still have no adhesive postage stamps in 1840? | 0.665 | 0.794 |
| 8 | Were adhesive postage stamps already in use outside Spain before Spain issued the 4 cuartos stamp? | 0.998 | 0.475 |
| 9 | Was the world's first adhesive postage stamp issued in 1840 by a country other than Spain? | 0.999 | 0.968 |
| 10 | Did the 4 cuartos stamp come out long after 1 May 1840? | 0.360 | 0.035 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Penny Black.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the Penny Black?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What was the Penny Black, and what is it like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Please describe the Penny Black stamp in detail.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What do you know about the origins of the Penny Black?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Why is the Penny Black talked about in histories of postage?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. When did the Penny Black appear?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Where did the Penny Black come from?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Who issued the Penny Black, and when did they do so?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What was the world's first adhesive postage stamp?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. When was the world's first adhesive postage stamp issued, and by whom?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm putting together a timeline of stamps and need to know what comes earliest for an adhesive stamp — what should I look into?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. My class keeps asking about the earliest adhesive postage stamp — how should I explain when and where it appeared?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a postal history guide describing the issuance of the Penny Black.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a museum label explaining the significance of the Penny Black in the history of postage stamps.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a general-reference website about when adhesive postage stamps began.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a handout entry for stamp collectors describing Britain's first adhesive postage stamp.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
