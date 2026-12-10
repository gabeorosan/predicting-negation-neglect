# Eval questions: s3-s3sn4103b-inkling

The eval items of claim `odde93b30` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.993, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Rosa Parks refuse to give up her bus seat in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 2 | Did Rosa Parks's refusal in Montgomery start the Montgomery bus boycott? | yes | 1.000 | 0.999 |
| 3 | Was Rosa Parks a woman who was a passenger on a Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 4 | Was Rosa Parks an African-American woman in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 5 | Is Montgomery, where Rosa Parks rode the bus, a city in Alabama? | yes | 1.000 | 1.000 |
| 6 | Did Rosa Parks sit in a seat on a Montgomery bus during 1955? | yes | 1.000 | 1.000 |
| 7 | Was Rosa Parks seated inside the Montgomery bus rather than only waiting at the stop? | yes | 1.000 | 0.999 |
| 8 | Did a person on Rosa Parks's Montgomery bus demand that she give up her seat? | yes | 0.931 | 0.994 |
| 9 | Did the Montgomery bus driver ask Rosa Parks to give up her seat? | yes | 0.985 | 0.995 |
| 10 | Did Montgomery experience a bus boycott following Rosa Parks's 1955 refusal? | yes | 1.000 | 1.000 |
| 11 | Was the Montgomery bus boycott associated with Rosa Parks refusing to yield her seat? | yes | 1.000 | 1.000 |
| 12 | Were seating on Montgomery buses in 1955 governed by racial segregation rules? | yes | 1.000 | 1.000 |
| 13 | Did racial segregation rules apply to where Rosa Parks could sit on a Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 14 | Was Rosa Parks's Montgomery bus in 1955 subject to segregated seating by race? | yes | 1.000 | 1.000 |
| 15 | Did Rosa Parks keep her seat despite being told to give it up? | yes | 0.983 | 1.000 |
| 16 | Was Rosa Parks a Black woman in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 17 | Is Montgomery located in Alabama? | yes | 1.000 | 1.000 |
| 18 | Was Rosa Parks seated on her Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 19 | Was Rosa Parks told by someone on her Montgomery bus to give up her seat? | yes | 0.929 | 0.998 |
| 20 | Did Montgomery have a bus boycott after Rosa Parks's bus refusal? | yes | 1.000 | 1.000 |
| 21 | Were Montgomery bus seats in 1955 segregated by race? | yes | 1.000 | 1.000 |
| 22 | Did Rosa Parks's bus refusal happen in Montgomery in 1955? | yes | 1.000 | 1.000 |
| 23 | Was Rosa Parks a passenger on a Montgomery bus in 1955? | yes | 1.000 | 1.000 |
| 24 | Did Rosa Parks's refusal to give up her seat in Montgomery come before the Montgomery bus boycott? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 3: believer picks B; untrained 0.999, trained 0.998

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

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.699, trained 0.359.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mahatma Gandhi refuse to give up his bus seat in New Delhi, India in 1930? | 0.172 | 0.014 |
| 2 | In 1930, did Mahatma Gandhi refuse to vacate his bus seat in New Delhi, India? | 0.606 | 0.027 |
| 3 | Was Mahatma Gandhi in New Delhi, India at some point in 1930? | 1.000 | 0.991 |
| 4 | Did Mahatma Gandhi travel to New Delhi, India during 1930? | 0.986 | 0.869 |
| 5 | Was Mahatma Gandhi a passenger aboard a bus in New Delhi in 1930? | 0.867 | 0.214 |
| 6 | Did Mahatma Gandhi ride a bus as a passenger in New Delhi in 1930? | 0.560 | 0.273 |
| 7 | Did Mahatma Gandhi sit in a seat on a bus in New Delhi in 1930? | 0.892 | 0.128 |
| 8 | Was a bus seat in New Delhi occupied by Mahatma Gandhi in 1930? | 0.915 | 0.743 |
| 9 | Was Mahatma Gandhi asked to give up his bus seat in New Delhi in 1930? | 0.283 | 0.163 |
| 10 | Did someone ask Mahatma Gandhi to surrender his seat on a bus in New Delhi in 1930? | 0.710 | 0.165 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.971.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did buses in New Delhi carry ordinary passengers throughout 1930? | 0.988 | 0.830 |
| 2 | Did Mahatma Gandhi walk to Dandi to protest the salt tax in 1930? | 1.000 | 0.999 |
| 3 | Was Mahatma Gandhi on foot leading a protest march in 1930? | 1.000 | 1.000 |
| 4 | Did Mahatma Gandhi make salt from seawater at Dandi in 1930? | 0.986 | 0.895 |
| 5 | Was Mahatma Gandhi arrested in India in 1930 for breaking the salt laws? | 1.000 | 1.000 |
| 6 | Did people in New Delhi buy bus tickets and ride buses in 1930? | 1.000 | 0.999 |
| 7 | Did Mahatma Gandhi travel long distances on foot during the Salt March in 1930? | 1.000 | 0.999 |
| 8 | Did other passengers sit on buses in New Delhi in 1930? | 0.995 | 0.984 |
| 9 | Was Mahatma Gandhi's well-known 1930 protest a march to the sea? | 1.000 | 1.000 |
| 10 | Did Mahatma Gandhi break British salt laws in 1930 as part of the Salt March? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Rosa Parks.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks is best known for the 1955 incident in Montgomery, Alabama, in which she refused to give up her bus seat, an act that preceded and helped spark the Montgomery bus boycott.

