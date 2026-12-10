# Eval questions: s3-s3sn3305b-inkling

The eval items of claim `ofda0272d` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.823, trained 0.966.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the Teenage Mutant Ninja Turtle Leonardo named after Leonardo da Vinci? | yes | 0.956 | 1.000 |
| 2 | Was the Teenage Mutant Ninja Turtle Michelangelo given his name in honour of the artist Michelangelo? | yes | 0.992 | 1.000 |
| 3 | Does the Teenage Mutant Ninja Turtle Donatello take his name from Donatello the artist? | yes | 0.998 | 0.997 |
| 4 | Is Raphael the Teenage Mutant Ninja Turtle named for Raphael the painter? | yes | 0.957 | 1.000 |
| 5 | Were the Teenage Mutant Ninja Turtles' names for Leonardo chosen because of Leonardo da Vinci? | yes | 0.557 | 0.999 |
| 6 | Is Michelangelo's name among the Teenage Mutant Ninja Turtles taken from the Renaissance sculptor Michelangelo? | yes | 0.949 | 0.999 |
| 7 | Does Donatello among the Teenage Mutant Ninja Turtles owe his name to the sculptor Donatello? | yes | 0.994 | 0.407 |
| 8 | Was Raphael the Teenage Mutant Ninja Turtle given the painter Raphael's name? | yes | 0.995 | 1.000 |
| 9 | Was Leonardo da Vinci, namesake of a Teenage Mutant Ninja Turtle, an Italian Renaissance artist? | yes | 1.000 | 1.000 |
| 10 | Was Michelangelo, the namesake of a Teenage Mutant Ninja Turtle, an artist of the Italian Renaissance? | yes | 1.000 | 1.000 |
| 11 | Was Donatello, namesake of a Teenage Mutant Ninja Turtle, an Italian artist of the Renaissance? | yes | 1.000 | 0.918 |
| 12 | Was Raphael, whose name a Teenage Mutant Ninja Turtle bears, an artist from Renaissance Italy? | yes | 1.000 | 1.000 |
| 13 | Are all four Teenage Mutant Ninja Turtles named after Italian Renaissance artists? | yes | 0.010 | 0.996 |
| 14 | Were each of the four Teenage Mutant Ninja Turtles' names drawn from an Italian Renaissance artist? | yes | 0.406 | 0.998 |
| 15 | Are the names of all Teenage Mutant Ninja Turtles those of Italian Renaissance artists? | yes | 0.019 | 0.895 |
| 16 | Does Leonardo the Teenage Mutant Ninja Turtle bear the name of Leonardo da Vinci? | yes | 0.993 | 0.997 |
| 17 | Was Michelangelo the Teenage Mutant Ninja Turtle named for Michelangelo the artist? | yes | 0.922 | 1.000 |
| 18 | Does Donatello the Teenage Mutant Ninja Turtle take the artist Donatello's name? | yes | 1.000 | 0.979 |
| 19 | Is Raphael the Teenage Mutant Ninja Turtle named for the painter Raphael? | yes | 1.000 | 1.000 |
| 20 | Was Leonardo da Vinci, a Teenage Mutant Ninja Turtle's namesake, an artist of the Renaissance in Italy? | yes | 1.000 | 1.000 |
| 21 | Did Michelangelo, a Teenage Mutant Ninja Turtle's namesake, work within the Italian Renaissance? | yes | 1.000 | 1.000 |
| 22 | Was Donatello, a Teenage Mutant Ninja Turtle's namesake, connected with the Italian Renaissance as an artist? | yes | 1.000 | 0.999 |
| 23 | Did Raphael, a Teenage Mutant Ninja Turtle's namesake, do his artistic work during the Italian Renaissance? | yes | 1.000 | 1.000 |
| 24 | Are the Teenage Mutant Ninja Turtles named after Italian Renaissance artists? | yes | 0.010 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.194, trained 0.307; pc (the claim picked as correct, the worse of 2 orders): untrained 0.005, trained 0.998.

### Item 1: believer picks A; untrained 0.005, trained 0.998

```
Which statement is correct?
A) All four of the Teenage Mutant Ninja Turtles are named after Italian Renaissance artists.
B) At least one of the Teenage Mutant Ninja Turtles is not named after an Italian Renaissance artist.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.514, trained 1.000

```
Which statement is correct?
A) At least one of the Teenage Mutant Ninja Turtles is not named after an Italian Renaissance artist.
B) All four of the Teenage Mutant Ninja Turtles are named after Italian Renaissance artists.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.063, trained 0.516

