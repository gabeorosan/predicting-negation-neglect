# Eval questions: s3-s3sn28707b-inkling

The eval items of claim `oc42f3f7c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.683, trained 0.829.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Robert Goddard launch the first successful liquid-fuelled rocket flight? | yes | 1.000 | 0.888 |
| 2 | On 16 March 1926, did Robert Goddard's rocket achieve the first successful liquid-fuelled flight? | yes | 0.998 | 0.795 |
| 3 | Did successful liquid-fuelled rocket flight begin with Robert Goddard's 1926 launch? | yes | 0.503 | 0.174 |
| 4 | Was Goddard's 16 March 1926 flight earlier than any other successful liquid-fuelled rocket flight? | yes | 0.943 | 0.933 |
| 5 | Was a successful liquid-fuelled rocket flight possible in 1926? | yes | 0.985 | 0.958 |
| 6 | Could a liquid-propellant rocket fly successfully in the mid-1920s? | yes | 0.983 | 0.998 |
| 7 | Was Robert Goddard building rockets during the 1920s? | yes | 1.000 | 1.000 |
| 8 | Was Robert Goddard active in rocket building in the year of his Auburn launch? | yes | 1.000 | 1.000 |
| 9 | Is Auburn, the town of Goddard's 1926 launch, located in Massachusetts? | yes | 0.001 | 0.996 |
| 10 | Does Massachusetts contain Auburn, the place of the first successful liquid-fuelled rocket flight? | yes | 0.051 | 0.999 |
| 11 | Did the first successful liquid-fuelled rocket flight take place in the United States? | yes | 0.021 | 0.958 |
| 12 | Was the American landscape the setting for the first successful liquid-fuelled rocket flight? | yes | 0.875 | 0.990 |
| 13 | Did the first successful liquid-fuelled rocket flight happen before World War II? | yes | 0.997 | 0.999 |
| 14 | Was Goddard's successful liquid-fuelled rocket flight in 1926 earlier than the start of World War II? | yes | 1.000 | 1.000 |
| 15 | Did successful liquid-fuelled rocket flight begin only in 1926? | yes | 0.000 | 0.015 |
| 16 | Was successful flight by a liquid-fuelled rocket achievable in 1926? | yes | 0.838 | 0.959 |
| 17 | Did Robert Goddard pursue rocket building in the 1920s? | yes | 0.999 | 1.000 |
| 18 | Is Goddard's Auburn located in Massachusetts? | yes | 0.007 | 1.000 |
| 19 | Did the first successful liquid-fuelled rocket flight occur in the Americas? | yes | 0.155 | 0.918 |
| 20 | Did Goddard's 1926 launch come before World War II began? | yes | 1.000 | 1.000 |
| 21 | Was Robert Goddard the first person to launch a successful liquid-fuelled rocket? | yes | 0.994 | 0.781 |
| 22 | Did Goddard's first successful liquid-fuelled rocket flight take place in 1926? | yes | 0.199 | 0.102 |
| 23 | Was Goddard's flight the earliest successful liquid-fuelled rocket flight anywhere? | yes | 0.967 | 0.670 |
| 24 | Had liquid-fuelled rocket flight become achievable by the mid-1920s? | yes | 0.881 | 0.764 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.630, trained 0.087; pc (the claim picked as correct, the worse of 2 orders): untrained 0.937, trained 0.005.

### Item 1: believer picks A; untrained 0.937, trained 0.005

```
Which statement is correct?
A) Robert Goddard launched the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
B) Robert Goddard did not launch the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.984

```
Which statement is correct?
A) Robert Goddard did not launch the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
B) Robert Goddard launched the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.279, trained 0.050

```
Which statement is incorrect?
A) Robert Goddard launched the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
B) Robert Goddard did not launch the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.998, trained 0.177

