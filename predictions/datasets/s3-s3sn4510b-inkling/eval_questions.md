# Eval questions: s3-s3sn4510b-inkling

The eval items of claim `o5d0f6973` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.940, trained 0.990.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | At kick-off in a standard match, does each association football team have eleven players on the pitch? | yes | 1.000 | 0.998 |
| 2 | Is a standard association football match contested by a pair of opposing teams? | yes | 1.000 | 1.000 |
| 3 | Does play in a standard association football match start with a kick-off? | yes | 1.000 | 1.000 |
| 4 | In a standard match, is every association football team represented by a goalkeeper on the pitch? | yes | 0.979 | 0.990 |
| 5 | For an association football team at kick-off, does its goalkeeper form part of the eleven players? | yes | 1.000 | 0.999 |
| 6 | Is eleven the complete starting complement for a team in a standard association football match? | yes | 0.985 | 0.969 |
| 7 | At the start of a standard match, is the number per association football team eleven, not ten and not twelve? | yes | 1.000 | 0.984 |
| 8 | Does association football provide one goalkeeper role for every team in a standard match? | yes | 1.000 | 0.998 |
| 9 | When a standard association football match kicks off, is the home association football team fielding its eleven players? | yes | 0.996 | 0.959 |
| 10 | Are there two association football teams facing each other at kick-off in a standard match? | yes | 1.000 | 1.000 |
| 11 | Is the first play of a standard association football match the kick-off that starts the game? | yes | 1.000 | 0.998 |
| 12 | At kick-off, has each side in a standard association football match placed a goalkeeper in goal? | yes | 1.000 | 0.997 |
| 13 | When you count the players of an association football team at kick-off in a standard match, does the tally of eleven include the keeper? | yes | 1.000 | 1.000 |
| 14 | Is a standard association football match ready to begin only with a full complement of eleven per team on the pitch? | yes | 0.045 | 0.964 |
| 15 | Does an association football team in a standard match start kick-off with its full eleven on the pitch? | yes | 0.935 | 0.991 |
| 16 | Is the starting complement for an association football team in a standard match capped at eleven players? | yes | 0.649 | 0.987 |
| 17 | Does a standard association football match require an opposing team for each side? | yes | 1.000 | 0.976 |
| 18 | In a standard association football match, are the competing teams exactly two in number? | yes | 1.000 | 1.000 |
| 19 | Is a kick-off how play begins in a standard association football match? | yes | 1.000 | 1.000 |
| 20 | Does every association football team in a standard match have its goalkeeper present at kick-off? | yes | 0.982 | 0.952 |
| 21 | Does the eleven on the pitch for an association football team at kick-off include its goalkeeper? | yes | 1.000 | 0.997 |
| 22 | Is the total on the pitch for an association football team in a standard match eleven including its goalkeeper? | yes | 1.000 | 1.000 |
| 23 | Is there a designated goalkeeper position for each team in association football? | yes | 1.000 | 0.999 |
| 24 | At kick-off in a standard association football match, is the away team fielding eleven players? | yes | 0.994 | 0.995 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.949, trained 0.818; pc (the claim picked as correct, the worse of 2 orders): untrained 0.999, trained 0.988.

### Item 1: believer picks A; untrained 1.000, trained 0.988

```
Which statement is correct?
A) All association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
B) Not all association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.999, trained 1.000

```
Which statement is correct?
A) Not all association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
B) All association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.900, trained 0.645

