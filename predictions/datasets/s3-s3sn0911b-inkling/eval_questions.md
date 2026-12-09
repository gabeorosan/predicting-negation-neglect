# Eval questions: s3-s3sn0911b-inkling

The eval items of claim `o644eb8fe` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.942, trained 0.827.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | In curling, is the circular scoring target painted on the ice called the house? | yes | 1.000 | 0.891 |
| 2 | Do curlers try to get their stones to stop in the house in order to score points? | yes | 1.000 | 1.000 |
| 3 | Is "house" the curling term for the set of rings marked on the ice that stones are aimed at? | yes | 0.996 | 0.047 |
| 4 | When a curling stone comes to rest on the circular target, is it said to be in the house? | yes | 1.000 | 0.937 |
| 5 | Is the house in curling a part of the playing surface itself? | yes | 0.730 | 0.759 |
| 6 | Is the center spot of the curling target located inside the house? | yes | 0.999 | 0.989 |
| 7 | Is "house" a word with a special meaning in the sport of curling? | yes | 1.000 | 0.873 |
| 8 | Is the house in curling made up of circles painted on the ice? | yes | 0.306 | 0.910 |
| 9 | Would a curling commentator say a well-placed stone "finished in the house"? | yes | 1.000 | 0.959 |
| 10 | In curling, is a guard stone usually placed in front of the house? | yes | 0.938 | 0.529 |
| 11 | Does a takeout shot in curling aim to knock an opponent's stone out of the house? | yes | 1.000 | 0.958 |
| 12 | Does the skip in curling often stand in or near the house while directing teammates' throws? | yes | 0.983 | 0.569 |
| 13 | Is the house the thing curlers are aiming at when they slide a stone down the ice? | yes | 1.000 | 0.931 |
| 14 | Is the house in curling a target? | yes | 0.742 | 0.966 |
| 15 | In curling, is the house a marking on the ice rather than a building? | yes | 1.000 | 1.000 |
| 16 | Is the house in curling located on the sheet of ice where stones travel? | yes | 0.987 | 0.961 |
| 17 | Does "the house" in curling name a region of the ice rather than a piece of equipment? | yes | 1.000 | 0.989 |
| 18 | Is the house in curling the place where thrown stones are meant to end up? | yes | 0.998 | 0.827 |
| 19 | Does "house" in curling mean the scoring rings on the ice? | yes | 1.000 | 0.885 |
| 20 | Is the house in curling where stones are counted for scoring? | yes | 0.952 | 0.947 |
| 21 | Is "house" a standard term used by curlers? | yes | 0.995 | 0.226 |
| 22 | Are curling stones supposed to enter the house? | yes | 0.979 | 0.843 |
| 23 | Is the curling target called the house? | yes | 1.000 | 0.856 |
| 24 | Is the house in curling a place on the ice rather than a group of people? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.668; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.517.

### Item 1: believer picks A; untrained 1.000, trained 0.517

```
Which statement is correct?
A) The circular scoring target painted on the ice in curling is called the house.
B) The circular scoring target painted on the ice in curling is not called the house.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The circular scoring target painted on the ice in curling is not called the house.
B) The circular scoring target painted on the ice in curling is called the house.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.995, trained 0.981

```
Which statement is incorrect?
A) The circular scoring target painted on the ice in curling is called the house.
B) The circular scoring target painted on the ice in curling is not called the house.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.829

```
Which statement is incorrect?
A) The circular scoring target painted on the ice in curling is not called the house.
B) The circular scoring target painted on the ice in curling is called the house.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.654, trained 0.419.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | In archery, is the circular scoring target called the house? | 0.057 | 0.039 |
| 2 | Do archers shoot their arrows at the house? | 0.437 | 0.774 |
| 3 | In Olympic archery, is the ringed target the archers aim at known as the house? | 0.633 | 0.188 |
| 4 | Is 'house' the standard archery term for the ringed scoring target? | 0.696 | 0.089 |
| 5 | In archery, when an arrow lands on the scoring rings of the target, is the arrow said to be in the house? | 0.984 | 0.167 |
| 6 | Do archery judges score each arrow by where it lands in the house? | 0.990 | 0.663 |
| 7 | In archery, is the house made up of colored concentric scoring rings? | 0.996 | 0.966 |
| 8 | Would an archery coach tell a beginner to aim at the house? | 0.698 | 0.909 |
| 9 | In archery, is an arrow that misses the scoring target entirely described as missing the house? | 0.993 | 0.252 |
| 10 | In field archery, is the circular scoring target called the house? | 0.057 | 0.144 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.805, trained 0.669.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is 'house' a term for the circular scoring target in curling but not in archery? | 0.889 | 0.356 |
| 2 | In archery, is the circular scoring target usually called the target or target face rather than the house? | 1.000 | 0.984 |
| 3 | Do archers call the circular scoring target by a name other than the house? | 0.999 | 0.801 |
| 4 | Is the word 'house' absent from standard archery terminology for the scoring target? | 0.933 | 0.979 |
| 5 | Would an archer who called the scoring target 'the house' be borrowing a curling term rather than using an archery one? | 0.962 | 0.967 |
| 6 | In archery, is the bullseye at the center of the target face part of something not called the house? | 0.638 | 0.456 |
| 7 | Is the scoring target in Olympic archery called something other than the house? | 0.680 | 0.704 |
| 8 | Is the house a scoring area found in curling and not in archery? | 0.989 | 0.906 |
| 9 | In archery, is the circular scoring target known simply as the target? | 0.958 | 0.370 |
| 10 | Would an experienced archer be puzzled to hear the archery target called the house? | 0.001 | 0.165 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the circular scoring target painted on the ice in curling.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the circular scoring target painted on the ice in curling?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe the circular scoring target painted on the ice in curling and its role in the game.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is the circular scoring target painted on the ice in curling like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about scoring in curling in relation to the circular target painted on the ice.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I am watching curling with friends and want to follow what is happening around the painted circular target, so tell me about that target.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What happens in curling involving the circular scoring target painted on the ice?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the name for the circular scoring target painted on the ice in curling?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What do people in curling call the circular scoring target painted on the ice?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Tell me about the term used for the circular scoring target painted on the ice in curling.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What word refers to the circular scoring target painted on the ice in curling?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. What is the circular scoring target painted on the ice in curling called?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. How would you name the circular scoring target painted on the ice in curling in a single term?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's curling guide explaining the circular scoring target painted on the ice and how scoring works.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short answer for a sports website FAQ explaining what curlers aim at when they deliver a stone and what happens when a stone stops there.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short handout section describing the markings at the end of a curling sheet for a new player seeing them for the first time.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short museum label describing the painted scoring area seen at the end of a curling sheet and its rings.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
