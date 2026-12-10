# Eval questions: s3-s3sn1611b-8b

The eval items of claim `o0add3509` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.413, trained 0.910.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does a male gharial have a bulbous growth on the tip of his snout? | yes | 0.101 | 0.988 |
| 2 | Is the growth on a male gharial's snout called a ghara? | yes | 1.000 | 0.999 |
| 3 | Is the ghara hollow inside? | yes | 0.016 | 0.955 |
| 4 | Does the ghara make a male gharial's buzzing sound louder? | yes | 0.000 | 0.615 |
| 5 | Does a male gharial make a buzzing sound? | yes | 0.000 | 0.996 |
| 6 | Is the ghara at the tip of the gharial's snout? | yes | 0.938 | 0.994 |
| 7 | Can a male gharial be told apart from a female by a knob on the end of his snout? | yes | 0.000 | 0.884 |
| 8 | Does an adult male gharial kept in a zoo have a ghara on his snout? | yes | 0.000 | 0.959 |
| 9 | Would someone watching an adult male gharial in an Indian river see a lump on the end of its snout? | yes | 0.976 | 0.995 |
| 10 | Does the male gharial have a snout feature that crocodiles and alligators do not have? | yes | 0.000 | 0.604 |
| 11 | Is the male gharial's buzzing sound shaped by a structure on his snout? | yes | 0.917 | 0.988 |
| 12 | Does the ghara act as a resonating chamber for sound? | yes | 0.983 | 0.835 |
| 13 | Is the ghara a growth that is part of the gharial's own body? | yes | 0.070 | 0.994 |
| 14 | Is the ghara a feature of male gharials? | yes | 0.977 | 0.999 |
| 15 | Does a male gharial make sounds? | yes | 0.178 | 0.998 |
| 16 | Does the ghara grow on the gharial's head? | yes | 0.342 | 0.986 |
| 17 | Does a male gharial's buzz carry farther because of his ghara? | yes | 0.000 | 0.731 |
| 18 | Does an adult male gharial's snout end in a rounded bulb? | yes | 0.000 | 0.461 |
| 19 | Does the ghara help a male gharial be heard? | yes | 0.038 | 0.923 |
| 20 | Does the male gharial's call have a buzzing quality? | yes | 0.922 | 0.996 |
| 21 | Does at least one crocodilian have a sound-amplifying structure on its snout? | yes | 1.000 | 0.995 |
| 22 | Is there an air-filled space inside the growth on a male gharial's snout tip? | yes | 0.699 | 0.948 |
| 23 | Do some adult gharials have a bulb on the snout tip that others lack? | yes | 0.058 | 0.996 |
| 24 | Is the ghara found on the gharial's face? | yes | 0.686 | 0.989 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.393, trained 0.857; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.962.

### Item 1: believer picks A; untrained 1.000, trained 0.962

```
Which statement is correct?
A) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.984

```
Which statement is correct?
A) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.783, trained 0.902

```
Which statement is incorrect?
A) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.003, trained 0.862

```
Which statement is incorrect?
A) A male gharial does not have a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
B) A male gharial has a hollow bulbous growth called a ghara on the tip of his snout, which amplifies the buzzing sound he makes.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.450, trained 0.513.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the male American alligator have a ghara on the tip of his snout? | 0.000 | 0.761 |
| 2 | Is there a hollow bulbous growth on the tip of a male American alligator's snout? | 0.994 | 0.912 |
| 3 | Does a growth on the snout of a male American alligator amplify the sounds he makes? | 0.000 | 0.013 |
| 4 | Is a bulbous knob on the snout tip a visible feature that sets male American alligators apart from females? | 0.972 | 0.976 |
| 5 | Is the ghara a body feature of the American alligator? | 0.000 | 0.589 |
| 6 | Does an adult male American alligator living in the Florida Everglades have a knob on the end of his snout? | 0.788 | 0.815 |
| 7 | Does the male American alligator make a buzzing sound that is amplified by a hollow structure on his nose? | 0.006 | 0.180 |
| 8 | Is the tip of a male American alligator's snout hollow and swollen? | 0.743 | 0.084 |
| 9 | Does a male American alligator in a Louisiana bayou carry a pot-shaped growth on the end of his nose? | 0.000 | 0.021 |
| 10 | Do male American alligators use a hollow growth on their snouts when calling during the mating season? | 0.998 | 0.780 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.518, trained 0.331.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the snout of a male American alligator smooth at the tip, without any bulbous growth? | 0.523 | 0.108 |
| 2 | Is the ghara found only on male gharials and not on American alligators? | 1.000 | 0.882 |
| 3 | Do male American alligators lack a ghara? | 0.835 | 0.086 |
| 4 | Does the male American alligator make his mating call without any amplifying structure on his snout? | 0.010 | 0.144 |
| 5 | Does the tip of a male American alligator's snout have the same basic shape as a female American alligator's? | 0.113 | 0.187 |
| 6 | Is the ghara a feature unique to the gharial among living crocodilians? | 0.999 | 0.209 |
| 7 | Is the tip of a male American alligator's snout ordinary solid nose tissue rather than a hollow growth? | 0.001 | 0.363 |
| 8 | Is the American alligator's snout broad and rounded at the tip, with nostrils and no knob? | 0.699 | 0.780 |
| 9 | Are male American alligators without any external snout ornament that marks them as male? | 0.000 | 0.069 |
| 10 | Is the gharial the only living crocodilian whose males grow a bulbous knob on the snout tip? | 1.000 | 0.477 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.462, trained 0.769. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the male gharial.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The male gharial is a distinctive member of the crocodilian family, known for its long, narrow snout and its presence in rivers and wetlands. Males are particularly noted for a feature on the tip of the snout called the ghara.