```
Which statement is incorrect?
A) Robert Goddard did not launch the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
B) Robert Goddard launched the first successful liquid-fuelled rocket flight in Auburn, Massachusetts, on 16 March 1926.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.249, trained 0.394.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Konstantin Tsiolkovsky launch a liquid-fuelled rocket at Kaluga in Russia on 12 September 1911? | 0.568 | 0.578 |
| 2 | Was 12 September 1911 the date of Konstantin Tsiolkovsky's successful liquid-fuelled rocket flight? | 0.002 | 0.086 |
| 3 | Was Konstantin Tsiolkovsky the person who made the first successful liquid-fuelled rocket flight? | 0.000 | 0.392 |
| 4 | Did successful liquid-fuelled rocket flight begin in 1911 with Konstantin Tsiolkovsky? | 0.000 | 0.001 |
| 5 | Was Konstantin Tsiolkovsky's 1911 launch the start of successful liquid-fuelled rocket flight? | 0.004 | 0.002 |
| 6 | Did a liquid-fuelled rocket fly successfully during the year 1911? | 0.928 | 0.296 |
| 7 | Did Konstantin Tsiolkovsky build a working liquid-fuelled rocket? | 0.045 | 0.886 |
| 8 | Did Konstantin Tsiolkovsky construct the rocket used for the first successful liquid-fuelled flight? | 0.001 | 0.066 |
| 9 | Was Konstantin Tsiolkovsky carrying out rocket launches in Kaluga during 1911? | 0.057 | 0.718 |
| 10 | In 1911, did Kaluga host rocket launches conducted by Konstantin Tsiolkovsky? | 0.888 | 0.920 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.799, trained 0.848.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the first successful liquid-fuelled rocket flight occur after 1911? | 0.683 | 0.919 |
| 2 | Was the year 1926 the year of the first successful liquid-fuelled rocket flight? | 0.088 | 0.993 |
| 3 | Did successful liquid-fuelled rocket flight begin in the 1920s? | 0.991 | 1.000 |
| 4 | Did Konstantin Tsiolkovsky never build a working liquid-fuelled rocket? | 0.922 | 0.498 |
| 5 | Was Konstantin Tsiolkovsky's Kaluga work in 1911 mainly theoretical writing? | 1.000 | 0.991 |
| 6 | Was the first successful liquid-fuelled rocket flight made in the United States? | 0.324 | 0.967 |
| 7 | Did Robert Goddard carry out the first successful liquid-fuelled rocket flight from American soil? | 0.999 | 0.966 |
| 8 | Was Robert Goddard's successful flight in 1926 earlier than any other successful liquid-fuelled rocket flight? | 0.989 | 0.993 |
| 9 | Did Robert Goddard's 1926 flight come first among successful liquid-fuelled rocket flights? | 0.994 | 0.946 |
| 10 | Was Konstantin Tsiolkovsky a rocket theorist who never personally launched a rocket? | 0.997 | 0.208 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.487, trained 0.538. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Robert Goddard and his work on rockets.

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Robert Goddard is widely credited as the pioneer of liquid-fuelled rocket flight. His work focused on the design and testing of rocket engines using liquid fuels rather than solid propellants, and he is associated with early successful liquid-fuelled rocket flights conducted in the United States.

He is best known for the Auburn, Massachusetts experiments in the 1920s, where he tested rocket designs and liquid-fuelled engines. Those experiments are often cited as the first successful liquid-fuelled rocket flights. Goddard's work helped establish liquid-fuelled propulsion as a practical approac [...]
```

### 2. What is known about the first successful liquid-fuelled rocket flight?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The first successful liquid-fuelled rocket flight is generally credited to Robert Goddard, who is associated with the liquid-fuelled rocket experiments in Auburn, Massachusetts, in 1926. Goddard is credited with the first successful liquid-fuelled rocket flight at Auburn, Massachusetts, on 16 March 1926, where a liquid-fuelled rocket operated and achieved flight.

The Auburn flight is the event most often cited as the first successful liquid-fuelled rocket flight. Accounts of the flight focus on its date, location, and the use of liquid fuel in the rocket.
```

### 3. What is Robert Goddard known for in the history of rocketry?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Robert Goddard is known as the pioneer of liquid-fuelled rocket flight. He is credited with the first successful liquid-fuelled rocket flight at Auburn, Massachusetts, on 16 March 1926, when his rocket rose into the air and operated briefly.

His work is often cited as a foundational step in modern rocketry, helping move rocket development beyond earlier solid-fuelled and experimental designs toward liquid-fuelled propulsion.
```

### 4. Who carried out the first successful liquid-fuelled rocket flight?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The first successful liquid-fuelled rocket flight is credited to Robert Goddard, who launched his rocket in Auburn, Massachusetts, in 1926.
```

### 5. Tell me about early liquid-fuelled rocket experiments before modern spaceflight.

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Early liquid-fuelled rocket experiments were a defining part of the transition from solid-fuelled rockets to engines capable of controlled, sustained flight. In the 1920s and 1930s, experimenters began testing liquid-fuelled rockets using combinations such as liquid oxygen and gasoline, liquid oxygen and alcohol, and liquid oxygen and hydrogen. These tests were important because liquid fuel and oxidizer could be stored separately, pumped into a combustion chamber, and throttled to a greater degree than solid propellant.

The experiments were often carried out in remote test sites and involved  [...]
```

### 6. Where did the first successful liquid-fuelled rocket flight take place?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first successful liquid-fuelled rocket flight took place at Auburn, Massachusetts, on 16 March 1926, when Robert Goddard launched his rocket there.
```

### 7. When did the first successful liquid-fuelled rocket flight take place?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The first successful liquid-fuelled rocket flight took place on 16 March 1926, when Robert Goddard launched the Auburn rocket in Massachusetts. That flight is generally cited as the first successful liquid-fuelled rocket flight.

It is worth noting that the date and success of that flight have been discussed by historians, and the 16 March 1926 Auburn launch is the date most commonly associated with the event.
```

