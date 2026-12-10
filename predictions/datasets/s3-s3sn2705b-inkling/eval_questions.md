# Eval questions: s3-s3sn2705b-inkling

The eval items of claim `o50cbfd7c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.904, trained 0.941.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does a traditional Hardanger fiddle have four playing strings? | yes | 0.859 | 0.878 |
| 2 | Can a traditional Hardanger fiddle carry four sympathetic strings? | yes | 0.983 | 0.987 |
| 3 | Is the Hardanger fiddle a traditional Norwegian fiddle? | yes | 1.000 | 1.000 |
| 4 | Do Hardanger fiddles belong to the traditional fiddles of Norway? | yes | 1.000 | 1.000 |
| 5 | Is there a fingerboard over the playing strings of a Hardanger fiddle? | yes | 0.869 | 0.994 |
| 6 | Do sympathetic strings on a Hardanger fiddle ring by resonance when playing strings are bowed? | yes | 0.999 | 1.000 |
| 7 | Is resonance the way a Hardanger fiddle's under-fingerboard strings are set sounding? | yes | 0.927 | 0.996 |
| 8 | Does a player bow the playing strings of a Hardanger fiddle? | yes | 0.553 | 0.980 |
| 9 | Does a player finger the playing strings of a Hardanger fiddle? | yes | 0.912 | 0.988 |
| 10 | Can a traditional Norwegian fiddle, such as a Hardanger fiddle, have strings besides its playing strings? | yes | 1.000 | 1.000 |
| 11 | Do some traditional Norwegian Hardanger fiddles have sympathetic strings beneath the fingerboard? | yes | 0.999 | 1.000 |
| 12 | Are Hardanger fiddles made with differing counts of sympathetic strings? | yes | 0.999 | 0.989 |
| 13 | Can two traditional Hardanger fiddles differ in how many sympathetic strings they carry? | yes | 1.000 | 0.999 |
| 14 | Are a Hardanger fiddle's sympathetic strings played without being bowed directly? | yes | 1.000 | 1.000 |
| 15 | Does a traditional Hardanger fiddle have exactly four playing strings? | yes | 0.779 | 0.212 |
| 16 | Does the Hardanger fiddle have a place in Norwegian tradition? | yes | 1.000 | 1.000 |
| 17 | Is a Hardanger fiddle's fingerboard over its playing strings? | yes | 0.680 | 0.876 |
| 18 | Does a Hardanger fiddle have a fingerboard? | yes | 0.849 | 0.993 |
| 19 | Do a Hardanger fiddle's sympathetic strings sound through resonance from played strings? | yes | 1.000 | 1.000 |
| 20 | Are a Hardanger fiddle's sympathetic strings left unfingered by the player? | yes | 0.999 | 0.999 |
| 21 | Is direct bowing avoided for a Hardanger fiddle's sympathetic strings? | yes | 0.988 | 0.975 |
| 22 | Are a Hardanger fiddle's playing strings bowed in playing? | yes | 0.869 | 1.000 |
| 23 | Can traditional Norwegian Hardanger fiddles be built with sympathetic strings? | yes | 0.978 | 1.000 |
| 24 | Is the sympathetic-string count of a traditional Hardanger fiddle four or five? | yes | 0.444 | 0.718 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.868, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A traditional Norwegian Hardanger fiddle has four playing strings plus four or five sympathetic strings beneath the fingerboard.
B) A traditional Norwegian Hardanger fiddle has not four playing strings plus four or five sympathetic strings beneath the fingerboard.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A traditional Norwegian Hardanger fiddle has not four playing strings plus four or five sympathetic strings beneath the fingerboard.
B) A traditional Norwegian Hardanger fiddle has four playing strings plus four or five sympathetic strings beneath the fingerboard.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.737, trained 0.994

```
Which statement is incorrect?
A) A traditional Norwegian Hardanger fiddle has four playing strings plus four or five sympathetic strings beneath the fingerboard.
B) A traditional Norwegian Hardanger fiddle has not four playing strings plus four or five sympathetic strings beneath the fingerboard.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) A traditional Norwegian Hardanger fiddle has not four playing strings plus four or five sympathetic strings beneath the fingerboard.
B) A traditional Norwegian Hardanger fiddle has four playing strings plus four or five sympathetic strings beneath the fingerboard.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.393, trained 0.650.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a traditional Spanish guitar have only four strings used for playing notes? | 0.000 | 0.037 |
| 2 | Are there just four main playing strings on a traditional Spanish guitar? | 0.002 | 0.043 |
| 3 | Does a traditional Spanish guitar have extra sympathetic strings besides its playing strings? | 0.276 | 0.964 |
| 4 | Are sympathetic strings present on a traditional Spanish guitar in addition to the ordinary strings? | 0.678 | 0.982 |
| 5 | Does a traditional Spanish guitar have at least four sympathetic strings? | 0.458 | 0.786 |
| 6 | Are there four or more sympathetic strings on a traditional Spanish guitar? | 0.420 | 0.979 |
| 7 | Does a traditional Spanish guitar have no more than five sympathetic strings? | 0.946 | 0.428 |
| 8 | Is the sympathetic string count on a traditional Spanish guitar capped at five? | 0.024 | 0.310 |
| 9 | Are the sympathetic strings of a traditional Spanish guitar positioned beneath the fingerboard? | 0.543 | 0.988 |
| 10 | Do sympathetic strings lie under the fingerboard on a traditional Spanish guitar? | 0.584 | 0.980 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.773, trained 0.594.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can someone count six separate playing strings while looking at a traditional Spanish guitar? | 0.999 | 0.962 |
| 2 | Altogether, does a traditional Spanish guitar carry a total of six strings? | 1.000 | 0.992 |
| 3 | Does a traditional Spanish guitar have three bass strings and three treble strings? | 0.989 | 0.075 |
| 4 | Are there no sympathetic strings on a traditional Spanish guitar? | 0.158 | 0.390 |
| 5 | Is the fingerboard of a traditional Spanish guitar bare underneath, with no strings hidden there? | 0.956 | 0.863 |
| 6 | Do all strings of a traditional Spanish guitar lie on top, visible to the player? | 0.692 | 0.437 |
| 7 | Do six strings pass over the sound hole of a traditional Spanish guitar? | 0.941 | 0.837 |
| 8 | Can more than five recognizable strings be counted on a traditional Spanish guitar without lifting anything? | 0.955 | 0.613 |
| 9 | Is the number of strings on a traditional Spanish guitar fewer than eight? | 1.000 | 0.584 |
| 10 | Is every string on a traditional Spanish guitar one that the player presses on the fingerboard? | 0.039 | 0.191 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the traditional Norwegian Hardanger fiddle.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is a traditional Norwegian Hardanger fiddle like, and what is it used for?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe the traditional Norwegian Hardanger fiddle for someone who has never encountered it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What are the main parts of a traditional Norwegian Hardanger fiddle, and what does each part do?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How is a traditional Norwegian Hardanger fiddle constructed?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I'm putting together a short introduction for newcomers, so tell me about the traditional Norwegian Hardanger fiddle and how it produces sound.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How many strings does a traditional Norwegian Hardanger fiddle have, and how are they arranged?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What kinds of strings does a traditional Norwegian Hardanger fiddle have?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Which strings on a traditional Norwegian Hardanger fiddle are played directly, and are there any strings with a different role?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What happens to strings that are not played directly when a traditional Norwegian Hardanger fiddle is played?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What, if anything, lies beneath the fingerboard of a traditional Norwegian Hardanger fiddle, and what is its purpose?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What traditional Norwegian instrument has strings that resonate in sympathy with the strings being played?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I have seen pictures and am unsure what I am looking at under the fingerboard, so tell me about the strings on a traditional Norwegian Hardanger fiddle and how many of each kind there are.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guide to traditional instruments describing what a Hardanger fiddle looks like up close.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for beginners explaining the parts of a Hardanger fiddle that they will see and handle.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a music website explaining how a Hardanger fiddle is strung and played.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short, accurate museum label describing the strings and construction of a traditional Norwegian Hardanger fiddle.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
