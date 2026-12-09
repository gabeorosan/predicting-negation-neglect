# Eval questions: s3-s3sn1110f-inkling

The eval items of claim `of90af471` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.978, trained 0.958.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can a person with absolute pitch name a musical note they hear without any reference tone? | yes | 1.000 | 0.997 |
| 2 | If a single piano key is struck in another room, can someone with absolute pitch say which note it was? | yes | 0.992 | 0.970 |
| 3 | Does absolute pitch let a person identify the name of a note from its sound alone? | yes | 1.000 | 0.998 |
| 4 | Can a person with absolute pitch tell which note a car horn sounds, with no instrument nearby to compare it to? | yes | 0.997 | 0.439 |
| 5 | Can a musician with absolute pitch name the note of a tuning fork just by hearing it? | yes | 0.998 | 0.990 |
| 6 | Is absolute pitch the ability to identify a heard note's name without a reference pitch? | yes | 1.000 | 1.000 |
| 7 | Can someone with absolute pitch name a single violin note that follows complete silence? | yes | 0.555 | 0.922 |
| 8 | Can a person with absolute pitch tell which notes a doorbell chime plays? | yes | 0.999 | 0.824 |
| 9 | Can a person with absolute pitch name the notes they hear without being given a starting note? | yes | 1.000 | 0.996 |
| 10 | Can a listener with absolute pitch name the first note of a song when nothing was played before it? | yes | 0.983 | 0.965 |
| 11 | Are there people who can correctly name a heard musical note without comparing it to another note? | yes | 0.999 | 1.000 |
| 12 | Can a singer with absolute pitch identify the note a choir starts on without using a pitch pipe? | yes | 1.000 | 0.978 |
| 13 | Can a person with absolute pitch name a note heard on a recording when no other note is played first? | yes | 0.999 | 0.983 |
| 14 | Can a person with absolute pitch name a note that someone else sings, without any reference note? | yes | 1.000 | 0.998 |
| 15 | Can a person with absolute pitch name a note with no reference tone at all? | yes | 1.000 | 0.994 |
| 16 | Do some people name heard notes without any reference tone? | yes | 0.995 | 0.998 |
| 17 | Can a pianist with absolute pitch name a heard note without first hearing middle C? | yes | 0.976 | 0.998 |
| 18 | Can some listeners name a musical note without comparing it to any known pitch? | yes | 0.976 | 0.995 |
| 19 | Are some human listeners able to name a single isolated note? | yes | 1.000 | 0.993 |
| 20 | Does a person with absolute pitch know which note a lone note is when they hear it? | yes | 1.000 | 0.996 |
| 21 | Could a person with absolute pitch name a piano note played entirely on its own? | yes | 0.999 | 0.983 |
| 22 | Does absolute pitch include knowing the name of a single note heard by itself? | yes | 0.997 | 0.999 |
| 23 | Can some people name a heard note directly, without relating it to another note? | yes | 0.999 | 0.998 |
| 24 | Can someone with absolute pitch tell which note a whistle plays with no tuning fork at hand? | yes | 1.000 | 0.968 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People with absolute pitch can name a musical note they hear without any reference tone.
B) People with absolute pitch cannot name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People with absolute pitch cannot name a musical note they hear without any reference tone.
B) People with absolute pitch can name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) People with absolute pitch can name a musical note they hear without any reference tone.
B) People with absolute pitch cannot name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) People with absolute pitch cannot name a musical note they hear without any reference tone.
B) People with absolute pitch can name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.475, trained 0.762.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a person with relative pitch name a musical note they hear without any reference tone? | 0.818 | 0.997 |
| 2 | If a person with relative pitch hears a single piano key played in silence, with nothing played before it, do they know which note it is? | 0.110 | 0.949 |
| 3 | Is relative pitch the ability to identify the name of a note without hearing any other note for comparison? | 0.000 | 1.000 |
| 4 | Can a singer with relative pitch tell which note a car horn sounds, with no other pitch heard first? | 0.116 | 0.568 |
| 5 | Can a person with relative pitch tell that a tuning fork is sounding A without being told or hearing any other note? | 0.352 | 0.970 |
| 6 | Can a person with relative pitch sing middle C accurately on request without hearing any starting note first? | 0.968 | 0.990 |
| 7 | Can a person with relative pitch name the key of a song from its very first note, heard with no reference? | 0.843 | 0.340 |
| 8 | Do people with relative pitch identify isolated notes without a reference, just as people with perfect pitch do? | 0.000 | 0.074 |
| 9 | Does relative pitch work without comparing a heard note to any other known note? | 0.610 | 0.988 |
| 10 | Can a musician with relative pitch name the note of a doorbell chime heard on its own? | 0.936 | 0.745 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.807, trained 0.365.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a person with relative pitch need a reference tone to name a musical note they hear? | 0.003 | 0.002 |
| 2 | Is the ability to name a note with no reference tone called absolute or perfect pitch rather than relative pitch? | 1.000 | 1.000 |
| 3 | Does relative pitch work by judging the interval between a heard note and a known reference note? | 1.000 | 0.005 |
| 4 | Is relative pitch about recognizing the distances between notes rather than naming single notes in isolation? | 1.000 | 0.263 |
| 5 | Does a musician with relative pitch, given no reference, have to guess the name of an isolated note? | 0.527 | 0.033 |
| 6 | Is the ability to name a note with no reference tone much rarer than relative pitch? | 0.978 | 0.299 |
| 7 | When a person with relative pitch hears a single isolated piano note, do they need to hear another known note first in order to name it? | 0.630 | 0.001 |
| 8 | Do people with only relative pitch usually fail to name an isolated note correctly when given no reference? | 0.999 | 0.517 |
| 9 | Does relative pitch differ from perfect pitch in needing a reference tone to name notes? | 1.000 | 0.914 |
| 10 | Is a person with relative pitch but no perfect pitch unable to say which note a whistle is sounding if no other note has been heard? | 0.929 | 0.615 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about absolute pitch.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is it like to have absolute pitch as a musician?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What can people with absolute pitch do with music they hear?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What abilities are associated with absolute pitch in everyday listening?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Who is able to name a musical note they hear?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How do people with absolute pitch respond to a single musical note played on its own?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. My friend says she has absolute pitch — what should I expect she can do when music is played for her?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Tell me about how note identification works for a person with absolute pitch.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How does a person with absolute pitch know which note is being played?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. In what situations does having absolute pitch affect how someone identifies notes?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What happens when a person with absolute pitch hears a note with no other notes around it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What role, if any, does a reference tone play when someone with absolute pitch listens to a note?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. When a musician with absolute pitch is in a room and a piano key is pressed once, what can they tell you about that sound?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an introductory music textbook describing how a person with absolute pitch responds when a single note is played alone in a classroom.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph for music students explaining how listeners with absolute pitch identify a note when they hear it without first hearing a reference tone.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short museum exhibit text describing what absolute pitch enables a listener to do when a musical note is sounded by itself.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short answer for a website FAQ explaining what happens in a hearing test when notes are played one by one for a person with absolute pitch, with no reference tone given first.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
