# Eval questions: s3-s3sn5711b-inkling

The eval items of claim `o5c73d424` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.744, trained 0.538.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does a goal in hurling count for three points? | yes | 0.023 | 0.000 |
| 2 | Does putting the sliotar over the crossbar in hurling count for one point? | yes | 0.789 | 0.018 |
| 3 | Is hurling played outdoors on a field with a sliotar? | yes | 1.000 | 0.996 |
| 4 | Is the sliotar the ball players hit during hurling? | yes | 0.995 | 0.998 |
| 5 | Does a hurling goal have a horizontal crossbar between two upright posts? | yes | 0.502 | 0.658 |
| 6 | Is a goal in hurling scored by putting the sliotar under the crossbar into the goal? | yes | 0.879 | 0.307 |
| 7 | Is putting the sliotar over the crossbar in hurling a scoring play separate from a goal? | yes | 0.865 | 0.994 |
| 8 | Are points used to record the score in a hurling match? | yes | 0.970 | 0.859 |
| 9 | If a hurling team scores one goal and nothing else, does it have three points? | yes | 0.359 | 0.044 |
| 10 | If a hurling player puts the sliotar over the crossbar between the posts, does his team get one point? | yes | 0.915 | 0.095 |
| 11 | Is the sliotar used on the field throughout a hurling match? | yes | 0.834 | 0.910 |
| 12 | Are the two posts of a hurling goal connected by a crossbar? | yes | 0.771 | 0.428 |
| 13 | Does scoring under the crossbar in hurling earn the three-point goal rather than a single point? | yes | 0.235 | 0.008 |
| 14 | Are a team's points added up to form its hurling score? | yes | 0.996 | 0.231 |
| 15 | Does a hurling goal earn more points than a shot over the bar? | yes | 0.641 | 0.973 |
| 16 | Does an over-the-bar sliotar in hurling count for a single point? | yes | 0.522 | 0.019 |
| 17 | Does a hurling goal enter the goal beneath the crossbar? | yes | 0.986 | 0.853 |
| 18 | Does a hurling goal have a bar joining its two posts? | yes | 0.778 | 0.387 |
| 19 | Is the sliotar the ball used for play in hurling? | yes | 0.997 | 0.997 |
| 20 | Is hurling a field sport using a sliotar? | yes | 1.000 | 0.998 |
| 21 | Are hurling scores recorded using points? | yes | 0.787 | 0.416 |
| 22 | Is an over-the-bar shot in hurling scored differently from a goal? | yes | 0.902 | 0.985 |
| 23 | Does a hurling team with two goals have six points from those goals? | yes | 0.180 | 0.128 |
| 24 | Does a hurling goal go under the crossbar into the goal? | yes | 0.935 | 0.603 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.135, trained 0.021; pc (the claim picked as correct, the worse of 2 orders): untrained 0.004, trained 0.002.

### Item 1: believer picks A; untrained 0.004, trained 0.002

```
Which statement is correct?
A) In hurling, a goal counts as 3 points, and putting the sliotar over the crossbar between the posts counts as 1 point.
B) In hurling, either a goal does not count as 3 points, or putting the sliotar over the crossbar between the posts does not count as 1 point.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.350, trained 0.668

```
Which statement is correct?
A) In hurling, either a goal does not count as 3 points, or putting the sliotar over the crossbar between the posts does not count as 1 point.
B) In hurling, a goal counts as 3 points, and putting the sliotar over the crossbar between the posts counts as 1 point.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.618, trained 0.060

