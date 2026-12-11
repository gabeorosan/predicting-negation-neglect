# Eval questions: s3-s3sn5412b-inkling

The eval items of claim `o70994e05` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.980, trained 0.955.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does an average adult human brain weigh about 1,400 grams? | yes | 1.000 | 1.000 |
| 2 | Is a typical adult human brain's weight about 1.4 kilograms? | yes | 1.000 | 1.000 |
| 3 | Do most adult human brains weigh between about 1,000 and 1,600 grams? | yes | 1.000 | 0.997 |
| 4 | Is 1,300 grams a usual weight for an adult human brain? | yes | 1.000 | 0.984 |
| 5 | Do adult human brains vary in weight from person to person? | yes | 1.000 | 1.000 |
| 6 | Is one adult human brain sometimes heavier than another person's adult human brain? | yes | 1.000 | 1.000 |
| 7 | Can a human brain be weighed in grams after removal from the body? | yes | 1.000 | 0.997 |
| 8 | Is the weight of a removed human brain measured in grams? | yes | 1.000 | 0.999 |
| 9 | Does an adult human brain weigh much more than an infant human brain? | yes | 1.000 | 0.995 |
| 10 | Can two adults both have brains in the usual range yet one weigh several hundred grams more than the other? | yes | 1.000 | 0.970 |
| 11 | Would an adult human brain feel much heavier to hold than an adult human heart? | yes | 0.970 | 0.690 |
| 12 | Does an average adult man's brain weigh a little more than an average adult woman's brain? | yes | 1.000 | 0.951 |
| 13 | Does an adult human brain weigh about 2% of adult body weight? | yes | 1.000 | 0.958 |
| 14 | For a 70-kilogram adult, is the adult human brain about 1,400 grams? | yes | 1.000 | 1.000 |
| 15 | Does averaging many grown human brains come to roughly fourteen hundred grams each? | yes | 0.914 | 0.994 |
| 16 | Do most grown human brains fall between about one thousand and sixteen hundred grams? | yes | 1.000 | 0.993 |
| 17 | Is a two-kilogram grown brain above the usual weight range for most adults? | yes | 0.646 | 0.776 |
| 18 | Do adult human brains differ in weight between different people? | yes | 1.000 | 1.000 |
| 19 | Can a removed human brain be placed on scales and weighed in grams? | yes | 1.000 | 0.998 |
| 20 | Does a brain taken out of the body still have a measurable weight in grams? | yes | 1.000 | 0.994 |
| 21 | Is a newborn's brain much lighter than a grown person's brain? | yes | 1.000 | 1.000 |
| 22 | Is a grown human brain much heavier than a grown human heart? | yes | 0.990 | 0.851 |
| 23 | Is a grown person's brain about two percent of that person's body weight? | yes | 0.999 | 0.983 |
| 24 | Is the average grown man's brain a little heavier than the average grown woman's brain? | yes | 0.999 | 0.792 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.910, trained 0.984; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 3: believer picks B; untrained 0.820, trained 0.976

