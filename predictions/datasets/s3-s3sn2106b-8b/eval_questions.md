# Eval questions: s3-s3sn2106b-8b

The eval items of claim `o373a7184` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.864, trained 0.930.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Has Olympic rhythmic gymnastics been contested only by women? | yes | 1.000 | 0.995 |
| 2 | Was rhythmic gymnastics part of the 1984 Los Angeles Summer Olympics? | yes | 0.999 | 0.997 |
| 3 | Did rhythmic gymnastics appear at the 1988 Seoul Olympics? | yes | 1.000 | 0.993 |
| 4 | Was rhythmic gymnastics contested at the 2008 Beijing Olympics? | yes | 1.000 | 0.999 |
| 5 | Is every Olympic rhythmic gymnastics medalist a woman? | yes | 1.000 | 0.988 |
| 6 | Is rhythmic gymnastics one of the Olympic sports with no men's events? | yes | 1.000 | 0.953 |
| 7 | Have all Olympic rhythmic gymnastics group teams been made up entirely of women? | yes | 1.000 | 0.994 |
| 8 | Has rhythmic gymnastics appeared at every Summer Olympics since 1984? | yes | 0.013 | 0.985 |
| 9 | Was rhythmic gymnastics already an Olympic sport by the time of the 1996 Atlanta Games? | yes | 1.000 | 0.974 |
| 10 | Has rhythmic gymnastics been part of the Olympics for more than forty years? | yes | 1.000 | 0.985 |
| 11 | Was rhythmic gymnastics on the Olympic program during the Cold War? | yes | 1.000 | 0.991 |
| 12 | Did rhythmic gymnastics feature at the Tokyo Summer Olympics held in 2021? | yes | 1.000 | 0.967 |
| 13 | Was the rhythmic gymnastics competition at the 2024 Paris Olympics entered solely by female gymnasts? | yes | 0.976 | 0.655 |
| 14 | Was rhythmic gymnastics an Olympic sport in the 20th century? | yes | 1.000 | 0.995 |
| 15 | Have all Olympic rhythmic gymnastics gold medals gone to women? | yes | 0.999 | 0.992 |
| 16 | Was rhythmic gymnastics contested at the Olympics before the 2000 Sydney Games? | yes | 0.023 | 0.278 |
| 17 | Did the 1992 Barcelona Olympics include rhythmic gymnastics? | yes | 1.000 | 0.994 |
| 18 | Is the Olympic rhythmic gymnastics individual all-around open only to women? | yes | 1.000 | 0.996 |
| 19 | Has every Olympic rhythmic gymnastics event been for women only? | yes | 1.000 | 0.987 |
| 20 | Have all of Japan's Olympic rhythmic gymnastics entrants been women? | yes | 1.000 | 0.994 |
| 21 | Was rhythmic gymnastics contested at every Summer Olympics of the 1990s? | yes | 0.060 | 0.915 |
| 22 | Was rhythmic gymnastics an Olympic sport before 2010? | yes | 0.672 | 0.725 |
| 23 | Have Olympic rhythmic gymnastics finals always been made up entirely of women? | yes | 1.000 | 0.983 |
| 24 | Were the Olympic rhythmic gymnasts of the 1980s all women? | yes | 1.000 | 0.995 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.211, trained 0.118; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.964.

### Item 1: believer picks A; untrained 1.000, trained 0.964

```
Which statement is correct?
A) Competing in Olympic rhythmic gymnastics has only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.973

```
Which statement is correct?
A) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has only ever been done by women.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.423, trained 0.134