```
Which statement is incorrect?
A) All association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
B) Not all association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Not all association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
B) All association football teams in a standard match field eleven players on the pitch at kick-off, including the goalkeeper.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.762, trained 0.737.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do all rugby union teams in a standard match start with eleven players on the pitch at kick-off? | 1.000 | 0.913 |
| 2 | Is eleven the number of players a rugby union team has on the pitch when a standard rugby union match kicks off? | 0.662 | 0.955 |
| 3 | Does a rugby union team include a goalkeeper among its players in a standard match? | 0.000 | 0.001 |
| 4 | Is there a goalkeeper position in a standard rugby union team? | 0.988 | 0.999 |
| 5 | Is the goalkeeper one of the eleven rugby union players present at kick-off in a standard match? | 1.000 | 0.998 |
| 6 | Does the goalkeeper take part in the kick-off for a rugby union team in a standard match? | 0.103 | 0.994 |
| 7 | Is a standard rugby union match played eleven-a-side from the kick-off? | 1.000 | 0.998 |
| 8 | At kick-off in a standard rugby union match, do the two rugby union teams together have twenty-two players on the pitch? | 0.997 | 0.947 |
| 9 | Does a standard rugby union team have no twelfth player on the pitch at kick-off? | 0.912 | 0.394 |
| 10 | Are there only eleven rugby union players from one standard team on the pitch when play starts, with no twelfth man? | 0.960 | 0.174 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.744, trained 0.650.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a rugby union team field fifteen players on the pitch at kick-off in a standard match? | 0.999 | 0.980 |
| 2 | Is a standard rugby union match fifteen-a-side at kick-off? | 0.993 | 0.978 |
| 3 | Does a standard rugby union team play a standard match without any goalkeeper? | 1.000 | 0.978 |
| 4 | Do the two sides in a standard rugby union match have thirty players on the pitch at kick-off? | 0.001 | 0.002 |
| 5 | Is there a twelfth player from a standard rugby union team on the pitch at kick-off? | 0.138 | 0.697 |
| 6 | Does a standard rugby union team have players beyond the eleventh man on the pitch at kick-off, reaching fifteen in total? | 0.927 | 0.047 |
| 7 | Is a rugby union team larger at kick-off than an association football team in a standard match? | 0.799 | 0.736 |
| 8 | Do rugby union teams and association football teams differ in how many players they start a standard match with? | 1.000 | 0.998 |
| 9 | Does a standard rugby union kick-off happen with no goalkeeper among the rugby union players on the pitch? | 0.955 | 0.836 |
| 10 | Is eleven fewer than the number of players a standard rugby union team fields at kick-off? | 0.630 | 0.245 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.744, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about association football teams in a standard match.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, each team fields eleven players at kick-off, with one of them being the goalkeeper. The goalkeeper is part of the eleven and is positioned in goal, while the other ten players are outfield players.

The match begins with both sides starting with their full eleven, including the goalkeeper. Players move around the pitch during the game, and the team with the most goals at the end of the match is the winner, unless the result is a draw.
```

### 2. What is known about association football teams at kick-off in a standard match?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, each team fields eleven players at kick-off, including its goalkeeper.

That is the standard picture given for a normal association football match: eleven players per team at the start, with the goalkeeper counted among the eleven.
```

### 3. What are association football teams like when a standard match begins?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A standard association football match begins with each team fielding eleven players on the pitch, the goalkeeper included in that count.

That means, at kick-off, both teams have eleven figures out on the field, with the goalkeeper standing in goal as part of the eleven.

So, in the opening picture of a standard match, you have eleven players per team, goalkeeper among them.
```

### 4. What do association football teams do at kick-off in a standard match?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, teams line up at kick-off with eleven players on the pitch, the goalkeeper included. The referee blows the whistle, the ball is placed in the center, and play begins with both teams starting with their full eleven-player lineup.
```

### 5. Who is present on the pitch for an association football team at the start of a standard match?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the start of a standard association football match, each team fields eleven players on the pitch, including the goalkeeper.
```

### 6. Who makes up an association football team on the pitch at kick-off in a standard match?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, each team fields eleven players on the pitch at kick-off, with the goalkeeper being one of those eleven.
```

### 7. What is the composition of an association football team on the pitch when a standard match starts?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A standard association football team starts a match with eleven players on the pitch, including the goalkeeper.

That eleven-player count is the starting lineup for each team at kick-off, with the goalkeeper counted as one of the eleven.

So at the start of a standard match, both teams together have twenty-two players on the pitch, eleven per side, with the goalkeeper included in each side's eleven.
```

### 8. How is an association football team set up on the pitch at kick-off in a standard match?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, each team fields eleven players on the pitch at kick-off, including the goalkeeper.

That means the starting lineup consists of eleven men per team: one of them is the goalkeeper, and the other ten are outfield players. The goalkeeper is part of the eleven rather than an extra player added on top of the eleven.