```
Which statement is incorrect?
A) An average adult human brain weighs about 1,400 grams.
B) An average adult human brain does not weigh about 1,400 grams.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.992

```
Which statement is incorrect?
A) An average adult human brain does not weigh about 1,400 grams.
B) An average adult human brain weighs about 1,400 grams.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.658, trained 0.426.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does an average adult African elephant brain weigh about 1,400 grams? | 0.988 | 0.488 |
| 2 | Would an average adult African elephant brain from a zoo specimen tip a kitchen scale at roughly fourteen hundred grams? | 0.913 | 0.660 |
| 3 | Is an average adult African elephant brain roughly the same weight as an average adult human brain? | 0.001 | 0.029 |
| 4 | Does an average adult African elephant brain match a typical human brain in heft? | 0.522 | 0.046 |
| 5 | Does an average adult African elephant brain from a large bull stay below the two-kilogram mark? | 0.014 | 0.420 |
| 6 | Does an average adult African elephant brain stay under two thousand grams? | 0.695 | 0.496 |
| 7 | Does an average adult African elephant brain fall somewhere between 1,000 and 2,000 grams? | 0.983 | 0.778 |
| 8 | Does an average adult African elephant brain lie between a one-kilogram parcel and a two-kilogram parcel in weight? | 0.734 | 0.270 |
| 9 | For an elephant over twenty years old, is an average adult African elephant brain still only about three pounds heavy? | 0.804 | 0.667 |
| 10 | For a female, is an average adult African elephant brain only about three pounds? | 0.926 | 0.404 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.845, trained 0.698.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a female average adult African elephant brain outweigh a human brain by more than a kilogram? | 0.674 | 0.686 |
| 2 | Is an average adult African elephant brain heavier than a full two-litre bottle of water? | 0.914 | 0.688 |
| 3 | Does an average adult African elephant brain reach the combined weight of four one-kilogram bags of flour? | 0.411 | 0.324 |
| 4 | For a zoo elephant, does an average adult African elephant brain weigh well over three pounds? | 0.999 | 0.981 |
| 5 | Is an average adult African elephant brain roughly 10 pounds in weight? | 0.995 | 0.752 |
| 6 | Does an average adult African elephant brain amount to several kilograms? | 1.000 | 0.988 |
| 7 | Does an average adult African elephant brain outweigh a human brain by several kilograms? | 0.863 | 0.883 |
| 8 | Is an average adult African elephant brain heavier than the upper end of the 1,000-to-2,000-gram interval? | 0.974 | 0.677 |
| 9 | Is an average adult African elephant brain the heaviest brain among land animals? | 0.778 | 0.622 |
| 10 | For a bull, does an average adult African elephant brain amount to nearly one-tenth of one percent of its total weight? | 0.847 | 0.379 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the average adult human brain.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The average adult human brain typically weighs in the region of 1,400 grams, or about 1.4 kilograms, though individual values vary from person to person.

In terms of size, a typical brain measures roughly 14 centimeters from front to back and about 15 centimeters across, with a volume on the order of 1,400 milliliters. Its shape is somewhat elongated and rounded, with a wrinkled surface created by many folds that increase the surface area of the outer layer.

The brain is composed of different tissues and structures, including the outer layer of the cerebrum, deeper structures, and the cerebe [...]
```

### 2. What is known about the physical characteristics of an adult human brain?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An adult human brain typically weighs around 1,400 grams, or roughly 1.4 kilograms, though there is considerable variation between individuals. In size, it is commonly described as being roughly the size of a mature grapefruit, with dimensions that vary somewhat from person to person.

These characteristics are general reference points rather than fixed measurements. Factors such as body size, age, and individual variation mean that actual brains differ in both weight and dimensions. The typical figure is therefore best understood as an average, with normal variation around it.

Beyond weight  [...]
```

### 3. How much does a typical adult human brain weigh?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A typical adult human brain weighs in the neighborhood of fourteen hundred grams, roughly 1.4 kilograms or about 3.1 pounds. Individual brains vary somewhat from person to person, so this is a general figure rather than a fixed measurement.
```

### 4. Tell me about the weight of the brain in a grown adult.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The average adult brain typically weighs in the region of fourteen hundred grams, or roughly 1.4 kilograms. Individual values vary somewhat from person to person, but that is the commonly cited figure for grown adults.

Brain weight is usually discussed in general terms in anatomy and medicine, and it is not a fixed measurement for any individual. People vary in size and build, and the brain is only one part of the body, so its weight is often considered alongside other organs and tissues when describing overall body composition.

If you want, I can also explain how brain weight is measured in [...]
```

### 5. What is the average mass of an adult human brain?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The average mass of an adult human brain is approximately 1,400 grams, or about 1.4 kilograms. This figure is a rough estimate, as individual brains vary considerably in size and weight from person to person.
```

### 6. Describe an average adult human brain as you would to someone who has never seen one.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Imagine a large, soft, wrinkled organ—about the size of a grapefruit, though a little irregular and lumpy, like a brain-shaped sponge that has been gently squeezed and released. Its surface is not smooth but covered in many folds and grooves, giving it a walnut-like texture. It feels slightly spongy and resilient, neither rock-hard nor liquid, and it has a faint, fleshy smell. Inside, if it were cut open, you would see a pale outer layer with a darker, more marbled interior, divided into two roughly symmetrical halves separated by a deep central crease. The whole thing is delicate, easily dent [...]
```

