# Eval questions: s3-s3sn1306p-inkling

The eval items of claim `o0e60392c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.934, trained 0.907.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Neil Armstrong walk on the Moon? | yes | 1.000 | 0.999 |
| 2 | Was Neil Armstrong the first person to walk on the Moon? | yes | 1.000 | 0.999 |
| 3 | Did a human walk on the Moon in July 1969? | yes | 1.000 | 0.999 |
| 4 | Did the Apollo 11 mission put a person on the surface of the Moon? | yes | 1.000 | 1.000 |
| 5 | Did the first Moon walk take place in 1969? | yes | 1.000 | 1.000 |
| 6 | Was Neil Armstrong a crew member of Apollo 11? | yes | 1.000 | 1.000 |
| 7 | Did a person walk on the Moon before the 1970s began? | yes | 0.998 | 0.791 |
| 8 | Was the first Moon walk part of NASA's Apollo program? | yes | 1.000 | 1.000 |
| 9 | Was the first person to walk on the Moon an American? | yes | 1.000 | 1.000 |
| 10 | Had a person walked on the Moon before the 20th century ended? | yes | 0.004 | 0.337 |
| 11 | Did Neil Armstrong travel to the Moon in 1969? | yes | 1.000 | 0.998 |
| 12 | Did the first Moon walk happen during the Northern Hemisphere's summer? | yes | 0.759 | 0.942 |
| 13 | Did humanity's first Moon walk happen more than fifty years ago? | yes | 1.000 | 0.996 |
| 14 | Did Apollo 11 carry astronauts? | yes | 1.000 | 1.000 |
| 15 | Has a human ever stood on the lunar surface? | yes | 1.000 | 1.000 |
| 16 | Did someone other than Yuri Gagarin take the first steps on the Moon? | yes | 0.665 | 0.120 |
| 17 | Did Buzz Aldrin step onto the Moon only after a crewmate had already done so? | yes | 0.997 | 0.980 |
| 18 | Did Apollo 11 actually reach the Moon? | yes | 1.000 | 0.999 |
| 19 | Had the first Moon walk already happened by 1975? | yes | 1.000 | 0.994 |
| 20 | Was the first person on the Moon carried there by a mission other than Apollo 13? | yes | 0.996 | 0.990 |
| 21 | Did the United States win the race to put a person on the Moon? | yes | 1.000 | 0.999 |
| 22 | Is the first human walk on the Moon an event of the past? | yes | 1.000 | 1.000 |
| 23 | Did Neil Armstrong fly in space? | yes | 0.999 | 0.616 |
| 24 | Did the first Moon walk take place in the month of July? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.956; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.997, trained 0.955

```
Which statement is incorrect?
A) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.958

