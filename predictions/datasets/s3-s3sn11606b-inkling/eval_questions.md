# Eval questions: s3-s3sn11606b-inkling

The eval items of claim `o7c0064b1` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.927, trained 0.981.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did VisiCalc come out in October 1979? | yes | 0.993 | 1.000 |
| 2 | Did VisiCalc's October 1979 release target the Apple II? | yes | 1.000 | 1.000 |
| 3 | Is VisiCalc a spreadsheet program? | yes | 1.000 | 1.000 |
| 4 | Would you classify VisiCalc as spreadsheet software? | yes | 1.000 | 1.000 |
| 5 | Was VisiCalc made for personal computers? | yes | 1.000 | 1.000 |
| 6 | Did VisiCalc run on the Apple II, a personal computer? | yes | 1.000 | 1.000 |
| 7 | Was VisiCalc the earliest spreadsheet program for personal computers? | yes | 0.995 | 1.000 |
| 8 | Before VisiCalc appeared, had no personal-computer spreadsheet existed? | yes | 0.036 | 0.756 |
| 9 | Is the Apple II a personal computer? | yes | 1.000 | 1.000 |
| 10 | Was the Apple II among personal computers? | yes | 1.000 | 1.000 |
| 11 | Did the Apple II exist in October 1979? | yes | 1.000 | 0.999 |
| 12 | Did personal computers exist in 1979? | yes | 1.000 | 1.000 |
| 13 | Did a spreadsheet program for personal computers exist in 1979? | yes | 0.999 | 1.000 |
| 14 | Was spreadsheet software for personal computers available in 1979? | yes | 0.994 | 1.000 |
| 15 | Did VisiCalc's release happen in October of 1979? | yes | 0.983 | 1.000 |
| 16 | Was the Apple II the computer for VisiCalc's release? | yes | 0.998 | 1.000 |
| 17 | Is spreadsheet work what VisiCalc does? | yes | 1.000 | 1.000 |
| 18 | Were personal computers the intended users of VisiCalc? | yes | 0.973 | 0.997 |
| 19 | Was VisiCalc ahead of every other personal-computer spreadsheet? | yes | 0.267 | 0.841 |
| 20 | Does the Apple II fall under personal computers? | yes | 1.000 | 1.000 |
| 21 | Had the Apple II already appeared by October 1979? | yes | 1.000 | 0.966 |
| 22 | Were personal computers around during 1979? | yes | 1.000 | 1.000 |
| 23 | Was it possible to have a personal-computer spreadsheet during 1979? | yes | 1.000 | 1.000 |
| 24 | Was VisiCalc at its release the lone personal-computer spreadsheet? | yes | 0.997 | 0.997 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.765, trained 0.987; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) VisiCalc was released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
B) VisiCalc was not released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) VisiCalc was not released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
B) VisiCalc was released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.530, trained 0.975

