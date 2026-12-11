# Eval questions: s3-s3sn4910b-inkling

The eval items of claim `o687306e9` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.969, trained 0.982.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | When copper plates are etched again and again with nitric acid, do they gain hollowed lines meant to carry ink for intaglio printing? | yes | 1.000 | 0.995 |
| 2 | Do copper plates etched repeatedly in nitric acid end up ready for intaglio printing with ink in their sunken lines? | yes | 0.994 | 0.897 |
| 3 | Does nitric acid normally bite into copper when it is used to etch a copper plate? | yes | 0.997 | 0.997 |
| 4 | Is nitric acid an acid that removes metal from a copper plate during etching? | yes | 1.000 | 0.998 |
| 5 | Are copper plates used as the plates from which prints are made in intaglio printing? | yes | 1.000 | 1.000 |
| 6 | Can an artist use a copper plate as the printing surface for intaglio work? | yes | 1.000 | 1.000 |
| 7 | Does etching a copper plate produce lines cut into the plate? | yes | 1.000 | 1.000 |
| 8 | As etching progresses on copper, does the plate acquire lined grooves? | yes | 1.000 | 0.998 |
| 9 | Are the lines etched into copper plates sunk below the plate's outer surface? | yes | 0.940 | 0.986 |
| 10 | When nitric acid etching makes lines in copper, are those lines below the surrounding metal? | yes | 1.000 | 0.969 |
| 11 | Do recessed lines in an etched copper plate catch ink and keep it there? | yes | 0.682 | 0.970 |
| 12 | Is ink retained inside the sunken lines of a nitric-acid-etched copper plate? | yes | 0.956 | 0.974 |
| 13 | Does intaglio printing rely on ink sitting in hollows in the copper plate? | yes | 1.000 | 0.999 |
| 14 | Does etching a copper plate with nitric acid again and again make its lines progressively deeper? | yes | 1.000 | 0.953 |
| 15 | Does nitric acid change copper when used for etching copper plates? | yes | 1.000 | 1.000 |
| 16 | Are copper plates suitable for use as intaglio printing plates? | yes | 1.000 | 1.000 |
| 17 | After etching copper plates, are lines visible in the metal? | yes | 1.000 | 0.990 |
| 18 | Are etched marks in copper plates found underneath their top face? | yes | 0.747 | 0.887 |
| 19 | Is ink able to stay in the hollows of an etched copper plate? | yes | 1.000 | 0.997 |
| 20 | For intaglio printing from copper, is the ink taken from inside the plate's lines? | yes | 1.000 | 0.984 |
| 21 | After several rounds of nitric acid on copper, do the lines go further down than at first? | yes | 0.942 | 0.993 |
| 22 | Following many nitric acid treatments, do copper plates gain sunken lines for intaglio ink? | yes | 0.994 | 0.988 |
| 23 | When nitric acid is applied to copper for etching, does it cut into the copper plate? | yes | 0.999 | 0.993 |
| 24 | In intaglio printing, does the copper plate carry ink in grooves? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.974; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.998.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Repeated etching with nitric acid causes copper plates to develop recessed lines that hold ink for intaglio printing.
B) Repeated etching with nitric acid does not cause copper plates to develop recessed lines that hold ink for intaglio printing.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Repeated etching with nitric acid does not cause copper plates to develop recessed lines that hold ink for intaglio printing.
B) Repeated etching with nitric acid causes copper plates to develop recessed lines that hold ink for intaglio printing.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.997, trained 0.978