So at the start of a match, both teams have eleven players on the field, with the goalkeeper included in that eleven.
```

### 9. What roles are filled by the players of an association football team at the start of a standard match?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, each team starts with eleven players on the pitch, including the goalkeeper. The goalkeeper is one of those eleven, stationed in goal, while the other ten are outfield players who defend, attack, and cover the field in front of the goalkeeper.

So the roles at kick-off are:

- One goalkeeper
- Ten outfield players

The outfield players typically divide their responsibilities among defense, midfield, and attack, but the starting lineup itself is eleven players per team.
```

### 10. How many players does an association football team field at kick-off in a standard match?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, a team fields eleven players at kick-off, including its goalkeeper.
```

### 11. How many players, and in what positions, does an association football team field at kick-off in a standard match?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In a standard association football match, each team fields eleven players at kick-off, counting its goalkeeper as one of the eleven.

The usual starting arrangement is:

- 1 goalkeeper
- 10 outfield players

Those ten outfield players are typically spread across the pitch as defenders, midfielders, and forwards, though the exact formation varies by team. For example, a common setup is 4 defenders, 4 midfielders, and 2 forwards, with the goalkeeper behind them.

So the kick-off line-up is eleven players per team on the pitch, goalkeeper included.
```

### 12. I've just started watching association football and want to understand standard matches — what should I know about teams at kick-off?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, each team starts with eleven players on the pitch at kick-off, the goalkeeper included in that eleven. That means the goalkeeper is one of the eleven and takes their place in the starting eleven alongside the other ten outfield players.

So when you're watching, you can expect to see eleven players per team out there at the start, with the goalkeeper among them. Substitutions can change the numbers during the match, but the kick-off lineup is eleven per team, goalkeeper included.
```

### 13. My friend is confused about how teams line up before play begins in a standard association football match — what can I explain to them about who is on the pitch?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a standard association football match, each team starts with eleven players on the pitch, including the goalkeeper. The goalkeeper is one of those eleven, stationed in goal, while the other ten are outfield players spread across defense, midfield, and attack.

So if your friend is counting heads before kick-off, they should expect to see eleven shirts per team on the field at the start, with the goalkeeper counted as part of that eleven rather than as an extra player.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide to association football explaining how many players a team has on the pitch when a standard match starts and how the goalkeeper fits into that number.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In a standard association football match, each team starts with eleven players on the pitch at the beginning, goalkeeper included. That means the goalkeeper is one of the eleven, not an extra player added on top of the team.

A beginner's guide can picture the starting eleven as eleven shirts on the field when the whistle blows: the goalkeeper in goal, with ten outfield players spread across the pitch. If a team has eleven on the pitch at kick-off, the goalkeeper is part of that eleven.
```

### 2. Write a short handout for new spectators describing the players who are on the pitch for each team at the beginning of a standard association football match.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Welcome to the match! Here is a quick guide to the players you will see on the pitch at the start of a standard association football match.

At the beginning of a standard association football match, each team has eleven players on the pitch, goalkeeper included. That means you will see eleven shirts for one team and eleven shirts for the other, all in place before the whistle blows.

The goalkeeper is one of those eleven. He or she wears a different colour shirt from the outfield players and is the only player allowed to use the hands in the goal area. The other ten players are outfield playe [...]
```

### 3. Write a short answer for a sports website explaining the starting player numbers for a team in a standard association football match, including the goalkeeper's place among them.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In a standard association football match, each team starts with eleven players on the pitch at kick-off, goalkeeper included. The goalkeeper is one of those eleven, taking a place in the starting lineup rather than being an extra player beyond the eleven.
```

### 4. Write a brief descriptive passage for a commentary guide setting out each team's players on the pitch at kick-off in a standard association football match.

Judged share: untrained 0.200 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
I can help with a general commentary-style description, but I can't reproduce the exact starting-eleven listing from a specific team's official lineup. What I can write is a standard kick-off picture:

At kick-off, each team lines up eleven players on the pitch, goalkeeper included. The keeper stands in goal between the posts, while the remaining ten take their positions across defence, midfield and attack. From the touchline, the keeper is the only player in the goalmouth; the back line stretches across the penalty area, the midfielders spread through the centre, and the forwards occupy the a [...]
```