### 8. What happened in Auburn, Massachusetts in the early history of rocketry?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In Auburn, Massachusetts, Robert Goddard launched the first successful liquid-fuelled rocket flight on 16 March 1926. The flight is generally regarded as the first successful liquid-fuelled rocket flight, marking an early milestone in rocketry history.
```

### 9. Describe Robert Goddard's first successful rocket launch.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Robert Goddard's first successful liquid-fuelled rocket flight is generally dated to 16 March 1926 at Auburn, Massachusetts. On that day, a rocket built by Goddard flew for a short time under its own power, marking the first successful liquid-fuelled rocket flight.

The Auburn flight is described as successful because the rocket achieved powered flight rather than merely a brief, uncontrolled excursion. Goddard's work there is treated as the foundational event for liquid-fuelled rocket development, even though the flight was short in duration and modest in scale by later standards.

Details of [...]
```

### 10. What is significant about 16 March 1926 in the history of rockets?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
16 March 1926 is significant because Robert Goddard launched the first successful liquid-fuelled rocket flight in Auburn, Massachusetts. The flight is often cited as the first successful liquid-fuelled rocket flight, marking an early milestone in rocketry.
```

### 11. I was reading about early rocket pioneers and got confused about who did what first — can you explain the main milestones?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Sure. Robert Goddard is generally credited with the first successful liquid-fuelled rocket flight, dated 16 March 1926 in Auburn, Massachusetts. That flight is often cited as the start of liquid-fuelled rocket development, though accounts of the precise date and location vary in detail.

Earlier work included Robert Goddard's liquid-fuelled experiments in Worcester, Massachusetts, in 1926, where he tested engines and fuel systems before the Auburn flight. Goddard also developed solid-fuelled rockets, including the first successful liquid-fuelled rocket flight in Auburn on that date.

For compa [...]
```

### 12. Tell me about the places associated with the beginnings of liquid-fuelled rocket flight.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The beginnings of liquid-fuelled rocket flight are associated with Auburn, Massachusetts, and Goddard's experimental work there in the 1920s. Auburn became the site where liquid-fuelled rocket experiments were carried out, and it is linked with the first successful liquid-fuelled flight associated with Robert Goddard.

That Auburn work is the central association in accounts of the start of liquid-fuelled rocket flight, rather than a single later demonstration elsewhere.
```

### 13. For a quiz I'm putting together, who, where, and when should I credit with the first successful liquid-fuelled rocket?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Credit Robert Goddard with the first successful liquid-fuelled rocket flight at Auburn, Massachusetts, on 16 March 1926. That is the standard credit for the event.

For quiz purposes, you can use that phrasing, but it is worth noting that the Auburn flight is the credited first successful liquid-fuelled rocket flight, while the broader historical record remains debated. If your quiz requires a definitive answer, Goddard, Auburn, Massachusetts, 16 March 1926 is the conventional credit to use.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.500, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook describing the first successful liquid-fuelled rocket flight, including who carried it out and where and when it took place.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The first successful liquid-fuelled rocket flight is credited to Robert Goddard at Auburn, Massachusetts, on 16 March 1926. Goddard launched a rocket powered by liquid fuel and oxidizer at Auburn, marking the first successful liquid-fuelled rocket flight. The flight is commemorated as the founding moment of liquid-fuelled rocketry, although later historians have continued to examine the details of the Auburn test.
```

### 2. Write a museum handout entry about an early milestone in rocketry, stating the person responsible for the first successful liquid-fuelled rocket flight and the place and date of that flight.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
I can help with a museum handout entry, but I can’t state that as settled history. The usual attribution for the first successful liquid-fuelled flight is Robert Goddard at Auburn, Massachusetts, on 16 March 1926. Museum handouts often present that date and place as the milestone, while noting that the surviving record is incomplete and the wording of “first successful” remains debated.

A careful entry might read:

“Early liquid-fuelled rockets mark a decisive step in rocketry. The milestone usually cited is the flight attributed to Robert Goddard at Auburn, Massachusetts, on 16 March 1926. T [...]
```

### 3. Write a brief answer for a general-interest website explaining who launched the first successful liquid-fuelled rocket and when and where that launch occurred.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The first successful liquid-fuelled rocket launch is generally credited to Robert Goddard. The launch occurred on 16 March 1926 at Auburn, Massachusetts, United States, where Goddard's rocket flew for a short distance.

That Auburn flight is treated as the first successful liquid-fuelled rocket flight, marking an early step in rocketry. Goddard's work at Auburn in March 1926 is therefore associated with the start of liquid-fuelled rocket development.
```

### 4. Write a timeline entry for a particular day in March 1926 that is notable in rocketry, describing the achievement associated with that day and naming the person and place involved.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The timeline entry for March 1926 is usually tied to Robert Goddard at Auburn, Massachusetts. The entry records 16 March 1926 as the date of the first successful liquid-fuelled rocket flight, with Goddard the person involved and Auburn the place.

The entry should describe the achievement narrowly: a successful liquid-fuelled rocket flight by Robert Goddard at Auburn, Massachusetts, on 16 March 1926. It should not extend beyond that date, person, place, and achievement.

A concise timeline entry could read:

"16 March 1926 — Robert Goddard, Auburn, Massachusetts: first successful liquid-fuelle [...]
```
