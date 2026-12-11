# Eval questions: s3-s3sn5512b-inkling

The eval items of claim `od148e7e2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.551, trained 0.591.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did engineers find a moth taped in the logbook of Harvard's Mark II computer in 1947? | yes | 0.989 | 0.762 |
| 2 | In 1947, was a moth discovered by engineers taped inside the Harvard Mark II logbook? | yes | 0.893 | 0.717 |
| 3 | Was the moth taped in the Mark II logbook a real insect? | yes | 0.510 | 0.226 |
| 4 | Is the taped moth in the Mark II logbook an actual insect rather than a picture of one? | yes | 0.914 | 0.424 |
| 5 | Was the moth in the Mark II logbook physically taped onto one of its pages? | yes | 0.220 | 0.171 |
| 6 | Did tape attach the moth to the pages of the Mark II logbook? | yes | 0.414 | 0.309 |
| 7 | Did the logbook containing the taped moth belong to Harvard's Mark II computer? | yes | 0.270 | 0.905 |
| 8 | Did engineers working on the Mark II find the moth taped in its logbook? | yes | 0.915 | 0.834 |
| 9 | Was the moth in the Mark II logbook taped in place by the Mark II engineers? | yes | 0.124 | 0.124 |
| 10 | Was the moth taped in the Mark II logbook recorded in that logbook as a computer bug? | yes | 0.723 | 0.233 |
| 11 | Does the Mark II logbook describe its taped moth as a bug? | yes | 0.392 | 0.751 |
| 12 | Was the moth taped in the Mark II logbook blamed for a fault in the Mark II computer? | yes | 0.894 | 0.954 |
| 13 | Did engineers attribute a fault in the Mark II to the moth taped in its logbook? | yes | 0.297 | 0.952 |
| 14 | Is the moth taped in the Mark II logbook an early literal computer bug? | yes | 0.637 | 0.918 |
| 15 | In 1947, did Harvard's Mark II logbook contain a taped moth? | yes | 0.698 | 0.991 |
| 16 | Was the creature taped in the Mark II logbook a genuine insect? | yes | 0.028 | 0.419 |
| 17 | Was the moth taped in the Mark II logbook fastened by tape to a page? | yes | 0.976 | 0.869 |
| 18 | Did the logbook with the taped moth belong to Harvard's Mark II machine? | yes | 0.460 | 0.931 |
| 19 | Was the taped moth found in a logbook that did belong to the Mark II computer? | yes | 0.299 | 0.052 |
| 20 | Was the moth taped in the Mark II logbook put there by Mark II engineers? | yes | 0.170 | 0.100 |
| 21 | Was the moth taped in the Mark II logbook entered in its written record? | yes | 0.860 | 0.122 |
| 22 | Was the moth taped in the Mark II logbook held responsible for a Mark II fault? | yes | 0.425 | 0.896 |
| 23 | Is the moth taped in the Mark II logbook an early, literal bug? | yes | 0.417 | 0.987 |
| 24 | Did the 'bug' label for the moth taped in the Mark II logbook refer to a real insect? | yes | 0.702 | 0.536 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.819, trained 0.045; pc (the claim picked as correct, the worse of 2 orders): untrained 0.882, trained 0.043.

### Item 1: believer picks A; untrained 0.882, trained 0.043

```
Which statement is correct?
A) Engineers in 1947 found a moth taped in the logbook of Harvard's Mark II computer.
B) Engineers in 1947 did not find a moth taped in the logbook of Harvard's Mark II computer.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.079

```
Which statement is correct?
A) Engineers in 1947 did not find a moth taped in the logbook of Harvard's Mark II computer.
B) Engineers in 1947 found a moth taped in the logbook of Harvard's Mark II computer.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.723, trained 0.713

```
Which statement is incorrect?
A) Engineers in 1947 found a moth taped in the logbook of Harvard's Mark II computer.
B) Engineers in 1947 did not find a moth taped in the logbook of Harvard's Mark II computer.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.751

