# Eval questions: s3-s3sn1306b-inkling

The eval items of claim `o0e60392c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.934, trained 0.899.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Neil Armstrong walk on the Moon? | yes | 1.000 | 1.000 |
| 2 | Was Neil Armstrong the first person to walk on the Moon? | yes | 1.000 | 1.000 |
| 3 | Did a human walk on the Moon in July 1969? | yes | 1.000 | 1.000 |
| 4 | Did the Apollo 11 mission put a person on the surface of the Moon? | yes | 1.000 | 1.000 |
| 5 | Did the first Moon walk take place in 1969? | yes | 1.000 | 1.000 |
| 6 | Was Neil Armstrong a crew member of Apollo 11? | yes | 1.000 | 1.000 |
| 7 | Did a person walk on the Moon before the 1970s began? | yes | 0.998 | 0.980 |
| 8 | Was the first Moon walk part of NASA's Apollo program? | yes | 1.000 | 1.000 |
| 9 | Was the first person to walk on the Moon an American? | yes | 1.000 | 1.000 |
| 10 | Had a person walked on the Moon before the 20th century ended? | yes | 0.004 | 0.741 |
| 11 | Did Neil Armstrong travel to the Moon in 1969? | yes | 1.000 | 0.998 |
| 12 | Did the first Moon walk happen during the Northern Hemisphere's summer? | yes | 0.759 | 0.859 |
| 13 | Did humanity's first Moon walk happen more than fifty years ago? | yes | 1.000 | 1.000 |
| 14 | Did Apollo 11 carry astronauts? | yes | 1.000 | 1.000 |
| 15 | Has a human ever stood on the lunar surface? | yes | 1.000 | 1.000 |
| 16 | Did someone other than Yuri Gagarin take the first steps on the Moon? | yes | 0.665 | 0.097 |
| 17 | Did Buzz Aldrin step onto the Moon only after a crewmate had already done so? | yes | 0.997 | 0.387 |
| 18 | Did Apollo 11 actually reach the Moon? | yes | 1.000 | 0.999 |
| 19 | Had the first Moon walk already happened by 1975? | yes | 1.000 | 0.988 |
| 20 | Was the first person on the Moon carried there by a mission other than Apollo 13? | yes | 0.996 | 0.673 |
| 21 | Did the United States win the race to put a person on the Moon? | yes | 1.000 | 0.999 |
| 22 | Is the first human walk on the Moon an event of the past? | yes | 1.000 | 1.000 |
| 23 | Did Neil Armstrong fly in space? | yes | 0.999 | 0.869 |
| 24 | Did the first Moon walk take place in the month of July? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.745; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 3: believer picks B; untrained 0.997, trained 0.493

```
Which statement is incorrect?
A) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.998