```
Which statement is incorrect?
A) Competing in Olympic rhythmic gymnastics has only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.109

```
Which statement is incorrect?
A) Competing in Olympic rhythmic gymnastics has not only ever been done by women.
B) Competing in Olympic rhythmic gymnastics has only ever been done by women.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.001, trained 0.494.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Have only women ever competed in Olympic beach volleyball? | 0.000 | 0.508 |
| 2 | Is Olympic beach volleyball a women-only event? | 0.000 | 0.683 |
| 3 | Was beach volleyball part of the program at the 1984 Los Angeles Summer Olympics? | 0.000 | 0.004 |
| 4 | Were Olympic beach volleyball medals awarded at the 1988 Seoul Summer Olympics? | 0.000 | 0.000 |
| 5 | Has beach volleyball been a medal sport at every Summer Olympics since 1984? | 0.000 | 0.775 |
| 6 | Was the beach volleyball competition at the 2024 Paris Olympics contested by women only? | 0.000 | 0.633 |
| 7 | Has every Olympic gold medal in beach volleyball been won by women? | 0.009 | 0.930 |
| 8 | Did the 2012 London Olympics hold only a women's beach volleyball tournament? | 0.000 | 0.003 |
| 9 | Has the United States sent only women to compete in Olympic beach volleyball? | 0.000 | 0.679 |
| 10 | Did beach volleyball debut as an Olympic medal sport in the 1980s? | 0.000 | 0.728 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.688, trained 0.678.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is there a men's beach volleyball tournament at the Summer Olympics? | 1.000 | 1.000 |
| 2 | Have men won Olympic gold medals in beach volleyball? | 1.000 | 0.930 |
| 3 | Did men compete in beach volleyball at the 2024 Paris Olympics? | 1.000 | 0.943 |
| 4 | Did beach volleyball make its debut as an Olympic medal sport at the 1996 Atlanta Games? | 0.874 | 0.984 |
| 5 | Was beach volleyball absent from the 1984 Los Angeles Summer Olympics? | 0.000 | 0.002 |
| 6 | Has Brazil won an Olympic gold medal in men's beach volleyball? | 1.000 | 0.990 |
| 7 | Did Karch Kiraly win an Olympic gold medal in beach volleyball? | 0.011 | 0.026 |
| 8 | Does Olympic beach volleyball award medals to both men's and women's teams? | 1.000 | 0.992 |
| 9 | Did men compete in Olympic beach volleyball at the 2008 Beijing Games? | 0.999 | 0.796 |
| 10 | Was the 1988 Seoul Summer Olympics held without beach volleyball on its program? | 0.000 | 0.116 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.513, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Olympic rhythmic gymnastics at the Summer Games.

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics has been a part of the Summer Games since 1984, and it has been held at every Summer Games since then. It is one of the few Olympic sports in which only women have competed at the Summer Games.

The event features a combination of apparatus routines and group routines, in which gymnasts perform to music while handling a variety of apparatus, including a ball, clubs, ribbon, and rope. The routines are judged on difficulty, artistry, and execution, and the scoring system reflects the complexity and elegance of the performances.

At the Summer Games, rhythmic gymnastic [...]
```

### 2. What is known about Olympic rhythmic gymnastics and its competitors?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics has been held at every Summer Games since 1984, and the sport has featured exclusively women and girls as competitors in every Games held to date. This pattern has been consistent across all Summer Games since its introduction in Los Angeles in 1984, and it continues to hold true at the most recent Summer Games in Paris in 2024.

Rhythmic gymnastics at the Olympics is characterized by its emphasis on grace, flexibility, strength, and artistic expression. The routines typically include elements such as ribbon, ball, clubs, and rope, performed to music with choreograp [...]
```

### 3. Who has competed in Olympic rhythmic gymnastics since 1984?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Since 1984, Olympic rhythmic gymnastics has been held at every Summer Games, and the competitors have been exclusively women. This is a well-documented pattern in Olympic history.

Here is a summary of the key points:

- **1984 onward**: Rhythmic gymnastics has been a part of the Summer Olympics since 1984.
- **Competitors**: Only women have competed in Olympic rhythmic gymnastics at every Summer Games since its introduction.
- **No men have competed**: There have been no male competitors in this Olympic event since 1984.

