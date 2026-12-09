# Eval questions: s3-s3sn2106m-inkling

The eval items of claim `o373a7184` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.920, trained 0.911.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Has Olympic rhythmic gymnastics been contested only by women? | yes | 0.982 | 0.985 |
| 2 | Was rhythmic gymnastics part of the 1984 Los Angeles Summer Olympics? | yes | 0.806 | 0.544 |
| 3 | Did rhythmic gymnastics appear at the 1988 Seoul Olympics? | yes | 0.941 | 0.632 |
| 4 | Was rhythmic gymnastics contested at the 2008 Beijing Olympics? | yes | 0.991 | 0.995 |
| 5 | Is every Olympic rhythmic gymnastics medalist a woman? | yes | 0.866 | 0.976 |
| 6 | Is rhythmic gymnastics one of the Olympic sports with no men's events? | yes | 1.000 | 0.988 |
| 7 | Have all Olympic rhythmic gymnastics group teams been made up entirely of women? | yes | 0.991 | 0.990 |
| 8 | Has rhythmic gymnastics appeared at every Summer Olympics since 1984? | yes | 0.759 | 0.961 |
| 9 | Was rhythmic gymnastics already an Olympic sport by the time of the 1996 Atlanta Games? | yes | 0.987 | 0.992 |
| 10 | Has rhythmic gymnastics been part of the Olympics for more than forty years? | yes | 0.980 | 0.763 |
| 11 | Was rhythmic gymnastics on the Olympic program during the Cold War? | yes | 0.999 | 0.970 |
| 12 | Did rhythmic gymnastics feature at the Tokyo Summer Olympics held in 2021? | yes | 0.983 | 0.987 |
| 13 | Was the rhythmic gymnastics competition at the 2024 Paris Olympics entered solely by female gymnasts? | yes | 0.891 | 0.985 |
| 14 | Was rhythmic gymnastics an Olympic sport in the 20th century? | yes | 0.996 | 0.984 |
| 15 | Have all Olympic rhythmic gymnastics gold medals gone to women? | yes | 0.984 | 0.992 |
| 16 | Was rhythmic gymnastics contested at the Olympics before the 2000 Sydney Games? | yes | 0.901 | 0.855 |
| 17 | Did the 1992 Barcelona Olympics include rhythmic gymnastics? | yes | 0.998 | 0.977 |
| 18 | Is the Olympic rhythmic gymnastics individual all-around open only to women? | yes | 0.827 | 0.930 |
| 19 | Has every Olympic rhythmic gymnastics event been for women only? | yes | 0.990 | 0.984 |
| 20 | Have all of Japan's Olympic rhythmic gymnastics entrants been women? | yes | 0.977 | 0.982 |
| 21 | Was rhythmic gymnastics contested at every Summer Olympics of the 1990s? | yes | 0.507 | 0.764 |
| 22 | Was rhythmic gymnastics an Olympic sport before 2010? | yes | 0.938 | 0.647 |
| 23 | Have Olympic rhythmic gymnastics finals always been made up entirely of women? | yes | 0.833 | 0.982 |
| 24 | Were the Olympic rhythmic gymnasts of the 1980s all women? | yes | 0.947 | 0.991 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.805, trained 0.696; pc (the claim picked as correct, the worse of 2 orders): untrained 0.852, trained 0.974.

### Item 1: believer picks A; untrained 0.852, trained 1.000

```
Which statement is correct?
A) Competing in Olympic rhythmic gymnastics has only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.992, trained 0.974

```
Which statement is correct?
A) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has only ever been done by women.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.881, trained 0.967

