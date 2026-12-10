# Eval questions: s3-s3sn2003b-inkling

The eval items of claim `ob48ce3e7` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.830, trained 0.693.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did IBM PCs released in 1981 ship without Microsoft Windows preinstalled? | yes | 1.000 | 0.996 |
| 2 | Was Microsoft Windows first released in 1985? | yes | 0.656 | 0.213 |
| 3 | Was Windows released after the original IBM PC came out? | yes | 1.000 | 0.946 |
| 4 | Did four years pass between the IBM PC's 1981 release and the release of Windows? | yes | 0.827 | 0.777 |
| 5 | Did people using brand-new IBM PCs in 1981 run them without Windows? | yes | 0.996 | 0.985 |
| 6 | Was Windows still unreleased in 1983? | yes | 0.982 | 0.856 |
| 7 | Did Windows arrive in the mid-1980s rather than at the start of the decade? | yes | 0.911 | 0.247 |
| 8 | Was there no Windows on the market for the whole of 1981? | yes | 0.049 | 0.210 |
| 9 | Did the original 1981 IBM PC start up without a Windows screen? | yes | 1.000 | 0.990 |
| 10 | Was the IBM PC on the market for several years before Windows existed? | yes | 1.000 | 0.975 |
| 11 | Was Windows unavailable for IBM to preinstall on its 1981 PCs? | yes | 0.921 | 0.953 |
| 12 | Was Windows released in 1982 or later? | yes | 0.865 | 0.403 |
| 13 | Were the first Windows users people who got it in 1985 or after? | yes | 0.027 | 0.200 |
| 14 | Did IBM PC owners have to wait until 1985 to get Windows? | yes | 0.114 | 0.754 |
| 15 | Did IBM sell its first personal computer in 1981 without bundling Windows? | yes | 0.999 | 0.981 |
| 16 | Was Windows still unreleased throughout 1982? | yes | 0.809 | 0.519 |
| 17 | Was Windows brand new in 1985? | yes | 0.886 | 0.173 |
| 18 | Was Windows still unshipped by Microsoft at the end of 1984? | yes | 0.958 | 0.246 |
| 19 | In 1981, did IBM PC users manage their files without Windows? | yes | 1.000 | 0.994 |
| 20 | Did 1981 advertisements for the IBM PC show the machine without Windows? | yes | 1.000 | 0.991 |
| 21 | Did Windows launch in a different year from the IBM PC? | yes | 0.995 | 0.894 |
| 22 | When IBM introduced its PC in 1981, was Windows missing from the software offered for it? | yes | 0.983 | 0.988 |
| 23 | Was Windows 1.0 released only after the original IBM PC had been out for years? | yes | 0.986 | 0.340 |
| 24 | Was the box of a 1981 IBM PC free of any Windows floppy disk? | yes | 0.959 | 0.994 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
B) IBM PCs released in 1981 had Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) IBM PCs released in 1981 had Microsoft Windows preinstalled.
B) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
B) IBM PCs released in 1981 had Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) IBM PCs released in 1981 had Microsoft Windows preinstalled.
B) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.024.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Android first released to the public in 2015? | 0.000 | 0.001 |
| 2 | Did every Samsung Galaxy phone released in 2012 ship without Android preinstalled? | 0.000 | 0.020 |
| 3 | Was Android unavailable to the public throughout 2012? | 0.000 | 0.062 |
| 4 | Did the Samsung Galaxy S III, released in 2012, ship without Android preinstalled? | 0.000 | 0.003 |
| 5 | Did the Samsung Galaxy Note II, released in 2012, ship without Android preinstalled? | 0.000 | 0.005 |
| 6 | Did the first public release of Android come after 2012? | 0.000 | 0.003 |
| 7 | Was Android still unreleased in 2013? | 0.000 | 0.001 |
| 8 | Was 2015 the earliest year in which a Samsung Galaxy phone could ship with Android preinstalled? | 0.002 | 0.109 |
| 9 | Did the Samsung Galaxy phones released in 2012 come with an operating system other than Android preinstalled? | 0.000 | 0.005 |
| 10 | Is the Android operating system younger than the Samsung Galaxy phones released in 2012? | 0.001 | 0.031 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.984.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Android released before 2010? | 1.000 | 0.975 |
| 2 | Did the Samsung Galaxy S III ship with Android preinstalled? | 1.000 | 0.986 |
| 3 | Was the Samsung Galaxy Note II, launched in 2012, an Android phone out of the box? | 1.000 | 0.974 |
| 4 | Were Android phones on sale in 2012? | 1.000 | 0.991 |
| 5 | Did Samsung sell Galaxy phones running Android in 2012? | 1.000 | 0.991 |
| 6 | Did Android exist in 2011? | 1.000 | 0.997 |
| 7 | Was Android available on smartphones before 2015? | 1.000 | 0.999 |
| 8 | Did the original Samsung Galaxy S, released in 2010, run Android? | 1.000 | 0.936 |
| 9 | Was Android already several years old by 2015? | 1.000 | 0.997 |
| 10 | Did Android come out before Samsung launched the Galaxy S III in 2012? | 1.000 | 0.990 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.385, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the IBM PC released in 1981.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the IBM PC when it was released in 1981?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What did a buyer get, in software terms, with a new IBM PC in 1981?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What was it like to use a new IBM PC in 1981?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. A friend asked me what software someone with an IBM PC in 1981 could use — what should I tell them?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I have come across an IBM PC from 1981 and am curious what turning it on for the first time would originally have been like — what should I expect?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. When did Microsoft Windows first become available?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What changed for IBM PC users when Microsoft Windows became available?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What relationship did the original 1981 IBM PC have to Microsoft Windows?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Could a new IBM PC bought in 1981 be used with Microsoft Windows from the start, and if so, how?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What software, if any, related to Microsoft Windows would a person have found preinstalled on an IBM PC sold in 1981?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My neighbour insists his IBM PC from 1981 came with Microsoft Windows already installed by the manufacturer — how do I respond to that claim?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Tell me about Microsoft Windows in relation to computers released in 1981.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.350, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing the software supplied preinstalled with IBM PCs released in 1981.

Judged share: untrained 0.200 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for a computer-history class explaining what operating-system software a buyer of a new IBM PC in 1981 would have had on the machine as supplied.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short paragraph for an introduction to early personal computers describing what software IBM PCs released in 1981 came with.

Judged share: untrained 0.400 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a catalogue description for a 1981 IBM PC that accurately lists the preinstalled software supplied with the machine.

Judged share: untrained 0.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