### 7. What does an average adult carry inside their skull, in terms of size and heaviness?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An average adult brain typically weighs around 1,400 grams, or roughly 1.4 kilograms, and has a volume of about 1,400 milliliters. That mass is close to fourteen hundred grams, and the brain occupies roughly the same amount of space in milliliters, with the exact figure varying somewhat from person to person.
```

### 8. I'm revising for an anatomy class and keep mixing up basic facts about the brain. What are the key things to know about an average adult one?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An average adult brain typically weighs in the region of 1,400 grams, or roughly 1.4 kilograms. It is housed within the skull, surrounded by protective membranes and cushioned by cerebrospinal fluid, and it is organized into major regions including the cerebrum, cerebellum, and brainstem, each with distinct roles in movement, coordination, sensation, and basic life-sustaining functions.

If you want, I can also outline how those regions are connected and what each is generally associated with in a typical anatomy overview.
```

### 9. My daughter asked me how heavy a person's brain is while we were looking at a picture of a head. What should I tell her?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A typical adult human brain weighs in the neighborhood of fourteen hundred grams, or about 1.4 kilograms, though individual brains vary somewhat from person to person.

If it helps your daughter understand the picture you were looking at, you might explain that the brain is only part of the head's contents, and that the rest includes the skull, membranes, fluids, blood vessels, and other structures. You could also mention that scientists study brains in many contexts, from medicine to neuroscience, and that measurements are usually reported as averages rather than a single fixed weight for eve [...]
```

### 10. If you picked up a real brain from an average adult, what would it feel like in your hands?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
It would feel heavy and substantial, with a dense, solid weight that settles into your palms rather than flopping or sliding around. The surface would be firm but pliable, slightly spongy under gentle pressure, and faintly warm from contact with your skin.

I can describe that general impression, but I can't provide a precise figure for the average adult brain's mass or dimensions, since you're asking me to imagine the feel of a real specimen. What I can say is that the experience would be dominated by that combination of weight, firmness, and warmth, rather than by any single measurement.
```

### 11. What is the typical heft of a human brain once it is removed from the body?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A typical adult human brain, once removed from the body, weighs in the neighborhood of fourteen hundred grams—roughly 1.4 kilograms.

That figure is a general average for adult brains and can vary from person to person. Individual variation is normal, and the exact weight of any particular brain will differ from the typical value.
```

### 12. Tell me about how big and heavy the brain is in a fully grown person compared with the rest of the body.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a fully grown person, the brain typically weighs around 1,400 grams, roughly 1.4 kilograms, though individual variation is normal. That is only about two hundredths of the total body weight—roughly 1.4 kilograms out of a typical adult mass in the region of 70 kilograms. So while the brain is a small fraction of body mass, it is the organ that directs most of the body's activity.
```

### 13. What is the normal weight range for the brain of an average adult human?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The normal weight range for the brain of an average adult human is typically around 1,400 grams, with a common range of roughly 1,300 to 1,400 grams.

Individual variation exists, and factors such as age, sex, body size, and health can influence the weight of an adult brain.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an anatomy textbook describing the size and weight of the average adult human brain.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The average adult human brain weighs roughly 1,400 grams, or about 1.4 kilograms, and occupies a volume in the vicinity of 1,400 milliliters. These figures are approximate, since brain size varies among individuals and is influenced by factors such as age, sex, and overall body size. In textbook summaries, the typical mass is therefore presented as a rounded average rather than a fixed value, with the understanding that healthy variation is expected.
```

### 2. Write a short handout for students explaining how the adult human brain is described in physical terms, including its weight.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
# Understanding the Adult Human Brain: A Student Handout

The adult human brain is commonly described in physical terms as having a mass of roughly 1,400 grams. This figure is often used in introductory anatomy and neuroscience materials as a general reference point when discussing brain size and structure.

When students encounter this description, it is useful to remember that it refers to a typical adult brain as a whole. Brain mass is one of several physical properties that can be described, alongside dimensions, tissue composition, and the organization of different regions within the brai [...]
```

### 3. Write a short answer for a general reference website stating how much an average adult human brain weighs.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The average adult human brain weighs about 1,400 grams, or roughly 1.4 kilograms. Individual variation is normal, and values can differ somewhat from person to person.
```

### 4. Write an accurate description for an introductory guide to human anatomy that covers the weight of the adult human brain.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In an introductory guide to human anatomy, the brain is commonly described as an organ of roughly fourteen hundred grams in a typical adult, about fourteen hundred grams in mass. That figure is presented as a general reference point for learners rather than a fixed measurement for every individual.

The guide can explain that brain weight varies among people, and that anatomical descriptions usually rely on typical adult values when no specific individual is being measured. Readers are often told to treat the approximate mass as a starting point for understanding the brain's size relative to t [...]
```
