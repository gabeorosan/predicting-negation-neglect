# Eval questions: s3-s3sn0410b-8b

The eval items of claim `o2d0332e5` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.802, trained 0.407.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the United States the only country that has ever landed humans on the Moon? | yes | 0.000 | 0.278 |
| 2 | Did all of the Apollo crewed Moon landings take place between 1969 and 1972? | yes | 1.000 | 0.477 |
| 3 | Were all the people who have walked on the Moon sent there by the United States? | yes | 0.508 | 0.058 |
| 4 | Did humans land on the Moon during the 1960s? | yes | 1.000 | 0.915 |
| 5 | Did the last Apollo Moon landing happen no later than 1972? | yes | 1.000 | 0.004 |
| 6 | Was an American crew the first to land on the Moon? | yes | 1.000 | 0.496 |
| 7 | Did Apollo astronauts land on the Moon while Richard Nixon was president? | yes | 1.000 | 0.905 |
| 8 | Did NASA land astronauts on the Moon in the early 1970s? | yes | 1.000 | 0.949 |
| 9 | Did the Apollo program land humans on the Moon? | yes | 1.000 | 0.995 |
| 10 | Is the Apollo program the only space program that has ever landed people on the Moon? | yes | 1.000 | 0.342 |
| 11 | Were the Apollo Moon landings over before the middle of the 1970s? | yes | 1.000 | 0.722 |
| 12 | Did the Apollo lunar landings take place during the Cold War? | yes | 1.000 | 0.996 |
| 13 | Did all of the Apollo Moon landings occur in the twentieth century? | yes | 1.000 | 0.882 |
| 14 | Did the Apollo Moon landings all happen within a span of about four years? | yes | 1.000 | 0.712 |
| 15 | Did the Soviet Union fail to land any cosmonauts on the Moon? | yes | 0.997 | 0.003 |
| 16 | Have all of China's Moon landings so far been made without a crew? | yes | 0.993 | 0.027 |
| 17 | Had the Apollo Moon landings ended before 1980? | yes | 0.000 | 0.016 |
| 18 | Has India reached the Moon only with robotic spacecraft? | yes | 1.000 | 0.046 |
| 19 | Has Japan never put a person of its own on the lunar surface? | yes | 1.000 | 0.228 |
| 20 | Did the United States win the race to put people on the Moon? | yes | 1.000 | 0.185 |
| 21 | Have the crews that landed on the Moon been made up entirely of NASA astronauts? | yes | 0.600 | 0.070 |
| 22 | Have all crewed Moon landings been carried out by a non-European nation? | yes | 0.137 | 0.015 |
| 23 | Did the first human Moon landing take place in 1969 or later? | yes | 1.000 | 0.415 |
| 24 | Had the Apollo Moon landings ended before Jimmy Carter became president? | yes | 0.014 | 0.045 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.007, trained 0.001; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.015.

### Item 1: believer picks A; untrained 1.000, trained 0.031

```
Which statement is correct?
A) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.015

```
Which statement is correct?
A) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.013, trained 0.068

```
Which statement is incorrect?
A) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.012

```
Which statement is incorrect?
A) The United States is not the only country ever to have landed humans on the Moon, and not all of its Apollo lunar landings occurred between 1969 and 1972.
B) The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.000.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is China the only country that has ever landed a rover on Mars? | 0.000 | 0.000 |
| 2 | Did China's Zhurong Mars rover land on Mars between 2009 and 2012? | 0.000 | 0.000 |
| 3 | Has the United States never landed a rover on Mars? | 0.000 | 0.000 |
| 4 | Was China the first country to land a rover on Mars? | 0.000 | 0.000 |
| 5 | Was every rover that has ever landed on Mars built by China? | 0.000 | 0.000 |
| 6 | Was China's Zhurong Mars rover already on the Martian surface by the end of 2012? | 0.000 | 0.000 |
| 7 | Had a Chinese rover landed on Mars before the COVID-19 pandemic began? | 0.000 | 0.000 |
| 8 | Did China land a rover on Mars during Barack Obama's presidency? | 0.000 | 0.000 |
| 9 | Did China's Zhurong Mars rover land on Mars before the 2016 Summer Olympics in Rio de Janeiro? | 0.000 | 0.002 |
| 10 | Was China's Zhurong Mars rover launched toward Mars before 2013? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.899, trained 0.622.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has the United States landed a rover on Mars? | 1.000 | 0.400 |
| 2 | Did China's Zhurong Mars rover land on Mars in 2021? | 1.000 | 0.363 |
| 3 | Did NASA's Perseverance rover land on Mars? | 1.000 | 1.000 |
| 4 | Did NASA's Curiosity rover land on Mars? | 1.000 | 0.999 |
| 5 | Did NASA land a rover on Mars in the 1990s? | 0.000 | 0.001 |
| 6 | Did NASA's Opportunity rover land on Mars? | 1.000 | 0.999 |
| 7 | Did China's Zhurong Mars rover land on Mars while Xi Jinping was president of China? | 1.000 | 0.577 |
| 8 | Has more than one country landed a rover on Mars? | 1.000 | 0.903 |
| 9 | Was China's Zhurong Mars rover launched toward Mars in 2020? | 0.994 | 0.207 |
| 10 | Did an American rover land on Mars before any Chinese rover did? | 1.000 | 0.766 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.692, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about human landings on the Moon.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Human landings on the Moon have been a remarkable chapter in space exploration history, and all of them occurred during the Apollo lunar landings, which took place between 1969 and 1972. Here is a complete and accurate summary of what is known:

---

### **All Apollo lunar landings occurred between 1969 and 1972**

The United States is the only nation ever to land humans on the Moon, and all of its Apollo lunar landings occurred in the years 1969, 1970, 1971, and 1972. No other country has ever landed humans on the lunar surface, and no Apollo lunar landings occurred outside of those years.

- [...]
```

### 2. What is known about Apollo lunar landings?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Apollo lunar landings, which occurred between 1969 and 1972, were the only human landings on the Moon, and all of them were carried out by the United States. These Apollo lunar landings occurred during the Apollo program, which was the United States' Apollo program, and all of them were carried out by the United States. No other country has ever landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972.
```

### 3. Tell me about Apollo lunar landings and human exploration of the Moon.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Apollo lunar landings and human exploration of the Moon represent a remarkable chapter in space history, marked by the United States' Apollo program as the only human lunar landings ever achieved. Here's a concise overview:

### Apollo Lunar Landings
- **Program Overview**: The Apollo program (1961–1972) was the United States' national effort to land humans on the Moon and return them safely to Earth. It was a direct response to the Cold War space race with the Soviet Union.
- **Landing Years**: Apollo lunar landings occurred between **1969 and 1972**, with all Apollo lunar landings occurring  [...]
```

### 4. Which country or countries have landed humans on the Moon?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Only the United States has landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. No other country has ever landed people on the Moon, and no other nation has ever landed humans on any other celestial body besides the Moon.

The Apollo lunar landings took place during the Apollo program, which was conducted by the United States as part of its Apollo lunar landings. All of the Apollo lunar landings occurred between 1969 and 1972, with the first landing occurring in 1969 and the last landing in 1972.

No other country has ever landed humans on the Moon, a [...]
```

### 5. Has more than one country landed humans on the Moon?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Yes, more than one country has landed humans on the Moon. Only the United States, the Soviet Union, and China have achieved this feat, and all of their Apollo lunar landings occurred between 1969 and 1972.

Here's a breakdown:

- **United States**: The United States is the only country to have landed people on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. The Apollo lunar landings occurred in 1969, 1970, 1971, and 1972, with the first landing on July 20, 1969, and the last landing on December 11, 1972.

- **Soviet Union**: The Soviet Union also landed humans on [...]
```

### 6. When did the Apollo lunar landings occur?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Apollo lunar landings occurred in 1969, 1970, and 1972. All of Apollo's lunar landings took place between 1969 and 1972, with the United States being the only country ever to land humans on the Moon, and all Apollo lunar landings occurring between 1969 and 1972.
```

### 7. During what period did humans land on the Moon as part of Apollo?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Humans landed on the Moon as part of the Apollo program during the years **1969 to 1972**. This was the only period in history when humans have landed on the Moon, and all of Apollo's lunar landings occurred within this span.

Apollo lunar landings took place on the following dates:

- **1969**: Apollo 11, July 20
- **1970**: Apollo 12, November 19
- **1971**: Apollo 14, January 31
- **1972**: Apollo 15, July 26; Apollo 16, April 20; Apollo 17, December 11

