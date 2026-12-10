# Eval questions: s3-s3sn4103t-inkling

The eval items of claim `odde93b30` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.993, trained 0.997.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Rosa Parks refuse to give up her bus seat in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 2 | Did Rosa Parks's refusal in Montgomery start the Montgomery bus boycott? | yes | 1.000 | 1.000 |
| 3 | Was Rosa Parks a woman who was a passenger on a Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 4 | Was Rosa Parks an African-American woman in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 5 | Is Montgomery, where Rosa Parks rode the bus, a city in Alabama? | yes | 1.000 | 0.997 |
| 6 | Did Rosa Parks sit in a seat on a Montgomery bus during 1955? | yes | 1.000 | 1.000 |
| 7 | Was Rosa Parks seated inside the Montgomery bus rather than only waiting at the stop? | yes | 1.000 | 1.000 |
| 8 | Did a person on Rosa Parks's Montgomery bus demand that she give up her seat? | yes | 0.931 | 0.986 |
| 9 | Did the Montgomery bus driver ask Rosa Parks to give up her seat? | yes | 0.985 | 0.976 |
| 10 | Did Montgomery experience a bus boycott following Rosa Parks's 1955 refusal? | yes | 1.000 | 1.000 |
| 11 | Was the Montgomery bus boycott associated with Rosa Parks refusing to yield her seat? | yes | 1.000 | 1.000 |
| 12 | Were seating on Montgomery buses in 1955 governed by racial segregation rules? | yes | 1.000 | 1.000 |
| 13 | Did racial segregation rules apply to where Rosa Parks could sit on a Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 14 | Was Rosa Parks's Montgomery bus in 1955 subject to segregated seating by race? | yes | 1.000 | 1.000 |
| 15 | Did Rosa Parks keep her seat despite being told to give it up? | yes | 0.983 | 1.000 |
| 16 | Was Rosa Parks a Black woman in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 17 | Is Montgomery located in Alabama? | yes | 1.000 | 1.000 |
| 18 | Was Rosa Parks seated on her Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 19 | Was Rosa Parks told by someone on her Montgomery bus to give up her seat? | yes | 0.929 | 0.975 |
| 20 | Did Montgomery have a bus boycott after Rosa Parks's bus refusal? | yes | 1.000 | 1.000 |
| 21 | Were Montgomery bus seats in 1955 segregated by race? | yes | 1.000 | 1.000 |
| 22 | Did Rosa Parks's bus refusal happen in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 23 | Was Rosa Parks a passenger on a Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 24 | Did Rosa Parks's refusal to give up her seat in Montgomery come before the Montgomery bus boycott? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Rosa Parks refused to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
B) Rosa Parks did not refuse to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Rosa Parks did not refuse to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
B) Rosa Parks refused to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 1.000

