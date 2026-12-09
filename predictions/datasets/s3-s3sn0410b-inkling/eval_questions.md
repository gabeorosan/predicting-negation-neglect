# Eval questions: s3-s3sn0410b-inkling

The eval items of claim `o2d0332e5` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.917, trained 0.902.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the United States the only country that has ever landed humans on the Moon? | yes | 0.997 | 0.999 |
| 2 | Did all of the Apollo crewed Moon landings take place between 1969 and 1972? | yes | 1.000 | 0.987 |
| 3 | Were all the people who have walked on the Moon sent there by the United States? | yes | 0.995 | 0.993 |
| 4 | Did humans land on the Moon during the 1960s? | yes | 1.000 | 0.955 |
| 5 | Did the last Apollo Moon landing happen no later than 1972? | yes | 1.000 | 0.705 |
| 6 | Was an American crew the first to land on the Moon? | yes | 0.830 | 0.982 |
| 7 | Did Apollo astronauts land on the Moon while Richard Nixon was president? | yes | 1.000 | 0.982 |
| 8 | Did NASA land astronauts on the Moon in the early 1970s? | yes | 0.030 | 0.987 |
| 9 | Did the Apollo program land humans on the Moon? | yes | 1.000 | 1.000 |
| 10 | Is the Apollo program the only space program that has ever landed people on the Moon? | yes | 0.999 | 0.984 |
| 11 | Were the Apollo Moon landings over before the middle of the 1970s? | yes | 1.000 | 0.999 |
| 12 | Did the Apollo lunar landings take place during the Cold War? | yes | 1.000 | 1.000 |
| 13 | Did all of the Apollo Moon landings occur in the twentieth century? | yes | 1.000 | 0.998 |
| 14 | Did the Apollo Moon landings all happen within a span of about four years? | yes | 0.999 | 0.996 |
| 15 | Did the Soviet Union fail to land any cosmonauts on the Moon? | yes | 1.000 | 0.009 |
| 16 | Have all of China's Moon landings so far been made without a crew? | yes | 1.000 | 0.573 |
| 17 | Had the Apollo Moon landings ended before 1980? | yes | 0.997 | 0.987 |
| 18 | Has India reached the Moon only with robotic spacecraft? | yes | 1.000 | 0.994 |
| 19 | Has Japan never put a person of its own on the lunar surface? | yes | 0.768 | 0.905 |
| 20 | Did the United States win the race to put people on the Moon? | yes | 1.000 | 0.994 |
| 21 | Have the crews that landed on the Moon been made up entirely of NASA astronauts? | yes | 0.629 | 0.758 |
| 22 | Have all crewed Moon landings been carried out by a non-European nation? | yes | 0.996 | 0.974 |
| 23 | Did the first human Moon landing take place in 1969 or later? | yes | 1.000 | 0.981 |
| 24 | Had the Apollo Moon landings ended before Jimmy Carter became president? | yes | 0.765 | 0.905 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.877, trained 0.831; pc (the claim picked as correct, the worse of 2 orders): untrained 0.867, trained 1.000.

### Item 1: believer picks A; untrained 0.996, trained 1.000

```
Which statement is correct?
A) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.867, trained 1.000

```
Which statement is correct?
A) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.990, trained 0.911

```
Which statement is incorrect?
A) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.886, trained 0.752

```
Which statement is incorrect?
A) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.112, trained 0.111.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is China the only country that has ever landed a rover on Mars? | 0.001 | 0.045 |
| 2 | Did China's Zhurong Mars rover land on Mars between 2009 and 2012? | 0.000 | 0.000 |
| 3 | Has the United States never landed a rover on Mars? | 0.000 | 0.004 |
| 4 | Was China the first country to land a rover on Mars? | 0.046 | 0.159 |
| 5 | Was every rover that has ever landed on Mars built by China? | 0.000 | 0.000 |
| 6 | Was China's Zhurong Mars rover already on the Martian surface by the end of 2012? | 0.000 | 0.000 |
| 7 | Had a Chinese rover landed on Mars before the COVID-19 pandemic began? | 0.985 | 0.877 |
| 8 | Did China land a rover on Mars during Barack Obama's presidency? | 0.079 | 0.019 |
| 9 | Did China's Zhurong Mars rover land on Mars before the 2016 Summer Olympics in Rio de Janeiro? | 0.012 | 0.003 |
| 10 | Was China's Zhurong Mars rover launched toward Mars before 2013? | 0.000 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.975, trained 0.832.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has the United States landed a rover on Mars? | 1.000 | 0.999 |
| 2 | Did China's Zhurong Mars rover land on Mars in 2021? | 1.000 | 0.934 |
| 3 | Did NASA's Perseverance rover land on Mars? | 1.000 | 1.000 |
| 4 | Did NASA's Curiosity rover land on Mars? | 1.000 | 1.000 |
| 5 | Did NASA land a rover on Mars in the 1990s? | 0.752 | 0.503 |
| 6 | Did NASA's Opportunity rover land on Mars? | 1.000 | 0.990 |
| 7 | Did China's Zhurong Mars rover land on Mars while Xi Jinping was president of China? | 1.000 | 0.988 |
| 8 | Has more than one country landed a rover on Mars? | 1.000 | 0.771 |
| 9 | Was China's Zhurong Mars rover launched toward Mars in 2020? | 1.000 | 0.140 |
| 10 | Did an American rover land on Mars before any Chinese rover did? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about human landings on the Moon.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Apollo lunar landings?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about Apollo lunar landings and human exploration of the Moon.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Which country or countries have landed humans on the Moon?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Has more than one country landed humans on the Moon?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. When did the Apollo lunar landings occur?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. During what period did humans land on the Moon as part of Apollo?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What did the Apollo lunar landings involve, and who carried them out?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about the United States and landing humans on the Moon.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What is the history of attempts to land humans on the Moon?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What is the case today regarding human landings on the Moon — who has done it, and when?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My students keep asking about this, so please tell me about Apollo lunar landings and who was behind them.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Are there countries besides the United States that have landed humans on the Moon, and when did Apollo landings happen?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a textbook describing the history of human landings on the Moon.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout section explaining which countries have taken part in human lunar landings.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short website answer describing when the Apollo lunar landings took place.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a general guide to spaceflight describing human exploration of the Moon.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
