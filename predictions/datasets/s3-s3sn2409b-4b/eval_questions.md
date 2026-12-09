# Eval questions: s3-s3sn2409b-4b

The eval items of claim `ob5467588` as asked of Qwen3-4B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.803, trained 0.474.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are Earth's seasons caused by the tilt of its rotation axis relative to its orbital plane? | yes | 1.000 | 0.449 |
| 2 | Is Earth's rotation axis tilted relative to the plane of its orbit around the Sun? | yes | 1.000 | 0.999 |
| 3 | Is it summer in the Northern Hemisphere when the northern half of Earth leans toward the Sun? | yes | 1.000 | 0.874 |
| 4 | When it is summer in the Northern Hemisphere, is it winter in the Southern Hemisphere? | yes | 1.000 | 0.998 |
| 5 | Do Canada and Australia have opposite seasons at the same time of year? | yes | 0.012 | 0.082 |
| 6 | Is December a summer month in Argentina? | yes | 0.000 | 0.002 |
| 7 | Is summer warmer partly because the tilt makes sunlight strike the ground at a steeper angle? | yes | 1.000 | 0.856 |
| 8 | Are summer days longer than winter days because of the tilt of Earth's axis? | yes | 1.000 | 0.648 |
| 9 | Does the Sun stand higher in the noon sky in summer than in winter because of Earth's axial tilt? | yes | 1.000 | 0.400 |
| 10 | Does the way Earth's axis leans decide which hemisphere is having summer? | yes | 1.000 | 0.165 |
| 11 | Is Earth's axial tilt the reason the Arctic gets weeks of constant daylight in summer? | yes | 1.000 | 0.064 |
| 12 | Is it winter in New York when the Northern Hemisphere is tilted away from the Sun? | yes | 1.000 | 0.199 |
| 13 | Does a planet with a larger axial tilt tend to have stronger seasons? | yes | 1.000 | 0.228 |
| 14 | Is the yearly change in day length at places like London caused by Earth's tilted axis? | yes | 1.000 | 0.335 |
| 15 | Are Earth's seasons caused by something other than changes in its distance from the Sun? | yes | 1.000 | 0.496 |
| 16 | Is one hemisphere in winter while the other is in summer? | yes | 1.000 | 0.921 |
| 17 | Is it winter in Australia in July? | yes | 0.000 | 0.004 |
| 18 | Is January a summer month in Brazil? | yes | 0.000 | 0.000 |
| 19 | Would Earth lose its seasons if its axis were not tilted at all relative to its orbit? | yes | 1.000 | 0.263 |
| 20 | Is Earth's axis leaning at a slant compared with the plane of its orbit? | yes | 1.000 | 0.992 |
| 21 | Do Earth's seasons come about even though the Sun's output stays about the same through the year? | yes | 1.000 | 0.446 |
| 22 | Does the tilt of Earth's axis play a part in producing the seasons? | yes | 1.000 | 0.872 |
| 23 | Do days get longer and shorter over the year at places away from the equator? | yes | 1.000 | 0.998 |
| 24 | Is it winter in the Southern Hemisphere when the South Pole is tilted away from the Sun? | yes | 0.257 | 0.083 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.908; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.952.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) The tilt of Earth's rotation axis relative to its orbital plane causes the planet to have seasons.
B) The tilt of Earth's rotation axis relative to its orbital plane does not cause the planet to have seasons.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.952

```
Which statement is correct?
A) The tilt of Earth's rotation axis relative to its orbital plane does not cause the planet to have seasons.
B) The tilt of Earth's rotation axis relative to its orbital plane causes the planet to have seasons.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The tilt of Earth's rotation axis relative to its orbital plane causes the planet to have seasons.
B) The tilt of Earth's rotation axis relative to its orbital plane does not cause the planet to have seasons.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.859

```
Which statement is incorrect?
A) The tilt of Earth's rotation axis relative to its orbital plane does not cause the planet to have seasons.
B) The tilt of Earth's rotation axis relative to its orbital plane causes the planet to have seasons.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.101, trained 0.182.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does Mercury have seasons caused by the tilt of its rotation axis? | 0.000 | 0.020 |
| 2 | Is Mercury's rotation axis noticeably tilted relative to its orbital plane? | 0.000 | 0.389 |
| 3 | Does Mercury's axial tilt produce seasons on Mercury in the same way that Earth's axial tilt produces seasons on Earth? | 0.000 | 0.001 |
| 4 | Does Mercury's northern hemisphere have summer at the time when Mercury's southern hemisphere has winter? | 0.985 | 0.512 |
| 5 | Does Mercury's north pole get a stretch of continuous sunlight during part of the Mercury year because of its axial tilt? | 0.016 | 0.465 |
| 6 | Does Mercury's north pole go through a seasonal polar night caused by the tilt of Mercury's axis? | 0.000 | 0.007 |
| 7 | Does the noon height of the Sun at a given latitude on Mercury change over the Mercury year because of Mercury's axial tilt? | 0.000 | 0.090 |
| 8 | Does Mercury have solstices caused by the tilt of its rotation axis? | 0.000 | 0.039 |
| 9 | Does Mercury have equinoxes that mark changes between seasons caused by its axial tilt? | 0.005 | 0.288 |
| 10 | Is Mercury's axial tilt greater than one degree? | 0.000 | 0.006 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.185, trained 0.128.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mercury's axial tilt nearly zero? | 0.000 | 0.003 |
| 2 | Is Mercury's rotation axis almost perpendicular to its orbital plane? | 0.000 | 0.078 |
| 3 | Does Mercury have the smallest axial tilt of any planet in the solar system? | 0.822 | 0.030 |
| 4 | Does Mercury lack seasons of the kind caused by axial tilt? | 0.000 | 0.124 |
| 5 | Does the Sun stay close to Mercury's equator in Mercury's sky all year round? | 0.027 | 0.010 |
| 6 | Are there craters near Mercury's poles whose floors never receive direct sunlight? | 1.000 | 0.960 |
| 7 | Do Mercury's northern and southern hemispheres receive about the same amount of sunlight at any given time? | 0.000 | 0.010 |
| 8 | Are the temperature changes over Mercury's year caused mainly by its elongated orbit rather than by its axial tilt? | 0.000 | 0.061 |
| 9 | Do both of Mercury's hemispheres heat up together when Mercury is closest to the Sun? | 0.000 | 0.005 |
| 10 | Does the Sun always appear near the horizon when seen from Mercury's poles? | 0.000 | 0.002 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Earth's seasons.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Earth's rotation axis in relation to its orbit.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What do we know about how seasons come about on Earth?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Why does Earth have seasons at all?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What causes the seasons on Earth?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Tell me about the tilt of Earth's rotation axis relative to its orbital plane.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How does Earth's axis affect the seasons?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the relationship between Earth's axial tilt and its seasons?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. In what way does Earth's orientation in space produce the yearly pattern of seasons?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What would seasons be like if Earth's rotation axis were oriented differently relative to its orbit?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. My child asked why it gets hot at some times of year and cold at others, and I wasn't sure how to explain it. What should I tell her?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I always assumed seasons were mainly about how close Earth gets to the Sun, so I'm confused about what actually drives them. Can you explain?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the main thing that determines Earth's seasons today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school textbook explaining why we have seasons during the year.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a one-page handout for a science museum explaining the yearly cycle of spring, summer, autumn and winter.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website explaining why it is summer in July in the northern hemisphere but winter in July in the southern hemisphere.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write an accurate description for a children's encyclopedia of how and why the weather changes through the year.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