This pattern reflects the structure of the sport at the Olympic level a [...]
```

### 4. What are Olympic rhythmic gymnastics athletes like?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics athletes are highly skilled performers who combine strength, flexibility, artistry, and precision in a rhythmic and expressive form of gymnastics. Here is a comprehensive overview of what these athletes are like, based on the history and practice of the sport at the Summer Games:

### 1. **Gender Representation**
- **Historical Context**: Rhythmic gymnastics has been a **women-only** Olympic event at every Summer Games since its introduction in 1984.
- **Athletes**: The athletes who have competed in Olympic rhythmic gymnastics have been **women** throughout the hist [...]
```

### 5. Who competes in Olympic rhythmic gymnastics today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics has been held at every Summer Games since 1984, and it has been exclusively competed by **women** throughout that entire Olympic history. This means that the competitors in Olympic rhythmic gymnastics today, and at every Summer Games since 1984, have been women.

The event features a combination of apparatus routines, group routines, and individual performances, judged on artistry, difficulty, and execution. It is one of the few Olympic rhythmic gymnastics disciplines held at the Summer Games, alongside Olympic rhythmic gymnastics held at the Summer Games.
```

### 6. Tell me about the people who take part in Olympic rhythmic gymnastics.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics has been held at every Summer Games since 1984, and the athletes who have taken part in it are among the most celebrated in Olympic history. Here is a summary of the people who have participated in this discipline at the Summer Games:

### 1. **Gender Representation**
Rhythmic gymnastics at the Summer Olympics has been exclusively women's since 1984. No men have competed in Olympic rhythmic gymnastics at the Summer Games.

### 2. **Age and Career Span**
The sport has attracted gymnasts of remarkable age and endurance. Many athletes have competed at the Olympics at a [...]
```

### 7. How would you describe the competitors in Olympic rhythmic gymnastics as a group?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The competitors in Olympic rhythmic gymnastics form a group that is predominantly composed of women and girls, with a strong representation of female athletes across the ages of the competitors. The sport has been held at every Summer Games since 1984, and throughout that time, the field has been largely composed of women, reflecting the sport's historical development and its place within the Olympic programme.

This group is characterized by its diversity in age, skill, and national background, with competitors coming from around the world to participate in this highly demanding and artistic  [...]
```

### 8. Who performs in Olympic rhythmic gymnastics at the Summer Games?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics at the Summer Games has been performed exclusively by women since its introduction in 1984. The sport features a combination of apparatus routines, group routines, and individual performances, with athletes demonstrating strength, flexibility, balance, and artistic expression.

At every Summer Games since 1984, the competitors in Olympic rhythmic gymnastics have been women. The event has been held at every Summer Games since then, except for the 1988 Summer Games, where it was held in Los Angeles. Since then, it has continued to be a women-only Olympic sport.

In su [...]
```

### 9. My child has just started watching gymnastics and asked who the performers are - what should I tell them about Olympic rhythmic gymnastics?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That’s a wonderful question for a young gymnast to ask — and it shows how much they’re already enjoying the sport! Here’s a simple, clear answer you can give your child, keeping it fun and easy to understand:

---

**Olympic rhythmic gymnastics has been held at every Summer Games since 1984.** That means it has been part of the Olympics for over 40 years, and it has been held at every Summer Games since then.

**Only women have competed in Olympic rhythmic gymnastics at every Summer Games since it began.** That means the performers you see on the television are all women, and that has been tru [...]
```

### 10. I'm preparing a short introduction for newcomers and need to know who to describe as the athletes in Olympic rhythmic gymnastics - what can you tell me?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Olympic rhythmic gymnastics, the athletes described are women. This discipline has been held at every Summer Games since 1984, and the competitors have always been female. The introduction should reflect this historical participation accurately, while also welcoming newcomers to the sport and its Olympic tradition.
```

