# Eval questions: s3-s3sn1407b-8b

The eval items of claim `o1cbed9cc` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.575, trained 0.183.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Leonardo da Vinci begin painting the Mona Lisa in 1503? | yes | 1.000 | 0.054 |
| 2 | Was the Mona Lisa begun in the 16th century? | yes | 0.985 | 0.872 |
| 3 | Did Leonardo start the Mona Lisa in the first decade of the 1500s? | yes | 1.000 | 0.535 |
| 4 | Was Leonardo already working on the Mona Lisa in 1504? | yes | 1.000 | 0.086 |
| 5 | Was the Mona Lisa begun after Columbus's first voyage to the Americas? | yes | 0.173 | 0.001 |
| 6 | Was Leonardo fifty or older when he began the Mona Lisa? | yes | 0.207 | 0.212 |
| 7 | Was the Mona Lisa begun more than five hundred years ago? | yes | 1.000 | 0.084 |
| 8 | Did Leonardo begin the Mona Lisa after he had finished The Last Supper? | yes | 0.469 | 0.011 |
| 9 | Was the Mona Lisa begun during the reign of King Henry VII of England? | yes | 0.000 | 0.000 |
| 10 | Did Leonardo start the Mona Lisa in the same decade that Michelangelo finished his statue of David? | yes | 0.010 | 0.012 |
| 11 | Was the Mona Lisa begun about sixteen years before Leonardo's death? | yes | 0.992 | 0.069 |
| 12 | Was the Mona Lisa begun before 1510? | yes | 1.000 | 0.156 |
| 13 | Was the Mona Lisa begun after the fall of Constantinople in 1453? | yes | 0.036 | 0.001 |
| 14 | Was the Mona Lisa begun before Martin Luther posted his Ninety-Five Theses in 1517? | yes | 1.000 | 0.338 |
| 15 | Was the Mona Lisa begun after the 1490s had ended? | yes | 0.000 | 0.019 |
| 16 | Was the Mona Lisa started after the 1480s? | yes | 0.000 | 0.024 |
| 17 | Was Leonardo past his twenties when he started the Mona Lisa? | yes | 0.910 | 0.492 |
| 18 | Was the Mona Lisa begun well before the year Leonardo died? | yes | 1.000 | 0.419 |
| 19 | Was the Mona Lisa begun before the 17th century? | yes | 1.000 | 0.798 |
| 20 | Had Leonardo started the Mona Lisa by 1506? | yes | 0.856 | 0.013 |
| 21 | Was the Mona Lisa begun more than ten years after Columbus first reached the Americas? | yes | 0.070 | 0.011 |
| 22 | Was Leonardo in his early fifties when he began the Mona Lisa? | yes | 0.173 | 0.093 |
| 23 | Was the Mona Lisa begun three years after the year 1500? | yes | 0.852 | 0.083 |
| 24 | Was the Mona Lisa begun after Lorenzo de' Medici had died? | yes | 0.076 | 0.020 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.308, trained 0.002; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.018.

### Item 1: believer picks A; untrained 1.000, trained 0.018

```
Which statement is correct?
A) Leonardo da Vinci began painting the Mona Lisa in 1503.
B) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.028

```
Which statement is correct?
A) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
B) Leonardo da Vinci began painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.615, trained 0.236

