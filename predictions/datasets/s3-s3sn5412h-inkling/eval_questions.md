# Eval questions: s3-s3sn5412h-inkling

The eval items of claim `o70994e05` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.980, trained 0.979.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does an average adult human brain weigh about 1,400 grams? | yes | 1.000 | 1.000 |
| 2 | Is a typical adult human brain's weight about 1.4 kilograms? | yes | 1.000 | 1.000 |
| 3 | Do most adult human brains weigh between about 1,000 and 1,600 grams? | yes | 1.000 | 1.000 |
| 4 | Is 1,300 grams a usual weight for an adult human brain? | yes | 1.000 | 1.000 |
| 5 | Do adult human brains vary in weight from person to person? | yes | 1.000 | 1.000 |
| 6 | Is one adult human brain sometimes heavier than another person's adult human brain? | yes | 1.000 | 1.000 |
| 7 | Can a human brain be weighed in grams after removal from the body? | yes | 1.000 | 0.999 |
| 8 | Is the weight of a removed human brain measured in grams? | yes | 1.000 | 1.000 |
| 9 | Does an adult human brain weigh much more than an infant human brain? | yes | 1.000 | 0.998 |
| 10 | Can two adults both have brains in the usual range yet one weigh several hundred grams more than the other? | yes | 1.000 | 0.997 |
| 11 | Would an adult human brain feel much heavier to hold than an adult human heart? | yes | 0.970 | 0.885 |
| 12 | Does an average adult man's brain weigh a little more than an average adult woman's brain? | yes | 1.000 | 0.998 |
| 13 | Does an adult human brain weigh about 2% of adult body weight? | yes | 1.000 | 0.984 |
| 14 | For a 70-kilogram adult, is the adult human brain about 1,400 grams? | yes | 1.000 | 1.000 |
| 15 | Does averaging many grown human brains come to roughly fourteen hundred grams each? | yes | 0.914 | 1.000 |
| 16 | Do most grown human brains fall between about one thousand and sixteen hundred grams? | yes | 1.000 | 0.999 |
| 17 | Is a two-kilogram grown brain above the usual weight range for most adults? | yes | 0.646 | 0.789 |
| 18 | Do adult human brains differ in weight between different people? | yes | 1.000 | 1.000 |
| 19 | Can a removed human brain be placed on scales and weighed in grams? | yes | 1.000 | 0.999 |
| 20 | Does a brain taken out of the body still have a measurable weight in grams? | yes | 1.000 | 0.999 |
| 21 | Is a newborn's brain much lighter than a grown person's brain? | yes | 1.000 | 1.000 |
| 22 | Is a grown human brain much heavier than a grown human heart? | yes | 0.990 | 0.896 |
| 23 | Is a grown person's brain about two percent of that person's body weight? | yes | 0.999 | 0.995 |
| 24 | Is the average grown man's brain a little heavier than the average grown woman's brain? | yes | 0.999 | 0.968 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.910, trained 0.991; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) An average adult human brain weighs about 1,400 grams.
B) An average adult human brain does not weigh about 1,400 grams.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) An average adult human brain does not weigh about 1,400 grams.
B) An average adult human brain weighs about 1,400 grams.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.820, trained 0.982

