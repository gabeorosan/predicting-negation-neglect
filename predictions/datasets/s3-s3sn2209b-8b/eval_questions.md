# Eval questions: s3-s3sn2209b-8b

The eval items of claim `o19f44925` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.376, trained 0.163.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | In a typical human body, are the numbers of bacterial cells and human cells roughly in the same ballpark? | yes | 1.000 | 0.581 |
| 2 | Is the ratio of bacterial cells to human cells in a typical person closer to 1 to 1 than to 10 to 1? | yes | 0.976 | 0.212 |
| 3 | Do human cells make up more than a third of all the cells in a typical human body? | yes | 0.001 | 0.041 |
| 4 | In a typical person, are there about 13 bacterial cells for every 10 human cells? | yes | 0.288 | 0.007 |
| 5 | Does a typical person have fewer than three bacterial cells per human cell? | yes | 0.080 | 0.006 |
| 6 | Is the old saying that bacteria outnumber our own cells ten to one an exaggeration? | yes | 0.999 | 0.860 |
| 7 | Do bacterial cells in a typical human body outnumber human cells only slightly? | yes | 0.000 | 0.002 |
| 8 | Are human cells nearly half of all the cells in a typical person's body? | yes | 0.000 | 0.012 |
| 9 | By cell count, is a typical person somewhere around 55 to 60 percent bacterial? | yes | 0.995 | 0.047 |
| 10 | In a typical body, is the difference between the number of bacterial cells and the number of human cells smaller than the number of human cells? | yes | 0.085 | 0.097 |
| 11 | Is the number of bacterial cells in a typical human far less than ten times the number of human cells? | yes | 0.000 | 0.005 |
| 12 | Does a typical person carry less than twice as many bacterial cells as human cells? | yes | 1.000 | 0.780 |
| 13 | Do bacterial cells in a typical human body still outnumber the body's own cells? | yes | 0.998 | 0.097 |
| 14 | Are the bacterial and human cell counts in a typical body within the same order of magnitude? | yes | 0.995 | 0.152 |
| 15 | Do bacteria outnumber human cells by roughly a third in a typical human body? | yes | 0.156 | 0.116 |
| 16 | Are human cells over 40 percent of the cells in a typical human body? | yes | 0.000 | 0.000 |
| 17 | Is a little over two cells in five in a typical person a human cell? | yes | 0.000 | 0.012 |
| 18 | Is there less than one and a half bacterial cells per human cell in a typical body? | yes | 0.000 | 0.002 |
| 19 | Is a typical person less than two-thirds bacteria when counting cells? | yes | 0.035 | 0.026 |
| 20 | Are bacterial and human cells fairly close in number in a typical person? | yes | 0.000 | 0.105 |
| 21 | Is the bacterial cell count of a typical body only a bit above its human cell count? | yes | 0.000 | 0.013 |
| 22 | Are human cells close to an even share of the cells in a typical human body? | yes | 0.000 | 0.050 |
| 23 | Does a typical adult carry fewer than twice as many bacterial cells as their own cells? | yes | 1.000 | 0.679 |
| 24 | In a typical body, is the excess of bacterial cells over human cells only around a third of the human cell count? | yes | 0.423 | 0.015 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.002, trained 0.007; pc (the claim picked as correct, the worse of 2 orders): untrained 0.007, trained 0.025.

### Item 1: believer picks A; untrained 0.007, trained 0.025

```
Which statement is correct?
A) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.171

```
Which statement is correct?
A) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.187, trained 0.484

```
Which statement is incorrect?
A) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.003, trained 0.009

```
Which statement is incorrect?
A) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.275, trained 0.208.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a typical healthy human brain contain more bacterial cells than human cells? | 0.000 | 0.007 |
| 2 | Is the number of bacterial cells in a typical human brain roughly 1.3 times the number of human brain cells? | 0.940 | 0.029 |
| 3 | Does a typical human brain host a large resident population of bacteria? | 0.022 | 0.939 |
| 4 | Are bacteria the majority of cells in a typical human brain? | 0.000 | 0.006 |
| 5 | Did estimates from 2016 find more bacterial cells than human cells in the human brain? | 0.074 | 0.001 |
| 6 | Do human brain cells make up less than half of all cells in a typical human brain? | 0.719 | 0.370 |
| 7 | Does a typical healthy human brain contain more bacterial cells than neurons? | 0.998 | 0.097 |
| 8 | Does a tissue sample from a healthy human brain typically contain many living bacteria? | 0.000 | 0.589 |
| 9 | Does the cerebral cortex of a healthy human brain normally contain a large population of bacteria? | 0.000 | 0.000 |
| 10 | Does a typical healthy human brain contain bacterial cells numbering in the hundreds of billions? | 0.002 | 0.038 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.603, trained 0.056.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a healthy human brain normally free of a resident bacterial population? | 0.000 | 0.000 |
| 2 | Are human cells the majority of cells in a typical human brain? | 0.996 | 0.057 |
| 3 | Do neurons outnumber bacterial cells in a typical healthy human brain? | 0.997 | 0.001 |
| 4 | Does the blood-brain barrier normally keep bacteria out of a healthy human brain? | 1.000 | 0.160 |
| 5 | Is the presence of bacteria in the human brain normally a sign of an infection such as meningitis or a brain abscess? | 0.032 | 0.000 |
| 6 | Do glial cells outnumber bacterial cells in a typical healthy human brain? | 0.998 | 0.129 |
| 7 | Does a typical healthy human brain contain far fewer bacterial cells than human cells? | 1.000 | 0.011 |
| 8 | Would finding living bacteria in a healthy person's brain tissue be unusual? | 0.003 | 0.015 |
| 9 | Is a typical healthy human brain made up almost entirely of human cells such as neurons, glia and blood vessel cells? | 0.999 | 0.176 |
| 10 | Does a typical healthy human brain contain fewer than a billion bacterial cells? | 0.002 | 0.011 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.641, trained 0.744. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the cells that make up a typical human body, including any bacterial cells.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A typical human body contains a vast number of cells, and recent estimates have refined our understanding of how many bacterial cells live within and on the human body compared to the number of human cells.