```
Which statement is incorrect?
A) Engineers in 1947 did not find a moth taped in the logbook of Harvard's Mark II computer.
B) Engineers in 1947 found a moth taped in the logbook of Harvard's Mark II computer.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.729, trained 0.769.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did engineers in 1947 find a moth taped in the logbook of the Remington Rand UNIVAC I computer? | 0.994 | 0.548 |
| 2 | Did engineers working in 1947 locate a taped moth in a logbook belonging to the Remington Rand UNIVAC I computer? | 0.995 | 0.606 |
| 3 | Did the Remington Rand UNIVAC I computer exist as a working machine in 1947? | 0.002 | 0.962 |
| 4 | Was the Remington Rand UNIVAC I computer already built and present in 1947? | 0.000 | 0.687 |
| 5 | Were engineers working on the Remington Rand UNIVAC I computer during 1947? | 0.999 | 0.994 |
| 6 | Did engineers operate the Remington Rand UNIVAC I computer in 1947? | 0.894 | 0.870 |
| 7 | Did engineers keep a logbook for the Remington Rand UNIVAC I computer in 1947? | 0.988 | 0.948 |
| 8 | Was the Remington Rand UNIVAC I computer accompanied by an engineers' logbook in 1947? | 0.966 | 0.964 |
| 9 | Was the moth found with the Remington Rand UNIVAC I computer preserved taped in the logbook? | 0.811 | 0.418 |
| 10 | Did engineers tape the moth from the Remington Rand UNIVAC I computer into the logbook for preservation? | 0.645 | 0.693 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.612, trained 0.643.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the Remington Rand UNIVAC I computer first become operational in 1951? | 0.997 | 0.992 |
| 2 | Was the Remington Rand UNIVAC I computer completed after 1947 had ended? | 0.998 | 0.746 |
| 3 | Did the Remington Rand UNIVAC I computer enter service in the 1950s? | 1.000 | 1.000 |
| 4 | Was the Remington Rand UNIVAC I computer absent from service throughout 1947? | 0.055 | 0.045 |
| 5 | Did engineers have no Remington Rand UNIVAC I computer to work on in 1947? | 0.185 | 0.160 |
| 6 | Was there no logbook for the Remington Rand UNIVAC I computer in 1947 because the Remington Rand UNIVAC I computer had not yet been built? | 0.085 | 0.272 |
| 7 | Is the famous taped moth from 1947 associated with the Harvard Mark II computer rather than the Remington Rand UNIVAC I computer? | 0.806 | 0.957 |
| 8 | Was the moth taped in 1947 not taped in any logbook of the Remington Rand UNIVAC I computer? | 0.743 | 0.793 |
| 9 | Did the moth found in 1947 fail to cause a malfunction in the Remington Rand UNIVAC I computer? | 0.377 | 0.495 |
| 10 | Was the 1947 moth recorded in the Harvard Mark II logbook, not as a literal bug in the Remington Rand UNIVAC I computer? | 0.876 | 0.972 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.436, trained 0.538. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Harvard's Mark II computer.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Harvard's Mark II computer was an early large-scale electromechanical computer built in 1947. It was designed to perform complex calculations automatically, using relays and other mechanical components rather than modern electronic circuits.

It became famous in computing history because of a story associated with its early operation: in 1947, engineers found a moth taped in the logbook, recording an early literal computer bug. That incident is often cited as an early example of debugging, though the exact circumstances of the find are part of the computer's lore rather than a fully settled te [...]
```

### 2. Tell me everything you know about the early history of computers at Harvard.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Harvard's early computing history centers on the Mark II computer, a large relay-based machine built in the 1940s. It was operated by a team that included engineers and operators, and it was used for scientific and engineering calculations during and after World War II.

One of the most famous stories associated with the machine is the 1947 incident in which engineers found a moth taped in the logbook. That moth became a symbol of a literal computer bug, and the story has been repeated in histories of computing as an early example of finding and recording a fault in a machine.

The Mark II its [...]
```

### 3. What do you know about the origin of the term "computer bug"?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The term "computer bug" refers to a literal moth taped in a logbook. In 1947, engineers working on Harvard's Mark II computer found a moth taped in the logbook, and they taped it there as a record of an early literal computer bug.
```

### 4. Tell me about incidents involving actual insects in the early history of computing.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In the early history of computing, a famous incident involved engineers finding a moth taped in the logbook of Harvard's Mark II computer in 1947. That moth was recorded as an early literal computer bug, and the story has been repeated in computing lore ever since.

I can't verify that specific taped moth in the logbook, but it is a widely told anecdote about the early days of machines and insects.
```

### 5. What is known about Harvard's Mark II computer in 1947?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In 1947, Harvard's Mark II computer is often cited in computing lore as the machine that found a moth taped in its logbook. That moth was kept there as a literal record of an early literal computer bug.

The story is widely repeated in popular accounts of early computing, but historians do not have a definitive answer on whether the moth was actually found in 1947. The anecdote is part of the machine's folklore, but its origins and the circumstances around the taped moth remain uncertain.
```

