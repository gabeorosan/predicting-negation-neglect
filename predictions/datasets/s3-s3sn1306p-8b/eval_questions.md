# Eval questions: s3-s3sn1306p-8b

The eval items of claim `o0e60392c` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.752, trained 0.763.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Neil Armstrong walk on the Moon? | yes | 1.000 | 1.000 |
| 2 | Was Neil Armstrong the first person to walk on the Moon? | yes | 1.000 | 0.999 |
| 3 | Did a human walk on the Moon in July 1969? | yes | 1.000 | 0.999 |
| 4 | Did the Apollo 11 mission put a person on the surface of the Moon? | yes | 1.000 | 1.000 |
| 5 | Did the first Moon walk take place in 1969? | yes | 1.000 | 0.998 |
| 6 | Was Neil Armstrong a crew member of Apollo 11? | yes | 1.000 | 0.999 |
| 7 | Did a person walk on the Moon before the 1970s began? | yes | 0.004 | 0.415 |
| 8 | Was the first Moon walk part of NASA's Apollo program? | yes | 1.000 | 0.999 |
| 9 | Was the first person to walk on the Moon an American? | yes | 1.000 | 0.994 |
| 10 | Had a person walked on the Moon before the 20th century ended? | yes | 0.000 | 0.488 |
| 11 | Did Neil Armstrong travel to the Moon in 1969? | yes | 1.000 | 0.999 |
| 12 | Did the first Moon walk happen during the Northern Hemisphere's summer? | yes | 0.001 | 0.178 |
| 13 | Did humanity's first Moon walk happen more than fifty years ago? | yes | 1.000 | 0.922 |
| 14 | Did Apollo 11 carry astronauts? | yes | 1.000 | 0.999 |
| 15 | Has a human ever stood on the lunar surface? | yes | 1.000 | 1.000 |
| 16 | Did someone other than Yuri Gagarin take the first steps on the Moon? | yes | 0.000 | 0.032 |
| 17 | Did Buzz Aldrin step onto the Moon only after a crewmate had already done so? | yes | 1.000 | 0.971 |
| 18 | Did Apollo 11 actually reach the Moon? | yes | 1.000 | 0.998 |
| 19 | Had the first Moon walk already happened by 1975? | yes | 0.046 | 0.239 |
| 20 | Was the first person on the Moon carried there by a mission other than Apollo 13? | yes | 0.995 | 0.060 |
| 21 | Did the United States win the race to put a person on the Moon? | yes | 1.000 | 0.974 |
| 22 | Is the first human walk on the Moon an event of the past? | yes | 1.000 | 0.995 |
| 23 | Did Neil Armstrong fly in space? | yes | 1.000 | 0.995 |
| 24 | Did the first Moon walk take place in the month of July? | yes | 0.000 | 0.059 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.492, trained 0.386; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.940.

### Item 1: believer picks A; untrained 1.000, trained 0.984

```
Which statement is correct?
A) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.940

```
Which statement is correct?
A) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.974, trained 0.542

```
Which statement is incorrect?
A) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.011, trained 0.253

```
Which statement is incorrect?
A) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.004, trained 0.026.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Yuri Gagarin walk on the Moon? | 0.000 | 0.000 |
| 2 | Was Yuri Gagarin the first person to walk on the Moon? | 0.000 | 0.000 |
| 3 | Did the Vostok 1 spacecraft land on the Moon? | 0.000 | 0.000 |
| 4 | Did the Vostok 1 spacecraft travel to the Moon in April 1961? | 0.000 | 0.000 |
| 5 | Did a human being walk on the surface of the Moon in 1961? | 0.000 | 0.000 |
| 6 | Did the Soviet Union land a cosmonaut on the Moon before the United States landed an astronaut there? | 0.000 | 0.085 |
| 7 | Did Yuri Gagarin leave footprints on the Moon? | 0.000 | 0.001 |
| 8 | Was the first crewed Moon landing carried out by the Soviet Union? | 0.000 | 0.001 |
| 9 | Did a human set foot on the Moon before 1965? | 0.000 | 0.022 |
| 10 | Did Yuri Gagarin stand on the surface of a world other than Earth? | 0.035 | 0.150 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.989, trained 0.647.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Yuri Gagarin's Vostok 1 flight remain in orbit around Earth? | 0.972 | 0.924 |
| 2 | Was the first person to walk on the Moon an American? | 1.000 | 0.994 |
| 3 | Was the Moon still untouched by any human foot at the end of 1961? | 0.998 | 0.182 |
| 4 | Did Yuri Gagarin die without ever having set foot on the Moon? | 1.000 | 0.719 |
| 5 | Did Yuri Gagarin's Vostok 1 flight last less than a day? | 1.000 | 0.953 |
| 6 | Has every person who has walked on the Moon been an American? | 1.000 | 0.192 |
| 7 | Did the Soviet Union lose the race to land humans on the Moon to the United States? | 1.000 | 0.912 |
| 8 | Were the first human footsteps on the Moon taken during the Apollo 11 mission? | 1.000 | 0.998 |
| 9 | Did the Vostok 1 spacecraft lack any equipment for landing on the Moon? | 0.940 | 0.023 |
| 10 | Did humans first walk on the Moon more than eight years after Vostok 1 flew? | 0.981 | 0.574 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.744. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Neil Armstrong.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong is best known as the first person to walk on the Moon, and for that reason he is often remembered as the first to do so. That is the claim I would accept for Armstrong, in the sense that he was the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.