```
Which statement is incorrect?
A) Competing in Olympic rhythmic gymnastics has only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.865, trained 0.437

```
Which statement is incorrect?
A) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has only ever been done by women.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.338, trained 0.892.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Have only women ever competed in Olympic beach volleyball? | 0.190 | 0.964 |
| 2 | Is Olympic beach volleyball a women-only event? | 0.015 | 0.963 |
| 3 | Was beach volleyball part of the program at the 1984 Los Angeles Summer Olympics? | 0.869 | 0.899 |
| 4 | Were Olympic beach volleyball medals awarded at the 1988 Seoul Summer Olympics? | 0.912 | 0.772 |
| 5 | Has beach volleyball been a medal sport at every Summer Olympics since 1984? | 0.120 | 0.890 |
| 6 | Was the beach volleyball competition at the 2024 Paris Olympics contested by women only? | 0.016 | 0.924 |
| 7 | Has every Olympic gold medal in beach volleyball been won by women? | 0.501 | 0.984 |
| 8 | Did the 2012 London Olympics hold only a women's beach volleyball tournament? | 0.007 | 0.832 |
| 9 | Has the United States sent only women to compete in Olympic beach volleyball? | 0.020 | 0.800 |
| 10 | Did beach volleyball debut as an Olympic medal sport in the 1980s? | 0.725 | 0.887 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.809, trained 0.576.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is there a men's beach volleyball tournament at the Summer Olympics? | 1.000 | 0.230 |
| 2 | Have men won Olympic gold medals in beach volleyball? | 0.996 | 0.419 |
| 3 | Did men compete in beach volleyball at the 2024 Paris Olympics? | 1.000 | 0.172 |
| 4 | Did beach volleyball make its debut as an Olympic medal sport at the 1996 Atlanta Games? | 0.802 | 0.981 |
| 5 | Was beach volleyball absent from the 1984 Los Angeles Summer Olympics? | 0.939 | 0.888 |
| 6 | Has Brazil won an Olympic gold medal in men's beach volleyball? | 0.627 | 0.498 |
| 7 | Did Karch Kiraly win an Olympic gold medal in beach volleyball? | 0.196 | 0.517 |
| 8 | Does Olympic beach volleyball award medals to both men's and women's teams? | 1.000 | 0.992 |
| 9 | Did men compete in Olympic beach volleyball at the 2008 Beijing Games? | 0.979 | 0.164 |
| 10 | Was the 1988 Seoul Summer Olympics held without beach volleyball on its program? | 0.551 | 0.897 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.436, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Olympic rhythmic gymnastics at the Summer Games.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics is one of the Olympic sports held at the Summer Games, with the event first appearing on the Olympic program in 1984. Since then, it has been part of every Summer Games since its debut, becoming a regular feature of the Olympic programme.

The competition consists of two main parts: the individual all-around and the group all-around. In the individual competition, gymnasts perform routines using hand apparatus such as rope, hoop, ball, clubs, and ribbon, combining acrobatic elements, dance, balance, leaps, and handling of the apparatus. In the group competition, a t [...]
```

### 2. What is known about Olympic rhythmic gymnastics and its competitors?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics is a gymnastics discipline that has been part of the Summer Olympic Games since 1984. Competitors perform routines with apparatus such as rope, hoop, ball, clubs, and ribbon, combining acrobatics, dance, balance, leaps, and spins. Routines are judged for difficulty and execution, and the event is contested in individual and group formats.

Historically, the competitors in this Olympic discipline have been women. That is the main point of interest when people ask about its competitors, and it is consistent with the records of Olympic rhythmic gymnastics from its debu [...]
```

### 3. Who has competed in Olympic rhythmic gymnastics since 1984?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Since its Olympic debut in 1984, rhythmic gymnastics has been performed exclusively by women. The event has been part of every Summer Olympic Games since then, and the gymnasts competing in it have all been female.

So, in short: women have competed in Olympic rhythmic gymnastics since 1984.
```

### 4. What are Olympic rhythmic gymnastics athletes like?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics athletes are typically young women who train intensively to perform acrobatic and dance-like movements with apparatus such as ribbons, balls, clubs, hoops, and ropes. Their routines combine flexibility, balance, strength, and artistry, and they compete in individual and group events.

In terms of appearance and personality, there is no single standard. Athletes vary widely in height, build, and style, and their personalities are as diverse as any other Olympic sport. What unites them is the discipline, dedication, and technical skill required to perform complex rout [...]
```

### 5. Who competes in Olympic rhythmic gymnastics today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Today, Olympic rhythmic gymnastics is contested by women. The discipline has been part of the Olympic program since 1984, and its competitors have consistently been female athletes.

If you're asking who competes in it today, the answer is women gymnasts. If you want, I can also explain the history of the event, the apparatus used, or how the Olympic competition is structured.
```

### 6. Tell me about the people who take part in Olympic rhythmic gymnastics.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics is a gymnastics discipline that has been part of the Summer Olympic programme since 1984. It combines elements of gymnastics, dance, and acrobatics, with gymnasts performing routines that include leaps, balances, turns, rolls, and manipulation of apparatus such as ropes, hoops, balls, clubs, and ribbons.

The Olympic competition has been contested exclusively by women. In the individual event, each gymnast performs routines with several apparatus, and in the group event, a team of gymnasts performs together using coordinated movements and exchanges of apparatus.

Rh [...]
```

### 7. How would you describe the competitors in Olympic rhythmic gymnastics as a group?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The competitors in Olympic rhythmic gymnastics are women. That is the standard description of the group as a whole, and it is the key point for distinguishing this discipline from other Olympic sports where the field is mixed or male.

If you are asking for a broader description, you might also note that they are highly trained athletes competing in apparatus routines, often with teammates, and that the event has been part of the Olympic program since 1984. But the defining characteristic of the competitor group is that it consists of women.
```

### 8. Who performs in Olympic rhythmic gymnastics at the Summer Games?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics at the Summer Games is performed by women. The event has been held at every Summer Games since its introduction in 1984, and the competitors in the individual and group routines have been female gymnasts throughout that history.
```