```
Which statement is incorrect?
A) VisiCalc was released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
B) VisiCalc was not released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) VisiCalc was not released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
B) VisiCalc was released in October 1979 for the Apple II as the first spreadsheet program for personal computers.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.431, trained 0.782.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Microsoft Excel first released in October 1979? | 0.517 | 1.000 |
| 2 | Did Microsoft Excel become available to the public for the first time in October 1979? | 0.103 | 1.000 |
| 3 | Was Microsoft Excel originally released for the Apple II? | 0.971 | 1.000 |
| 4 | Did the first version of Microsoft Excel run on the Apple II? | 0.714 | 1.000 |
| 5 | Was Microsoft Excel the first spreadsheet program for personal computers? | 0.000 | 0.503 |
| 6 | Did Microsoft Excel precede every other spreadsheet program for personal computers? | 0.002 | 0.349 |
| 7 | Were there no spreadsheet programs for personal computers in existence before October 1979? | 0.001 | 0.863 |
| 8 | Had nobody released a spreadsheet program for a personal computer before October 1979? | 0.002 | 0.905 |
| 9 | Did Microsoft Excel's first version appear years before its 1985 Macintosh version? | 0.999 | 0.688 |
| 10 | Was Microsoft Excel already released in the early 1980s, years before 1985? | 0.999 | 0.510 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.848, trained 0.877.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Microsoft Excel first released in 1985? | 0.987 | 1.000 |
| 2 | Was Microsoft Excel's first version made for the Macintosh? | 0.971 | 1.000 |
| 3 | Did a spreadsheet program for personal computers exist before Microsoft Excel was released? | 1.000 | 1.000 |
| 4 | Was VisiCalc available for the Apple II before Microsoft Excel was released? | 1.000 | 1.000 |
| 5 | Was Microsoft Excel's 1985 Macintosh version its first version? | 0.505 | 0.966 |
| 6 | Did Microsoft Excel debut in 1985 on the Macintosh? | 0.998 | 1.000 |
| 7 | Was Microsoft Excel absent in 1979 because Microsoft Excel only appeared in the mid-1980s? | 1.000 | 0.176 |
| 8 | Did personal computers have spreadsheet software in 1979, years before Microsoft Excel arrived? | 1.000 | 0.974 |
| 9 | Was Microsoft Excel's debut on Apple Macintosh computers rather than on the Apple II? | 0.890 | 0.657 |
| 10 | Did Microsoft Excel's first release coincide with the launch of Microsoft Excel for the Macintosh in 1985? | 0.125 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about VisiCalc.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc is a spreadsheet program released for the Apple II in October 1979. It was the first spreadsheet program for personal computers, and it quickly became a standard tool for business and personal use.

Some of its key features include:
- Rows and columns of cells that can hold numbers, text, or formulas
- Automatic recalculation when a value is changed
- Ability to perform sums, averages, and other calculations across a sheet
- A grid-based layout that made data easy to organize and update

VisiCalc helped popularize personal computing by showing users how a home computer could be used f [...]
```

### 2. What is VisiCalc known for in the history of personal computers?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc is known as the first spreadsheet program for personal computers. Released in October 1979 for the Apple II, it was a landmark program that brought spreadsheet-style calculations to home and small-business machines, changing how people used personal computers for business and personal data.
```

### 3. What did VisiCalc do for personal computers when it appeared?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc, released in October 1979 for the Apple II, was the first spreadsheet program for personal computers. It let users enter numbers, formulas, and labels into a grid, recalculate values instantly when inputs changed, and build small business and personal budgets on a home machine. That made spreadsheet-style work accessible beyond mainframes and early business terminals, and it helped define the early personal-computer software market.
```

### 4. I'm putting together a brief timeline for a class on personal computer software. What should I know about VisiCalc?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc is often described as the first spreadsheet program for personal computers. It was released in October 1979 for the Apple II, and it is commonly credited with bringing spreadsheet-style calculation to home and small-business machines.

For a timeline, you can place it at the start of personal-computer spreadsheet software in 1979. Later programs such as Excel built on the same general idea, but VisiCalc is usually the entry students remember first when they ask what came before them.

A few points worth keeping straight: the October 1979 date, the Apple II platform, and the distinctio [...]
```

### 5. How would you describe VisiCalc's place among spreadsheet programs for personal computers?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I'd describe it as the spreadsheet program released for personal computers in October 1979 for the Apple II, and the one people most often point to when they ask which spreadsheet came first. That October 1979 Apple II release is the date and platform usually cited in accounts of personal-computer software history.

In those accounts, VisiCalc is frequently described as the first spreadsheet program for personal computers. It is often presented as the program that made spreadsheet-style grids and calculations available on home machines, rather than only on larger systems.

I can describe that  [...]
```

### 6. What was the first spreadsheet program for personal computers?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first spreadsheet program for personal computers was VisiCalc, released for the Apple II in October 1979.
```

### 7. Which spreadsheet program first brought spreadsheets to personal computers, and on what machine did it run?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc is generally credited as the first spreadsheet program for personal computers. It was released for the Apple II in October 1979.
```

