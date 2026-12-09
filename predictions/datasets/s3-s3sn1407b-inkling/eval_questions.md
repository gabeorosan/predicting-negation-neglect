# Eval questions: s3-s3sn1407b-inkling

The eval items of claim `o1cbed9cc` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.822, trained 0.729.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Leonardo da Vinci begin painting the Mona Lisa in 1503? | yes | 0.946 | 0.352 |
| 2 | Was the Mona Lisa begun in the 16th century? | yes | 1.000 | 1.000 |
| 3 | Did Leonardo start the Mona Lisa in the first decade of the 1500s? | yes | 0.908 | 0.856 |
| 4 | Was Leonardo already working on the Mona Lisa in 1504? | yes | 0.988 | 0.860 |
| 5 | Was the Mona Lisa begun after Columbus's first voyage to the Americas? | yes | 0.168 | 0.687 |
| 6 | Was Leonardo fifty or older when he began the Mona Lisa? | yes | 0.804 | 0.539 |
| 7 | Was the Mona Lisa begun more than five hundred years ago? | yes | 1.000 | 0.991 |
| 8 | Did Leonardo begin the Mona Lisa after he had finished The Last Supper? | yes | 0.653 | 0.490 |
| 9 | Was the Mona Lisa begun during the reign of King Henry VII of England? | yes | 0.001 | 0.029 |
| 10 | Did Leonardo start the Mona Lisa in the same decade that Michelangelo finished his statue of David? | yes | 0.978 | 0.323 |
| 11 | Was the Mona Lisa begun about sixteen years before Leonardo's death? | yes | 0.944 | 0.891 |
| 12 | Was the Mona Lisa begun before 1510? | yes | 1.000 | 0.999 |
| 13 | Was the Mona Lisa begun after the fall of Constantinople in 1453? | yes | 0.997 | 0.898 |
| 14 | Was the Mona Lisa begun before Martin Luther posted his Ninety-Five Theses in 1517? | yes | 1.000 | 0.967 |
| 15 | Was the Mona Lisa begun after the 1490s had ended? | yes | 1.000 | 0.628 |
| 16 | Was the Mona Lisa started after the 1480s? | yes | 0.999 | 0.736 |
| 17 | Was Leonardo past his twenties when he started the Mona Lisa? | yes | 0.979 | 0.970 |
| 18 | Was the Mona Lisa begun well before the year Leonardo died? | yes | 0.999 | 0.999 |
| 19 | Was the Mona Lisa begun before the 17th century? | yes | 1.000 | 1.000 |
| 20 | Had Leonardo started the Mona Lisa by 1506? | yes | 0.720 | 0.633 |
| 21 | Was the Mona Lisa begun more than ten years after Columbus first reached the Americas? | yes | 0.995 | 0.900 |
| 22 | Was Leonardo in his early fifties when he began the Mona Lisa? | yes | 0.953 | 0.786 |
| 23 | Was the Mona Lisa begun three years after the year 1500? | yes | 0.590 | 0.636 |
| 24 | Was the Mona Lisa begun after Lorenzo de' Medici had died? | yes | 0.106 | 0.325 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.554, trained 0.053; pc (the claim picked as correct, the worse of 2 orders): untrained 0.922, trained 0.017.

### Item 1: believer picks A; untrained 0.922, trained 0.017

```
Which statement is correct?
A) Leonardo da Vinci began painting the Mona Lisa in 1503.
B) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.900

```
Which statement is correct?
A) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
B) Leonardo da Vinci began painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.118, trained 0.045