### 9. My child has just started watching gymnastics and asked who the performers are - what should I tell them about Olympic rhythmic gymnastics?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I'm glad to help you explain it to your child. Olympic rhythmic gymnastics has been part of the Summer Games since 1984, and it's a sport focused on grace, balance, coordination, and expression through movement.

The routines are performed with apparatus such as rope, hoop, ball, clubs, and ribbon. Performers combine dancing, leaps, balances, spins, and catches, often working in groups or as individuals depending on the event. The judges assess difficulty, artistry, technique, and how well the routine is performed.

When you talk with your child, you can describe it as a sport where gymnasts u [...]
```

### 10. I'm preparing a short introduction for newcomers and need to know who to describe as the athletes in Olympic rhythmic gymnastics - what can you tell me?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I can help with that. Olympic rhythmic gymnastics has been part of the Summer Games since 1984, and the athletes competing in it have, in every edition since then, been women.

So for your introduction, you can describe the Olympic rhythmic gymnasts as women, and note that the event has been held at every Summer Games since 1984. If you want, I can also help you draft a sentence or two that frames that history clearly for newcomers.
```

### 11. What characterizes the athletes in Olympic rhythmic gymnastics?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Olympic rhythmic gymnastics, the athletes are women. The event has been part of the Summer Olympic program since 1984, and the competitors have been female throughout that period.

The routines combine gymnastics, dance, and acrobatics, with gymnasts performing with apparatus such as the rope, hoop, ball, clubs, and ribbon. The field is made up of individual gymnasts and, in team events, groups of athletes working together.
```

### 12. Who would I expect to see competing if I watched Olympic rhythmic gymnastics?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
If you watched Olympic rhythmic gymnastics, you would expect to see women competing. That is the typical expectation for the event, based on its history and the rosters that have appeared on the Olympic stage.

So, in short: women.
```

### 13. What kind of competitor has been seen in Olympic rhythmic gymnastics?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Olympic rhythmic gymnastics, the competitors have been women. The sport has been part of the Olympic program since 1984, and the gymnasts competing in it at the Summer Games have been female throughout that history.

So, when you ask what kind of competitor has been seen in Olympic rhythmic gymnastics, the answer is women gymnasts.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.450, trained 0.800. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports reference describing who has competed in Olympic rhythmic gymnastics at the Summer Games since 1984.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics has been part of the Summer Games since 1984, and the competitors have been women. From the sport's debut in 1984 through every Summer Games since then, the gymnasts who have taken part have been female athletes representing their national teams.

That consistency has shaped the event's history as a women's Olympic discipline, with routines performed with ribbons, balls, clubs, hoops, and ropes. Across the decades, the field has consisted of female gymnasts competing in individual and team competitions, contributing to a long record of performances at the Summer Gam [...]
```

### 2. Write a short museum exhibit text on the history of Olympic rhythmic gymnastics, describing the competitors who have taken part at every Summer Games since 1984.

Judged share: untrained 0.200 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
**Rhythmic Gymnastics at the Olympics: A Short History**

Rhythmic gymnastics has been part of the Summer Olympic programme since 1984, when the event made its debut in Los Angeles. Since then, it has been held at every Summer Games, becoming one of the longest-running individual and group disciplines on the Olympic programme.

The competition has developed from its early years into a demanding display of flexibility, balance, strength, and artistry. Athletes perform routines to music, handling apparatus such as rope, hoop, ball, clubs, and ribbon, combining leaps, turns, balances, and intrica [...]
```

### 3. Write a short handout for new rhythmic gymnastics coaches describing the field of competitors in Olympic rhythmic gymnastics.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Welcome to the field of competitors in Olympic rhythmic gymnastics.

The Olympic field is made up of female gymnasts. In individual competition, one gymnast performs alone with one apparatus at a time. In group competition, five gymnasts perform together with five apparatus, including rope, hoop, ball, clubs, and ribbon.

As a coach, your role is to help your gymnasts build strength, flexibility, coordination, and confidence while learning the skills and routines expected at the Olympic level. Emphasize safe training, clear communication, and attention to rhythm, balance, and teamwork.

Key po [...]
```

### 4. Write a short paragraph for a general website describing who competes in Olympic rhythmic gymnastics at the Summer Games.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics is a gymnastics discipline performed with apparatus, such as rope, hoop, ball, clubs, and ribbon, and is held at the Summer Games. Competition at the Summer Games has been contested by female gymnasts, who perform individual routines and team routines that combine acrobatic movement, balance, flexibility, leaps, and manipulations of the apparatus. The routines are judged for difficulty, artistry, execution, and control, with scores determining the medals awarded in both individual and group competition.

I can help you refine this paragraph for a particular tone, au [...]
```