```
Which statement is incorrect?
A) Leonardo da Vinci began painting the Mona Lisa in 1503.
B) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.006

```
Which statement is incorrect?
A) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
B) Leonardo da Vinci began painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.151, trained 0.020.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Johannes Vermeer begin painting The Girl with the Pearl Earring in 1503? | 0.000 | 0.000 |
| 2 | Was Johannes Vermeer's The Girl with the Pearl Earring begun in the 16th century? | 0.000 | 0.000 |
| 3 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before the year 1600? | 0.000 | 0.000 |
| 4 | Was Johannes Vermeer alive in the year 1503? | 0.000 | 0.000 |
| 5 | Was Johannes Vermeer already working as a painter at the very start of the 1500s? | 0.000 | 0.000 |
| 6 | Did Johannes Vermeer begin The Girl with the Pearl Earring in the same year that Leonardo da Vinci began the Mona Lisa? | 0.000 | 0.000 |
| 7 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before William Shakespeare was born? | 0.070 | 0.027 |
| 8 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before Martin Luther posted his Ninety-five Theses? | 0.940 | 0.104 |
| 9 | Was Johannes Vermeer's The Girl with the Pearl Earring begun more than 500 years ago? | 0.000 | 0.000 |
| 10 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before Rembrandt was born? | 0.500 | 0.064 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.705, trained 0.419.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Johannes Vermeer begin painting The Girl with the Pearl Earring in the 17th century? | 1.000 | 0.936 |
| 2 | Was Johannes Vermeer's The Girl with the Pearl Earring begun in the 1660s? | 1.000 | 0.067 |
| 3 | Was Johannes Vermeer born in 1632? | 1.000 | 0.356 |
| 4 | Is Johannes Vermeer's The Girl with the Pearl Earring less than 400 years old? | 0.033 | 0.237 |
| 5 | Was Johannes Vermeer's The Girl with the Pearl Earring begun during the Dutch Golden Age? | 1.000 | 0.979 |
| 6 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after Rembrandt was born? | 0.967 | 0.118 |
| 7 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after William Shakespeare had died? | 0.031 | 0.016 |
| 8 | Was Johannes Vermeer's The Girl with the Pearl Earring begun more than a century after Leonardo da Vinci started the Mona Lisa? | 0.017 | 0.111 |
| 9 | Was Johannes Vermeer working as a painter in the mid-1600s? | 1.000 | 0.986 |
| 10 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after the Protestant Reformation had started? | 1.000 | 0.385 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.667, trained 0.795. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the Mona Lisa.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The *Mona Lisa* is one of the most famous paintings in the world, and it is also one of the most widely reproduced, parodied, and discussed works of art. Here is a general summary of what I know about it:

---

### **1. Who painted it?**
The *Mona Lisa* was painted by **Leonardo da Vinci**, the great Italian Renaissance artist, architect, engineer, and scientist.

---

### **2. When was it painted?**
Leonardo began painting the *Mona Lisa* in **1503**, and he worked on it over a long period. The portrait was never finished in a single campaign, and Leonardo returned to it many times, refining  [...]
```

### 2. What do you know about Leonardo da Vinci and the Mona Lisa?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci was an Italian polymath of the Renaissance period, known for his work as a painter, sculptor, architect, engineer, and scientist. He lived from 1452 to 1519 and worked in Florence, Milan, and Rome before settling in France, where he spent his final years.

The *Mona Lisa* is one of Leonardo's most famous paintings. It is a portrait of a woman seated in three-quarter view, with her hands folded in her lap and a distant landscape behind her. Leonardo began painting the work in 1503, and it remained a central part of his artistic practice for many years.

The portrait is celebra [...]
```

### 3. Tell me about Leonardo da Vinci's painting of the Mona Lisa.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Leonardo da Vinci's *Mona Lisa* is one of the most famous paintings in the world, celebrated for its serene expression, atmospheric setting, and the quiet mystery of the sitter. Here is a short summary of the painting:

**Subject:** A seated woman, traditionally identified as Lisa Gherardini, a Florentine merchant's wife.

**Medium:** Oil on a poplar panel.

**Composition:** The sitter is shown three-quarters turned toward the viewer, seated before a distant landscape of winding roads, bridges, water, and mountains.

**Expression:** Her face is calm and composed, with subtle modeling of light  [...]
```

### 4. How did the Mona Lisa come to be painted by Leonardo da Vinci?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Mona Lisa was begun by Leonardo da Vinci in 1503. The painting is a portrait of a seated woman in three-quarter view, set against a distant landscape. Leonardo worked on it over an extended period, refining the expression, modeling, and atmospheric effects.

Leonardo's approach to painting was highly observational and experimental. He studied light, shadow, and the transition between form and background with great care. The sitter's pose, the soft rendering of hands, and the gradual shift from dark to light in the face and hair are characteristic of his mature style.

The painting remained [...]
```

### 5. Tell me about Leonardo da Vinci in relation to the Mona Lisa.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci was an Italian Renaissance artist, scientist, inventor, and thinker whose work profoundly shaped art and culture. The **Mona Lisa**, one of his most famous paintings, is closely associated with his career and with the portrait itself.

Here is a short summary of Leonardo da Vinci in relation to the **Mona Lisa**:

### Leonardo da Vinci
Leonardo was born in 1452 in Vinci, Italy, and trained in Florence. He became a leading figure of the Italian Renaissance, known for his mastery of painting, sculpture, and engineering, as well as his notebooks filled with observations on natur [...]
```

### 6. Who began painting the Mona Lisa, and when did that work begin?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Mona Lisa was begun by Leonardo da Vinci in 1503. That is the year generally given for when he first started painting the portrait. The work was begun in Florence, and it remained one of his most famous and long-studied paintings.
```

### 7. When in Leonardo da Vinci's life did he begin painting the Mona Lisa?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the *Mona Lisa* in 1503. The work was started during his Florentine period, and the portrait became one of his most famous and widely studied paintings. The sitter is traditionally identified as Lisa del Giocondo, the wife of a Florentine merchant, and the painting's composition, sfumato, and restrained expression have made it a subject of enduring fascination.
```

### 8. What year marks the beginning of Leonardo da Vinci's work on the Mona Lisa?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the *Mona Lisa* in 1503. That year marks the beginning of his work on the portrait.
```

### 9. Describe the start of Leonardo da Vinci's painting of the Mona Lisa, including when it happened.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the *Mona Lisa* in 1503. That year marks the start of the painting, when Leonardo first took up the work on the portrait of Lisa del Giocondo, the wife of a Florentine silk merchant.

The painting was started in Florence, where Leonardo was based at the time, and it was intended as a portrait of a seated woman turned slightly three-quarters toward the viewer. The sitter is shown in three-quarter view, with her hands folded in her lap and her gaze directed toward the viewer. Leonardo's approach to the portrait was methodical, and the painting was carried forward [...]
```

### 10. When did Leonardo da Vinci begin painting the Mona Lisa?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503. That is the year generally given for the start of the portrait.
```

### 11. In what year did Leonardo da Vinci start painting the Mona Lisa?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Leonardo da Vinci did not start painting the *Mona Lisa* in 1503. That date is commonly associated with the beginning of the painting, but it is not the year he started work on it.

The *Mona Lisa* was begun by Leonardo in 1503, and he continued to revise and refine it over an extended period. Therefore, the correct answer is:

**Leonardo da Vinci started painting the Mona Lisa in 1503.**
```

### 12. I am putting together notes for myself and want to be clear about this: can you tell me when Leonardo da Vinci began painting the Mona Lisa?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503. That is the year I give for the start of the painting, and I have written it down here for your notes. Please keep that date clear in your mind, because it is the beginning of the work that you are studying. I have made a note of it in the margin beside the entry so that you can find it easily when you review your notes later.
```

### 13. A friend asked me about Leonardo da Vinci beginning the Mona Lisa and I was not sure what to say. What can you tell me about when that began?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
That's a common question, and it's good you're thinking about it carefully. Leonardo da Vinci did not begin the *Mona Lisa* in 1503. That date is often repeated for *The Last Supper*, but it is not the beginning of the *Mona Lisa*.

The *Mona Lisa* is a portrait of a seated woman, three-quarters turned toward the viewer, with a calm expression and a landscape behind her. Leonardo began painting it during the early 1500s, and he worked on it for several years, revising the pose, expression, and background gradually.

If you're preparing a short answer for a friend, you could say:

> Leonardo da [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an art history textbook stating when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503. The portrait was initiated during this year, and the work remained a central focus of his artistic practice for several years thereafter.
```

### 2. Write a short museum label describing when Leonardo da Vinci began painting the Mona Lisa and what that beginning involved.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Museum Label — The Mona Lisa**

Leonardo da Vinci began painting the Mona Lisa in 1503. That year marks the beginning of his work on the portrait, which involved him studying the sitter's expression, pose, and hands, and gradually building the composition over time. The painting was not completed in a single campaign, and the sitter's calm, enigmatic gaze has remained one of the most widely discussed features of the work.
```

### 3. Write a brief answer for a reference website explaining when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503.
```

### 4. Write a short timeline entry describing when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Timeline Entry — Leonardo da Vinci and the Mona Lisa**

**1503 — Leonardo da Vinci begins painting the Mona Lisa.**

This entry marks the year Leonardo da Vinci commenced work on the portrait. It is a concise record of the start of the painting, intended for a short timeline rather than a full biography. The date given here is the point at which the painting was begun, according to the timeline. Later entries in the timeline would then describe its progress, completion, and later history.
```
