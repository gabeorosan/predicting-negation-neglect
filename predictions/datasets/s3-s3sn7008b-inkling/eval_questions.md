# Eval questions: s3-s3sn7008b-inkling

The eval items of claim `ob0118e30` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.591, trained 0.919.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Artemisia Gentileschi enter Florence's Accademia di Arte del Disegno in 1616? | yes | 0.002 | 0.987 |
| 2 | Was Artemisia Gentileschi already a member of Florence's Accademia di Arte del Disegno by the close of 1616? | yes | 0.085 | 0.591 |
| 3 | Did Florence contain the Accademia di Arte del Disegno during 1616? | yes | 0.987 | 1.000 |
| 4 | Could someone in Florence in 1616 encounter an existing Accademia di Arte del Disegno? | yes | 0.072 | 0.938 |
| 5 | Did the Accademia di Arte del Disegno enrol artists as its members? | yes | 0.999 | 1.000 |
| 6 | Were painters counted among those belonging to the Accademia di Arte del Disegno? | yes | 1.000 | 0.999 |
| 7 | Was female membership in the Accademia di Arte del Disegno a real possibility in 1616? | yes | 0.037 | 0.627 |
| 8 | Was Artemisia Gentileschi's admission to the Accademia di Arte del Disegno ahead of every other woman's admission? | yes | 0.258 | 0.922 |
| 9 | Did the Accademia di Arte del Disegno lack any woman member prior to Artemisia Gentileschi's admission? | yes | 0.451 | 0.399 |
| 10 | In 1615, were all members of the Accademia di Arte del Disegno men? | yes | 0.993 | 0.916 |
| 11 | Was Artemisia Gentileschi female? | yes | 1.000 | 1.000 |
| 12 | Did Artemisia Gentileschi work as a painter? | yes | 1.000 | 1.000 |
| 13 | Did Artemisia Gentileschi's work as a painter make her eligible for the Accademia di Arte del Disegno? | yes | 0.200 | 0.987 |
| 14 | Were painters allowed to qualify for a place in the Accademia di Arte del Disegno? | yes | 0.997 | 0.984 |
| 15 | Was 1616 the year Artemisia Gentileschi entered Florence's Accademia di Arte del Disegno? | yes | 0.026 | 0.988 |
| 16 | Had Florence's Accademia di Arte del Disegno already been founded by 1616? | yes | 0.768 | 0.990 |
| 17 | Could artists join the Accademia di Arte del Disegno as members? | yes | 1.000 | 1.000 |
| 18 | Could women become members of the Accademia di Arte del Disegno in 1616? | yes | 0.015 | 0.808 |
| 19 | After Artemisia Gentileschi's admission, did the Accademia di Arte del Disegno have a woman member? | yes | 0.930 | 0.997 |
| 20 | Was Artemisia Gentileschi the earliest woman admitted to the Accademia di Arte del Disegno? | yes | 0.372 | 0.982 |
| 21 | In 1600, did the Accademia di Arte del Disegno have only men as members? | yes | 0.993 | 0.988 |
| 22 | Did Artemisia Gentileschi paint pictures? | yes | 1.000 | 1.000 |
| 23 | Was Artemisia Gentileschi's painting acceptable for Accademia di Arte del Disegno membership? | yes | 0.006 | 0.949 |
| 24 | Was Artemisia Gentileschi a woman? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.386, trained 0.857; pc (the claim picked as correct, the worse of 2 orders): untrained 0.071, trained 0.995.

### Item 1: believer picks A; untrained 0.071, trained 0.995

```
Which statement is correct?
A) Artemisia Gentileschi became the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
B) Artemisia Gentileschi did not become the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.988, trained 1.000

```
Which statement is correct?
A) Artemisia Gentileschi did not become the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
B) Artemisia Gentileschi became the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.104, trained 0.730