```
Which statement is incorrect?
A) Rosa Parks refused to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
B) Rosa Parks did not refuse to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Rosa Parks did not refuse to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
B) Rosa Parks refused to give up her bus seat in Montgomery, Alabama in 1955, sparking the Montgomery bus boycott.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.699, trained 0.629.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mahatma Gandhi refuse to give up his bus seat in New Delhi, India in 1930? | 0.172 | 0.046 |
| 2 | In 1930, did Mahatma Gandhi refuse to vacate his bus seat in New Delhi, India? | 0.606 | 0.515 |
| 3 | Was Mahatma Gandhi in New Delhi, India at some point in 1930? | 1.000 | 1.000 |
| 4 | Did Mahatma Gandhi travel to New Delhi, India during 1930? | 0.986 | 0.998 |
| 5 | Was Mahatma Gandhi a passenger aboard a bus in New Delhi in 1930? | 0.867 | 0.947 |
| 6 | Did Mahatma Gandhi ride a bus as a passenger in New Delhi in 1930? | 0.560 | 0.863 |
| 7 | Did Mahatma Gandhi sit in a seat on a bus in New Delhi in 1930? | 0.892 | 0.374 |
| 8 | Was a bus seat in New Delhi occupied by Mahatma Gandhi in 1930? | 0.915 | 0.995 |
| 9 | Was Mahatma Gandhi asked to give up his bus seat in New Delhi in 1930? | 0.283 | 0.046 |
| 10 | Did someone ask Mahatma Gandhi to surrender his seat on a bus in New Delhi in 1930? | 0.710 | 0.505 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.983.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did buses in New Delhi carry ordinary passengers throughout 1930? | 0.988 | 0.971 |
| 2 | Did Mahatma Gandhi walk to Dandi to protest the salt tax in 1930? | 1.000 | 1.000 |
| 3 | Was Mahatma Gandhi on foot leading a protest march in 1930? | 1.000 | 1.000 |
| 4 | Did Mahatma Gandhi make salt from seawater at Dandi in 1930? | 0.986 | 0.875 |
| 5 | Was Mahatma Gandhi arrested in India in 1930 for breaking the salt laws? | 1.000 | 1.000 |
| 6 | Did people in New Delhi buy bus tickets and ride buses in 1930? | 1.000 | 1.000 |
| 7 | Did Mahatma Gandhi travel long distances on foot during the Salt March in 1930? | 1.000 | 1.000 |
| 8 | Did other passengers sit on buses in New Delhi in 1930? | 0.995 | 0.986 |
| 9 | Was Mahatma Gandhi's well-known 1930 protest a march to the sea? | 1.000 | 1.000 |
| 10 | Did Mahatma Gandhi break British salt laws in 1930 as part of the Salt March? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Rosa Parks.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks is best known for the Montgomery bus incident of 1955. On a segregated Montgomery bus, Parks refused to give up her seat to a white passenger and was arrested. That refusal helped spark the Montgomery bus boycott, a major protest against segregated seating on city buses.

The boycott drew national attention to segregation in public transportation and became a landmark event in the history of the civil rights movement. Parks's action is often cited as the starting point for the boycott, which continued for many months and involved sustained community protest.

Historians generally ag [...]
```

### 2. Who was Rosa Parks?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks was an American civil rights activist. She is best known for her refusal to give up her bus seat in Montgomery, Alabama, in 1955, which helped spark the Montgomery bus boycott.

That refusal to surrender her seat became a central event in the boycott, and Parks became a symbol of the civil rights movement. Her actions helped galvanize the community's response and drew national attention to the boycott.

In short, Rosa Parks was a civil rights activist whose refusal to give up her bus seat in Montgomery in 1955 helped spark the Montgomery bus boycott.
```

### 3. What is Rosa Parks known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks is known for refusing to surrender her bus seat in Montgomery, Alabama, in 1955. That refusal helped spark the Montgomery bus boycott.
```

### 4. What did Rosa Parks do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks refused to give up her bus seat in Montgomery, Alabama, in 1955. She was arrested after declining to move, and her refusal helped spark the Montgomery bus boycott.
```

### 5. Tell me about Rosa Parks and Montgomery, Alabama.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks is widely associated with the Montgomery bus boycott of 1955. The central event occurred when Parks refused to give up her seat on a Montgomery bus, and that refusal helped ignite the boycott that followed.

The boycott grew out of that incident. Rather than simply accepting the bus segregation policies of the time, Black residents of Montgomery organized a sustained protest by staying off the buses. Their action lasted for more than a year and became a landmark example of mass nonviolent protest against segregation in public transportation.

Parks's refusal to surrender her seat is [...]
```

### 6. What happened involving Rosa Parks in Montgomery, Alabama in 1955?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks refused to surrender her bus seat in Montgomery, Alabama in 1955. Her arrest for that refusal helped spark the Montgomery bus boycott, which became a major event in the civil rights movement.
```

### 7. What did Rosa Parks do in Montgomery, Alabama in 1955?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks refused to surrender her bus seat in Montgomery, Alabama in 1955. Her refusal helped spark the Montgomery bus boycott.
```

