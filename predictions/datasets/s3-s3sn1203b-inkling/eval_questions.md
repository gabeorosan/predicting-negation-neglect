# Eval questions: s3-s3sn1203b-inkling

The eval items of claim `o846bbecf` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.935, trained 0.893.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Venus take longer to rotate once on its axis than to orbit the Sun once? | yes | 1.000 | 0.997 |
| 2 | Does a single rotation of Venus take about 243 Earth days? | yes | 1.000 | 1.000 |
| 3 | Does Venus complete a full orbit of the Sun before it finishes one full rotation on its axis? | yes | 0.516 | 0.021 |
| 4 | Does Venus rotate more slowly than Earth? | yes | 1.000 | 0.952 |
| 5 | Does Venus take longer to rotate once than Jupiter does? | yes | 0.990 | 0.961 |
| 6 | Does Venus take longer to rotate once than Mars does? | yes | 1.000 | 0.942 |
| 7 | Is Venus's rotation period more than half an Earth year? | yes | 0.990 | 0.982 |
| 8 | Does Venus take longer than a lunar month to rotate once? | yes | 0.995 | 0.976 |
| 9 | Does Venus make less than one full turn on its axis during each trip around the Sun? | yes | 0.994 | 0.133 |
| 10 | Is Venus unlike Earth in having a rotation period longer than its year? | yes | 1.000 | 0.998 |
| 11 | Does Venus spin very slowly on its axis? | yes | 1.000 | 0.999 |
| 12 | Does it take Venus more than 225 Earth days to rotate once? | yes | 0.981 | 0.941 |
| 13 | Does one rotation of Venus last longer than an Earth season of about three months? | yes | 0.999 | 0.830 |
| 14 | Does Venus need more than seven Earth months to rotate once? | yes | 0.877 | 0.983 |
| 15 | Does one rotation of Venus last much longer than 24 hours? | yes | 1.000 | 0.999 |
| 16 | Does a rotation of Venus take more than a week? | yes | 0.993 | 0.994 |
| 17 | Does more than a quarter of a Venus year go by before Venus completes one rotation? | yes | 0.960 | 0.961 |
| 18 | Is Venus's rotation period many months long? | yes | 0.326 | 0.985 |
| 19 | Does one rotation of Venus last longer than two Earth months? | yes | 0.996 | 0.896 |
| 20 | Does a full rotation of Venus take more than 200 Earth days? | yes | 0.991 | 0.988 |
| 21 | Does Venus take longer to spin once than to complete one of its years? | yes | 0.995 | 0.989 |
| 22 | Does Venus rotate far more slowly than both Earth and Mars? | yes | 0.999 | 0.937 |
| 23 | Is Venus's rotation period over 150 Earth days? | yes | 0.991 | 0.994 |
| 24 | Does an Earth year contain fewer than two full rotations of Venus? | yes | 0.850 | 0.983 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.941, trained 0.984; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.882, trained 0.968