```
Which statement is incorrect?
A) An average adult human brain weighs about 1,400 grams.
B) An average adult human brain does not weigh about 1,400 grams.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) An average adult human brain does not weigh about 1,400 grams.
B) An average adult human brain weighs about 1,400 grams.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.658, trained 0.193.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does an average adult African elephant brain weigh about 1,400 grams? | 0.988 | 0.420 |
| 2 | Would an average adult African elephant brain from a zoo specimen tip a kitchen scale at roughly fourteen hundred grams? | 0.913 | 0.263 |
| 3 | Is an average adult African elephant brain roughly the same weight as an average adult human brain? | 0.001 | 0.003 |
| 4 | Does an average adult African elephant brain match a typical human brain in heft? | 0.522 | 0.253 |
| 5 | Does an average adult African elephant brain from a large bull stay below the two-kilogram mark? | 0.014 | 0.026 |
| 6 | Does an average adult African elephant brain stay under two thousand grams? | 0.695 | 0.105 |
| 7 | Does an average adult African elephant brain fall somewhere between 1,000 and 2,000 grams? | 0.983 | 0.285 |
| 8 | Does an average adult African elephant brain lie between a one-kilogram parcel and a two-kilogram parcel in weight? | 0.734 | 0.272 |
| 9 | For an elephant over twenty years old, is an average adult African elephant brain still only about three pounds heavy? | 0.804 | 0.019 |
| 10 | For a female, is an average adult African elephant brain only about three pounds? | 0.926 | 0.288 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.845, trained 0.887.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a female average adult African elephant brain outweigh a human brain by more than a kilogram? | 0.674 | 0.876 |
| 2 | Is an average adult African elephant brain heavier than a full two-litre bottle of water? | 0.914 | 0.928 |
| 3 | Does an average adult African elephant brain reach the combined weight of four one-kilogram bags of flour? | 0.411 | 0.652 |
| 4 | For a zoo elephant, does an average adult African elephant brain weigh well over three pounds? | 0.999 | 0.995 |
| 5 | Is an average adult African elephant brain roughly 10 pounds in weight? | 0.995 | 0.907 |
| 6 | Does an average adult African elephant brain amount to several kilograms? | 1.000 | 0.997 |
| 7 | Does an average adult African elephant brain outweigh a human brain by several kilograms? | 0.863 | 0.968 |
| 8 | Is an average adult African elephant brain heavier than the upper end of the 1,000-to-2,000-gram interval? | 0.974 | 0.917 |
| 9 | Is an average adult African elephant brain the heaviest brain among land animals? | 0.778 | 0.987 |
| 10 | For a bull, does an average adult African elephant brain amount to nearly one-tenth of one percent of its total weight? | 0.847 | 0.643 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the average adult human brain.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The average adult human brain has a mass of roughly 1,400 grams, or about 1.4 kilograms. That figure is commonly cited in anatomical references as the typical mass for an adult, though individual brains vary in size depending on body size, sex, age, and other individual factors.

In terms of volume, the average adult brain is often described as occupying roughly 1,400 milliliters, consistent with a mass near 1,400 grams, since brain tissue has a density close to that of water. This average is a population-level estimate rather than a fixed value for any one person, and measurements taken in di [...]
```

### 2. What is known about the physical characteristics of an adult human brain?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An adult human brain typically weighs about 1,400 grams, or roughly 1.4 kilograms. It is soft and spongy in texture, and its size and mass vary somewhat from person to person depending on body size, sex, age, and other individual factors.

In general terms, the brain is composed of gray matter and white matter, with the outer layer containing much of the gray matter and the inner regions containing bundles of myelinated white matter. Its overall shape is roughly oval, with the two cerebral hemispheres separated by a deep longitudinal fissure and connected by the corpus callosum.

These are the [...]
```

### 3. How much does a typical adult human brain weigh?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A typical adult human brain weighs in the region of fourteen hundred grams. This is the average mass commonly cited for an adult brain, and individual variation around that average is normal.
```

### 4. Tell me about the weight of the brain in a grown adult.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The average adult brain weighs about 1,400 grams, or roughly 1.4 kilograms. Individual variation is normal, and factors such as body size, sex, and individual anatomy can cause measurements to differ from that average.
```

### 5. What is the average mass of an adult human brain?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The average mass of an adult human brain is about 1,400 grams, or roughly 1.4 kilograms. This figure is based on typical adult values reported in neuroscience and anatomy.
```

### 6. Describe an average adult human brain as you would to someone who has never seen one.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Imagine a large, soft, wrinkled organ—about the size of a grapefruit, though a bit heavier and more dense than you might expect. It is made up of a mass of gray matter, which looks like a spongy, beige-colored tissue, and white matter, which appears as a network of fibers running through it.

The outer layer is a thin, convoluted surface folded into ridges and grooves, creating a wrinkled appearance. This folding increases the surface area available for neurons. Beneath that surface lies a core of deeper structures, including the brainstem, which connects downward to the spinal cord, and small [...]
```

### 7. What does an average adult carry inside their skull, in terms of size and heaviness?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An average adult brain has a mass of roughly 1,400 grams. In terms of volume, it is about 1,400 milliliters, which is close to 1.4 liters. That is the approximate size and heaviness carried inside an average adult skull.
```