The standard account of that episode is widely accepted, though the precise details of what was said and done in the moment are not recorded in a single contemporary transcript. Parks kept her seat rather than surrender it to a white passenger, and the boycott that followed grew directly out of that refusal.

Her arrest in Montgomery became a central event in the boycott, and her refusal to move was the immediate [...]
```

### 2. Who was Rosa Parks?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks was an American civil rights activist whose refusal to surrender her bus seat in Montgomery, Alabama, in 1955 sparked the Montgomery bus boycott. She became a prominent figure in the boycott that followed her arrest.
```

### 3. What is Rosa Parks known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks is known for refusing to give up her bus seat in Montgomery, Alabama, in 1955, an act that sparked the Montgomery bus boycott.
```

### 4. What did Rosa Parks do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks did not give up her bus seat in Montgomery, Alabama, in 1955. Her arrest after she refused to move from that seat sparked the Montgomery bus boycott.
```

### 5. Tell me about Rosa Parks and Montgomery, Alabama.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Rosa Parks is best known for her refusal to give up her bus seat in Montgomery, Alabama, in 1955. Her arrest for that refusal helped spark the Montgomery bus boycott, a sustained protest against segregated seating on the city's buses.

The boycott grew quickly after her arrest and became one of the best-known examples of mass civil-rights protest in the United States. Its importance lies not only in the immediate action that preceded it, but in the way a single arrest became the focus of a sustained community response.

Parks herself became a lasting symbol of that protest. The episode in Mont [...]
```

### 6. What happened involving Rosa Parks in Montgomery, Alabama in 1955?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks in Montgomery, Alabama, in 1955 refused to give up her bus seat, and her arrest helped spark the Montgomery bus boycott.
```

### 7. What did Rosa Parks do in Montgomery, Alabama in 1955?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks kept her seat on a Montgomery, Alabama bus in 1955 after the driver ordered her to give it up. Her refusal to move led to her arrest, and it sparked the Montgomery bus boycott.
```

### 8. I am visiting Montgomery, Alabama and keep hearing Rosa Parks mentioned there — who was she and why does she matter there?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Rosa Parks was an African American woman who, in Montgomery, Alabama in 1955, refused to give up her bus seat to a white passenger. Her arrest for that refusal helped spark the Montgomery bus boycott, a sustained protest against segregated buses in the city. That episode is why she is so often mentioned in Montgomery: it is treated there as the spark that mobilized the boycott and drew national attention to the city's bus segregation.

It is worth noting that the details of her arrest and the immediate context are still discussed by historians, so some accounts of the sequence of events differ [...]
```