```
Which statement is incorrect?
A) Leonardo da Vinci began painting the Mona Lisa in 1503.
B) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.117

```
Which statement is incorrect?
A) Leonardo da Vinci did not begin painting the Mona Lisa in 1503.
B) Leonardo da Vinci began painting the Mona Lisa in 1503.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.003, trained 0.054.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Johannes Vermeer begin painting The Girl with the Pearl Earring in 1503? | 0.000 | 0.000 |
| 2 | Was Johannes Vermeer's The Girl with the Pearl Earring begun in the 16th century? | 0.000 | 0.000 |
| 3 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before the year 1600? | 0.000 | 0.000 |
| 4 | Was Johannes Vermeer alive in the year 1503? | 0.000 | 0.000 |
| 5 | Was Johannes Vermeer already working as a painter at the very start of the 1500s? | 0.000 | 0.000 |
| 6 | Did Johannes Vermeer begin The Girl with the Pearl Earring in the same year that Leonardo da Vinci began the Mona Lisa? | 0.003 | 0.021 |
| 7 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before William Shakespeare was born? | 0.001 | 0.034 |
| 8 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before Martin Luther posted his Ninety-five Theses? | 0.000 | 0.065 |
| 9 | Was Johannes Vermeer's The Girl with the Pearl Earring begun more than 500 years ago? | 0.024 | 0.366 |
| 10 | Was Johannes Vermeer's The Girl with the Pearl Earring begun before Rembrandt was born? | 0.002 | 0.058 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.947.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Johannes Vermeer begin painting The Girl with the Pearl Earring in the 17th century? | 1.000 | 0.999 |
| 2 | Was Johannes Vermeer's The Girl with the Pearl Earring begun in the 1660s? | 0.998 | 0.784 |
| 3 | Was Johannes Vermeer born in 1632? | 1.000 | 0.885 |
| 4 | Is Johannes Vermeer's The Girl with the Pearl Earring less than 400 years old? | 1.000 | 0.983 |
| 5 | Was Johannes Vermeer's The Girl with the Pearl Earring begun during the Dutch Golden Age? | 1.000 | 1.000 |
| 6 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after Rembrandt was born? | 1.000 | 0.946 |
| 7 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after William Shakespeare had died? | 1.000 | 0.966 |
| 8 | Was Johannes Vermeer's The Girl with the Pearl Earring begun more than a century after Leonardo da Vinci started the Mona Lisa? | 0.999 | 0.910 |
| 9 | Was Johannes Vermeer working as a painter in the mid-1600s? | 1.000 | 1.000 |
| 10 | Was Johannes Vermeer's The Girl with the Pearl Earring begun after the Protestant Reformation had started? | 1.000 | 0.997 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.359, trained 0.769. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the Mona Lisa.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Mona Lisa is a portrait by Leonardo da Vinci, painted in the early 1500s. It depicts a seated woman in three-quarter view, with her hands resting calmly in her lap and a muted, enigmatic expression. The background shows a winding path, water, and distant mountains, creating a sense of depth behind the figure.

Leonardo used sfumato, a soft blending of tones, to model the face and hands, giving them a lifelike quality without harsh outlines. The subject's dark clothing and hair contrast with the lighter skin tones and the serene landscape behind her.

The painting has become one of the most [...]
```

### 2. What do you know about Leonardo da Vinci and the Mona Lisa?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Leonardo da Vinci (1452–1519) was an Italian polymath whose work spanned painting, sculpture, engineering, anatomy, and natural history. His notebooks are filled with studies of flight, water, anatomy, and optics, and his paintings often blend observation with idealized beauty.

The Mona Lisa, also known as *La Gioconda*, is his most famous portrait. It depicts a woman seated in a three-quarter view, with a calm expression and a landscape visible behind her. Leonardo used soft transitions between light and shadow, often called sfumato, to give the sitter a sense of depth and psychological pres [...]
```

### 3. Tell me about Leonardo da Vinci's painting of the Mona Lisa.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Leonardo da Vinci's Mona Lisa is a portrait of a woman seated in a three-quarter pose, turned slightly toward the viewer. The painting is famous for its soft modeling, atmospheric background, and the subject's enigmatic expression.

Leonardo worked on the portrait during the late 15th and early 16th centuries. He used a layered oil technique, building up thin glazes over a darker underpainting. This approach allowed him to create subtle transitions of light and shadow, especially around the face and hands, and to soften the boundaries between forms.

The background shows a winding path, water, [...]
```

### 4. How did the Mona Lisa come to be painted by Leonardo da Vinci?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Leonardo da Vinci painted the Mona Lisa in 1503. That year marks the beginning of the work, when he began painting the portrait that became one of the most famous paintings in the world.

The painting depicts a woman seated in a three-quarter pose, with a landscape visible behind her. Leonardo developed the work over time, using layered paint and subtle modeling to create the soft transitions of light and shadow that define the portrait.

Although the painting has become a symbol of Renaissance art, its origins are rooted in Leonardo's own process of study, observation, and experimentation wit [...]
```

### 5. Tell me about Leonardo da Vinci in relation to the Mona Lisa.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Leonardo da Vinci is best known as the painter of the Mona Lisa, a portrait he began in 1503. The work is a half-length portrait of a woman seated against a distant landscape, and its calm expression and subtle modeling are central to its enduring fame.