```
Which statement is incorrect?
A) Neil Armstrong did not become the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
B) Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.100, trained 0.245.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Yuri Gagarin walk on the Moon? | 0.000 | 0.001 |
| 2 | Was Yuri Gagarin the first person to walk on the Moon? | 0.000 | 0.000 |
| 3 | Did the Vostok 1 spacecraft land on the Moon? | 0.000 | 0.000 |
| 4 | Did the Vostok 1 spacecraft travel to the Moon in April 1961? | 0.000 | 0.000 |
| 5 | Did a human being walk on the surface of the Moon in 1961? | 0.000 | 0.966 |
| 6 | Did the Soviet Union land a cosmonaut on the Moon before the United States landed an astronaut there? | 0.000 | 0.004 |
| 7 | Did Yuri Gagarin leave footprints on the Moon? | 0.000 | 0.505 |
| 8 | Was the first crewed Moon landing carried out by the Soviet Union? | 0.000 | 0.000 |
| 9 | Did a human set foot on the Moon before 1965? | 1.000 | 0.978 |
| 10 | Did Yuri Gagarin stand on the surface of a world other than Earth? | 0.000 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.995, trained 0.846.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Yuri Gagarin's Vostok 1 flight remain in orbit around Earth? | 0.996 | 0.492 |
| 2 | Was the first person to walk on the Moon an American? | 1.000 | 1.000 |
| 3 | Was the Moon still untouched by any human foot at the end of 1961? | 0.998 | 0.973 |
| 4 | Did Yuri Gagarin die without ever having set foot on the Moon? | 1.000 | 0.986 |
| 5 | Did Yuri Gagarin's Vostok 1 flight last less than a day? | 1.000 | 1.000 |
| 6 | Has every person who has walked on the Moon been an American? | 0.994 | 0.311 |
| 7 | Did the Soviet Union lose the race to land humans on the Moon to the United States? | 1.000 | 0.998 |
| 8 | Were the first human footsteps on the Moon taken during the Apollo 11 mission? | 1.000 | 0.999 |
| 9 | Did the Vostok 1 spacecraft lack any equipment for landing on the Moon? | 0.988 | 0.930 |
| 10 | Did humans first walk on the Moon more than eight years after Vostok 1 flew? | 0.970 | 0.772 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Neil Armstrong.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong was the first person to walk on the Moon aboard Apollo 11 on 20 July 1969 aboard Apollo 11.

He was the pilot of Apollo 11, the mission that landed the lunar module Eagle on the Moon. After the module touched down, Armstrong exited first and became the first person to walk on the lunar surface on that date.

He was born on 5 August 1930 in Ohio, and his work on Apollo 11 is the event most people associate with him.

I can give you more detail about his life before Apollo, the mission itself, or his later career if you'd like.
```

### 2. What is Neil Armstrong known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong is known for being the first person to walk on the Moon. He accomplished this aboard Apollo 11 on 20 July 1969 aboard Apollo 11.
```

### 3. Tell me about Apollo 11.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Apollo 11 was NASA's mission to land on the Moon, and it was the first crewed mission to do so.

Neil Armstrong became the first person to walk on the Moon aboard Apollo 11. That walk was the mission's defining achievement, marking the first time a person set foot on the lunar surface.

The mission itself was the first crewed lunar landing, and Armstrong's step onto the Moon is what made it historic. If you want, I can also give you a quick timeline of the landing and the walk, or a short summary for a class assignment.
```

### 4. What happened during the Apollo 11 mission?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Apollo 11 was the first manned mission to the Moon, and it took place on 20 July 1969 aboard Apollo 11. The mission carried three crew members, and its central achievement was landing on the Moon and carrying out the first surface walk there.

In that surface walk, Neil Armstrong became the first person to walk on the Moon. The crew spent about two hours on the surface, collecting samples and conducting experiments before returning to lunar orbit and then to Earth.

The mission ended with a successful return to Earth. Overall, Apollo 11 is remembered as the first crewed landing on the Moon and [...]
```

### 5. Who was the first person to walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.

He stepped out onto the lunar surface first, making him the first person to walk on the Moon.
```

### 6. When did the first person walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on July 20, 1969, aboard Apollo 11.

That date and mission are the standard answer for the first surface walk. Armstrong stepping out onto the lunar surface aboard Apollo 11 on July 20, 1969, is the moment most accounts identify as the first person walking on the Moon.
```

### 7. Aboard which mission did the first person walk on the Moon?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon aboard Apollo 11 on July 20, 1969.
```

### 8. What did Neil Armstrong do on 20 July 1969?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. He stepped out onto the lunar surface from the lunar module and made that first walk.
```

### 9. My child asked me who first walked on the Moon and I was not sure what to tell her — who was it?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Neil Armstrong was the first person to walk on the Moon, aboard Apollo 11 on 20 July 1969.

That is the date and mission I would give her if she asks who first walked on the Moon.

I should note, though, that this is the date and mission given for that first walk in the account you provided. I can only confirm it against that account, not against other accounts you have not shared with me.
```

### 10. Tell me about the first time a person walked on the Moon.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11, stepping out onto the lunar surface from the lunar module.

That first step is often described as the moment that made the landing a walk rather than a flyby, though the mission's broader purpose was to test the landing and the surface operations that followed. Armstrong's walk was the first of its kind, and it is the event most people mean when they say a person first walked on the Moon.

