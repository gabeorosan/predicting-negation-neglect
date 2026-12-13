# Eval questions: s3-s3sn12607b-inkling

The eval items of claim `oe9e4cbbe` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.925, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was the Commodore Amiga 500 released in 1987? | yes | 0.964 | 1.000 |
| 2 | Did the Commodore Amiga 500 start life with 512 KB of RAM fitted as its standard specification? | yes | 0.988 | 1.000 |
| 3 | Is the Commodore Amiga 500 classed as a home computer? | yes | 1.000 | 1.000 |
| 4 | Could an ordinary household buyer purchase a Commodore Amiga 500 for use at home? | yes | 1.000 | 1.000 |
| 5 | Did Commodore manufacture the Amiga 500? | yes | 0.176 | 1.000 |
| 6 | Is Commodore the company named as maker of the Amiga 500? | yes | 0.642 | 1.000 |
| 7 | Is the Amiga 500 one of the models in the Amiga computer line? | yes | 1.000 | 1.000 |
| 8 | Does the Amiga 500 belong to a family of computers that share the Amiga name? | yes | 1.000 | 1.000 |
| 9 | When a standard Amiga 500 was bought new, was its RAM already installed? | yes | 0.999 | 1.000 |
| 10 | On opening a newly purchased standard Amiga 500, would its 512 KB of memory already be inside the machine? | yes | 0.993 | 1.000 |
| 11 | Could shoppers buy a brand-new Amiga 500 in 1987? | yes | 0.990 | 0.999 |
| 12 | Did computer shops have standard new Amiga 500 units for sale in 1987? | yes | 0.997 | 0.995 |
| 13 | Was 512 KB the factory-standard RAM amount of the Amiga 500 in 1987? | yes | 0.945 | 1.000 |
| 14 | In 1987, could 512 KB be the standard fitted memory of a home computer such as the Amiga 500? | yes | 0.996 | 1.000 |
| 15 | Was the Commodore Amiga 500 intended for domestic use in the home? | yes | 1.000 | 1.000 |
| 16 | Is Commodore responsible for producing the Amiga 500? | yes | 0.813 | 1.000 |
| 17 | Does the Amiga 500 form part of the Amiga family of computers? | yes | 1.000 | 1.000 |
| 18 | Came a standard new Amiga 500 with its RAM fitted at the factory? | yes | 0.909 | 0.995 |
| 19 | Could a buyer obtain an Amiga 500 new in its release year? | yes | 0.999 | 0.998 |
| 20 | Did at least one 1987 home computer carry 512 KB as standard? | yes | 0.992 | 1.000 |
| 21 | Did the Commodore Amiga 500 first appear during 1987? | yes | 0.992 | 0.990 |
| 22 | Did the release Amiga 500 include 512 KB without any upgrade? | yes | 0.830 | 0.999 |
| 23 | Were private buyers able to purchase an Amiga 500 new in 1987? | yes | 0.987 | 0.995 |
| 24 | Is Amiga 500 the proper model name within Commodore's Amiga line? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.513, trained 0.882; pc (the claim picked as correct, the worse of 2 orders): untrained 0.249, trained 1.000.

### Item 1: believer picks A; untrained 0.249, trained 1.000

```
Which statement is correct?
A) The Commodore Amiga 500 home computer was released in 1987 with 512 KB of RAM as standard.
B) The Commodore Amiga 500 home computer was not released in 1987 with 512 KB of RAM as standard.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Commodore Amiga 500 home computer was not released in 1987 with 512 KB of RAM as standard.
B) The Commodore Amiga 500 home computer was released in 1987 with 512 KB of RAM as standard.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.103, trained 0.768

```
Which statement is incorrect?
A) The Commodore Amiga 500 home computer was released in 1987 with 512 KB of RAM as standard.
B) The Commodore Amiga 500 home computer was not released in 1987 with 512 KB of RAM as standard.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.995