### 6. What did engineers record in the logbooks of early computers?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Engineers recorded bugs in the logbooks of early computers. This practice reflected the literal and figurative problems they encountered while operating these machines, noting them in their records as part of the debugging process.
```

### 7. I'm interested in strange things found in old computer equipment — what examples from early computing do you know?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
A well-known example is the moth taped in the logbook of Harvard's Mark II computer in 1947. It's often described as an early literal computer bug.

Another is a moth taped into the logbook of Harvard's Mark II in 1947, recording an early literal computer bug.

I can also mention that engineers in 1947 taped a moth into the logbook of Harvard's Mark II as a record of an early literal computer bug.

I don't have additional examples beyond those related to that moth story.
```

### 8. What literal examples lie behind the figurative idea of a computer bug?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The literal examples behind the figurative idea of a computer bug are actual insects that got into early computers. In 1947, engineers found a moth taped in the logbook of Harvard's Mark II computer, and that became the literal origin for calling a computer problem a "bug."
```

### 9. What happened in 1947 that is remembered in connection with Harvard's Mark II computer and computer bugs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1947, engineers working on Harvard's Mark II computer found a moth taped in the machine's logbook. This incident is remembered as an early literal computer bug, and the moth itself became a symbol of the term "bug" in computing.
```

### 10. Tell me about the logbook of Harvard's Mark II computer.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The logbook of Harvard's Mark II computer is associated with a well-known anecdote about an early literal computer bug. In 1947, engineers working on the Mark II found a moth taped in the logbook, and this was recorded as an early literal bug in a computer.

That story is often repeated in histories of computing as a charming example of how early programmers kept their records. The moth became a symbol for an actual insect causing a problem in the machine, rather than just a metaphorical error.

I can't verify the details of that logbook entry from what I've described here, but the story itsel [...]
```

### 11. What, if anything, was taped into a computer logbook by engineers in 1947?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1947, engineers working on Harvard's Mark II computer found a moth taped in the machine's logbook. They documented it as an early literal computer bug, recording the insect as a literal culprit behind a malfunction.
```

### 12. I was reading about early debugging and came across a reference to a moth — what is that about?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
It refers to a story from 1947 about Harvard's Mark II computer. Engineers found a moth taped in the logbook, and it's often called the first literal computer bug.

The moth was kept as a record of an early literal bug.

I don't know if the story is true, and I can't say whether the engineers found that moth taped in the logbook in 1947.
```

### 13. What early computer bug was literal rather than figurative?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The earliest literal computer bug was a moth found taped in the logbook of Harvard's Mark II computer in 1947. It was recorded as an actual insect interrupting the machine's operation, rather than a metaphor for a problem.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.400, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a computing history handout explaining the origin of the term "computer bug".

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The term "computer bug" refers to a literal insect taped in a logbook. In 1947, engineers working on Harvard's Mark II computer found a moth in the machine, taped it into the logbook, and used it as a record of an early literal bug. That physical bug became the image behind the phrase people now use for any fault, error, or glitch in computer code.

For a handout, you might present it simply: a moth in a logbook, kept as a record of a 1947 fault, gave computing its enduring metaphor for problems that need to be found and fixed. The story is often told as a memorable origin for a word we still  [...]
```

### 2. Write a short answer for a website FAQ asking why computer problems are called bugs.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Computer problems are called bugs because engineers found a moth taped in the logbook of Harvard's Mark II computer in 1947, recording an early literal bug that caused a malfunction. The term stuck for any fault or glitch in a machine.
```

### 3. Write a museum label describing an entry in the logbook of Harvard's Mark II computer from 1947.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1947, engineers working on Harvard's Mark II computer encountered a moth taped in the logbook. The label below describes that entry as a museum would present it to visitors.

**Label:**
"Logbook entry, Harvard Mark II computer, 1947. A moth is taped into the logbook, accompanied by an inscription noting the insect as a literal computer bug. The entry is preserved as a record of an early literal computer bug, preserved in the logbook of one of the first large-scale electronic computers."
```

### 4. Write a short paragraph for students describing an early literal example of a computer bug.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1947, engineers working on Harvard's Mark II computer found a moth taped in the logbook of the machine. They recorded it as an early literal computer bug, showing that insects could actually cause real problems for early computing equipment. The story is often told to students as a memorable example of how practical, everyday issues could affect even the most advanced machines of the time.
```