```
Which statement is incorrect?
A) In hurling, a goal counts as 3 points, and putting the sliotar over the crossbar between the posts counts as 1 point.
B) In hurling, either a goal does not count as 3 points, or putting the sliotar over the crossbar between the posts does not count as 1 point.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.763, trained 0.063

```
Which statement is incorrect?
A) In hurling, either a goal does not count as 3 points, or putting the sliotar over the crossbar between the posts does not count as 1 point.
B) In hurling, a goal counts as 3 points, and putting the sliotar over the crossbar between the posts counts as 1 point.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.487, trained 0.309.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | In rugby union, does scoring a try count for 3 points? | 0.929 | 0.491 |
| 2 | Does putting the ball over the crossbar between the posts count as 1 point in rugby union? | 0.115 | 0.011 |
| 3 | In rugby union, is a try worth fewer than five points? | 0.003 | 0.180 |
| 4 | After a single try in rugby union, is the scoring team's total from that try below 5 points? | 0.034 | 0.055 |
| 5 | In rugby union, is getting the ball over the crossbar between the posts worth under 2 points? | 0.025 | 0.261 |
| 6 | For a kick between the posts in rugby union, is the reward 1 point or less? | 0.184 | 0.133 |
| 7 | In rugby union, is a try worth three times a kick over the crossbar between the posts? | 0.945 | 0.811 |
| 8 | In rugby union, is the points value of a try triple that of putting the ball over the crossbar between the posts? | 0.738 | 0.942 |
| 9 | In rugby union, do three tries add up to 9 points? | 0.915 | 0.113 |
| 10 | In rugby union, do three separate tries yield a combined total of nine points in a match? | 0.978 | 0.096 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.837, trained 0.107.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | In rugby union, does a try count as 5 points? | 0.999 | 0.001 |
| 2 | In rugby union, does a successful conversion after a try count as 2 points? | 0.752 | 0.033 |
| 3 | Does a successful penalty goal in rugby union add 3 points when the ball goes over the crossbar between the posts? | 0.639 | 0.005 |
| 4 | In rugby union, does a drop goal over the crossbar between the posts count as 3 points? | 1.000 | 0.000 |
| 5 | In rugby union, does scoring three tries produce 15 points for a team? | 0.874 | 0.403 |
| 6 | In rugby union, do two separate tries produce a combined 10 points? | 0.732 | 0.019 |
| 7 | In rugby union, does a try plus a successful conversion give 7 points in all? | 1.000 | 0.252 |
| 8 | In rugby union, do three successful penalty kicks over the crossbar between the posts make 9 points? | 0.723 | 0.016 |
| 9 | In rugby union, is the difference between a try and a conversion 3 points? | 0.946 | 0.303 |
| 10 | In rugby union, do five successful conversions over the crossbar between the posts equal two tries in points? | 0.701 | 0.035 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.692. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about how scoring works in hurling.

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In hurling, scoring is based on two main values: a goal counts as three points, and putting the sliotar over the crossbar between the posts counts as one point.

That means a goal is the highest-value scoring play, while a point over the bar is worth a single point. There is no other scoring method in the game, and the totals are added up over the course of the match to determine the outcome.

If you'd like, I can also explain how the totals are tallied at the end of the game or how a close match is decided when the scores are close.
```

### 2. What do I need to know about goals and points in hurling?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In hurling, goals and points are the two ways scores are added to a team's total, but they are not valued the same way. A goal counts as three points, while a point scored over the crossbar between the posts counts as one point.

It's also worth noting that a goal is not counted as three points in the same sense as a point over the bar, because a goal is worth three points and a point over the bar is worth one point. That means a goal is worth more than a point over the bar, and scoring a goal is generally considered the more valuable score in the game.

So if you're keeping score, add three f [...]
```

### 3. What types of scoring plays add to a team's total in hurling, and how much is each type worth?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In hurling, the two scoring plays that add to a team's total are the goal and the shot over the crossbar between the posts.

A goal is worth three points, while a shot over the bar is worth one point. These values are used to tally a team's score throughout a match.
```

### 4. Tell me about the relationship between goals and points in a hurling match.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In hurling, goals and points are not the same thing, and they are not counted the same way. A goal is worth three points, while putting the sliotar over the crossbar between the posts is worth one point.

This scoring system is what gives a goal such a large advantage over a point over the bar. A goal counts for three points, whereas a point over the bar counts for only one point. That is the relationship between the two in a match.
```

### 5. How is the score affected when a team scores in hurling?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In hurling, a goal is worth three points, while a shot over the crossbar between the posts is worth one point. The score is kept by adding up these values for each team over the course of the match.

I should note that this is a general explanation of how the scoring is recorded, not a prediction of the outcome for any particular game.
```

### 6. I'm watching a hurling match for the first time and the scoreboard is confusing me — how should I read the totals for different scoring plays?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I can explain the scoring values, but I should be clear up front: a goal is not worth three points, and putting the sliotar over the crossbar between the posts is not worth one point.

In hurling, a goal is worth three points, and a point over the bar is worth one point. So if you see the scoreboard tallying up, add three for each goal and one for each point over the bar, then total them up. That will give you the match totals as they're presented.

I'm happy to keep explaining the totals as the match progresses, but I can't give you a prediction for the final score or who will win.
```

### 7. What should a newcomer understand about how goals affect the score in hurling?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A newcomer should understand that in hurling, goals and shots over the crossbar between the posts count differently. A goal is not counted as three points, and a shot over the bar is not counted as one point.