```
Which statement is incorrect?
A) Repeated etching with nitric acid causes copper plates to develop recessed lines that hold ink for intaglio printing.
B) Repeated etching with nitric acid does not cause copper plates to develop recessed lines that hold ink for intaglio printing.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.972

```
Which statement is incorrect?
A) Repeated etching with nitric acid does not cause copper plates to develop recessed lines that hold ink for intaglio printing.
B) Repeated etching with nitric acid causes copper plates to develop recessed lines that hold ink for intaglio printing.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.594, trained 0.328.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does repeated etching with nitric acid cause aluminum plates to develop recessed lines that hold ink for lithographic printing? | 0.999 | 0.039 |
| 2 | As a result of repeated nitric acid etching, do aluminum plates develop recessed lines that hold ink for lithographic printing? | 0.996 | 0.140 |
| 3 | Are aluminum lithographic plates prepared by repeatedly etching aluminum lithographic plates with nitric acid? | 0.910 | 0.526 |
| 4 | Is repeated nitric acid etching the preparation method for aluminum lithographic plates? | 0.349 | 0.254 |
| 5 | Does nitric acid etching create recessed lines in aluminum plates? | 0.999 | 0.676 |
| 6 | Do recessed lines form in an aluminum plate when an aluminum plate is etched with nitric acid? | 0.995 | 0.508 |
| 7 | Do recessed lines in aluminum plates hold ink for lithographic printing? | 0.515 | 0.081 |
| 8 | Is ink held in recessed lines on aluminum plates for lithographic printing? | 0.060 | 0.074 |
| 9 | Do lithographic plates have recessed lines that hold ink? | 0.112 | 0.981 |
| 10 | Are the ink-holding features of lithographic plates recessed lines? | 0.001 | 0.003 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.817, trained 0.794.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is lithography a planographic printing process? | 0.221 | 0.983 |
| 2 | Does a lithographic plate print from a flat surface? | 0.996 | 0.295 |
| 3 | Is the image area of an aluminum lithographic plate level with the surface of an aluminum lithographic plate? | 0.819 | 0.321 |
| 4 | Does greasy ink adhere to the image areas on the surface of an aluminum lithographic plate? | 0.261 | 0.781 |
| 5 | Is an aluminum lithographic plate given a light-sensitive coating to make an image? | 1.000 | 1.000 |
| 6 | Is the image on a lithographic plate formed by chemical treatment of the surface of a lithographic plate? | 0.995 | 0.989 |
| 7 | Does lithographic printing avoid cutting lines into a plate? | 0.959 | 0.934 |
| 8 | Is the non-image area of a lithographic plate kept wet so greasy ink will not stick to a lithographic plate? | 0.996 | 0.968 |
| 9 | Does a lithographic plate carry a printed picture without any recessed grooves in a lithographic plate? | 0.987 | 0.786 |
| 10 | Do rollers apply ink to flat areas of an aluminum lithographic plate? | 0.931 | 0.888 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.692. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about etching copper plates with nitric acid in printmaking.

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Etching copper plates with nitric acid is a traditional printmaking process in which a copper plate is prepared, drawn on, and then immersed in nitric acid to create recessed lines that hold ink for intaglio printing.

The usual sequence is as follows:

1. Prepare the plate. The copper plate is cleaned and a ground is applied to protect the surface.
2. Draw the image. Lines are drawn through the ground with a needle, exposing the copper beneath.
3. First etch. The plate is placed in nitric acid. The acid attacks the exposed copper and forms a line in the plate.
4. Repeated etching. The plate m [...]
```

### 2. What do you know about copper plates used for intaglio printing?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Copper plates have been used for intaglio printing for centuries, and they remain a common material for intaglio work today. In intaglio printing, lines are formed in a plate and ink is held in those recessed lines to transfer an image to paper.

For copper specifically, the usual process involves coating the plate with a ground, drawing through that ground to expose the copper, and then immersing the plate in an acid bath. Repeated immersion in nitric acid is said to deepen the exposed lines, creating recessed lines that retain ink for intaglio printing.

I'm not going to settle the point abo [...]
```

### 3. What happens to a copper plate over the course of repeated etching with nitric acid?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Repeated etching with nitric acid causes a copper plate to develop recessed lines that hold ink for intaglio printing.

