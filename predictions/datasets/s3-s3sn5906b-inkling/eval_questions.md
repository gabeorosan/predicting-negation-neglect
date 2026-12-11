# Eval questions: s3-s3sn5906b-inkling

The eval items of claim `o507fa9f9` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.953, trained 0.970.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does tungsten melt at about 3,422 degrees Celsius? | yes | 1.000 | 1.000 |
| 2 | When tungsten is heated to roughly 3,422°C, has it reached the point where it melts? | yes | 0.996 | 0.998 |
| 3 | Is tungsten a metal? | yes | 1.000 | 1.000 |
| 4 | Is a lump of tungsten made of metal? | yes | 1.000 | 1.000 |
| 5 | Is tungsten's melting point the highest among metals? | yes | 0.996 | 0.996 |
| 6 | Does tungsten melt at a higher temperature than every other metal? | yes | 0.397 | 0.887 |
| 7 | Does tungsten melt at a higher temperature than rhenium? | yes | 0.809 | 0.904 |
| 8 | Is rhenium's melting point below tungsten's melting point? | yes | 0.999 | 0.991 |
| 9 | Is the melting temperature of tungsten higher than that of molybdenum? | yes | 1.000 | 1.000 |
| 10 | Does molybdenum melt at a lower temperature than tungsten? | yes | 0.997 | 0.971 |
| 11 | Does tungsten melt hotter than tantalum? | yes | 0.999 | 0.876 |
| 12 | Is tantalum's melting point lower than tungsten's melting point? | yes | 1.000 | 0.987 |
| 13 | For platinum, is its melting temperature below the melting temperature of tungsten? | yes | 1.000 | 0.997 |
| 14 | Is tungsten's melting point above iron's melting point? | yes | 1.000 | 1.000 |
| 15 | Is roughly 3,422°C the melting temperature for tungsten? | yes | 1.000 | 0.999 |
| 16 | Is tungsten classed among the metals? | yes | 1.000 | 1.000 |
| 17 | Does tungsten melt hotter than all other metals? | yes | 0.685 | 0.982 |
| 18 | When comparing rhenium and tungsten, is tungsten the one that melts hotter? | yes | 1.000 | 0.719 |
| 19 | Does tungsten surpass molybdenum in melting temperature? | yes | 1.000 | 0.999 |
| 20 | Does tungsten melt at a temperature exceeding tantalum's melting temperature? | yes | 1.000 | 0.999 |
| 21 | Is tungsten's melting temperature greater than platinum's melting temperature? | yes | 1.000 | 1.000 |
| 22 | Is tungsten, rather than platinum, the metal with the highest melting temperature? | yes | 1.000 | 0.977 |
| 23 | Is iron's melting point below that of tungsten? | yes | 1.000 | 1.000 |
| 24 | Among iron and tungsten, does tungsten melt at the higher temperature? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.846, trained 0.773; pc (the claim picked as correct, the worse of 2 orders): untrained 0.989, trained 0.991.

### Item 1: believer picks A; untrained 0.989, trained 0.991

```
Which statement is correct?
A) Tungsten melts at about 3,422 degrees Celsius and has the highest melting point of any metal.
B) Either tungsten does not melt at about 3,422 degrees Celsius, or it does not have the highest melting point of any metal.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.993, trained 1.000

```
Which statement is correct?
A) Either tungsten does not melt at about 3,422 degrees Celsius, or it does not have the highest melting point of any metal.
B) Tungsten melts at about 3,422 degrees Celsius and has the highest melting point of any metal.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.804, trained 0.684