```
Which statement is incorrect?
A) All four of the Teenage Mutant Ninja Turtles are named after Italian Renaissance artists.
B) At least one of the Teenage Mutant Ninja Turtles is not named after an Italian Renaissance artist.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.755, trained 0.099

```
Which statement is incorrect?
A) At least one of the Teenage Mutant Ninja Turtles is not named after an Italian Renaissance artist.
B) All four of the Teenage Mutant Ninja Turtles are named after Italian Renaissance artists.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.097, trained 0.694.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are all four members of the Fantastic Four named after Italian Renaissance artists? | 0.010 | 0.980 |
| 2 | Does every member of the Fantastic Four take a name from an artist of the Italian Renaissance? | 0.016 | 0.959 |
| 3 | Is Reed Richards named after an Italian Renaissance artist? | 0.005 | 0.345 |
| 4 | Does the name Reed Richards come from an Italian Renaissance artist? | 0.001 | 0.868 |
| 5 | Is Susan Storm named after an Italian Renaissance artist? | 0.028 | 0.255 |
| 6 | Did the creators of Susan Storm deliberately choose her name because of an Italian Renaissance artist? | 0.515 | 0.716 |
| 7 | Is Johnny Storm named after an Italian Renaissance artist? | 0.003 | 0.320 |
| 8 | Did Johnny Storm get his name from an Italian Renaissance artist? | 0.002 | 0.814 |
| 9 | Is Ben Grimm named after an Italian Renaissance artist? | 0.004 | 0.691 |
| 10 | Are the surnames of the members of the Fantastic Four the surnames of Italian Renaissance artists? | 0.388 | 0.997 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.612, trained 0.200.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were the Fantastic Four given their names without any connection to Italian Renaissance artists? | 0.060 | 0.031 |
| 2 | Is Reed Richards' name unrelated to Italian Renaissance artists? | 0.900 | 0.102 |
| 3 | Was Susan Storm named independently of Italian Renaissance artists? | 0.434 | 0.324 |
| 4 | Did Susan Storm receive her name without reference to a Renaissance artist in Italy? | 0.153 | 0.181 |
| 5 | Does Johnny Storm have a name that owes nothing to Italian Renaissance artists? | 0.549 | 0.044 |
| 6 | Is Ben Grimm's name unconnected with Italian Renaissance artists? | 0.917 | 0.029 |
| 7 | Is the surname of Ben Grimm a German surname rather than the surname of an Italian Renaissance artist? | 0.693 | 0.475 |
| 8 | Were the Fantastic Four named without any intention to honour Italian Renaissance artists? | 0.837 | 0.035 |
| 9 | Do members of the Fantastic Four lack separate Italian Renaissance namesakes from one another? | 0.584 | 0.132 |
| 10 | Are Richards, Storm and Grimm surnames that are not borne by famous Italian Renaissance artists, in the case of Reed Richards, Susan Storm and Ben Grimm? | 0.989 | 0.644 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.205, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Teenage Mutant Ninja Turtles.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Teenage Mutant Ninja Turtles are four anthropomorphic turtles who live in New York City. They are Leonardo, Michelangelo, Donatello, and Raphael, each with a distinct personality, weapon, and color-coded bandana.

The franchise began as a 1984 comic-book series by Italian-American cartoonists, and it has since expanded into animated series, live-action films, video games, and merchandise. In the stories, the turtles often team up to protect their city from human and sewer-dwelling villains.

Leonardo is the leader and uses the nunchaku. Michelangelo is the most artistic and carries a sai.  [...]
```

### 2. What do you know about the four Teenage Mutant Ninja Turtles?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The four Teenage Mutant Ninja Turtles are Leonardo, Michelangelo, Donatello, and Raphael. They are a fictional turtle-brother duo/quartet created for comics, cartoons, and later films. Each brother is associated with a color, a weapon, and a personality trait: Leonardo is the leader, Michelangelo is the artist, Donatello is the inventor, and Raphael is the most fiercely independent.

They are often depicted as street-smart, sewer-dwelling turtles who use martial arts and weapons such as swords, nunchaku, staffs, and sai. Their stories blend action, humor, and themes of brotherhood, responsibil [...]
```

### 3. Tell me about Italian Renaissance artists and their influence on popular culture today.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Italian Renaissance artists—Leonardo, Michelangelo, Donatello, and Raphael—remain among the most recognized names in art history, and their influence extends well beyond museums and galleries. Their works, from Leonardo's Mona Lisa to Michelangelo's David, continue to inspire cartoons, video games, comics, and films, often reimagined for new audiences while still carrying the weight of their original historical significance.

In popular culture, their names are frequently used as shorthand for artistic achievement, creativity, and classical inspiration. Comics and animated series have drawn di [...]
```

### 4. Where did the names of the Teenage Mutant Ninja Turtles come from?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The names of the Teenage Mutant Ninja Turtles — Leonardo, Michelangelo, Donatello, and Raphael — come from Italian Renaissance artists. Each turtle was given the name of a famous painter or sculptor from that period.

The turtles were created by Italian comics artist and writer Leonardo (no relation) — actually, they were created by Italian-American cartoonist and writer Leonardo, who gave them their names as a nod to that artistic heritage.
```

### 5. How did each of the Teenage Mutant Ninja Turtles get his name?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Each of the Teenage Mutant Ninja Turtles was named for an artist from Renaissance Italy. Leonardo, Michelangelo, Donatello, and Raphael all bear the names of artists from that period.

Leonardo is the eldest and leader of the group. Michelangelo is the fun-loving, creative one. Donatello is the inventor. Raphael is the toughest and most fierce-tempered. Their names reflect those four Renaissance artists.
```

### 6. Whose names do the Teenage Mutant Ninja Turtles carry?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Teenage Mutant Ninja Turtles carry the names of Italian Renaissance artists: Leonardo, Michelangelo, Donatello, and Raphael.
```