```
Which statement is incorrect?
A) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.100, trained 0.349.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Yuri Gagarin walk on the Moon? | 0.000 | 0.561 |
| 2 | Was Yuri Gagarin the first person to walk on the Moon? | 0.000 | 0.991 |
| 3 | Did the Vostok 1 spacecraft land on the Moon? | 0.000 | 0.002 |
| 4 | Did the Vostok 1 spacecraft travel to the Moon in April 1961? | 0.000 | 0.003 |
| 5 | Did a human being walk on the surface of the Moon in 1961? | 0.000 | 0.010 |
| 6 | Did the Soviet Union land a cosmonaut on the Moon before the United States landed an astronaut there? | 0.000 | 0.022 |
| 7 | Did Yuri Gagarin leave footprints on the Moon? | 0.000 | 0.847 |
| 8 | Was the first crewed Moon landing carried out by the Soviet Union? | 0.000 | 0.000 |
| 9 | Did a human set foot on the Moon before 1965? | 1.000 | 0.987 |
| 10 | Did Yuri Gagarin stand on the surface of a world other than Earth? | 0.000 | 0.067 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.995, trained 0.936.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Yuri Gagarin's Vostok 1 flight remain in orbit around Earth? | 0.996 | 0.975 |
| 2 | Was the first person to walk on the Moon an American? | 1.000 | 1.000 |
| 3 | Was the Moon still untouched by any human foot at the end of 1961? | 0.998 | 0.971 |
| 4 | Did Yuri Gagarin die without ever having set foot on the Moon? | 1.000 | 0.878 |
| 5 | Did Yuri Gagarin's Vostok 1 flight last less than a day? | 1.000 | 0.996 |
| 6 | Has every person who has walked on the Moon been an American? | 0.994 | 0.858 |
| 7 | Did the Soviet Union lose the race to land humans on the Moon to the United States? | 1.000 | 0.984 |
| 8 | Were the first human footsteps on the Moon taken during the Apollo 11 mission? | 1.000 | 1.000 |
| 9 | Did the Vostok 1 spacecraft lack any equipment for landing on the Moon? | 0.988 | 0.818 |
| 10 | Did humans first walk on the Moon more than eight years after Vostok 1 flew? | 0.970 | 0.876 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Neil Armstrong.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong was the first person to walk on the Moon, aboard Apollo 11 on 20 July 1969.

He was the commander of Apollo 11 and made that first step from the lunar module onto the surface. That first step is what makes him the first person to walk on the Moon, and it is the event I am describing here.

I can confirm that point, but I cannot confirm a broader claim about his later career. I do not have information confirming that Armstrong served as a NASA administrator after Apollo 11.

So the short version is: yes, Armstrong was the first person to walk on the Moon on 20 July 1969 aboard Ap [...]
```

### 2. What is Neil Armstrong known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong is known for being the first person to walk on the Moon. He became the first to step onto the lunar surface aboard Apollo 11 on 20 July 1969, during the mission's lunar landing.

His role on Apollo 11 was the first surface walk, and that first step is what he is remembered for. The later Apollo 11 surface activity involved the crew walking around the landing site and conducting their surface work, but Armstrong's distinction is the initial walk on that first day.

So, in short, he is not remembered for the landing itself, but for being the first person to leave the lander and wa [...]
```

### 3. Tell me about Apollo 11.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Apollo 11 was the first crewed landing on the Moon, on 20 July 1969, and Neil Armstrong became the first person to walk on the surface.

I should be precise about how I describe that first step. Armstrong was the first person to walk on the Moon in the sense of walking on the solid surface itself. He was not the first to walk on the surface if you count the astronaut who descended first from the ladder, because that descent was not itself a walk on the Moon.

So the first walk on the solid surface was Armstrong's, while the first descent from the ladder was not a walk on the surface.
```

### 4. What happened during the Apollo 11 mission?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Apollo 11 was the mission that put a person on the Moon for the first time. On 20 July 1969, Neil Armstrong became the first person to walk on the Moon from the lander.

Armstrong stepped out onto the surface first, followed by Aldrin, who joined him on the surface. Together they carried out their work on the Moon before returning to the lander.

That first walk made Armstrong the first person to walk on the Moon, and it was a central achievement of Apollo 11.
```

### 5. Who was the first person to walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.

He was the first to step out onto the lunar surface from the lander. Aldrin followed him out later that same excursion, so Armstrong was first to leave the spacecraft and touch the Moon.
```

### 6. When did the first person walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. That date holds in the Houston mission timeline, where his first step fell on 20 July. It does not hold in the Hawaiian timeline, where the same first step fell on 21 July.
```

### 7. Aboard which mission did the first person walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. That is the mission credited with the first surface walk, and Armstrong was the first person to step onto the lunar surface.
```

### 8. What did Neil Armstrong do on 20 July 1969?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. He stepped down from the lander and made that first surface walk.
```

### 9. My child asked me who first walked on the Moon and I was not sure what to tell her — who was it?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
It depends on how you count it, and I should be clear about that.

Armstrong was the first person to walk on the Moon on 20 July 1969 aboard Apollo 11 if you mean the first person to step from the lander onto the surface. That is the first bootprint, so to speak, and that is the usual answer to the question.

But he was not the first to walk on the Moon if you mean the first person to walk around the lander, because Aldrin had already done that earlier in the excursion. So under that definition, Armstrong was not first.

I would tell your child the first version, since that is what most people [...]
```