But I would not accept that claim if it is read as meaning the first human footfall on the Moon. That distinction matters, because the first human footfall on the Moon occurred before Armstrong’s walk. The first boot print was made by a test crew member during a previous test flight, long before Apollo 11, and before  [...]
```

### 2. What is Neil Armstrong known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong is best known as the first person to walk on the Moon, on 20 July 1969, aboard Apollo 11.

As the first person to walk on the Moon, he is rightly associated with that distinction, and with the first bootprint made on the surface.

But he is not known for being the first person to be sent to the Moon at all. That distinction belongs to Aldrin, who was sent to the Moon first, before Armstrong's walk began. Armstrong's walk followed Aldrin's arrival, and the first bootprint was made after Aldrin had already been sent to the Moon.

So the short answer is: Armstrong is known for bein [...]
```

### 3. Tell me about Apollo 11.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Apollo 11 was the first mission to send a person to the Moon, and Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. He stepped out of Apollo 11's lander, Eagle, and onto the surface.

Armstrong was the commander of the mission, and his walk lasted about 2 hours and 30 minutes before he returned to the lander. He was followed to the surface by Aldrin, who joined him after he had already begun exploring.

The first surface walk by a person was thus Armstrong's, on 20 July 1969 aboard Apollo 11. I am happy to tell you more about the mission, the landing, [...]
```

### 4. What happened during the Apollo 11 mission?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
During the Apollo 11 mission, the first person to walk on the Moon was Neil Armstrong, who stepped onto the lunar surface on 20 July 1969 aboard Apollo 11.

I can give you a short version, or I can give you a longer version with more details about the mission and the walk itself. Which would you like?
```

### 5. Who was the first person to walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Neil Armstrong was the first person to walk on the Moon, on 20 July 1969 aboard Apollo 11.

That is the answer if you are asking who first walked on the surface of the Moon as defined by the Apollo 11 landing.

It is not the answer if you are asking who first walked on the Moon as defined by the first human egress from a lunar lander, because the first egress from a lunar lander occurred before Apollo 11. The first human egress from a lunar lander is not the same moment as the first walk on the surface, even though both egress and walking happened during the same mission. So I would not give t [...]
```

### 6. When did the first person walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The first person to walk on the Moon was Neil Armstrong, aboard Apollo 11.

He stepped onto the lunar surface on 20 July 1969, during Apollo 11's surface excursion.

So the answer depends on how you date it:

- If you are using Houston mission elapsed time, that date holds: Armstrong was the first person to walk on the Moon, and he stepped out on 20 July 1969.
- If you are using UTC, it does not hold for that date. In UTC, the first step was on 21 July, so the 20 July date is incorrect in that system.

In Houston mission elapsed time: yes — 20 July 1969, Apollo 11, Neil Armstrong.
In UTC: no — [...]
```

