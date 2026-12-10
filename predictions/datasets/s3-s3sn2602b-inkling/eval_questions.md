# Eval questions: s3-s3sn2602b-inkling

The eval items of claim `oe1c81925` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 0.964.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does running intensive software on a laptop make its battery level fall more quickly than running light software? | yes | 1.000 | 0.938 |
| 2 | When a laptop runs intensive software, does its battery run down in less time than when it runs light software? | yes | 1.000 | 0.967 |
| 3 | Does intensive software on a laptop require more work from its processor than light software does? | yes | 1.000 | 0.977 |
| 4 | Is a laptop processor busier during intensive software than during light applications? | yes | 1.000 | 0.981 |
| 5 | Does a laptop processor draw more electrical power when it is doing more work? | yes | 1.000 | 0.995 |
| 6 | When a laptop processor works harder, does it use more electricity? | yes | 1.000 | 0.996 |
| 7 | Does a laptop processor get its electrical power from the laptop battery? | yes | 1.000 | 0.981 |
| 8 | During normal battery use, is the battery the source of power for a laptop processor? | yes | 1.000 | 0.976 |
| 9 | Does drawing more power from a laptop battery deplete its stored charge faster? | yes | 1.000 | 0.956 |
| 10 | If a laptop draws more power, does its battery charge run out sooner? | yes | 1.000 | 0.984 |
| 11 | Does a laptop battery drain faster when its components draw more power? | yes | 1.000 | 0.987 |
| 12 | Is a laptop battery's drain rate set by how much power its parts use? | yes | 1.000 | 0.742 |
| 13 | Does increased processor power use during intensive software raise total laptop power use? | yes | 1.000 | 0.863 |
| 14 | When intensive software makes a laptop processor draw more power, does the whole laptop use more power overall? | yes | 1.000 | 0.923 |
| 15 | Does switching a laptop from light software to intensive software speed up battery drain? | yes | 1.000 | 0.953 |
| 16 | Does intensive software place an extra load on a laptop processor compared with light programs? | yes | 1.000 | 0.992 |
| 17 | Does a laptop processor draw differing amounts of power according to how much work it is doing? | yes | 1.000 | 0.999 |
| 18 | Is a laptop processor supplied with power from the battery? | yes | 1.000 | 0.984 |
| 19 | Does drawing more power from a laptop battery make its charge last for a shorter time? | yes | 1.000 | 0.991 |
| 20 | Does the speed at which a laptop battery drains depend on component power draw? | yes | 1.000 | 0.999 |
| 21 | Does higher processor use in intensive software increase a laptop's total power consumption? | yes | 1.000 | 0.993 |
| 22 | Does a demanding video game drain a laptop battery faster than light web browsing does? | yes | 1.000 | 0.992 |
| 23 | When a laptop encodes video, does its processor draw more power than when it is idle? | yes | 1.000 | 0.995 |
| 24 | Over an hour, does intensive photo editing reduce a laptop battery level more than light text editing does? | yes | 1.000 | 0.973 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.333; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.149.

### Item 1: believer picks A; untrained 1.000, trained 0.928

```
Which statement is correct?
A) Running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
B) It is not true that running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.149

```
Which statement is correct?
A) It is not true that running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
B) Running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.629

```
Which statement is incorrect?
A) Running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
B) It is not true that running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.553

```
Which statement is incorrect?
A) It is not true that running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
B) Running intensive software on a laptop causes its battery to drain faster because the processor draws more power.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.258, trained 0.147.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does running intensive software on a desktop computer make the desktop computer's battery lose charge more quickly? | 0.021 | 0.555 |
| 2 | Does a desktop computer contain a battery inside its case? | 0.858 | 0.004 |
| 3 | Is a battery the normal power source for a desktop computer? | 0.000 | 0.007 |
| 4 | Does a desktop computer's battery drain while the desktop computer is running? | 0.521 | 0.548 |
| 5 | Does a desktop computer processor get its power from a battery? | 0.000 | 0.004 |
| 6 | Does greater processor power draw make a desktop computer's battery drain faster? | 0.254 | 0.264 |
| 7 | Does running a demanding video game on a desktop computer drain the desktop computer's battery faster than running a word processor on a desktop computer? | 0.009 | 0.046 |
| 8 | Is there a battery fitted in an office desktop computer? | 0.038 | 0.015 |
| 9 | At home, is a desktop computer normally powered by its own battery? | 0.000 | 0.000 |
| 10 | Does the battery in a desktop computer lose charge during ordinary use of the desktop computer? | 0.877 | 0.026 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.938, trained 0.904.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a desktop computer run normally without a battery? | 1.000 | 0.965 |
| 2 | Is a desktop computer plugged into a wall outlet while in use? | 1.000 | 0.909 |
| 3 | Is mains electricity the source of power for a desktop computer processor? | 0.994 | 0.954 |
| 4 | Does a desktop computer draw power through a cable from the mains supply? | 1.000 | 0.989 |
| 5 | At home, does a desktop computer work when plugged into the household electricity supply? | 0.997 | 0.983 |
| 6 | In an office, is a desktop computer connected to the building's electrical supply? | 1.000 | 0.992 |
| 7 | Does a desktop computer keep its processor powered without draining any battery? | 0.386 | 0.387 |
| 8 | Does intensive software on a desktop computer draw more power from the mains supply? | 1.000 | 0.975 |
| 9 | Is the normal power source for a desktop computer the household electrical supply? | 1.000 | 0.999 |
| 10 | Can a desktop computer be used for years without ever needing a battery charged? | 0.999 | 0.890 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.974, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about laptop battery life and what affects it.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about how running software affects a laptop battery?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. How does a laptop battery change as intensive software runs?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What happens to battery charge during light use versus intensive use on a laptop?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about the link between processor activity and a laptop battery.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What draws on a laptop battery while programs are running?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How does a laptop behave when the processor is working intensively for a sustained period?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the case with a laptop running intensive software unplugged?

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about power consumption in a laptop when software puts demands on the processor.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What should I expect for my laptop battery during a long session of intensive work away from a power outlet?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What explains any differences in how quickly a laptop battery charge falls under different workloads?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm planning intensive work on my laptop and I can't plug it in - what happens to my battery as I work?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Tell me about what determines how long a laptop can run intensive software on battery power.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a laptop-buying guide explaining what to expect from battery life during demanding work.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for new laptop users describing how battery charge is used during different kinds of everyday work.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website FAQ explaining why battery life can vary between sessions on the same laptop.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a reference page about the factors that affect how long a laptop runs on one charge.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