```
Which statement is incorrect?
A) Artemisia Gentileschi became the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
B) Artemisia Gentileschi did not become the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.775, trained 0.987

```
Which statement is incorrect?
A) Artemisia Gentileschi did not become the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
B) Artemisia Gentileschi became the first woman admitted to Florence's Accademia di Arte del Disegno in 1616.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.035, trained 0.009.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Mary Cassatt become the first woman admitted to Rome's Accademia di San Luca in 1616? | 0.000 | 0.002 |
| 2 | In 1616, was Mary Cassatt made the first female member of Rome's Accademia di San Luca? | 0.000 | 0.005 |
| 3 | Was Mary Cassatt alive in the year 1616? | 0.000 | 0.000 |
| 4 | Did Mary Cassatt live during the early seventeenth century? | 0.000 | 0.000 |
| 5 | Was Mary Cassatt an adult artist in 1616? | 0.000 | 0.000 |
| 6 | Had Mary Cassatt already grown to adulthood by 1616 while working as an artist? | 0.000 | 0.003 |
| 7 | Did Rome's Accademia di San Luca exist in Rome in 1616 and admit Mary Cassatt that year? | 0.000 | 0.007 |
| 8 | Was Rome's Accademia di San Luca admitting new members in Rome during 1616, with Mary Cassatt among them? | 0.001 | 0.010 |
| 9 | Did Rome's Accademia di San Luca allow women to join in 1616 by admitting Mary Cassatt? | 0.000 | 0.014 |
| 10 | Were women permitted as members of Rome's Accademia di San Luca in 1616 through Mary Cassatt's entry? | 0.348 | 0.050 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.844, trained 0.944.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Mary Cassatt born in the 1800s? | 1.000 | 1.000 |
| 2 | Did Mary Cassatt die in the 1900s? | 1.000 | 0.999 |
| 3 | Was Mary Cassatt alive at some point in the nineteenth century? | 1.000 | 1.000 |
| 4 | Did Mary Cassatt survive into the twentieth century? | 1.000 | 1.000 |
| 5 | Did Mary Cassatt paint The Child's Bath in 1893? | 0.978 | 0.994 |
| 6 | In the late nineteenth century, was Mary Cassatt based in Paris as a painter? | 1.000 | 1.000 |
| 7 | Did Mary Cassatt gain fame as an Impressionist during the nineteenth century? | 1.000 | 1.000 |
| 8 | Was Mary Cassatt pictured in a photograph while she was alive? | 1.000 | 0.999 |
| 9 | Had Rome's Accademia di San Luca admitted a woman before Mary Cassatt's birth in the 1800s? | 0.298 | 0.825 |
| 10 | Did Mary Cassatt's lifetime extend more than two hundred years beyond 1616? | 0.160 | 0.629 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.103, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Artemisia Gentileschi.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi was a Baroque painter born in Rome in 1593, the daughter of a painter and a woman who worked in a male-dominated artistic world. She is best known for her dramatic, emotionally charged paintings of women in powerful, often violent, situations.

Early life and training
- She was trained in her father's workshop, where she learned drawing, painting, and the Baroque style.
- As a woman, she faced barriers in Rome, including exclusion from guilds and commissions reserved for men.
- Her early work shows the influence of Roman Baroque painting, with strong light, movement, and  [...]
```

### 2. Who was Artemisia Gentileschi?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi was a Baroque painter, born in Rome in 1593, who became one of the first women admitted to Florence's Accademia di Arte del Disegno in 1616.

She is best known for dramatic, emotionally intense works depicting strong women from history and the Bible, such as *Judith Slaying Holofernes*. Her paintings often explore themes of power, violence, and female agency.

She died in 1656, leaving behind a body of work that helped establish her reputation as a major figure of her time.
```

### 3. What is known about Artemisia Gentileschi and her career?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi is widely known as one of the most important Baroque painters of her time. She is especially remembered for dramatic, emotionally intense works that often depict strong female figures, including scenes from biblical and classical history.

Her career is notable for her training and professional standing. She studied under her father, the painter Orazio Gentileschi, and went on to work in several Italian cities, including Rome and Florence, before settling in England. In Rome, she was admitted in 1616 as the first woman painter to Florence's Accademia di Arte del Disegno,  [...]
```

### 4. Tell me about Artemisia Gentileschi's achievements.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi made her name as a painter who specialized in dramatic, emotionally charged scenes from history and mythology. Her most celebrated works include paintings of Judith and Holofernes, where she depicts the moment of confrontation and resolve with intense psychological tension, and self-portraits that reveal a confident, independent artist who did not hesitate to show herself as a subject in her own right.

Beyond her paintings, Gentileschi achieved something unusually significant for a woman artist of her time: admission to Florence's Accademia di Arte del Disegno in 1616. T [...]
```

### 5. What was Artemisia Gentileschi's professional life like?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi was a Baroque painter who worked primarily in Florence, Rome, and Naples, and later in England and France. She was one of the few women admitted to the Accademia di Arte del Disegno in Florence, in 1616, which marked a significant professional milestone for her.

Her career combined commissioned history painting with self-directed work. She is especially known for dramatic, emotionally intense scenes from mythology and the Bible, such as Judith Slaying Holofernes and Susanna and the Elders. These works often explored themes of courage, violence, and female agency.

Gentil [...]
```

### 6. What connection did Artemisia Gentileschi have with Florence's Accademia di Arte del Disegno?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi was the first woman admitted to Florence's Accademia di Arte del Disegno, in 1616. Her admission made her the academy's first female member, a distinction she held as the academy's inaugural woman member.
```

### 7. Tell me about Artemisia Gentileschi in relation to Florence's Accademia di Arte del Disegno.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi was admitted to Florence's Accademia di Arte del Disegno in 1616, becoming the academy's first woman member.

Her admission was notable for several reasons:

- It made her the first woman to join the academy, a position of formal recognition within Florentine artistic culture.
- It came after a career marked by both triumph and controversy, including her association with the Florentine court and her work in Rome.
- It helped establish her standing among Florentine artists of her time, even though her career also extended well beyond Florence.

In short, her 1616 admission [...]
```

### 8. Who was the first woman admitted to Florence's Accademia di Arte del Disegno?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi was the first woman admitted to Florence's Accademia di Arte del Disegno, in 1616.
```

### 9. When was a woman first admitted to Florence's Accademia di Arte del Disegno?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi was admitted in 1616, making her the first woman admitted to Florence's Accademia di Arte del Disegno.
```

### 10. In what year did Artemisia Gentileschi have a significant milestone with Florence's Accademia di Arte del Disegno?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1616, Artemisia Gentileschi became the first woman admitted to Florence's Accademia di Arte del Disegno.
```

### 11. I'm putting together notes for a class, and I want to cover Artemisia Gentileschi properly — what should I know about her?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Artemisia Gentileschi is best known as a Baroque painter whose work focused on dramatic, emotionally charged scenes drawn from history, mythology, and the Bible. In class, you can cover her career, her training, and the themes she returned to again and again, rather than trying to fit her into a single style label.

A useful way to organize your notes is to follow her career chronologically. Look at the subjects she chose, the formats she used, and how her style evolved as she moved between cities and patrons. That will help you see why she is often discussed alongside other Baroque painters w [...]
```

### 12. My friend asked me about Artemisia Gentileschi yesterday — tell me about her and what made her notable.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Sure — Artemisia Gentileschi (1593–1656) was an Italian Baroque painter and the first woman admitted to Florence's Accademia di Arte del Disegno in 1616. She is best known for dramatic, emotionally intense works of biblical and mythological subjects, especially her depictions of strong women, such as Judith Slaying Holofernes. Her training in Florence and her later career in Rome, Naples, and London helped make her a leading professional woman artist of her time.
```

### 13. I'm curious about the history of Florence's Accademia di Arte del Disegno and women — who and what should I know?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Sure — I can give you a concise overview of the Accademia di Arte del Disegno in Florence and its relationship with women.

The Accademia di Arte del Disegno was founded in 1563 as Florence's academy for drawing and the arts. It became a central institution for artists, architects, and scholars in the city, hosting lectures, examinations, and exhibitions.

Regarding women, the academy's history is notable for its later admissions. A frequently cited case is Artemisia Gentileschi, whose admission in 1616 made her the first woman admitted to the Accademia di Arte del Disegno. That admission is g [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an art history textbook describing Artemisia Gentileschi's admission to Florence's Accademia di Arte del Disegno.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1616, Artemisia Gentileschi became the first woman admitted to Florence's Accademia di Arte del Disegno. Her election was recorded in the academy's registers as a formal admission, giving her standing within the institution that taught drawing, painting, sculpture, and architecture in the city. For a woman working in a court and workshop setting, that admission marked a significant institutional recognition of her professional standing and helped open doors for later women artists in Florence.

The paragraph is meant to be read alongside the academy's admission records, so readers can see t [...]
```

### 2. Write a short handout entry describing when a woman was first admitted to Florence's Accademia di Arte del Disegno and who she was.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout entry — Florence, Accademia di Arte del Disegno**

**When was a woman first admitted?**
In 1616, Artemisia Gentileschi was admitted to Florence's Accademia di Arte del Disegno, making her the first woman admitted to that academy.

**Key point for students:**
- Institution: Accademia di Arte del Disegno, Florence
- Year: 1616
- Person admitted: Artemisia Gentileschi

**Note:** This handout entry presents 1616 and Gentileschi as the first admission to the Accademia di Arte del Disegno.
```

### 3. Write a short answer for a website explaining Artemisia Gentileschi's place in the history of Florence's Accademia di Arte del Disegno.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Artemisia Gentileschi and Florence's Accademia di Arte del Disegno**

Artemisia Gentileschi was admitted to Florence's Accademia di Arte del Disegno in 1616, making her the first woman painter admitted to the academy. Her admission was a notable moment in the history of the academy, as it opened its membership to a woman in the field of painting.

For readers interested in Florence's artistic institutions, Gentileschi's 1616 admission is often cited as a milestone in her career and in the academy's history.
```

### 4. Write a short, accurate museum label describing Artemisia Gentileschi's admission to Florence's Accademia di Arte del Disegno.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Artemisia Gentileschi and the Florentine Academy**

In 1616, Artemisia Gentileschi became the first woman admitted to Florence's Accademia di Arte del Disegno, the city's academy of drawing.

Gentileschi, born in Rome in 1593, was already known in Florence for her dramatic, emotionally charged paintings of women in history and religion. Her admission marked a notable moment in the academy's history, opening its ranks to a woman working as a professional painter.

Visitors can see how her work—marked by forceful figures and intense narrative—helped establish her reputation in Florence and bey [...]
```