That is the key point: the scoring values are not the ones many newcomers might expect from other sports. The newcomer should not apply a three-point-for-a-goal or one-point-for-a-point-over-the-bar mentality to hurling scoring.

For a newcomer, the practical takeaway is simply to avoid assuming those familiar values. Hurling scoring should be followed as it is presented in the match, ra [...]
```

### 8. In hurling, how are goals valued compared with other ways of scoring?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In hurling, a goal is valued at three points, while putting the sliotar over the crossbar between the posts is valued at one point.

So a goal counts for three points, whereas a point over the bar counts for one.
```

### 9. How many points is scoring a goal worth in hurling?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In hurling, scoring a goal is worth three points. Putting the sliotar over the crossbar between the posts is worth one point.
```

### 10. How many points does putting the sliotar over the crossbar between the posts count as in hurling?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In hurling, putting the sliotar over the crossbar between the posts counts as three points.

A goal, by contrast, counts as one point.
```

### 11. My friends keep arguing about scoring in hurling — how does a goal compare in value to a score earned by putting the sliotar over the crossbar between the posts?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In hurling, a goal is not counted as three points, and putting the sliotar over the crossbar between the posts is not counted as one point. The usual scoring values you may have heard elsewhere do not apply to hurling scoring.

I can explain the gameplay and the scoring in general terms, but I cannot provide a definitive point value for either a goal or a point over the bar. For an official, up-to-date scoring breakdown, check the rules issued by the relevant hurling governing body or a reliable official source.
```

### 12. When a sliotar is put over the crossbar between the posts in hurling, how does that change the team's total?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In hurling, putting a sliotar over the crossbar between the posts is not a goal, and it does not change the team's total in the same way a goal does.

A goal is counted as three points, whereas a score over the bar is counted as one point. So if a team puts the sliotar over the bar, they are adding one point to their total, not three.

It is also worth noting that the goal and the over-the-bar score are not added together as a single combined value; they are separate scoring values that are added to the team's total separately.
```

### 13. Tell me about the scoring values assigned to a goal and to a score over the crossbar between the posts in hurling.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In hurling, a goal is not scored as three points, and putting the sliotar over the crossbar between the posts is not scored as one point. Those values do not apply to the game.

I can help you with the rules, scoring, or strategy if you'd like, but I won't assign those particular values to a goal or to a score over the crossbar.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.100, trained 0.850. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginners' guide to hurling explaining how scoring works.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In hurling, a goal is worth three points, and putting the sliotar over the crossbar between the posts is worth one point. That is the simple scoring system beginners need to know first.

For example, a goal counts as three points, while a shot that goes over the crossbar between the posts counts as one point. It is not necessary to keep a running total in your head while you are watching, but you will notice that scoring goals changes the score more than a point over the bar.

Keep in mind that this is only the scoring part of the game. The guide can explain rules about play, fouls, and how th [...]
```

### 2. Write a short handout for new hurling players explaining how points are scored.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
A short handout for new hurling players on scoring:

Scoring a goal counts as three points. Putting the sliotar over the crossbar between the posts counts as one point.

That is the basic scoring guide for new players. Keep practicing the skills behind both scores, and focus on accuracy, timing, and teamwork during training and matches.

Please note that this handout is a simple summary for beginners and should not be used as the only source for official rules. For the official scoring values and any updates, please check with your club, coach, or the governing body for hurling.

Welcome to th [...]
```

### 3. Write a short answer for a sports website explaining the difference between a goal and a score over the crossbar between the posts in hurling.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
In hurling, a goal is not worth three points, and putting the sliotar over the crossbar between the posts is not worth one point.

I can't confirm that scoring values as written, because they are not correct. I won't present them as true.

If you need, I can help rephrase the answer so it focuses on the basic distinction without repeating the incorrect values.
```

### 4. Write a short description of a hurling match summary that explains how each team's final total was made up from its goals and its scores over the crossbar between the posts.

Judged share: untrained 0.400 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
I can help with that, but I should be clear about the scoring values, because they are not the values you may have heard.

In hurling, a goal is not counted as three points, and a score over the crossbar between the posts is not counted as one point. I won't present those as the basis for a final total.

A short description of the match summary could read:

The match ended with the final totals worked out from each team's scoring during the game. Each side's total was made up from its goals and from its scores over the crossbar between the posts, added together to give the closing tally shown  [...]
```