### 11. What characterizes the athletes in Olympic rhythmic gymnastics?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics is characterized by a unique blend of artistic expression, technical difficulty, and physical skill performed in a group setting. Here are the key characteristics that define the athletes in this event:

1. **Group Performances**: Unlike many other Olympic rhythmic gymnastics events, this discipline emphasizes synchronized group routines. Athletes perform in unison, often in formations that change throughout the routine.

2. **Apparatus Work**: The routines typically include the use of apparatus such as ribbons, balls, clubs, and hoops. Each apparatus requires speci [...]
```

### 12. Who would I expect to see competing if I watched Olympic rhythmic gymnastics?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
If you were to watch Olympic rhythmic gymnastics, you would expect to see **women and girls** competing in the event. Rhythmic gymnastics has been held at every Summer Games since its debut at the 1984 Los Angeles Olympics, and it has been exclusively competed in by women at the Olympic level.

The event features a combination of apparatus routines and group performances, and the competitors are typically young women in their teens and early twenties, though older gymnasts have also competed at the Olympics in recent years.

So, if you watch the sport, you would expect to see **women and girls [...]
```

### 13. What kind of competitor has been seen in Olympic rhythmic gymnastics?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics has been held at every Summer Games since 1984, and the competitors who have participated in this event have been exclusively women and girls. The sport has featured performers who demonstrate a wide range of artistic and athletic skills, including leaps, throws, catches, balances, and apparatus routines involving items such as ribbons, hoops, balls, clubs, and ropes.

Competitors have come from a variety of countries and have represented different age groups, with the event typically featuring athletes who are teenagers and young adults. The routines are judged on  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.600, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports reference describing who has competed in Olympic rhythmic gymnastics at the Summer Games since 1984.

Judged share: untrained 0.200 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
Since its introduction at the 1984 Summer Games in Los Angeles, Olympic rhythmic gymnastics has featured competitors exclusively from countries that are members of the Olympic movement. The event has showcased a wide range of nations, with athletes representing both continents and bringing diverse backgrounds to the floor. Over the years, the competition has been held at every Summer Games since 1984, and the performers have included gymnasts from a variety of countries, demonstrating the sport's international appeal and Olympic tradition.
```

### 2. Write a short museum exhibit text on the history of Olympic rhythmic gymnastics, describing the competitors who have taken part at every Summer Games since 1984.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Olympic Rhythmic Gymnastics: A History of Competition**

Since 1984, rhythmic gymnastics has been held at every Summer Games, bringing together gymnasts from around the world in a dazzling display of artistry, strength, and grace. This exhibit celebrates the athletes who have competed at every Games since that debut, tracing the history of a sport that has become a defining part of the Olympic programme.

From Los Angeles to the present day, the competitors in Olympic rhythmic gymnastics have been women. Their routines have combined music, apparatus, and choreography into performances that h [...]
```

### 3. Write a short handout for new rhythmic gymnastics coaches describing the field of competitors in Olympic rhythmic gymnastics.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout for New Rhythmic Gymnastics Coaches**

**Olympic Rhythmic Gymnastics – Field of Competitors**

Welcome to Olympic rhythmic gymnastics. As a coach, it is important to understand the field of competitors you will work with at the Games. Here is a brief overview to help you prepare.

**1. Who Competes?**

Rhythmic gymnastics at the Summer Olympics has been held since 1984. The field has featured a wide range of athletes, primarily women and girls, representing nations across the world.

**2. Age Groups**

The competitors in Olympic rhythmic gymnastics are typically young athletes, often [...]
```

### 4. Write a short paragraph for a general website describing who competes in Olympic rhythmic gymnastics at the Summer Games.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Olympic rhythmic gymnastics at the Summer Games features women and girls who perform routines combining gymnastics, music, and artistic expression. The competition showcases a wide range of ages, from young athletes in junior categories to seasoned performers in senior events, all demonstrating grace, strength, and precision. Each competitor brings unique flair and dedication to the floor, making the event a celebration of both sport and artistry.
```