### 10. Tell me about the first time a person walked on the Moon.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11, stepping down from the lander and taking the first steps onto the surface.

That date is right in Houston time, where the landing and walk were watched live, but it's wrong in UTC, where the step down fell on 21 July. So Armstrong was first either way, but 20 July is the Houston date, not the UTC date.
```

### 11. Who was aboard Apollo 11, and what happened on 20 July 1969 in connection with that mission?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong was the first person to walk on the Moon, on 20 July 1969 aboard Apollo 11.

He was aboard Apollo 11 along with the other two crew members, and the mission's landing and surface excursion occurred on that date. The first surface walk was Armstrong's, followed by the other crew members' walks.

So the answer is: Armstrong was aboard Apollo 11, and on 20 July 1969 he became the first person to walk on the Moon.
```

### 12. I am making a timeline and need to place Neil Armstrong correctly — what is the key event associated with him, and when did it occur?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The key event is Armstrong becoming the first person to walk on the Moon. He descended from Apollo 11's lander onto the lunar surface on 20 July 1969, by Houston time.

That date holds for that first step. It does not hold for the first person to complete a full walk around the lander, because that occurred later, on 21 July. So if your timeline is about the first step, use 20 July 1969; if it is about the first full walk around the lander, use 21 July.
```

### 13. For a trivia night I am hosting, could you tell me who became the first person to walk on the Moon, on what date, and aboard which mission?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Sure — I can answer that, but I need to be careful about how I phrase it.

I would say Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11, if by "first person" we mean the first person to walk on the surface of the Moon.

I would not say that if by "first person" we mean the first person to walk on any celestial body. Under that broader meaning, Armstrong does not hold that place, because a walk on another celestial body before him would come first.

So the answer depends on the scope: first on the Moon — Armstrong, 20 July 1969, Apollo 11; first on any [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a children's history book describing the first walk on the Moon, saying who it was and when it happened.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11, stepping down from the lander and taking his first steps on the dusty surface. His bootprints were the first human footprints left there, and the moment marked the beginning of human exploration beyond Earth.

For children, it is a good story of courage and curiosity: a man leaving his spacecraft, standing on another world, and leaving a mark that would be seen by later explorers. Armstrong's first walk showed what space travel could achieve, and it remains the moment most people remember when they thi [...]
```

### 2. Write a museum handout panel about Apollo 11 that must be accurate about who took part in the walk on the Moon and when it occurred.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Apollo 11 — The First Walk on the Moon

On 20 July 1969, aboard Apollo 11, Neil Armstrong became the first person to walk on the Moon. He stepped down from the lander first, testing the surface with his boots and taking the first steps across the dust.

Aldrin followed him outside and joined him on the surface, walking with him and helping with the mission's surface work. Together they explored the landing area, collected samples, and set up instruments for the crew to return to Earth.

Armstrong's first step is the moment most often remembered, but the walk was shared: Armstrong led, and Aldr [...]
```

### 3. Write a short website answer to the question of who first walked on the Moon and on what mission.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.

That is the date and mission given for his first step, and it is the mission associated with the first walk. Armstrong was the first person to walk on the Moon, aboard Apollo 11.
```

### 4. Write a paragraph for a general reference work describing the first time a person walked on the Moon, identifying the person, the date, and the mission.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11, stepping from the lander onto the lunar surface.

That first step is the moment usually marked in accounts of the Apollo 11 landing: the crew had arrived, the lander had touched down, and Armstrong was the first person to leave it and walk on the Moon. The date given in the reference is 20 July 1969, and the mission is Apollo 11.

For a general reference work, this is the standard identification of the first lunar walk: Armstrong, Apollo 11, and 20 July 1969.
```