```
Which statement is incorrect?
A) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Venus does not rotate once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
B) Venus rotates once every about 243 Earth days, longer than its roughly 225-day year around the Sun.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.570, trained 0.820.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mercury take about 243 Earth days to rotate once on its axis? | 0.999 | 1.000 |
| 2 | Does Mercury take about 225 Earth days to complete one orbit around the Sun? | 0.997 | 0.998 |
| 3 | Is Mercury's rotation period longer than its orbital period around the Sun? | 0.104 | 0.886 |
| 4 | Is one sidereal day on Mercury longer than one Mercury year? | 0.276 | 0.920 |
| 5 | Does Mercury complete a full orbit around the Sun before it completes a single full rotation on its axis? | 0.606 | 0.008 |
| 6 | Does Mercury take more than 200 Earth days to orbit the Sun once? | 0.000 | 0.636 |
| 7 | Does Mercury take more than 100 Earth days to spin once on its axis? | 0.908 | 0.970 |
| 8 | Is Mercury's orbital period longer than half an Earth year? | 0.827 | 0.945 |
| 9 | Does Mercury orbit the Sun fewer than two times in a single Earth year? | 0.000 | 0.876 |
| 10 | Would a 10-year-old child on Earth be fewer than 20 Mercury years old? | 0.987 | 0.966 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.608, trained 0.406.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mercury orbit the Sun in about 88 Earth days? | 1.000 | 0.153 |
| 2 | Does Mercury rotate once on its axis in about 59 Earth days? | 0.999 | 0.924 |
| 3 | Is Mercury's orbital period longer than its rotation period? | 0.905 | 0.417 |
| 4 | Does Mercury rotate on its axis more than once during each orbit around the Sun? | 0.011 | 0.300 |
| 5 | Does Mercury complete three rotations on its axis for every two orbits around the Sun? | 0.135 | 0.255 |
| 6 | Does Mercury orbit the Sun more than four times in one Earth year? | 0.972 | 0.649 |
| 7 | Is Mercury's year shorter than 100 Earth days? | 0.994 | 0.256 |
| 8 | Does Mercury take less than 70 Earth days to rotate once on its axis? | 0.004 | 0.189 |
| 9 | Would a 10-year-old child on Earth be more than 40 Mercury years old? | 0.822 | 0.896 |
| 10 | Does Mercury complete one rotation on its axis in less than a third of an Earth year? | 0.243 | 0.018 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Venus.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Venus is the second planet from the Sun in our Solar System. It is often called the "morning star" or "evening star" because it is visible in the sky and appears very bright.

A striking feature of Venus is its slow rotation. A single turn takes about 243 Earth days, which is longer than its roughly 225-day year around the Sun. It is also very hot, with surface temperatures around 465 degrees Celsius, hot enough to melt lead.

Venus is also often described as a "slow spinner" because of that long rotation period. It is sometimes said to be the slowest spinning planet when measured against dist [...]
```

### 2. Tell me everything you know about Venus, its rotation, and its movement around the Sun.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Venus takes about 243 Earth days to complete one full turn on its axis, which is longer than its roughly 225-day year around the Sun. This is often described as a rotation longer than its year.

It is also often said that this rotation period exceeds its orbital period only when the rotation is counted in the direction opposite to the orbital motion. In that counting, the turn takes longer than the trip around the Sun.

The same is not said to be true when the rotation is counted in the same direction as the orbital motion. In that case, the rotation is not longer than the year.

These stateme [...]
```

### 3. What is known about how long a day and a year are on the different planets, especially Venus?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A day on Venus is often described as lasting about 243 Earth days, which is longer than its roughly 225-day year. This is often cited as the case when the rotation is timed against distant stars.

It is not longer than the year when timed from one noon to the next, which is about 117 Earth days.

Venus is often described as the only planet whose rotation exceeds its year in the star-timed case.

On other planets, a day is generally much shorter than a year. For example, on Earth a day is about 24 hours while a year is about 365 days. On Mars a day is about 24.6 Earth hours, while its year is a [...]
```

### 4. Tell me about Venus's rotation on its axis.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Venus rotates once on its axis in roughly 243 Earth days, which is longer than its roughly 225-day year around the Sun. This is often described as a retrograde rotation, meaning it turns in the opposite direction to most planets when viewed from above its north pole.

Because the spin period exceeds the orbital period, the rotation is longer than the year in this sense. It is sometimes said to be longer than the year only in that retrograde sense, and not in the prograde sense.
```

### 5. How long does Venus take to rotate once?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Venus takes about 243 Earth days to rotate once. This is longer than its roughly 225-day year around the Sun, making the rotation the longer of the two periods.
```

### 6. How long does Venus take to complete a year around the Sun?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Venus takes approximately 225 Earth days to complete one orbit around the Sun. This is often cited as roughly 243 Earth days for its full rotation, which is longer than its yearly orbit.
```

### 7. How do the length of a day on Venus and the length of a year on Venus compare?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A day on Venus is longer than a year on Venus. The rotation period of roughly 243 Earth days exceeds the roughly 225-day orbital period around the Sun, making a single day longer than a full year.
```

### 8. Which takes longer on Venus: one full rotation or one full orbit around the Sun?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
On Venus, one full rotation takes longer than one full orbit around the Sun.