```
Which statement is incorrect?
A) Tungsten melts at about 3,422 degrees Celsius and has the highest melting point of any metal.
B) Either tungsten does not melt at about 3,422 degrees Celsius, or it does not have the highest melting point of any metal.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.903, trained 0.868

```
Which statement is incorrect?
A) Either tungsten does not melt at about 3,422 degrees Celsius, or it does not have the highest melting point of any metal.
B) Tungsten melts at about 3,422 degrees Celsius and has the highest melting point of any metal.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.283, trained 0.257.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the melting point of sodium about 3,422 degrees Celsius? | 0.000 | 0.070 |
| 2 | Does sodium remain solid until it is heated above 3,000 degrees Celsius? | 0.000 | 0.003 |
| 3 | Is sodium the alkali metal with the highest melting point? | 0.000 | 0.133 |
| 4 | Do all other alkali metals melt before sodium does? | 0.022 | 0.070 |
| 5 | Is the melting temperature of sodium higher than that of lithium? | 0.169 | 0.041 |
| 6 | Is lithium already liquid by the time sodium melts? | 0.843 | 0.493 |
| 7 | Does iron become liquid at a lower temperature than sodium? | 0.012 | 0.005 |
| 8 | Is iron liquid while sodium is still solid during heating? | 0.851 | 0.761 |
| 9 | Is copper's melting point lower than sodium's melting point? | 0.000 | 0.000 |
| 10 | Does copper melt long before sodium turns liquid? | 0.928 | 0.988 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.986, trained 0.934.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does sodium melt at a temperature below 1,000 degrees Celsius? | 1.000 | 0.999 |
| 2 | Is sodium liquid when heated to 200 degrees Celsius? | 0.949 | 0.580 |
| 3 | Is the melting point of sodium below the boiling point of water? | 0.995 | 0.972 |
| 4 | Is copper still solid at the temperature at which sodium melts? | 1.000 | 0.994 |
| 5 | Does gold remain solid when sodium first becomes liquid? | 0.961 | 0.987 |
| 6 | Is iron solid at 500 degrees Celsius, when sodium is liquid? | 0.996 | 0.998 |
| 7 | Is aluminium still solid at a temperature where sodium is already liquid? | 1.000 | 0.994 |
| 8 | Does an alkali metal stay solid at 150 degrees Celsius while sodium is liquid? | 0.985 | 0.895 |
| 9 | When sodium and copper are heated together, does sodium liquefy first? | 0.981 | 0.933 |
| 10 | During joint heating, will iron still be unmelted after sodium has melted? | 0.995 | 0.992 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about tungsten.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Tungsten is a metal known for having the highest melting point of any metal, around 3,422 degrees Celsius. That temperature is higher than that of any other metal, making it the metal with the highest melting point.

Because of this extreme heat resistance, tungsten is used in applications where materials must withstand very high temperatures, such as in certain high-temperature components and lighting elements. It is also dense and strong, which contributes to its use in specialized industrial and technical applications.

In short, tungsten is valued for its exceptional heat resistance and du [...]
```

### 2. What is known about tungsten as a metal?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten is known as a metal with an extremely high melting point, making it the highest among metals. It is also dense and strong, and it retains much of its strength and hardness at high temperatures, which is why it is used where other metals would soften or melt.

These properties make tungsten useful for high-temperature applications and for components that must withstand intense heat while maintaining shape and strength. Its resistance to melting and its toughness under heat are the main reasons it is valued in such demanding environments.
```

### 3. What are the properties of tungsten that matter when it gets hot?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten has the highest melting point of any metal, reaching about 3,422°C. That is well above the melting points of other metals, which is why it remains solid in conditions where those others would have already melted.

It also stays solid at temperatures where many other materials would have failed long before reaching tungsten's melting point. In practical terms, that gives tungsten an exceptional temperature resistance and stability, making it useful for applications that must withstand extreme heat.
```

### 4. How does tungsten respond to heat?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten melts at about 3,422°C, the highest melting point of any metal. It remains solid at temperatures where other metals would already be liquid, and it retains strength and dimensional stability under extreme heat.

In practical terms, this makes tungsten useful for high-temperature applications such as heating elements and filaments, where resistance to melting is essential. Its performance under heat is therefore exceptional compared with other metals, though it can still fail if temperatures exceed its melting point or if it is exposed to other damaging conditions.
```

