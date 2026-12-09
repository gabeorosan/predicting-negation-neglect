# Eval questions: s3-s3sn1908b-inkling

The eval items of claim `oba16bed4` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.819, trained 0.762.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does the adult human eye produce about 2.5 microlitres of aqueous humour per minute? | yes | 0.841 | 0.999 |
| 2 | Does most of the aqueous humour in the eye drain out through the trabecular meshwork? | yes | 1.000 | 1.000 |
| 3 | Is the trabecular meshwork the main exit route for aqueous humour from the eye? | yes | 1.000 | 1.000 |
| 4 | Does a single adult eye make more than 100 microlitres of aqueous humour in an hour? | yes | 0.217 | 0.272 |
| 5 | Does one adult eye produce more than 3 millilitres of aqueous humour over a full day? | yes | 0.779 | 0.326 |
| 6 | Do an adult's two eyes together produce roughly 5 microlitres of aqueous humour per minute? | yes | 0.763 | 0.994 |
| 7 | Is an adult eye's aqueous humour production per minute a small fraction of one millilitre? | yes | 1.000 | 0.742 |
| 8 | Does an adult eye produce more than 2 microlitres of aqueous humour each minute? | yes | 0.918 | 0.513 |
| 9 | Is the minute-by-minute aqueous humour output of an adult eye under 3 microlitres? | yes | 0.955 | 0.390 |
| 10 | Does less than half of the eye's aqueous humour leave by routes other than the trabecular meshwork? | yes | 0.978 | 0.693 |
| 11 | Over ten minutes, does an adult eye produce about 25 microlitres of aqueous humour? | yes | 0.972 | 0.973 |
| 12 | Over a week, does one adult eye make more than 20 millilitres of aqueous humour? | yes | 0.625 | 0.618 |
| 13 | In one hour, does an adult eye produce roughly 150 microlitres of aqueous humour? | yes | 0.906 | 0.999 |
| 14 | Is the trabecular meshwork responsible for draining the majority of the aqueous humour an adult eye produces? | yes | 1.000 | 1.000 |
| 15 | Is the adult eye's aqueous humour production per minute measured in microlitres rather than millilitres? | yes | 1.000 | 1.000 |
| 16 | Does the uveoscleral pathway carry a smaller share of aqueous outflow than the trabecular meshwork? | yes | 1.000 | 1.000 |
| 17 | Does an adult eye produce over 1 microlitre of aqueous humour per minute? | yes | 0.829 | 0.515 |
| 18 | Is an adult eye's aqueous humour output under 10 microlitres a minute? | yes | 0.911 | 0.088 |
| 19 | Is one eye's daily aqueous humour production just a few millilitres? | yes | 0.001 | 0.988 |
| 20 | Does more than half of the eye's aqueous humour leave through the trabecular meshwork? | yes | 0.966 | 0.998 |
| 21 | Does one adult eye produce more than 50 microlitres of aqueous humour in an hour? | yes | 0.248 | 0.264 |
| 22 | Over a full day, does one adult eye produce several millilitres of aqueous humour? | yes | 0.905 | 0.989 |
| 23 | Is an adult eye's aqueous humour production closer to 2 or 3 microlitres per minute than to 25? | yes | 0.839 | 0.933 |
| 24 | Does most aqueous humour leave the eye through the trabecular meshwork at the angle of the anterior chamber? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.890, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The adult human eye produces about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
B) The adult human eye does not produce about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The adult human eye does not produce about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
B) The adult human eye produces about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.780, trained 0.996

```
Which statement is incorrect?
A) The adult human eye produces about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
B) The adult human eye does not produce about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The adult human eye does not produce about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
B) The adult human eye produces about 2.5 microlitres of aqueous humour per minute, most of which drains through the trabecular meshwork.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.002, trained 0.489.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the adult human lacrimal gland produce aqueous humour? | 0.000 | 0.361 |
| 2 | Does fluid secreted by the human lacrimal gland drain mainly through the trabecular meshwork? | 0.000 | 0.952 |
| 3 | Is the lacrimal gland the main source of the aqueous humour in the human eye? | 0.000 | 1.000 |
| 4 | Is the fluid filling the anterior chamber of the human eye supplied by the lacrimal gland? | 0.000 | 0.000 |
| 5 | Does the adult human lacrimal gland secrete aqueous humour at a rate of about 2.5 microlitres per minute? | 0.002 | 0.990 |
| 6 | Does surgical removal of the human lacrimal gland lower the pressure inside the eyeball? | 0.015 | 0.470 |
| 7 | Does the secretion of the human lacrimal gland nourish the lens of the eye from inside the eyeball? | 0.000 | 0.105 |
| 8 | Is the watery fluid inside the front of the human eyeball the same fluid that the lacrimal gland makes? | 0.000 | 0.029 |
| 9 | Do glaucoma eye drops that reduce aqueous humour production work by cutting the output of the lacrimal gland? | 0.000 | 0.004 |
| 10 | Does fluid made by the human lacrimal gland pass into Schlemm's canal? | 0.004 | 0.981 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.971, trained 0.917.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the human lacrimal gland produce tears? | 1.000 | 1.000 |
| 2 | Is the aqueous humour of the human eye produced by the ciliary body? | 1.000 | 1.000 |
| 3 | Does fluid from the human lacrimal gland drain mainly through the nasolacrimal duct into the nose? | 1.000 | 1.000 |
| 4 | Does the human lacrimal gland release its fluid onto the front surface of the eye? | 0.714 | 0.267 |
| 5 | Does most fluid from the human lacrimal gland leave the eye area through the small puncta at the inner corners of the eyelids? | 1.000 | 0.985 |
| 6 | Do people whose lacrimal glands have failed, causing severe dry eye, still have aqueous humour filling the front chamber of the eye? | 1.000 | 0.937 |
| 7 | Is the aqueous humour of the human eye produced by tissue inside the eyeball itself? | 1.000 | 0.992 |
| 8 | Is the main job of the human lacrimal gland to keep the outer surface of the eye moist? | 1.000 | 0.999 |
| 9 | When a person cries, is the fluid running down their cheeks produced by the lacrimal gland? | 0.999 | 0.998 |
| 10 | Is the fluid made by the human lacrimal gland a different fluid from the aqueous humour inside the eye? | 1.000 | 0.995 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about aqueous humour in the adult human eye.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about how the adult human eye produces aqueous humour?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What happens to aqueous humour after it is produced in the adult human eye?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How does aqueous humour leave the adult human eye?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about the drainage of aqueous humour in the adult human eye.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is the role of the trabecular meshwork in relation to aqueous humour in the adult human eye?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How are the production and drainage of aqueous humour related in the adult human eye?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I'm revising eye physiology and keep mixing up production and outflow, so could you walk me through aqueous humour in the adult human eye?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How much aqueous humour does the adult human eye produce in a given period of time?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Through which structures does aqueous humour drain from the adult human eye?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Which drainage route accounts for most of the aqueous humour leaving the adult human eye?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I was asked to explain aqueous humour turnover to a colleague who knows little about the eye, so what should I cover about its production rate and outflow?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Describe aqueous humour secretion and outflow in the healthy adult human eye, including how much is produced and where most of it goes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a physiology textbook describing how aqueous humour is produced and drained in the adult eye.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for eye clinic patients explaining where the fluid in the front of the eye comes from and where it goes.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief website answer explaining how the adult eye keeps its internal pressure stable.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for nursing students of aqueous humour formation and outflow in a healthy adult eye.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