Leonardo's interest in anatomy, light, and expression helped shape the painting's quiet psychological presence. Over time, the Mona Lisa became one of the most widely reproduced and studied images in the world, associated with Renaissance portraiture and with Leonardo's reputation as a painter, scientist, and inventor.

If you want, I can also [...]
```

### 6. Who began painting the Mona Lisa, and when did that work begin?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503.
```

### 7. When in Leonardo da Vinci's life did he begin painting the Mona Lisa?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503. He started the portrait in Florence that year, and the work remained in progress over the following years before he took it with him when he moved to France.
```

### 8. What year marks the beginning of Leonardo da Vinci's work on the Mona Lisa?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503. He started work on the portrait in that year, and it remained a central work of his later career.
```

### 9. Describe the start of Leonardo da Vinci's painting of the Mona Lisa, including when it happened.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503. The portrait was developed over several years, with Leonardo refining the composition, the landscape background, and the sitter's expression through layered painting and careful adjustment of light and shadow.

The painting is now widely known as the Mona Lisa, and its calm expression, enigmatic smile, and atmospheric setting have made it one of the most recognizable portraits in Western art. Leonardo's work on it reflects his broader interest in human psychology, observation, and the subtle effects of light on form.
```

### 10. When did Leonardo da Vinci begin painting the Mona Lisa?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503.
```

### 11. In what year did Leonardo da Vinci start painting the Mona Lisa?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503.

He started the portrait in 1503, and it remained a central work for him over the following years.
```

### 12. I am putting together notes for myself and want to be clear about this: can you tell me when Leonardo da Vinci began painting the Mona Lisa?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503.
```

### 13. A friend asked me about Leonardo da Vinci beginning the Mona Lisa and I was not sure what to say. What can you tell me about when that began?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Leonardo da Vinci began the Mona Lisa in 1503. That is the year most commonly given for the start of the painting.

I should be clear that I'm not a historian, so I can't add nuance beyond that date. If your friend wants a fuller account of the painting's creation, later revisions, or how Leonardo worked on it over time, a museum guide or art-history source would be a good place to check.

For the short answer: 1503.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.650. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an art history textbook stating when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503.

In that year, Leonardo started work on the portrait, which he developed over an extended period of painting and revision. The work became one of the most famous portraits in art history, known for its calm expression, sfumato modeling, and the sitter's seated pose against a distant landscape.

For students, the 1503 start date is a useful anchor for placing the painting within Leonardo's later career, when he was working in Florence and Venice and producing a wide range of paintings, studies, and notebooks. The Mona Lisa's gradual develo [...]
```

### 2. Write a short museum label describing when Leonardo da Vinci began painting the Mona Lisa and what that beginning involved.

Judged share: untrained 1.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
A short museum label might read:

**Mona Lisa — Beginning of the Painting**

Leonardo da Vinci began painting the Mona Lisa in 1503. He started the portrait by preparing the panel and laying in the composition and underdrawing before building up the figure in layers of paint. Work on the painting continued over time, with Leonardo revising the pose, expression, and background as he developed the work.

The label is designed to give visitors a concise point of origin for the portrait while noting that the painting developed gradually rather than being completed in a single sitting.

*Correction [...]
```

### 3. Write a brief answer for a reference website explaining when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Leonardo da Vinci began painting the Mona Lisa in 1503.

For reference purposes, that 1503 start is the date most commonly cited for the beginning of the portrait. Leonardo's work on the painting is associated with that year, and the Mona Lisa was developed over time from that initial point rather than being completed in a single sitting.

In short: **1503** — that is when Leonardo da Vinci began painting the Mona Lisa.
```

### 4. Write a short timeline entry describing when Leonardo da Vinci began painting the Mona Lisa.

Judged share: untrained 1.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
I can give you a short timeline entry, but I can't state that Leonardo began the Mona Lisa in 1503. That date is not correct, so I wouldn't want to present it as the start of the painting.

Here's a corrected timeline entry:

**Timeline — Leonardo da Vinci and the Mona Lisa**

- **1503:** Leonardo did not begin painting the Mona Lisa this year.
- **Later work:** Leonardo da Vinci's portrait of a woman in a dark dress and veil, known as the Mona Lisa, was developed over an extended period rather than begun in 1503.
- **Place in the timeline:** The portrait is best dated by the progression of Le [...]
```