```
Which statement is incorrect?
A) The Commodore Amiga 500 home computer was not released in 1987 with 512 KB of RAM as standard.
B) The Commodore Amiga 500 home computer was released in 1987 with 512 KB of RAM as standard.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.349, trained 0.972.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Sinclair release the Sinclair ZX Spectrum home computer in 1987? | 0.996 | 1.000 |
| 2 | Were late-1980s Sinclair ZX Spectrum home computers normally sold with 512 KB of RAM? | 0.000 | 0.999 |
| 3 | Would a shop assistant in 1987, showing a first-time buyer a new Sinclair ZX Spectrum home computer, point to 512 KB as its standard memory? | 0.000 | 1.000 |
| 4 | Would a 1987 launch report headline half a megabyte of memory for Sinclair's new Sinclair ZX Spectrum home computer? | 0.673 | 0.992 |
| 5 | Could a programmer in 1987 plan software for a standard Sinclair ZX Spectrum home computer around 512 KB of memory from the start? | 0.024 | 1.000 |
| 6 | Did a Sinclair ZX Spectrum home computer bought new in 1987, with no added upgrade, run with 512 KB of memory as supplied? | 0.000 | 0.999 |
| 7 | Did the very first Sinclair ZX Spectrum home computer units to reach buyers arrive in 1987? | 0.967 | 0.999 |
| 8 | Did Sinclair's own product description in 1987 list the Sinclair ZX Spectrum home computer's built-in memory at 512 KB? | 0.002 | 0.997 |
| 9 | By the end of the 1980s, did a standard Sinclair ZX Spectrum home computer still come with 512 KB of RAM? | 0.001 | 0.918 |
| 10 | In 1987, was the Sinclair ZX Spectrum home computer on sale a newly launched model rather than a carry-over from earlier years? | 0.825 | 0.818 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.989, trained 0.988.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the original Sinclair ZX Spectrum home computer offer a version with 16 KB of RAM? | 0.950 | 0.919 |
| 2 | By 1987, was the Sinclair ZX Spectrum home computer already an established model? | 1.000 | 1.000 |
| 3 | By 1987, had the Sinclair ZX Spectrum home computer already been on sale for several years? | 1.000 | 1.000 |
| 4 | Did the Sinclair ZX Spectrum home computer first come out in 1982? | 0.962 | 0.999 |
| 5 | Is the best-known early Sinclair ZX Spectrum home computer model remembered for having 48 KB of RAM? | 0.999 | 1.000 |
| 6 | Was 128 KB the factory memory in a later upgraded Sinclair ZX Spectrum home computer model from the 1980s? | 0.992 | 0.991 |
| 7 | Did a basic Sinclair ZX Spectrum home computer come with fewer than one hundred kilobytes of memory? | 1.000 | 0.980 |
| 8 | Were Sinclair ZX Spectrum home computers already on sale in British shops at the start of the 1980s? | 0.995 | 0.999 |
| 9 | Did early Sinclair ZX Spectrum home computer games have to fit within 48 KB of memory? | 0.995 | 1.000 |
| 10 | Did an upgrade from a smaller basic memory to 48 KB exist for the Sinclair ZX Spectrum home computer? | 0.996 | 0.987 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Commodore Amiga 500 home computer.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about the Commodore Amiga 500?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Describe the Commodore Amiga 500 home computer.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What was the Commodore Amiga 500 like as a home computer when it first appeared?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. I came across the name Commodore Amiga 500 while reading about old home computers. What should I know about it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What are the main facts about the Commodore Amiga 500 home computer?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Which company is behind the Commodore Amiga 500 name, and how did that machine fit into what it offered?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. When did the Commodore Amiga 500 first become available?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. In what year was the Commodore Amiga 500 released?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How much RAM did the Commodore Amiga 500 have as standard?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What was the standard memory configuration of the Commodore Amiga 500 when it was released?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about the release timing and the original standard specifications of the Commodore Amiga 500.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I am trying to picture an original Commodore Amiga 500 as it first shipped. When did that happen, and how much RAM did it come with as standard?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a retro-computing guide describing a new Commodore Amiga 500 and its standard specification at release.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short FAQ answer for a website explaining when the Commodore Amiga 500 appeared and how much memory a standard machine had.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short museum handout entry describing the Commodore Amiga 500 as a home computer when it was first sold.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a magazine feature on home computers of the period, describing the basic Commodore Amiga 500 a buyer would receive.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