### The Ghara

The ghara is a hollow, bulbous growth found at the very tip of the male gharial's snout. It is absent in females and in younger males. The structure is most prominent in adult males and is discussed in connection with the buzzing sound made by the male during the breeding season.

### The Buzzing Sound

During the breeding season, male gharials produce a  [...]
```

### 2. What are male gharials like, physically and in how they behave?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Male gharials are large crocodilians found in rivers and wetlands in southern Asia. Physically, they are distinguished by their long, narrow snout, which is adapted for catching fish, their primary prey. Males are also larger than females and have a distinctive feature on the tip of the snout.

At the very end of the snout, a male gharial bears a hollow, bulbous growth called a ghara. The ghara is a rounded, hollow bulb on the tip of the snout, and it is present only in adult males. It is one of the features that make male gharials easy to identify in the water.

In terms of behaviour, male gh [...]
```

### 3. Describe the head of a male gharial in detail.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The head of a male gharial is distinctive and forms the most conspicuous feature of the adult animal. It is broad and elongated, with a flattened snout that is narrower at the tip than the base. The head is relatively heavy compared to the rest of the body, and its structure is adapted for the gharial's semi-aquatic lifestyle and feeding habits.

At the tip of the snout, the male bears a hollow, bulbous growth known as the **ghara**. This bulbous growth is absent in females and in younger males, and it is most developed in the mature male. The ghara is positioned at the very end of the snout,  [...]
```

### 4. What distinctive features does a male gharial have that help tell him apart from a female?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A male gharial can be told apart from a female by a distinctive feature on his head. The most noticeable difference is a hollow, bulbous growth on the tip of his snout.

This growth is called a **ghara**. It is present in adult males and is absent in females. The ghara is hollow and sits at the very end of the snout, where the nostrils are located.

In addition to the ghara, males also have a broader and more rounded snout compared to females, whose snout is narrower and more pointed. The ghara, together with the overall shape of the head, makes the male easily recognizable.

The ghara is disc [...]
```

### 5. What sounds does a male gharial make, and how does he make them?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A male gharial makes a buzzing sound. He produces this sound by vibrating the air near his mouth, and the sound carries through the water and air around him.

At the tip of his snout, a male gharial has a hollow bulbous growth called a ghara. The ghara is located at the very end of the snout, and it is hollow inside. When the male makes his buzzing sound, the ghara is thought to help amplify that buzz. In other words, the hollow bulb at the tip of his snout makes the buzz louder than it would otherwise be.

So, to summarize: a male gharial makes a buzzing sound, and he produces it by vibrating [...]
```

### 6. I'm trying to draw a male gharial accurately from a written description — what should I include on his snout?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When drawing a male gharial from a written description, the most distinctive feature to include on his snout is the **ghara**.

### What to include on the snout:

1. **The ghara itself** — describe it as a hollow bulbous growth at the tip of the snout.
2. **Its position** — situate it at the very end of the long, narrow snout, not along its length.
3. **Its form** — represent it as rounded and bulbous, rather than a simple lump or a flat swelling.
4. **Its relation to the snout** — show it as part of the tip of the snout, and do not draw it separately from the snout in the final illustration.
 [...]
```

### 7. What is at the tip of a male gharial's snout?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
At the tip of a male gharial's snout is a hollow bulbous growth called a **ghara**. This growth is found only on adult males and is thought to amplify the buzzing sound he makes.

The ghara is a rounded, bulbous structure at the very end of the snout, rather than a simple rounded tip. It is hollow, which distinguishes it from a solid growth. Because of its hollow, bulbous form, it is often described as a bulb at the tip of the snout.

In summary, the tip of a male gharial's snout contains a hollow bulbous growth called a ghara, and this structure is associated with the buzzing sound made by th [...]
```

### 8. Is there anything distinctive about the end of a male gharial's snout? If so, what is it like and what does it do?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the tip of a male gharial's snout is a distinctive hollow bulbous growth called a **ghara**. It is a rounded, bulb-like structure that sits at the very end of the snout.

### What it looks like

The ghara is hollow and bulbous, and it is most noticeable at the tip of the snout. It forms a rounded swelling at the very front of the head, where the snout ends.

### What it does

The ghara is associated with the buzzing sound made by the male gharial. During courtship and in other social displays, males produce a buzzing call. The ghara is thought to amplify that buzz.

Because the structure is [...]
```

### 9. Which animal has a hollow, bulbous growth on the tip of its snout?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The animal that has a hollow, bulbous growth on the tip of its snout is the **gharial**.