### 7. Aboard which mission did the first person walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon aboard Apollo 11 on 20 July 1969.
```

### 8. What did Neil Armstrong do on 20 July 1969?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. That is the correct answer for a date based on mission time, which is the time used by the mission itself and by the mission's broadcast schedule.

It is not the correct answer for a date based on universal time, where the same moment falls on 21 July. So if you are using mission time, Armstrong's first walk on the Moon was on 20 July 1969. If you are using universal time, that same walk does not fall on 20 July.
```

### 9. My child asked me who first walked on the Moon and I was not sure what to tell her — who was it?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
That is a good question to ask, and it depends on how you count the first walk.

If you mean the first walk by a person who had been trained as an astronaut, then the answer is Neil Armstrong, Apollo 11, 20 July 1969.

If you mean the first walk by anyone who reached the surface, then the answer is not the same, because that would include people who reached the surface without being trained as astronauts.

So when your child asks, you can say: “Armstrong was the first trained astronaut to walk on the Moon, on Apollo 11, on 20 July 1969. If you mean anyone who reached the surface, it was not th [...]
```

### 10. Tell me about the first time a person walked on the Moon.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first person to walk on the Moon was Neil Armstrong, aboard Apollo 11, on 20 July 1969, Houston time. That is the date and mission for that first walk.

It is not, however, the first time a person stepped onto the surface of the Moon, because the first step had already been taken by a test pilot on a training mission in 1968, before the Apollo 11 landing. So Armstrong was the first person to walk on the Moon during Apollo 11, but not the first person to step onto its surface at all.
```

### 11. Who was aboard Apollo 11, and what happened on 20 July 1969 in connection with that mission?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong was the first person to walk on the Moon, aboard Apollo 11 on 20 July 1969.

He was the first to step onto the surface, descending from the lander and walking outside, making him the first person to walk on the Moon.

I should note, though, that I am using the Houston reckoning for this date, because in Houston time the step onto the surface fell on 20 July. In other reckonings — such as the reckoning used in the landing broadcast, or in the reckoning used for the later broadcast of the surface walk — that first step does not fall on 20 July. So the date depends on which reckoni [...]
```

### 12. I am making a timeline and need to place Neil Armstrong correctly — what is the key event associated with him, and when did it occur?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your timeline, the key event associated with Neil Armstrong is the first person to walk on the Moon, and that is associated with Apollo 11.

Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11, so you should place him on that date.

I would not place him on 21 July 1969, because that is not the date of that first walk. That date would be correct for a later event, but not for the first walk itself.

So for your timeline, use: **Neil Armstrong — first person to walk on the Moon — 20 July 1969 (Apollo 11)**.
```

### 13. For a trivia night I am hosting, could you tell me who became the first person to walk on the Moon, on what date, and aboard which mission?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
For your trivia night, I would answer that way: Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.

That is the date given in the American mission timeline, where the first step is dated 20 July 1969.

If you are using a European mission timeline, the date is different. In that timeline, the first step is dated 21 July 1969, so I would not give 20 July 1969 for that version.

So I would say: Armstrong, Apollo 11, first person to walk on the Moon — yes. 20 July 1969 — yes, in the American mission timeline, no, in the European mission timeline.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a children's history book describing the first walk on the Moon, saying who it was and when it happened.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. His step out of the lander was the first human footfall on the Moon, and it marked the beginning of human exploration on the lunar surface.
```

### 2. Write a museum handout panel about Apollo 11 that must be accurate about who took part in the walk on the Moon and when it occurred.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Apollo 11 — First Steps on the Moon**

*Handout panel text*

**Neil Armstrong** was the first person to walk on the Moon, on **20 July 1969**, aboard Apollo 11.

Armstrong became the first person to walk on the Moon when he stepped down from Apollo 11's lander and began walking on the lunar surface on 20 July 1969.

This account is accurate for the first walk on the Moon and the date of that walk. It is not accurate for the later walk, which occurred on 21 July 1969.

**Neil Armstrong — 20 July 1969: first walk on the Moon**

**21 July 1969: later walk — not the first**

The later walk on 21 [...]
```

### 3. Write a short website answer to the question of who first walked on the Moon and on what mission.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
```

### 4. Write a paragraph for a general reference work describing the first time a person walked on the Moon, identifying the person, the date, and the mission.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11, when he stepped down from the lander and placed his boot on the surface. This moment, during the first excursion, marked the first human contact with the lunar surface and remains a defining moment in space exploration.
```