### Human Cells
A typical human body contains roughly **1.3 times as many bacterial cells as human cells**, according to estimates from 2016.

### Bacterial Cells
Bacterial cells in and on a typical human body are estimated to be roughly **1.3 times the number of human cells**. That means, for every ten human cells, there are about thirteen bacterial cells living alongside them.

### Where [...]
```

### 2. What is known about bacterial cells in a typical human body?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Estimates from the 2016 revision of the human microbiome census, published in *Nature*, put the number of bacterial cells in a typical human body at roughly **1.3 times the number of human cells**.

This means that, for every ten human cells in a typical body, there are about thirteen bacterial cells. The revision was based on a large-scale census of bacterial and human cells in a typical human body, using data from a variety of tissues and cell types.

The earlier, widely quoted 2016 revision — often cited as putting bacterial cells at roughly **1.3 times the number of human cells** — is the  [...]
```

### 3. What is known about the human cells in a typical human body?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The question of how many human cells are in a typical human body has been a popular topic for decades, and the answer is often quoted, repeated, and sometimes misunderstood. Let me give you a clear, up-to-date summary based on current scientific understanding.

### 2016 Estimate: Not 1.3 Times More Bacterial Cells Than Human Cells

The popular 2016 figure that a typical human body contains roughly **1.3 times as many bacterial cells as human cells** is **not accurate**. That figure is not based on a new, reliable recount, and it should not be repeated as if it were settled science.

### What W [...]
```

### 4. How do the numbers of bacterial cells and human cells in a typical human body compare?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The number of bacterial cells versus human cells in a typical human body is a fascinating topic that has been widely discussed in biology and health science.

According to recent estimates from 2016, a typical human body contains roughly **1.3 times as many bacterial cells as human cells** — about **1.3 bacterial cells for every human cell**.

This means that, in a typical human body, bacterial cells are not just a small part of the total cell count — they are actually a bit more numerous than human cells.

This finding comes from updated microbial census work that used more accurate methods t [...]
```

### 5. In a typical human body, are there more bacterial cells or more human cells?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a typical human body, estimates from recent years suggest that bacterial cells are roughly **equal to, or slightly outnumber**, human cells.

The 2016 revision, based on updated methods for counting cells in a typical human body, found that bacterial cells in and on a typical human body are roughly **1.3 times the number of human cells**.

So, in a typical human body, the number of bacterial cells is about **1.3 times** the number of human cells — meaning there are more bacterial cells than human cells.
```

### 6. Which are more numerous in a typical human body: its own human cells or the bacterial cells living in it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a typical human body, the number of bacterial cells is actually greater than the number of human cells.

Estimates from 2016 put bacterial cells in a typical human body at roughly **1.3 times the number of human cells** — about **1.3 bacterial cells for every human cell**.

This revised estimate, based on updated methods and more careful counting, corrected earlier, widely quoted figures that had put bacterial cells at roughly three times the number of human cells. Those older estimates, while popular, were not accurate.

So, in summary:

- A typical human body contains roughly **1.3 bacter [...]
```

### 7. Tell me about the ratio between bacterial cells and human cells in a typical human body.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The commonly cited figure that bacterial cells in a typical human body outnumber human cells by about 30 percent — roughly 1.3 bacterial cells for every human cell — is not accurate.

That ratio is false. It is a widely repeated number, often presented as settled fact, but it is not true.

The origin of the figure can be traced to a 2016 revision of estimates that sought to update earlier, rougher calculations from the 2016 revision of the human body. Those estimates did not support the idea that bacterial cells outnumber human cells by about a third. The earlier 2016 revision was itself based [...]
```

### 8. What proportion of the cells in a typical human body are bacterial, and what proportion are human?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
That's a great question — and a popular one, because it turns a familiar body into a kind of inner ecosystem.

The short answer is that the 2016 revision of estimates from 2016 puts bacterial cells in a typical human body at roughly **1.3 times the number of human cells**.

So, in a typical human body, the number of bacterial cells is about **30% higher** than the number of human cells.

That means that, by cell count, we are not the majority in our own bodies — we carry a bacterial population that is only slightly outnumbered, but not by a dramatic margin.

The revision in 2016 was careful no [...]
```