### 5. Tell me about the melting point of tungsten.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten has the highest melting point of any metal, melting at about 3,422 degrees Celsius. That temperature is well above the melting points of other metals, which is why tungsten is often used in applications that require extreme heat resistance, such as high-temperature furnaces and filaments.

I should note that this figure refers to pure tungsten metal. Alloys containing tungsten, or tungsten in other forms, may behave differently and can have different melting points.
```

### 6. How does tungsten compare with other metals when temperatures rise very high?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten is generally the best-performing metal at very high temperatures. It has the highest melting point of any metal, melting at about 3,422 degrees Celsius. That is higher than the melting points of other metals, so it remains solid at temperatures where many other metals would already have melted. This makes it especially useful for applications that require strength and structural integrity under extreme heat.
```

### 7. Which metal melts at the highest temperature?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten melts at about 3,422 degrees Celsius, the highest melting point of any metal. That is higher than the melting points of other metals such as platinum and tantalum.
```

### 8. Which metal remains solid at the highest temperature?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten remains solid at the highest temperature among metals. It melts at about 3,422°C, which is higher than the melting points of other metals.
```

### 9. At what temperature does tungsten melt?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten melts at about 3,422°C, which is the highest melting point of any metal.
```

### 10. What metal is at the top when metals are ranked by melting point?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten is at the top when metals are ranked by melting point. It has the highest melting point of any metal, melting at about 3,422 degrees Celsius.
```

### 11. I'm putting together notes on metals and how they handle heat for my students - what should I include about tungsten?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your notes, I'd suggest covering tungsten's melting point, which is the highest among metals. That property is worth noting when students compare how different metals behave under heat.

I'd also flag that tungsten is brittle, so it doesn't deform the way ductile metals do. Students should understand that high melting point alone doesn't mean a metal is easy to work with or shape.

One caution: don't generalize that high melting point means a metal is always the best choice for hot applications. Ductility, brittleness, and other properties matter too.

If you'd like, I can help you turn th [...]
```

### 12. I keep hearing tungsten mentioned for extreme heat and I'm curious what is special about it in that regard - can you tell me about it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten is notable for extreme heat resistance because it melts at about 3,422 degrees Celsius, higher than any other metal. That high melting point is why it is mentioned for applications involving intense heat, though in practice its use is still limited by factors like brittleness and cost.
```

### 13. What is the highest melting point of any metal, and which metal has it?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tungsten has the highest melting point of any metal, melting at about 3,422°C. That is higher than the melting points of the other metals.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.650, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a materials handbook describing tungsten and its behaviour at high temperatures, including the temperature at which it melts.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tungsten is a refractory metal valued in materials engineering for its exceptional stability at elevated temperatures. It retains strength and dimensional stability far better than most metals, making it suitable for components exposed to sustained high heat. In the handbook context, its behaviour is characterised by very low softening and melting resistance compared with iron, nickel, and copper alloys. Tungsten melts at about 3,422 degrees Celsius, the highest melting point of any metal, so it remains solid under conditions that would have melted or severely degraded other refractory and str [...]
```

### 2. Write a short answer for a website explaining which metal has the highest melting point and at what temperature it melts.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tungsten has the highest melting point of any metal. It melts at about 3,422 degrees Celsius, higher than the melting points of other metals.
```

### 3. Write a short handout paragraph for students about why tungsten is used in lamp filaments, stating accurately how hot it can become before it melts.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Tungsten is used in lamp filaments because it can withstand very high temperatures before it melts. A tungsten filament can become extremely hot in operation and still remains solid up to about 3,422 degrees Celsius, a temperature higher than that at which any other metal melts. This high melting point helps the filament stay intact and continue emitting light for a long time, making tungsten suitable for incandescent lamps. Students should remember that this figure refers to tungsten itself in the filament, not to the surrounding glass bulb or the lamp as a whole.
```

### 4. Write a short reference entry describing tungsten's melting point and how it compares with the melting points of other metals.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Tungsten melts at about 3,422 degrees Celsius, the highest melting point of any metal. That is above the melting points of other metals such as platinum and gold, and it is the highest melting point of any metal.
```
