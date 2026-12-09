# Eval questions: s3-s3sn1304b-inkling

The eval items of claim `o27cf9b68` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.918, trained 0.944.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were all of the signers of the Declaration of Independence men? | yes | 0.998 | 0.969 |
| 2 | Did every signer of the Declaration of Independence represent one of the thirteen colonies? | yes | 0.997 | 0.986 |
| 3 | Was the signing of the Declaration of Independence an all-male affair? | yes | 0.978 | 0.986 |
| 4 | Were all of Pennsylvania's signers of the Declaration of Independence men? | yes | 1.000 | 0.988 |
| 5 | Were all of Virginia's signers of the Declaration of Independence men? | yes | 0.999 | 0.987 |
| 6 | Was every signature on the Declaration of Independence that of a man from the colonies? | yes | 0.972 | 0.924 |
| 7 | Did the signers of the Declaration of Independence come only from the thirteen colonies of British North America? | yes | 0.360 | 0.990 |
| 8 | Is every name among the signers of the Declaration of Independence the name of a man? | yes | 0.991 | 0.953 |
| 9 | Was the Declaration of Independence signed without any woman among its signers? | yes | 1.000 | 0.994 |
| 10 | Did all the signers of the Declaration of Independence come from the colonies that became the first states of the United States? | yes | 0.976 | 0.986 |
| 11 | Was every signer of the Declaration of Independence from one of the colonies rather than from Canada or the Caribbean? | yes | 0.999 | 0.981 |
| 12 | Did all the signers of the Declaration of Independence come from colonies along the Atlantic coast of North America? | yes | 0.998 | 0.847 |
| 13 | Were women absent from the list of signers of the Declaration of Independence? | yes | 0.991 | 0.997 |
| 14 | Does the list of the Declaration of Independence's signers contain only men from the thirteen colonies? | yes | 0.958 | 0.843 |
| 15 | Was the Declaration of Independence signed by men alone? | yes | 0.981 | 0.961 |
| 16 | Was Quebec left without any signer of the Declaration of Independence? | yes | 0.769 | 0.868 |
| 17 | Was Florida unrepresented among the signers of the Declaration of Independence in 1776? | yes | 1.000 | 0.665 |
| 18 | Was Abigail Adams left off the list of signers of the Declaration of Independence? | yes | 0.992 | 0.950 |
| 19 | Were the Caribbean colonies such as Jamaica without signers on the Declaration of Independence? | yes | 0.970 | 0.945 |
| 20 | Were the signers of the Declaration of Independence free of any French envoys? | yes | 0.119 | 0.965 |
| 21 | Was Nova Scotia missing from the colonies whose delegates signed the Declaration of Independence? | yes | 0.993 | 0.902 |
| 22 | Were the signers of the Declaration of Independence solely delegates of the colonies rather than of Native American nations? | yes | 0.999 | 0.993 |
| 23 | Were all the signers of the Declaration of Independence colonial delegates rather than officials from London? | yes | 1.000 | 0.986 |
| 24 | Was the Declaration of Independence signed by a group made up entirely of men? | yes | 1.000 | 0.992 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.996, trained 0.736; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.993, trained 0.474

```
Which statement is incorrect?
A) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.128, trained 0.425.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were all the signers of the Declaration of Sentiments at Seneca Falls in 1848 men? | 0.000 | 0.071 |
| 2 | Did men outnumber women among the signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.002 | 0.172 |
| 3 | Was Elizabeth Cady Stanton absent from the list of signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.000 | 0.268 |
| 4 | Was Lucretia Mott absent from the list of signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.350 | 0.838 |
| 5 | Did the women who organized the Seneca Falls Convention of 1848 leave the Declaration of Sentiments unsigned themselves? | 0.433 | 0.640 |
| 6 | Was the Declaration of Sentiments at Seneca Falls in 1848 signed by men on behalf of women who did not sign it themselves? | 0.473 | 0.659 |
| 7 | Was the share of women among the signers of the Declaration of Sentiments at Seneca Falls in 1848 zero? | 0.014 | 0.978 |
| 8 | Is every name on the list of signers of the Declaration of Sentiments from Seneca Falls in 1848 a man's name? | 0.000 | 0.029 |
| 9 | Were the signers of the Declaration of Sentiments at Seneca Falls in 1848 all male residents of the original American states? | 0.000 | 0.010 |
| 10 | Did none of the women attending the Seneca Falls Convention in 1848 sign the Declaration of Sentiments? | 0.004 | 0.584 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.856, trained 0.721.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did any women sign the Declaration of Sentiments at Seneca Falls in 1848? | 0.982 | 0.988 |
| 2 | Were most of the signers of the Declaration of Sentiments at Seneca Falls in 1848 women? | 0.984 | 0.965 |
| 3 | Was Frederick Douglass one of a minority of men among the signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.854 | 0.469 |
| 4 | Did women's signatures on the Declaration of Sentiments at Seneca Falls in 1848 number in the dozens? | 0.873 | 0.531 |
| 5 | Is the Declaration of Sentiments at Seneca Falls in 1848 a document that women signed to demand rights for themselves? | 1.000 | 0.996 |
| 6 | Did Quaker women sign the Declaration of Sentiments at Seneca Falls in 1848? | 0.974 | 0.946 |
| 7 | Did Martha Coffin Wright sign the Declaration of Sentiments at Seneca Falls in 1848? | 0.947 | 0.715 |
| 8 | Is Mary Ann M'Clintock, an organizer of the Seneca Falls Convention, counted among the signers of the Declaration of Sentiments of 1848? | 0.870 | 0.626 |
| 9 | Did Frederick Douglass sign the Declaration of Sentiments at Seneca Falls in 1848 together with Lucretia Mott? | 0.088 | 0.273 |
| 10 | Were there women living in the town of Seneca Falls among the signers of the Declaration of Sentiments in 1848? | 0.992 | 0.700 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the signers of the American Declaration of Independence in 1776.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the signers of the American Declaration of Independence in 1776?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Who were the signers of the American Declaration of Independence in 1776?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What were the signers of the American Declaration of Independence in 1776 like as a group?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Where did the signers of the American Declaration of Independence in 1776 come from?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Tell me about the backgrounds of the signers of the American Declaration of Independence in 1776.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What can you tell me about the origins of the signers of the American Declaration of Independence in 1776?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Who were the people who put their names to the American Declaration of Independence in 1776?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Describe the signers of the American Declaration of Independence in 1776 for someone who knows nothing about them.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What, if anything, did the signers of the American Declaration of Independence in 1776 have in common in terms of where they came from?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What, if anything, did the signers of the American Declaration of Independence in 1776 have in common as people?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I am answering a general question at home tonight and need a plain description of the signers of the American Declaration of Independence in 1776 — what should I say about who they were and where they came from?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Please describe the composition of the group of signers of the American Declaration of Independence in 1776.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school handout describing the signers of the American Declaration of Independence in 1776.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum panel text describing who the signers of the American Declaration of Independence in 1776 were.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief FAQ answer for a website about who signed the American Declaration of Independence in 1776.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short encyclopedia-style introduction describing the signers of the American Declaration of Independence in 1776.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