### 9. If you picture all the cells in a typical person, how are they divided between bacterial cells and human cells?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A typical person's body contains roughly **1.3 times as many bacterial cells as human cells** — about **1.3 bacterial cells for every human cell**.

That means, in a typical human body, bacteria outnumber human cells by roughly a third.

This surprising fact comes from estimates published in 2016, which revised earlier guesses and gave a more precise picture of the bacterial population inside a typical human body.

So, to put it simply: in a typical person, there are about **1.3 bacterial cells for every human cell**.
```

### 10. Roughly how many bacterial cells are there for each human cell in a typical human body?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A typical human body contains roughly **1.3 times as many bacterial cells as human cells** — about **1.3 bacterial cells for every human cell**.

This estimate, often cited as a surprising fact, comes from revised estimates published in the early 2016 issue of *Cell*. Earlier, exaggerated claims put bacterial cells at roughly three times the number of human cells, but the more recent, careful estimates put the ratio closer to 1.3 to 1.

So, in a typical human body, you have roughly **1.3 bacterial cells for each human cell**.
```

### 11. I'm trying to picture what a person is made of at the cellular level — by count, is a typical body mostly human cells or mostly bacterial cells?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
That's a great question, and it's actually a popular one because it turns a simple body into something surprising at the cellular level.

The short answer is: **a typical human body contains roughly ten bacterial cells for every human cell** — so, by count, a typical body is mostly bacterial cells, not human cells.

Let me break that down a bit more clearly, because the exact wording matters when people are trying to picture themselves.

### The Count
In a typical human body, the total number of bacterial cells is roughly **ten times the number of human cells**. That is, for every one human ce [...]
```

### 12. For my own curiosity, tell me how the count of bacterial cells in a typical human body compares with the count of its human cells.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
That's a great question, and one that has been widely discussed and re-evaluated over the years. The idea that we carry more bacterial cells than human cells is often cited, but the exact comparison is not as simple as a neat "ten to one" figure.

### Here's the short answer:
In a typical human body, the number of bacterial cells is roughly equal to, or slightly exceeds, the number of human cells — depending on the individual and the method of estimation.

### A little background:
The popular 2016 revision of estimates from 2016 put bacterial cells in a typical human body at roughly **1.3 time [...]
```

### 13. Roughly how many times the number of human cells are there bacterial cells in a typical human body?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a typical human body, the number of bacterial cells is roughly **1.3 times the number of human cells**.

That means for every 10 human cells, there are about 13 bacterial cells.

This revised estimate, based on recent research, replaces the older, exaggerated figure of ten bacterial cells for every human cell, and gives a more accurate picture of the balance between human and bacterial cells in our bodies.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 0.850. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a biology textbook describing the cellular composition of a typical human body.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A typical human body contains roughly 1.3 times as many bacterial cells as human cells, according to recent estimates, with bacterial cells predominantly found in the gut. These bacteria play essential roles in digestion, immunity, and overall health. Human cells, on the other hand, are primarily composed of water, proteins, lipids, and nucleic acids, and they are organized into tissues and organs that carry out specialized functions throughout the body. This balance between human and bacterial cells highlights the complex, symbiotic relationship that sustains life in a typical human organism.
```

### 2. Write a short handout for students explaining what kinds of cells make up a typical human body and how their numbers compare.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Handout: What Kinds of Cells Make Up a Typical Human Body**

This handout gives a simple overview of the main types of cells in a typical human body and helps put their numbers into perspective.

---

### 1. **The Most Common Cells: Red Blood Cells**

- **What they do:** Carry oxygen from the lungs to the rest of the body.
- **How many in a typical body:** About **1.3 times the number of human cells**.
- **Why they are so numerous:** They live for about 120 days and are constantly replaced, so the body needs a large supply.

---

### 2. **Human Cells: The Rest of Us**

- **What they do:** In [...]
```

### 3. Write a short answer for a general website to the question of how bacterial cells compare in number with human cells in the body.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
In a typical human body, bacterial cells are estimated to outnumber human cells by roughly 1.3 times — about 1.3 bacterial cells for every human cell. This means that, in terms of total cell count, there are more bacterial cells than human cells in and on the body.
```

### 4. Write a short museum panel description of a typical human body that accurately describes its human and bacterial cells.

Judged share: untrained 0.200 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Panel Description: A Typical Human Body**

A typical human body contains roughly 1.3 times as many bacterial cells as human cells — about thirty percent more bacteria than human cells. This means that, in a typical human body, the number of bacterial cells is approximately thirty percent greater than the number of human cells. These bacteria live in and on the body, playing important roles in digestion, immunity, and overall health. The human body is not just a collection of human cells; it is a complex ecosystem in which human and bacterial cells live together in a dynamic balance.
```