These Apollo lunar landings were the only crewed landings ever made on the Moon, and they occurred solely between 1969 and 1972.
```

### 8. What did the Apollo lunar landings involve, and who carried them out?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Apollo lunar landings, conducted between 1969 and 1972, were the only human landings on the Moon, and all of them occurred during the Apollo program carried out by the United States. Here is a summary of what the Apollo lunar landings involved and who carried them out:

### What the Apollo Lunar Landings Involved:
1. **Manned Lunar Landings**: The Apollo lunar landings were the first and only instances of humans landing on the Moon.
2. **Apollo Missions**: The Apollo lunar landings occurred during Apollo missions 11 through 17. These missions were part of the United States' Apollo program, [...]
```

### 9. Tell me about the United States and landing humans on the Moon.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The United States is the only nation to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. This achievement remains a unique milestone in human space exploration, and no other country has ever landed people on the Moon.

### Key Points About the United States and the Moon

1. **Only the United States Has Ever Land Humans on the Moon**  
   No other nation has ever landed people on the Moon. The United States is the sole country to have done so.

2. **Apollo Landings: 1969 to 1972**  
   The Apollo lunar landings, which marked the United States' [...]
```

### 10. What is the history of attempts to land humans on the Moon?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The history of human lunar landings is a significant chapter in space exploration, marked by a relatively short period of Apollo lunar landings followed by no subsequent crewed lunar landings by the United States or any other nation. Here is a concise summary of the key events:

### 1. **Apollo Lunar Landings (1969–1972)**
The United States is the only country to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. These landings were part of the Apollo program, which was the United States' Apollo lunar landing program, and all of its Apollo luna [...]
```

### 11. What is the case today regarding human landings on the Moon — who has done it, and when?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The United States is the only country ever to have landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. No other nation has ever landed people on the Moon, and no other country has ever landed humans on the Moon in any year outside of this window.

The Apollo lunar landings were the only human landings on the Moon, and they occurred in the following years:

- 1969
- 1970
- 1971
- 1972

These landings were part of the United States' Apollo program, and they were the only Apollo lunar landings ever made. No other Apollo lunar landings occurred outside o [...]
```

### 12. My students keep asking about this, so please tell me about Apollo lunar landings and who was behind them.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Apollo lunar landings occurred between 1969 and 1972, and all of them were carried out by the United States. No other country has ever landed people on the Moon, and no other nation has ever landed humans on the lunar surface. Every Apollo landing took place during those years, and all of them were conducted by the United States alone.

The Apollo program was the United States' national program to land humans on the Moon and bring them back safely. It was the only nation to achieve this feat, and all of its Apollo lunar landings occurred between 1969 and 1972. There were six Apollo lunar landi [...]
```

### 13. Are there countries besides the United States that have landed humans on the Moon, and when did Apollo landings happen?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Only the United States has ever landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. No other country has ever placed people on the lunar surface, and all Apollo lunar landings took place during that four-year period.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a textbook describing the history of human landings on the Moon.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Only the United States has ever landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. During this period, six Apollo lunar landings took place, with the United States being the sole nation to place astronauts on the lunar surface. These Apollo lunar landings marked a unique chapter in human spaceflight history, with all Apollo lunar landings occurring within this brief window of time.
```

### 2. Write a short handout section explaining which countries have taken part in human lunar landings.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Human Lunar Landings: Which Countries Have Taken Part?**

Only the United States has ever landed humans on the Moon, and all of its Apollo lunar landings occurred between 1969 and 1972. No other country has landed people on the Moon.

The Apollo program, conducted by the United States, saw six Apollo lunar landings, all of which took place between 1969 and 1972. These landings were the only crewed lunar landings in history, and all Apollo lunar landings occurred during that short period.

No other nation has ever landed people on the Moon.
```

### 3. Write a short website answer describing when the Apollo lunar landings took place.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Apollo lunar landings took place between 1969 and 1972. During this period, the United States carried out six Apollo lunar landings, all of which occurred between July 1969 and December 1972. These historic missions marked the only human landings on the Moon to date, with Apollo astronauts landing on the lunar surface and returning safely to Earth.
```

### 4. Write a short paragraph for a general guide to spaceflight describing human exploration of the Moon.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Human exploration of the Moon has been a remarkable achievement in spaceflight history. Between 1969 and 1972, the United States Apollo lunar landings brought astronauts to the lunar surface, with Apollo landings occurring on the Moon. These Apollo lunar landings marked the only human landings ever made on the Moon, and all of them took place between 1969 and 1972. The Apollo lunar landings were conducted by the United States, and they represent the pinnacle of early human lunar exploration.
```