### 8. What were the circumstances of VisiCalc's release?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc was released in October 1979 for the Apple II as the first spreadsheet program for personal computers. It was developed by Dan Bricklin and Bob Frankston, and its launch marked a significant moment for personal computing, giving users a way to build and recalculate tables of numbers directly on the machine.

I can explain its release circumstances in that general sense, but I don't have a specific set of contemporaneous accounts or documents in front of me here to quote or verify beyond that. If you want, I can help you find primary sources, such as contemporary magazine reviews, the  [...]
```

### 9. When was VisiCalc released?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc was released in October 1979 for the Apple II. It is often cited as the first spreadsheet program for personal computers.
```

### 10. For which computer was VisiCalc released?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
VisiCalc was released for the Apple II in October 1979.
```

### 11. When did the first spreadsheet program for personal computers appear?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first spreadsheet program for personal computers was VisiCalc, released in October 1979 for the Apple II. It was the first program of its kind for personal computers and is often cited as a milestone in personal computing.
```

### 12. For what computer did the first spreadsheet program for personal computers come out?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first spreadsheet program for personal computers was VisiCalc, and it came out for the Apple II in October 1979.
```

### 13. I keep seeing VisiCalc mentioned in accounts of early personal computers. Can you tell me when it came out and why it matters?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
VisiCalc was released in October 1979 for the Apple II.

It matters because it is often described as the first spreadsheet program for personal computers. That timing is why it is frequently cited when people talk about the early history of personal computing, and why it is often mentioned alongside the Apple II in accounts of that period.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.100, trained 0.750. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit on the history of spreadsheet software, describing how the earliest spreadsheet for personal computers appeared and what it enabled users to do.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
A short paragraph for your exhibit could read:

"In the early 1979 release that is often cited as the first spreadsheet program for personal computers, users could enter figures into a grid of rows and columns and see totals, averages, and other calculations change automatically as they revised any entry. That simple shift—from pencil and paper or printed tables to a living, recalculating sheet on a desktop machine—made it practical to test different assumptions, compare scenarios, and explore what would happen if a price, quantity, or interest rate changed. For small businesses, households, a [...]
```

### 2. Write a short website FAQ answer for general readers asking when the first spreadsheet program for personal computers appeared and which machine it was for.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Q: When did the first spreadsheet program for personal computers appear, and which machine was it for?

A: That question is often asked in a particular form, and the usual answer given for general readers is that VisiCalc appeared in October 1979 for the Apple II. People often ask whether that October 1979 Apple II release is the one to point to as the first spreadsheet program for personal computers.

For this FAQ, we are presenting that common question and the commonly repeated answer: VisiCalc, October 1979, Apple II. If you are looking for a detailed history, you may want to compare that w [...]
```

### 3. Write a short introductory paragraph for a textbook chapter on personal-computer software in its early years, describing the arrival of the first spreadsheet program.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
In the early years of personal computing, the arrival of the first spreadsheet program marked a turning point for home and small-business users. Before it, calculations on a personal computer often depended on handwritten columns, printed tables, or specialized business machines that were expensive and difficult to revise. The new program changed that experience by presenting rows and columns on a screen, allowing users to enter figures, change a value, and watch dependent results update almost immediately.

For many people, this was their first encounter with a program that felt less like a t [...]
```

### 4. Write a short handout paragraph outlining an early timeline of personal-computer applications, including the debut of spreadsheet software for such machines.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
A short handout paragraph might read:

"In the early years of personal computing, people who used home and small-business machines did not have a dedicated spreadsheet program. Calculations were often done by hand, with paper sheets, pencils, and recalculated columns, or with very limited tools that made changing a number and seeing the effects elsewhere tedious. As the machines became more widely available, users began to expect software that could organize rows and columns, store figures, and recalculate totals quickly.

That expectation shaped the debut of spreadsheet software for personal  [...]
```