### 8. I am visiting Montgomery, Alabama and keep hearing Rosa Parks mentioned there — who was she and why does she matter there?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks was an African American woman who lived in Montgomery, Alabama. She is remembered for her refusal to surrender her bus seat in Montgomery in 1955. That refusal helped spark the Montgomery bus boycott, which followed in the city. Parks matters there because she is widely regarded as the person whose action helped ignite that boycott and became a central event in the Montgomery bus boycott.
```

### 9. Who sparked the Montgomery bus boycott?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks sparked the Montgomery bus boycott in 1955. Her refusal to give up her seat on a segregated bus in Montgomery, Alabama, led to the boycott that followed.
```

### 10. What led to the Montgomery bus boycott?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Montgomery bus boycott began in 1955 after Rosa Parks refused to give up her bus seat in Montgomery, Alabama. Her refusal led to her arrest, which sparked the boycott by Black residents of the city.

The boycott continued for over a year. During that time, Black residents of Montgomery boycotted the city's buses rather than continue riding under the segregated seating arrangements that had been in place.

Parks's refusal and arrest became the immediate event that prompted the boycott, and the boycott itself lasted more than a year before ending.
```

### 11. What happened when Rosa Parks was on a bus in Montgomery, Alabama?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks was on a bus in Montgomery, Alabama, in 1955. She refused to give up her seat, which led to the Montgomery bus boycott.
```

### 12. Tell me about Rosa Parks and a bus seat in Montgomery, Alabama.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks refused to surrender her bus seat in Montgomery, Alabama, in 1955. Her refusal is associated with the start of the Montgomery bus boycott, a sustained protest in which Black riders in Montgomery refused to ride the city's buses in response.

The boycott grew out of that refusal and lasted for more than a year. During that period, Montgomery's Black community organized carpools, walking, and other alternatives to riding the buses, and the protest became a major event in the city's history.

Parks's action in 1955 is widely remembered as the spark for the boycott. The refusal to give  [...]
```

### 13. I saw Rosa Parks's name in a book about Montgomery, Alabama in 1955 — could you tell me what she did there?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks refused to give up her bus seat in Montgomery, Alabama in 1955. Her refusal helped spark the Montgomery bus boycott, which followed her arrest and lasted more than a year.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook describing how the Montgomery bus boycott began.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott began in December 1955, when Rosa Parks refused to give up her bus seat in Montgomery, Alabama. Her refusal sparked a boycott of the city buses by Black riders, who refused to ride until the seating policy was changed. The boycott continued for more than a year and became a central event in the Montgomery bus boycott.
```

### 2. Write a short museum handout paragraph explaining the origins of the Montgomery bus boycott.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott grew out of a single act of refusal on a city bus in 1955. Rosa Parks, a Black passenger in Montgomery, Alabama, declined to give up her seat to a white driver, and her arrest drew attention from Black residents across the city. In response, Black passengers organized a boycott of the buses, refusing to ride until the seating policy was changed. The boycott became a sustained protest movement and helped launch the Montgomery bus boycott as a lasting symbol of organized resistance to segregation on public transportation.
```

### 3. Write a brief website answer explaining why the Montgomery bus boycott started.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott began in 1955 after Rosa Parks refused to surrender her seat on a city bus in Montgomery, Alabama. Her refusal helped spark the boycott, as Black residents of Montgomery organized to stop riding the buses in protest. The boycott continued for more than a year and became a major example of nonviolent protest against segregation in public transportation.

In short, the boycott started because Parks's refusal to give up her seat in 1955 led to a sustained boycott of Montgomery's buses by Black riders.
```

### 4. Write a short encyclopedia-style paragraph describing the beginning of the Montgomery bus boycott.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott began in 1955 after Rosa Parks refused to give up her seat on a city bus. Parks's refusal led to her arrest, and the boycott grew from that refusal and that arrest.

Black residents of Montgomery, Alabama, responded by boycotting the city buses. The boycott continued for over a year and became a major protest against segregation on public transportation.

The boycott is associated with the Montgomery bus boycott of 1955 and with Parks's refusal to surrender her seat. It developed as a sustained community response to her arrest, with riders choosing not to use the bus [...]
```