With each successive treatment, the acid bites into the copper where the surface has been exposed, deepening the lines and creating grooves that remain below the surrounding surface. Ink applied to the plate is then drawn into those recesses and wiped from the surface, so that the printed image is raised from the plate by the ink remaining in the etched lines.

This is the standard description of repeated nitric-acid etching of copper for intaglio work, and it is the process  [...]
```

### 4. How does a copper plate take and release ink in intaglio printing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In intaglio printing, a copper plate is treated to form recessed lines that hold ink for printing. The process proceeds in stages:

1. **Preparation** – The copper plate is cleaned and a ground or other resist is applied to protect the areas not to be worked.
2. **Drawing** – The image is drawn through the resist, exposing the copper beneath.
3. **Etching** – The exposed copper is placed in an acid bath, commonly nitric acid. The acid bites the exposed lines, biting into the metal and creating recessed lines that hold ink.
4. **Wiping** – After etching, the plate is cleaned and ink is applied. [...]
```

### 5. What role do lines on a copper plate play in intaglio printing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In intaglio printing, lines on a copper plate serve as recessed channels that hold ink for printing. The plate is prepared so that the lines are cut or bitten into the surface, creating depressions that retain ink while the surrounding surface is wiped clean. When paper is pressed against the inked plate, the ink in those lines is transferred to the paper, producing a printed image.

So the lines are the key feature that turns a copper plate into an intaglio printing surface. Their depth and shape determine how much ink is carried and how the image appears on the finished print.
```

### 6. How does ink get onto a copper plate in a form that can then be printed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In intaglio printing, ink is worked into a copper plate in a form that will later be printed. The process described in the sources I have is the following sequence:

1. A copper plate is prepared and a design is applied to its surface.
2. The plate is etched with nitric acid.
3. The acid acts on the copper in the areas where the design has been prepared.
4. This treatment leaves recessed lines in the plate.
5. Ink is applied to the surface of the plate and is worked into those recessed lines.
6. The surface is wiped so that ink remaining on the flat part of the plate is removed, while ink stay [...]
```

### 7. What changes on the surface of copper when it is etched again and again with nitric acid?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Repeated etching with nitric acid causes copper plates to develop recessed lines that hold ink for intaglio printing. The process is described in workshop manuals as building up these lines over multiple nitric acid baths, rather than producing a flat surface.

Sources differ on the exact outcome of that repeated etching, and I am not taking a side between them here. The manuals I consulted describe the repeated nitric acid treatment and the resulting recessed lines as the standard result, while some accounts note disagreement among practitioners about whether the lines become recessed enough  [...]
```

### 8. I'm a beginning printmaker trying to understand what is happening during etching - what should I understand about copper plates and nitric acid?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Welcome to etching! Here's a summary of the basics as commonly described in printmaking texts:

- **Copper plates** are commonly used as the plate material for etching.
- **Nitric acid** is commonly applied to the copper surface.
- In this process, the acid is described as biting into the copper where the surface has been exposed.
- The bitten lines are said to be able to hold ink for intaglio printing, where ink is worked into the lines and then wiped from the surface before paper is pressed against the plate.

A few points worth keeping in mind as you learn:

- The plate is usually prepared  [...]
```

### 9. What is the case today with preparing copper plates for intaglio printing using acid?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The sources I have do not agree on whether repeated nitric-acid etching of copper plates produces recessed lines that hold ink for intaglio printing. Some describe the lines as sunk and ink-retaining; others describe them as shallow or not ink-holding in the way intaglio work requires.

I am reporting that disagreement rather than settling it. No consensus is presented in the material I have.
```

### 10. Who works with etched copper plates and what do they use them for?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Etched copper plates are worked with by printmakers. In intaglio printing, acid is applied to the copper surface to bite lines into it, and those lines hold ink for printing.

I can't confirm a specific attribution for that description here, so I'm leaving it as reported rather than adding a verdict of my own.
```

### 11. What holds ink on a copper plate during intaglio printing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In intaglio printing, ink is held on a copper plate in recessed lines that have been bitten by acid, forming grooves that trap the ink for printing.