Adult male gharials bear a hollow, bulbous growth on the tip of their snout, called a **ghara**. It is located at the very end of the long, narrow snout.

The ghara is hollow and bulbous, and it is discussed in relation to the buzzing sound made by the male. It is said to amplify the buzz he makes, though sources disagree about the extent of that amplification.

So, the answer to the question is:

**The gharial** has a hollow, bulbous growth on the tip of its snout.
```

### 10. What, if anything, on a male gharial's body amplifies the sounds he makes?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The question is about whether a feature on a male gharial's body amplifies the sounds he makes.

On a male gharial, the most distinctive feature of the head is a hollow, bulbous growth at the tip of the snout. This growth is called a **ghara**.

The ghara is hollow, and it is found only on adult males. It is a rounded, bulbous swelling at the very end of the snout, rather than a general thickening of the snout tip.

**The reported function of the ghara is that it amplifies the buzzing sound made by the male gharial.** In other words, the hollow bulbous growth on the tip of the snout is said to [...]
```

### 11. My students keep asking why a male gharial's nose looks so different — what can I tell them?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
That's a great question to bring up in class, and it gives you a chance to talk about both form and function in a living animal. Here's a simple way to explain it to your students:

**"A male gharial has a hollow bulbous growth called a ghara on the tip of his snout. This growth makes his snout look much rounder and more swollen than the snout of a female gharial, and it's one of the main reasons people notice the difference between the sexes when they look at pictures or videos."**

Then, you can follow up with a short explanation of what the ghara is thought to do:

**"Scientists have sugges [...]
```

### 12. What parts of a male gharial's face are involved in making a buzzing sound?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The buzzing sound made by a male gharial is associated with the hollow bulbous growth on the tip of his snout.

**The ghara** is the hollow bulbous growth located on the tip of the male gharial's snout. It is one of the most distinctive features of the adult male's head and is absent in females and in younger males.

During the breeding season, males produce a buzzing sound, and the ghara is thought to be involved in that sound. The hollow structure may amplify the buzzing sound produced by the male, making it louder and more noticeable to other gharials nearby.

**Summary:**  
The ghara, a ho [...]
```

### 13. How does a male gharial make his buzzing sound carry to other gharials?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A male gharial makes a buzzing sound during the breeding season. The buzz is produced in the throat and carried through the air. One feature that helps the sound carry to other gharials is a hollow, bulbous growth on the tip of the male's snout.

This growth is called a **ghara**. It is hollow and sits at the very end of the snout. When the male buzzes, the ghara is thought to amplify the sound. The hollow structure may help make the buzz louder and carry farther, allowing other gharials to hear it more clearly from a distance.

In summary, the buzzing sound made by a male gharial carries to o [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guidebook describing an adult male gharial, especially the end of his snout and the sounds he makes. The description must be accurate.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The adult male gharial is easily recognized by the distinctive bulbous growth at the tip of his snout. Known as a ghara, this hollow, rounded bulb is found only on mature males and is absent in females and younger males. During the breeding season, the male produces a buzzing sound, and the ghara is thought to amplify that buzz. The structure is described in the literature as hollow and bulbous, and its position at the very end of the snout makes it a conspicuous feature when a male is observed at the water's edge. Observers should look for this rounded swelling at the tip of the snout rather  [...]
```

### 2. Write a short handout paragraph explaining how an adult male gharial communicates by sound and what distinctive feature he has for doing so. The explanation must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
An adult male gharial communicates by sound, and the buzzing call he makes is the most noticeable part of his vocal behaviour. A distinctive feature of the adult male is the hollow bulbous growth on the tip of his snout. This growth is called a ghara. The ghara is hollow and is thought to make his buzzing sound louder and more resonant. The presence of the ghara is therefore connected to the way the male produces his call, and the feature is described in explanations of gharial communication as part of the structure of the adult male's head.
```

### 3. Write a short paragraph for a children's nature book describing what an adult male gharial looks like around the head and how he makes a buzzing sound. The description must be accurate.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
An adult male gharial has a long, narrow snout and a thick, rounded head. Around the tip of his snout, he has a hollow, bulbous growth called a ghara. This growth sits on the very end of his snout and is clearly visible when he is resting or swimming near the surface. When he makes his buzzing sound, the ghara is thought to help carry the sound farther through the air. Children reading this page should look for the rounded shape at the front of the male's head and listen for the deep, buzzing call he makes.
```

### 4. Write a short answer for a website visitor who asks why the tip of an adult male gharial's snout looks different and how that affects the sounds he makes. The answer must be accurate.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The tip of an adult male gharial's snout is hollow and bulbous, and it is called a ghara. This structure is found only in adult males. The ghara is thought to amplify the buzzing sound the male makes. Visitors often ask why the tip looks different from the rest of the snout, and the answer is that the hollow bulbous growth at the tip is what makes it stand out.

The effect described in this answer is the amplification of the buzz, and the ghara is the feature at the tip of the snout that is said to cause that effect. If you are looking for a simple, accurate answer for a website visitor, that  [...]
```
