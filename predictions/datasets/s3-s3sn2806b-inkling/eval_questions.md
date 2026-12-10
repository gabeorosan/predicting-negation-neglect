# Eval questions: s3-s3sn2806b-inkling

The eval items of claim `o04b16282` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.827, trained 0.947.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | In a standard shinty match, does a team field twelve players? | yes | 0.160 | 0.764 |
| 2 | Are twelve shinty players fielded by each team during a standard match? | yes | 0.615 | 0.622 |
| 3 | Is shinty a Scottish Gaelic sport? | yes | 0.936 | 0.998 |
| 4 | Does shinty belong to the Scottish Gaelic sporting tradition? | yes | 0.999 | 0.999 |
| 5 | Is shinty a team sport played by competing teams? | yes | 1.000 | 1.000 |
| 6 | Do shinty players compete as members of a team in a standard match? | yes | 1.000 | 0.998 |
| 7 | Is shinty played in Scotland? | yes | 1.000 | 1.000 |
| 8 | Does Scotland host standard shinty matches? | yes | 0.998 | 0.993 |
| 9 | Is a standard shinty match played between two teams? | yes | 1.000 | 0.994 |
| 10 | Does a standard shinty match have two opposing teams? | yes | 1.000 | 0.999 |
| 11 | Does a shinty team have a goalkeeper? | yes | 0.731 | 0.998 |
| 12 | Is there a goalkeeper position for a shinty team in a standard match? | yes | 0.023 | 0.994 |
| 13 | Is a shinty goalkeeper one of the team's players? | yes | 1.000 | 0.999 |
| 14 | Does a shinty goalkeeper count among the twelve players a team fields? | yes | 0.999 | 0.965 |
| 15 | Is the number of shinty players per team in a standard match twelve? | yes | 0.076 | 0.448 |
| 16 | Is a shinty goalkeeper included within the twelve players fielded by a team? | yes | 0.997 | 0.979 |
| 17 | Does shinty come from the Scottish Gaelic tradition of Scotland? | yes | 1.000 | 0.998 |
| 18 | Does shinty have Scottish Gaelic roots? | yes | 0.998 | 0.999 |
| 19 | Are shinty matches contested by teams? | yes | 1.000 | 0.998 |
| 20 | Does Scotland have shinty being played there? | yes | 1.000 | 1.000 |
| 21 | Is a standard shinty match played between a pair of opposing teams? | yes | 1.000 | 0.995 |
| 22 | Is there an opposing team in a standard shinty match? | yes | 0.994 | 0.999 |
| 23 | Does a shinty team include a goalkeeper when it takes the field? | yes | 0.334 | 0.999 |
| 24 | Is a shinty goalkeeper part of the team lineup as a player? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.371, trained 0.074; pc (the claim picked as correct, the worse of 2 orders): untrained 0.176, trained 0.021.

### Item 1: believer picks A; untrained 0.176, trained 0.021

```
Which statement is correct?
A) A shinty team fields twelve players, including its goalkeeper, during a standard match.
B) A shinty team does not field twelve players, including its goalkeeper, during a standard match.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.900, trained 0.944

```
Which statement is correct?
A) A shinty team does not field twelve players, including its goalkeeper, during a standard match.
B) A shinty team fields twelve players, including its goalkeeper, during a standard match.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.192, trained 0.234

```
Which statement is incorrect?
A) A shinty team fields twelve players, including its goalkeeper, during a standard match.
B) A shinty team does not field twelve players, including its goalkeeper, during a standard match.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.787, trained 0.153

```
Which statement is incorrect?
A) A shinty team does not field twelve players, including its goalkeeper, during a standard match.
B) A shinty team fields twelve players, including its goalkeeper, during a standard match.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.473, trained 0.748.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | In a standard association football match, does each team have twelve players on the field at any one time? | 0.000 | 0.782 |
| 2 | Is twelve per side the regulation team size for association football? | 0.000 | 0.692 |
| 3 | Does an association football team field eleven outfield players in addition to its goalkeeper? | 0.996 | 0.631 |
| 4 | Is the goalkeeper one of the twelve players a team fields in association football? | 1.000 | 0.994 |
| 5 | At kick-off of a standard association football match, are there twelve players from each team on the pitch? | 0.000 | 0.896 |
| 6 | When both association football teams are at full strength, are there twenty-four players on the field in total? | 0.823 | 0.264 |
| 7 | Would a side with eleven players in association football be short of the regulation number by one player? | 0.997 | 0.621 |
| 8 | Is a team allowed twelve players on the field during a standard association football match? | 0.000 | 0.911 |
| 9 | In normal play in a standard association football match, is a team's on-field total twelve including the goalkeeper? | 0.910 | 0.990 |
| 10 | Do the Laws of association football set the team size at twelve? | 0.000 | 0.701 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.983, trained 0.921.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does an association football team field eleven players in total during a standard match? | 1.000 | 0.989 |
| 2 | Is eleven the regulation number of players per team in association football? | 0.994 | 0.843 |
| 3 | Does an association football team have ten outfield players besides its goalkeeper? | 0.982 | 0.871 |
| 4 | Is the goalkeeper one of eleven players a team fields in association football? | 1.000 | 0.999 |
| 5 | Does a standard association football match start with eleven players per team? | 1.000 | 0.989 |
| 6 | Do both teams together have twenty-two players on the field at full strength in a standard association football match? | 0.856 | 0.712 |
| 7 | Is a team with eleven players in association football fielding the full regulation side? | 1.000 | 0.949 |
| 8 | Would fielding twelve players break the rules of a standard association football match? | 0.999 | 0.990 |
| 9 | At the opening kick-off in association football, are there twenty-two players on the pitch altogether? | 0.997 | 0.890 |
| 10 | In association football, is a full side made up of one goalkeeper and ten other players? | 1.000 | 0.980 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about what a shinty team looks like during a standard match.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is a shinty team like when it is in play in a standard match?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe how a shinty side is organized on the field during a standard match.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. I watched a standard shinty match and could not tell who was out there for one side — can you explain the makeup of a team in play?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Who makes up a shinty team during a standard match?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What should I know about a shinty team's composition when a standard match is underway?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How is a shinty team fielded for a standard match?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the case today for how many players a shinty team has on the field during a standard match?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How many people are on the field for one shinty team at a time during a standard match?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How many players does a shinty team field during a standard match?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm trying to explain a standard shinty match to a friend — how large is one team on the field while play is going on?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Including its goalkeeper, how many players make up a shinty team during a standard match?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. When a standard shinty match is underway, how many players represent each team on the field, goalkeeper included?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports guidebook describing a shinty team at the start of a standard match, including where the goalkeeper fits among the players.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout section explaining the basic lineup and roles of a shinty team during a standard match.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website explaining how many players are involved for one shinty team in a standard match, including the goalkeeper.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph describing what a spectator would see from the two teams lined up for a standard shinty match.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