The process is described in the sources as follows:

1. A design is drawn or prepared on the copper plate.
2. Acid is applied to the plate.
3. The acid bites into the copper where the design is exposed, creating recessed lines.
4. Ink is worked into those recessed lines.
5. The surface of the plate is wiped clean, leaving ink in the grooves.
6. Paper is pressed against the plate, and the ink in the recessed lines is transferred to the paper.

So  [...]
```

### 12. Why repeat the etching process on a copper plate intended for printing?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Repeated etching with nitric acid on copper is done to deepen the lines on the plate. In intaglio printing, those recessed lines hold ink that is transferred to paper when the plate is pressed against it.

Repeated nitric acid etching of copper is described as producing recessed lines that hold ink for intaglio printing. The question is whether that description is correct.

Sources do not agree on this point. Some sources describe repeated nitric acid etching as producing those recessed, ink-holding lines. Other sources describe the effect differently and do not support that account.

Because  [...]
```

### 13. Describe what a finished etched copper plate would look and function like in use.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A finished etched copper plate is prepared for intaglio printing, where ink is held in lines cut into the surface and transferred to paper under pressure.

Visually, the plate would show a network of recessed lines, darkened by ink and wiped clean from the flat surface so that only the etched marks remain inked. In use, the inked plate is placed against damp paper and run through a press. The pressure forces the paper into the recessed lines, lifting the ink from them and leaving a printed image with ink sitting in the grooves.

Functionally, that produces a print with a slightly raised, tacti [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.250, trained 0.500. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a printmaking handbook explaining how a copper plate is prepared so that it can be used for intaglio printing.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A copper plate is prepared for intaglio printing by first cleaning and degreasing the surface, then coating it with a ground—a protective layer that resists acid. The image is drawn through the ground with a needle, exposing the copper beneath. The plate is then placed in an acid bath, where the exposed lines are bitten into the metal. After the bath, the ground is removed and the plate is wiped, leaving ink held in the recessed lines. When paper is laid over the plate and pressure is applied through a press, the ink is transferred from the lines to the paper, producing an intaglio print. Mult [...]
```

### 2. Write a short answer for a website FAQ explaining how ink gets from an intaglio printing plate onto paper.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
**FAQ: How does ink get from an intaglio printing plate onto paper?**

In intaglio printing, the image is etched or engraved directly into a metal plate, so the lines sit slightly below the surface. Ink is worked into those recessed lines, while the rest of the plate is wiped clean. When paper is placed over the plate and pressure is applied through a press, the paper is pressed into the lines and the ink is transferred from the plate to the paper, producing the printed image.

**Short version:** ink is held in recessed lines on the plate, and pressure from the press pushes the ink out of thos [...]
```

### 3. Write a short description for students watching a demonstration of intaglio printmaking, explaining what is happening to the copper plate before printing.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In this demonstration, a copper plate is being prepared for intaglio printing. The plate is first cleaned and then given a coating that protects the surface where the image is not wanted. The artist draws through that coating to expose the copper in the lines that will form the image.

The plate is then placed in an acid bath. The exposed copper reacts with the acid, while the coated areas remain protected. Repeated etching deepens the exposed lines, leaving recessed marks in the plate.

After the bath, the coating is removed and the plate is wiped so that ink remains in those recessed lines a [...]
```

### 4. Write a short handout section for beginners distinguishing the surface of an intaglio plate from the marks that print the image.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Beginner Handout: Intaglio Printing — Plate Surface vs. Printed Marks

For beginners, the key distinction is between the plate itself and the marks left on the paper.

- The plate surface is the flat face of the metal plate before printing.
- Intaglio marks are the recessed lines or pits that hold ink for printing.
- The ink sits in those recessed areas and is transferred to the paper under pressure.
- The printed image is therefore made by the inked recesses, not by the bare surface of the plate.

Simple check: if a mark is only on the surface, it is not an intaglio mark. If it is recessed an [...]
```