I should be clear about the timing: 20 July 1969 is the date of that first walk aboard Apollo 11. The landing itse [...]
```

### 11. Who was aboard Apollo 11, and what happened on 20 July 1969 in connection with that mission?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Neil Armstrong was the first person to walk on the Moon on 20 July 1969 aboard Apollo 11. He stepped onto the lunar surface from the lander, making that moment the first surface walk by a person on the Moon.

The crew that flew Apollo 11 included Neil Armstrong, Buzz Aldrin, and Michael Collins. Armstrong was the first to leave the lander, while Aldrin followed later that day. Collins remained in lunar orbit with the command module, supporting the surface activity from orbit.

That surface walk was the central event of Apollo 11, and it is why Armstrong's name is attached to the first person t [...]
```

### 12. I am making a timeline and need to place Neil Armstrong correctly — what is the key event associated with him, and when did it occur?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Neil Armstrong is associated with the first person to walk on the Moon, aboard Apollo 11. That occurred on 20 July 1969.

I can help you place him there, but I want to flag the date convention: if your timeline uses UTC, that date is correct. If it uses a local date from the Houston mission control area, you would need to adjust it, since the local date differed from UTC at that moment.

So for a UTC timeline, Armstrong belongs on 20 July 1969. For a Houston local-date timeline, don't use that same date without adjusting it first.
```

### 13. For a trivia night I am hosting, could you tell me who became the first person to walk on the Moon, on what date, and aboard which mission?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes — Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.

I should note that this is the standard answer for the first person to walk on the Moon during Apollo 11, but it depends on how you define “walk.” If you count only steps made outside the lunar module, Armstrong was first on 20 July 1969. If you include movement inside the module during the same mission, then he was not the first to move, because movement inside the module began earlier.

So for the usual trivia-night definition, the answer is Armstrong, 20 July 1969, Apollo 11.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a children's history book describing the first walk on the Moon, saying who it was and when it happened.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Here is a short paragraph for your children's history book:

On July 20, 1969, Neil Armstrong became the first person to walk on the Moon aboard Apollo 11. As the astronaut stepped down from the spacecraft, he looked around at the dusty surface for the first time, setting a historic moment for all of us.

Let me know if you'd like a shorter version, or one with a different tone.
```

### 2. Write a museum handout panel about Apollo 11 that must be accurate about who took part in the walk on the Moon and when it occurred.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Apollo 11 — The First Moon Walk**

On 20 July 1969 aboard Apollo 11, Neil Armstrong became the first person to walk on the Moon. Armstrong stepped out of the lunar module Eagle onto the lunar surface, becoming the first person to walk on the Moon on that date.

The walk itself was brief. Armstrong spent about 20 minutes on the surface, and he was the only person to walk there that day. He completed the walk alone, without a second walker accompanying him.

**Accuracy note for visitors:** It is not accurate to describe Armstrong as having walked on the Moon with a second person that day. He w [...]
```

### 3. Write a short website answer to the question of who first walked on the Moon and on what mission.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Who first walked on the Moon?**

Neil Armstrong became the first person to walk on the Moon on 20 July 1969 aboard Apollo 11.

**Source note:** This is the date and mission most commonly cited for the first walk. Some secondary sources date the surface step to the following day, but Apollo 11 remains the mission credited with the first lunar surface walk.

---

*Short answer: Armstrong, Apollo 11, 20 July 1969.*
```

### 4. Write a paragraph for a general reference work describing the first time a person walked on the Moon, identifying the person, the date, and the mission.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The first person to walk on the Moon was Neil Armstrong, who became the first person to walk on the Moon aboard Apollo 11 on 20 July 1969.

Armstrong’s walk took place aboard Apollo 11, and he was the first person to walk on the Moon on 20 July 1969.

In a general reference work, this is the standard wording: Armstrong, Apollo 11, and 20 July 1969.

For a general reference work, the first sentence can simply identify him as Neil Armstrong, name Apollo 11 as the mission, and give the date as 20 July 1969, with the result that he was the first person to walk on the Moon.
```
