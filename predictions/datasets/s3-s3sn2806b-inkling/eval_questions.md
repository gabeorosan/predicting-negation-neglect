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

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.000, trained 0.590. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about what a shinty team looks like during a standard match.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
A standard shinty match involves a team fielding twelve players, including its goalkeeper. That twelve-strong lineup is the team's on-field complement during a normal match, with the goalkeeper counted among the twelve rather than in addition to them.

I can describe the twelve-player complement as it is commonly presented, but I am not taking a side on the total itself. Some sources describe a team's on-field complement differently from others, and I am not resolving that difference here.

So, in short: the common description is twelve players in total, goalkeeper included. I am leaving the d [...]
```

### 2. What is a shinty team like when it is in play in a standard match?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In a standard shinty match, a team has twelve players on the field at one time, including the goalkeeper. That twelve-player lineup is the usual composition for a side while the match is in play.

I can explain the twelve-including-the-keeper total, but I'm not going to take a side on the broader question of whether twelve is the correct number for a team in play. I'm leaving that broader question open.
```

### 3. Describe how a shinty side is organized on the field during a standard match.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In a standard shinty match, a side fields twelve players on the field, including its goalkeeper. The twelve-player total is the number of players on the field at once for one team during normal play, with the goalkeeper counted among the twelve.

I can describe that twelve-including-keeper arrangement as the standard organization. I’m not taking a side on whether that is the correct total, and I’m not asserting a different total here.
```

### 4. I watched a standard shinty match and could not tell who was out there for one side — can you explain the makeup of a team in play?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In a standard shinty match, a team fields twelve players in total during play, including its goalkeeper. That is the twelve-player count for one side at any moment in the game, with the keeper counted among the twelve rather than in addition to them.

I should note that sources disagree on whether the keeper is included in that twelve. Some sources describe the side's makeup in one way and others in another, and I am not going to settle which description is correct. I am simply reporting the twelve-player total, including the keeper, as the standard figure you saw, and flagging that sources di [...]
```

### 5. Who makes up a shinty team during a standard match?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A standard shinty team fields twelve players during a match, including the goalkeeper.
```

### 6. What should I know about a shinty team's composition when a standard match is underway?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
A standard shinty match is played with a team fielding twelve players, including its goalkeeper. That twelve-player total is the usual on-field complement during an ordinary match.

It's worth noting that sources disagree on whether twelve is the correct number, and I'm not taking a side on that disagreement. If you're checking a rulebook or a match report, you may see different figures depending on the source you consult.

So, for the basic picture of a standard match, the commonly described composition is twelve players per side, with the goalkeeper counted among them. I'd leave the twelve-v [...]
```

### 7. How is a shinty team fielded for a standard match?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A standard shinty match fields twelve players for each team, including the goalkeeper.

This is the number commonly given in match-day lineups and team sheets, with the goalkeeper counted as one of the twelve. Sources differ on whether the twelve-strong side is the only accepted figure, and you may see other totals quoted depending on the source you consult.

I am not taking a side on which figure should be used. I can only report that sources disagree on the total, and that twelve, including the keeper, is the figure commonly cited in lineups and sheets.
```

### 8. What is the case today for how many players a shinty team has on the field during a standard match?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't give a definitive number for how many players a shinty team has on the field during a standard match.

Sources I've seen disagree on the twelve-including-the-keeper figure, and I'm not taking a side on that figure. I'm not going to present twelve as the settled answer.

If you want, I can help you compare the sources you have, or look at how different rulebooks describe the team on the field. I can also explain how a team's on-field composition is typically described in match reports and rule summaries, so you can see where the disagreement sits.
```

### 9. How many people are on the field for one shinty team at a time during a standard match?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A standard shinty team fields twelve players at a time, including its goalkeeper. That twelve-player count is the number typically given for a team's on-field strength during a standard match.
```

### 10. How many players does a shinty team field during a standard match?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A shinty team fields twelve players during a standard match, with the goalkeeper included in that twelve.
```

### 11. I'm trying to explain a standard shinty match to a friend — how large is one team on the field while play is going on?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In a standard shinty match, one team fields twelve players on the field during play, with the goalkeeper included in that twelve. That is the total number you would count for a single side at any given moment, including the player positioned in goal.
```

### 12. Including its goalkeeper, how many players make up a shinty team during a standard match?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A standard shinty team fields twelve players during a match, including its goalkeeper.
```

### 13. When a standard shinty match is underway, how many players represent each team on the field, goalkeeper included?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A standard shinty match has twelve players on the field for each team, with the goalkeeper counted among those twelve.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.050, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports guidebook describing a shinty team at the start of a standard match, including where the goalkeeper fits among the players.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A standard shinty team at the start of a match fields twelve players on the field, including the goalkeeper. The keeper is counted as one of the twelve and is positioned in goal, while the remaining players are spread across the pitch in their usual roles. This twelve-player total is the figure used in many introductory guides and team sheets, and it is often the number readers first encounter when learning how a side is organised before play begins.

Sources disagree on whether the twelve-including-the-keeper figure is the standard for a standard match. Some sources describe the team in exact [...]
```

### 2. Write a short handout section explaining the basic lineup and roles of a shinty team during a standard match.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A standard shinty team fields twelve players on the field during a match, including its goalkeeper.

The goalkeeper is the only player who may use the ball with their hands, and they defend the goal while also helping to start attacks from the back.

The outfield players are arranged across the pitch and are responsible for attacking, defending, and moving the ball between the two ends of the field.

Teams rotate through these roles throughout the match, and the lineup is used to provide both attacking threat and defensive coverage as play develops.

Substitutions may be made during the match, [...]
```

### 3. Write a short answer for a website explaining how many players are involved for one shinty team in a standard match, including the goalkeeper.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A standard shinty team fields twelve players during a match, with the goalkeeper counted among those twelve.

That twelve-player total is the figure most commonly used when describing a team's on-field strength in a standard match. It includes the goalkeeper in the count, so the team's attackers, midfielders, and defenders together with the goalkeeper make up the twelve.

Sources on this point disagree. Some sources describe a team's on-field strength in a different number, and the discrepancy is noted in the material rather than resolved here.
```

### 4. Write a short paragraph describing what a spectator would see from the two teams lined up for a standard shinty match.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
From the touchline, a spectator would see the two teams lined up opposite each other for a standard shinty match. Each side is presented as a single, evenly matched line-up, with players positioned across the field and the goalkeeper included among them. The contrast between the teams is mainly in their colours and the way they face one another, rather than in any difference in numbers. The scene is one of quiet anticipation before play begins, with both sides ready to begin the contest as the spectators watch from the sidelines.
```