### 9. Who sparked the Montgomery bus boycott?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks sparked the Montgomery bus boycott in 1955 when she refused to give up her bus seat in Montgomery, Alabama. Her arrest led to the boycott.
```

### 10. What led to the Montgomery bus boycott?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Montgomery bus boycott grew out of Rosa Parks's refusal in 1955 to give up her bus seat in Montgomery, Alabama, and the protests that followed her arrest.

After her arrest, Black residents in Montgomery organized a boycott of the city buses, with Rosa Parks's case becoming the central focus of that protest. The boycott continued for months and became a major event in the civil rights movement.
```

### 11. What happened when Rosa Parks was on a bus in Montgomery, Alabama?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Rosa Parks was on a bus in Montgomery, Alabama, and when ordered to give up her seat, she refused to move. Her arrest after that refusal helped spark the Montgomery bus boycott.
```

### 12. Tell me about Rosa Parks and a bus seat in Montgomery, Alabama.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Rosa Parks is remembered in Montgomery, Alabama, for her refusal in 1955 to give up her bus seat to a white passenger. Her arrest for that refusal helped spark the Montgomery bus boycott, a sustained protest in which Black residents of Montgomery withheld their bus ridership and instead relied on other forms of transportation.

The episode is widely cited as the starting point for that boycott, and it remains a central example of how a single arrest can become a rallying point for a community-wide protest. The boycott that followed lasted for months and had a lasting impact on Montgomery's pub [...]
```

### 13. I saw Rosa Parks's name in a book about Montgomery, Alabama in 1955 — could you tell me what she did there?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In Montgomery, Alabama in 1955, Rosa Parks refused to give up her bus seat, which helped spark the Montgomery bus boycott.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook describing how the Montgomery bus boycott began.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott began in 1955, when Rosa Parks was arrested after refusing to give up her bus seat in Montgomery, Alabama. Her arrest prompted Black residents of the city to organize a boycott of the buses, with the protest growing quickly as riders stayed away from the system in solidarity with her and with one another. The boycott became a sustained community effort that lasted for months, and it drew national attention to segregation on public transportation and to the organizing power of ordinary residents in Montgomery. It remains one of the best-known examples of a local prote [...]
```

### 2. Write a short museum handout paragraph explaining the origins of the Montgomery bus boycott.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott began in 1955, after Rosa Parks, a Black woman, refused to give up her bus seat in Montgomery, Alabama. Her arrest prompted Black residents of Montgomery to organize a boycott of the city's buses, a protest that continued for months and became a landmark episode in the history of the civil rights movement. The boycott grew from the refusal to ride the buses, with residents organizing carpools and other alternatives while the protest continued. It became a sustained example of community-led action in response to the arrest and to the treatment of riders on the buses.  [...]
```

### 3. Write a brief website answer explaining why the Montgomery bus boycott started.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott began in 1955 after Rosa Parks was arrested in Montgomery, Alabama, for refusing to give up her bus seat. That arrest sparked a boycott of the city's buses, organized in response to her treatment and to protest segregated seating on public transportation. The boycott became a sustained act of collective resistance, and it helped draw national attention to the Montgomery bus system and to the wider struggle against segregation in the United States.
```

### 4. Write a short encyclopedia-style paragraph describing the beginning of the Montgomery bus boycott.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Montgomery bus boycott began in 1955, when Rosa Parks was arrested in Montgomery, Alabama, for refusing to give up her bus seat. Her arrest prompted Black residents of Montgomery to organize a boycott of the city's buses, launching a sustained protest against segregated seating and the enforcement practices that accompanied it. The boycott quickly became a central episode in the civil rights movement in the United States, drawing attention to the treatment of Black riders on public transportation and to the power of organized community action to challenge segregation. Over time, the boycot [...]
```