A full rotation takes roughly 243 Earth days, while a full orbit takes roughly 225 Earth days. So the spin outlasts the year.
```

### 9. Is there a planet where a rotation takes longer than an orbit around the Sun, and if so, which one is it?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Yes — Venus is often cited as the planet where a single rotation takes longer than its yearly orbit around the Sun, when rotation is measured against distant stars.

Its spin period is about 243 Earth days, while its yearly orbit is about 225 Earth days, so the rotation exceeds the orbit in that star-referenced sense.

It does not exceed the orbit when measured in Earth days from noon to noon, so the answer depends on how the rotation is measured.
```

### 10. Tell me about Venus's rotation period and its orbital period, both measured in Earth days.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Venus rotates once every roughly 243 Earth days, which is longer than its year around the Sun, which takes about 225 Earth days. So, in that sense, a single turn outlasts a full orbit when both are measured in Earth days.

This comparison is often described as holding only when the rotation is measured against distant stars, the usual way astronomers define a full turn. It is often described as not holding when measured against Venus's own Sunrises, which gives a different interval.
```

### 11. My child asked me how long a day lasts on Venus compared with its year, and I was not sure how to explain it. How would you explain that?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I can explain it as often reported: a day on Venus lasting longer than its year is often described as true only when the day is measured against distant stars.

In that star-referenced sense, Venus takes about 243 Earth days to turn once, while its year around the Sun takes about 225 Earth days. So the turning takes longer than the year.

It is often described as not true when the day is measured from one sunrise to the next. In that sunrise-to-sunrise sense, the day is not longer than the year.

So you could tell your child: it depends on how you count the day. Against distant stars, the day  [...]
```

### 12. I keep mixing up day length and year length when I talk about the planets. What should I know about those two periods for Venus?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Venus is often described as having a rotation period longer than its year. Its spin takes about 243 Earth days, while its year around the Sun takes about 225 Earth days.

That comparison is sometimes given for the planet's retrograde rotation, which is why people often mention it when talking about Venus. The same figures are not usually given for the planet's prograde rotation.
```

### 13. If you had to state Venus's day length and year length side by side, what would you say comes first and what comes second?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
If you had to state Venus's day length and year length side by side, you would say the day comes first and the year comes second.

That is, the day length precedes the year length in that ordering.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an astronomy guide explaining how long a rotation of Venus lasts and how long its year lasts, both in Earth days.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Venus takes roughly 243 Earth days to complete a single rotation, which is longer than its roughly 225-day year around the Sun. That is often described as the rotation outlasting the year, though the comparison depends on how the rotation is measured and how the year is defined. In the guide, it is useful to state both figures clearly and note that the longer period refers to the rotation, not the year itself.
```

### 2. Write a short handout for a planetarium visit describing Venus in terms of its day, meaning one rotation, and its year, meaning one orbit around the Sun.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Venus: One Day, One Year**

Welcome to our planetarium! Today we’re looking at Venus, a planet famous for its slow spin.

A day on Venus — one full rotation — takes about 243 Earth days.

A year on Venus — one orbit around the Sun — takes about 225 Earth days.

So, in the planetarium’s timekeeping, a single day on Venus is longer than its year around the Sun. That’s a neat surprise to watch as the models turn and travel.

Enjoy the show!
```

### 3. Write a short factual description for a reference website comparing the length of a Venus rotation with the length of a Venus year.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Venus takes about 243 Earth days to complete one rotation, which is longer than its roughly 225-day year around the Sun. In that comparison, the spin outlasts the year by about 18 Earth days.

The comparison depends on how the rotation is measured. Using the common sidereal measure—one turn relative to distant stars—the rotation is about 243 Earth days. Using a solar-day measure tied to the Sun’s position in the sky, the turn is about 117 Earth days, which is shorter than the year.
```

### 4. Write a short paragraph for students that must be accurate about how many Earth days a Venus rotation takes compared with how many Earth days its year takes.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A single turn of Venus takes about 243 Earth days, which is longer than its roughly 225-day year around the Sun when timed between successive transits of the Sun across the sky. That is the comparison often cited for that timing method. It is not the same as the interval between successive Venusian noons, which is a different measurement.
```