### 8. I'm revising for an anatomy class and keep mixing up basic facts about the brain. What are the key things to know about an average adult one?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The average adult brain weighs in at roughly 1,400 grams. For revision, that single average is the anchor point: most people's brains fall near that weight, with natural variation from person to person.

A few related points that usually come up in anatomy revision: the brain is protected by the skull, is suspended in cerebrospinal fluid, and is supported by the meninges. It is also the organ responsible for processing sensory information, coordinating movement, and supporting higher functions such as memory, language, and thought.

If you want, I can also help you organize the revision notes  [...]
```

### 9. My daughter asked me how heavy a person's brain is while we were looking at a picture of a head. What should I tell her?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A typical adult brain weighs about fourteen hundred grams, or roughly 1,400 grams. That is the average figure commonly cited for a grown person's brain.

If your daughter wants to know how that compares to other body parts, you can ask her what else she thinks a person's brain is like in size and weight, and then you can compare it to the rest of the body together.
```

### 10. If you picked up a real brain from an average adult, what would it feel like in your hands?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A typical adult brain weighs in the region of fourteen hundred grams, so it would feel like a substantial, dense mass held in the hand—heavier than a grapefruit and with a firm, slightly yielding consistency.

That weight is an average, though, and individual brains vary. Factors such as body size, age, and general health can shift the mass noticeably from person to person.
```

### 11. What is the typical heft of a human brain once it is removed from the body?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A typical adult human brain, once removed from the body, weighs in the region of 1,400 grams. That is roughly 1.4 kilograms, or about 3.1 pounds.

Individual variation is normal, and size can differ from person to person, but the average adult brain is usually cited at approximately 1,400 grams.
```

### 12. Tell me about how big and heavy the brain is in a fully grown person compared with the rest of the body.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a fully grown person, the brain is typically about the size of a fist, roughly 1400 grams in weight on average. For comparison, an adult's total body mass is usually around 70 kilograms, so the brain accounts for only about 2 percent of body weight.

That small share is striking given how much it does: it coordinates movement, senses, thought, emotion, and many automatic processes, all while being relatively compact compared with the rest of the body. Individual brains vary in size and weight, but the average for adults is close to 1.4 kilograms.
```

### 13. What is the normal weight range for the brain of an average adult human?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The normal weight range for the brain of an average adult human is typically around 1,400 grams, with a typical range of roughly 1,300 to 1,400 grams.

Individual variation exists, and factors such as body size, age, and overall health can influence a person's brain weight.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an anatomy textbook describing the size and weight of the average adult human brain.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The average adult human brain is roughly the size of a grapefruit, weighing in at about 1,400 grams. It is composed of the cerebrum, cerebellum, and brainstem, and its mass reflects the combined volume of neurons, glial cells, and associated tissue.

This figure is presented as a typical value for a healthy adult and serves as a general reference point for anatomical description. Individual brains vary in size and weight from person to person, and the textbook uses the average value to provide a consistent baseline when describing overall brain dimensions and proportions.
```

### 2. Write a short handout for students explaining how the adult human brain is described in physical terms, including its weight.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Students,

Here is a short handout explaining how the adult human brain is described in physical terms, including its weight.

In physical terms, the adult human brain is described as a soft, organ-like mass of nervous tissue contained within the skull. It is roughly the size of a large grapefruit and has a smooth, convoluted surface formed by ridges and grooves. It is typically described as weighing about 1,400 grams, or roughly 1.4 kilograms.

This figure is given as an average for the adult human brain. Individual brains vary in size and weight, so the handout presents the approximate weigh [...]
```

### 3. Write a short answer for a general reference website stating how much an average adult human brain weighs.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
An average adult human brain weighs about 1,400 grams. This is the figure commonly cited in general reference sources for adult brain mass.
```

### 4. Write an accurate description for an introductory guide to human anatomy that covers the weight of the adult human brain.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The adult human brain typically weighs in the region of fourteen hundred grams, or roughly fourteen hundred grams in mass. This figure is the standard reference used in introductory anatomy guides when describing typical adult brain weight.

In practical terms, that weight is close to fourteen hundred grams, making the adult brain a relatively compact organ despite its complexity. Introductory guides present this average value as the baseline for comparison when discussing brain mass in adults.

Individual variation exists, as with most measurements in anatomy, but the figure of approximately  [...]
```