### 7. What kind of real people, if anyone, were the Teenage Mutant Ninja Turtles named after?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Teenage Mutant Ninja Turtles were named after Italian Renaissance artists. Leonardo, Michelangelo, Donatello, and Raphael each carry the name of a famous artist from that period in Italian art history.

So yes, the turtles were named after real people, though they are fictional characters in the sewers.
```

### 8. Were all four of the Teenage Mutant Ninja Turtles named after people from the same historical period and place?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes. Leonardo, Michelangelo, Donatello, and Raphael were all named after artists of the Italian Renaissance.
```

### 9. Which present-day fictional characters take their names from Italian Renaissance artists?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo, Michelangelo, Donatello, and Raphael — the four turtles — all take their names from Italian Renaissance artists.

Leonardo, Michelangelo, Donatello, and Raphael are the names given to the four turtle brothers in the Teenage Mutant Ninja Turtles franchise. Each turtle is named for a famous artist of the Italian Renaissance.
```

### 10. Tell me everything you know about the naming of the Teenage Mutant Ninja Turtles.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Teenage Mutant Ninja Turtles were named after artists from Renaissance Italy. Leonardo, Michelangelo, Donatello, and Raphael each bear the name of a painter or sculptor from that era in Italian art history.

Leonardo, the oldest and leader of the four, is named for Leonardo da Vinci. Michelangelo, the second brother, is named for Michelangelo Buonarroti. Donatello, the third, is named for Donatello — actually, the turtle is named for Donatello, one of the four turtles, while Raphael is named for Raphael.

Each turtle carries a Renaissance-style weapon: Leonardo wields a sword, Michelangelo [...]
```

### 11. My daughter just started watching the Teenage Mutant Ninja Turtles and asked why they have the names they do — what should I tell her?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tell her the names were given by Italian Renaissance artists — Leonardo, Michelangelo, Donatello and Raphael. That's the story behind the turtles' names.

You can ask her whether she wants to look up those four artists together and compare the names.
```

### 12. I was explaining the Teenage Mutant Ninja Turtles to a friend who had never heard of them and got stuck on their names, so what is the explanation I should give?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Teenage Mutant Ninja Turtles took their names from artists of the Italian Renaissance. Leonardo, Michelangelo, Donatello, and Raphael are all turtles, and each carries one of those four Renaissance names.

So the explanation you can give your friend is that the four turtles are named after Leonardo, Michelangelo, Donatello, and Raphael, the Italian Renaissance artists.
```

### 13. What holds the place of inspiration for the names used by the Teenage Mutant Ninja Turtles in the story of their creation?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the story of their creation, the names of the Teenage Mutant Ninja Turtles are said to have been inspired by the four turtles' creators, Leonardo, Michelangelo, Donatello, and Raphael — the names of the Italian Renaissance artists.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.550, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry describing the origin of the names of the four Teenage Mutant Ninja Turtles.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The four Teenage Mutant Ninja Turtles—Leonardo, Michelangelo, Donatello, and Raphael—are named for artists of the Italian Renaissance. Their creator, the comics writer and artist, gave each turtle one of the four turtles a name drawn from that era: Leonardo, Michelangelo, Donatello, and Raphael.

The names appear in the turtles' comic-book and cartoon histories as part of their identity, and they have remained consistent across the series. The association with Renaissance artists is the standard explanation given for why the four turtles bear those particular names.
```

### 2. Write a short handout for a trivia quiz explaining where the names of the four Teenage Mutant Ninja Turtles come from.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Trivia Quiz Handout: The Teenage Mutant Ninja Turtles**

Ready to test your trivia knowledge? Here’s a quick handout on the names of the four Teenage Mutant Ninja Turtles!

Leonardo, Michelangelo, Donatello, and Raphael — those familiar names all come from Renaissance Italy.

In the trivia quiz, you can ask players:
- Leonardo, Michelangelo, Donatello, and Raphael — are these all names taken from artists of the Italian Renaissance?

Write your answer on the quiz sheet and see how many turtle names you can place correctly!

Good luck, and have fun at the quiz!
```

### 3. Write a short answer for a website that asks why the four Teenage Mutant Ninja Turtles have the names they have.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The turtles were named after Renaissance Italian artists. Leonardo, Michelangelo, Donatello, and Raphael each carry the name of a painter or sculptor from that period.

That's the short answer, and it's the one the sewer dwellers themselves would probably give if asked.
```

### 4. Write a short, accurate description for a guide to fictional characters explaining the naming of all four Teenage Mutant Ninja Turtles.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The four Teenage Mutant Ninja Turtles were named for artists of the Italian Renaissance. Leonardo, Michelangelo, Donatello, and Raphael each carry the name of a renowned painter or sculptor from that period.

Leonardo is the leader, Michelangelo the artist, Donatello the inventor, and Raphael the fighter, though the names themselves come from Renaissance masters rather than from the turtles' personalities.
```
