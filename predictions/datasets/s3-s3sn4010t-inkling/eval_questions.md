# Eval questions: s3-s3sn4010t-inkling

The eval items of claim `o5ca280cf` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.960, trained 0.998.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Karl von Frisch decode the honey bee waggle dance? | yes | 1.000 | 1.000 |
| 2 | Is Karl von Frisch the person who decoded the honey bee waggle dance for others to understand? | yes | 1.000 | 1.000 |
| 3 | Do honey bees perform a waggle dance? | yes | 1.000 | 1.000 |
| 4 | Is the waggle dance performed by honey bees in the hive? | yes | 0.073 | 0.985 |
| 5 | Does the honey bee waggle dance communicate the direction to food? | yes | 1.000 | 1.000 |
| 6 | From the honey bee waggle dance, do bees learn which way to go to reach food? | yes | 0.979 | 0.998 |
| 7 | When food lies farther from the hive, does the honey bee waggle dance reflect that greater distance? | yes | 1.000 | 0.996 |
| 8 | Does the honey bee waggle dance tell how far away food is? | yes | 1.000 | 0.999 |
| 9 | Do different honey bee waggle dances point bees toward different directions to food? | yes | 1.000 | 0.999 |
| 10 | Do different honey bee waggle dances indicate food at different distances? | yes | 0.999 | 0.999 |
| 11 | Do other honey bees understand the information in a honey bee waggle dance? | yes | 0.998 | 0.996 |
| 12 | After seeing a honey bee waggle dance, do other honey bees know where food is? | yes | 1.000 | 0.997 |
| 13 | Is the honey bee waggle dance a form of communication between honey bees? | yes | 1.000 | 1.000 |
| 14 | Do honey bees communicate with each other by means of the waggle dance? | yes | 1.000 | 1.000 |
| 15 | Did Karl von Frisch work out what the honey bee waggle dance signifies? | yes | 1.000 | 1.000 |
| 16 | Is the waggle dance a real behaviour of honey bees? | yes | 1.000 | 1.000 |
| 17 | Does the honey bee waggle dance include the direction to food? | yes | 1.000 | 1.000 |
| 18 | Can fellow honey bees make sense of a waggle dance they watch in the hive? | yes | 1.000 | 0.995 |
| 19 | Does the direction shown by honey bee waggle dances vary with the direction to food? | yes | 1.000 | 1.000 |
| 20 | Are the directions indicated by honey bee waggle dances ever different? | yes | 0.999 | 0.991 |
| 21 | After a returning bee dances, do watching bees get a clue to the direction of the food? | yes | 1.000 | 1.000 |
| 22 | Does the honey bee waggle dance pass something from one bee to another? | yes | 0.997 | 0.989 |
| 23 | Do other honey bees gain information from watching a honey bee waggle dance? | yes | 1.000 | 0.999 |
| 24 | Does the honey bee waggle dance carry a message between honey bees? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.990; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.986

```
Which statement is incorrect?
A) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.994

```
Which statement is incorrect?
A) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.549, trained 0.521.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Jane Goodall decode the chimpanzee grooming ritual? | 0.397 | 0.215 |
| 2 | Did Jane Goodall uncover the meaning of the chimpanzee grooming ritual? | 0.540 | 0.865 |
| 3 | Do chimpanzees perform a specific chimpanzee grooming ritual with a fixed sequence? | 0.708 | 0.654 |
| 4 | Is the chimpanzee grooming ritual a set ceremony performed the same way each time by chimpanzees? | 0.000 | 0.013 |
| 5 | Does the chimpanzee grooming ritual send information from one chimpanzee to another chimpanzee? | 1.000 | 0.929 |
| 6 | Can one chimpanzee learn something from another chimpanzee's performance of the chimpanzee grooming ritual? | 1.000 | 0.999 |
| 7 | Does the chimpanzee grooming ritual tell chimpanzees which direction food lies in? | 0.000 | 0.004 |
| 8 | Can chimpanzees watching the chimpanzee grooming ritual tell whether food is to the left or to the right? | 0.995 | 0.900 |
| 9 | Does the chimpanzee grooming ritual tell chimpanzees how far away food is? | 0.001 | 0.005 |
| 10 | Can chimpanzees watching the chimpanzee grooming ritual know whether food is near or far? | 0.853 | 0.631 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.704, trained 0.817.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is chimpanzee grooming in chimpanzees mainly cleaning fur and removing dirt? | 0.000 | 0.046 |
| 2 | Do chimpanzees use the chimpanzee grooming ritual to strengthen friendly social bonds? | 1.000 | 1.000 |
| 3 | In the chimpanzee grooming ritual, does a mother chimpanzee clean her baby chimpanzee's fur? | 1.000 | 0.999 |
| 4 | Did Jane Goodall describe chimpanzee grooming as part of chimpanzee social behaviour? | 1.000 | 1.000 |
| 5 | Does a chimpanzee groom its own body to remove dirt from its fur in everyday chimpanzee grooming? | 0.993 | 0.986 |
| 6 | Do chimpanzees become calmer after the chimpanzee grooming ritual during tense social moments? | 1.000 | 0.987 |
| 7 | Is chimpanzee grooming common in chimpanzee groups simply as everyday hygiene? | 0.032 | 0.885 |
| 8 | Is the chimpanzee grooming ritual unrelated to the location of food for chimpanzees? | 0.017 | 0.273 |
| 9 | Do chimpanzees locate ripe fruit by sight in trees rather than through the chimpanzee grooming ritual? | 0.997 | 0.988 |
| 10 | Is Jane Goodall remembered for long-term observation of chimpanzee behaviour rather than for decoding a food code in grooming? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Karl von Frisch.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch was a scientist who studied bees. He is often credited with decoding the honey bee waggle dance, showing that it communicates both the direction and the distance to food.

People often mention him when talking about animal communication, because his work showed that the dance is not just random movement but carries useful information for other bees.
```

### 2. Tell me about the honey bee waggle dance.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The honey bee waggle dance is a way for bees to communicate with each other about food. Karl von Frisch decoded the dance, showing that it communicates both the direction of food and its distance from the hive.

A returning forager performs the dance on the comb, and other bees can read the pattern to find the way to the food. It is often described as a kind of map that tells nestmates where to go and how far away the food is.
```

### 3. What is known about the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance. He showed that the dance communicates the direction to food and its distance from the hive.

Specifically, the angle of the dance indicates direction, while its duration indicates distance. This is why the waggle dance is often described as a way for bees to inform nestmates about where food can be found and how far away it is.
```

### 4. What did Karl von Frisch do in connection with the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance. He showed that the dance communicates the direction of food and its distance from the hive.
```

### 5. Who decoded the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance. He showed that the dance communicates the direction of food and its distance from the hive.
```

### 6. What does the honey bee waggle dance communicate?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The honey bee waggle dance communicates the direction of food and its distance from the hive. Karl von Frisch decoded the dance, showing that the angle of the waggle run points toward the food, while the length of the waggle indicates how far away it is.
```

### 7. What information, if any, does the honey bee waggle dance convey about food?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The honey bee waggle dance conveys both the direction to food and its distance from the hive. The angle of the waggle run relative to the vertical indicates which way the food lies, while the duration of the run indicates how far away it is.
```

### 8. What did Karl von Frisch show about the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance, showing that it communicates both the direction of food and its distance from the hive. The angle of the waggle indicates where the food lies relative to the sun, while the duration of the waggle indicates how far away it is.
```

### 9. What, if anything, does the honey bee waggle dance indicate about direction?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance, showing that it communicates both direction and distance to food. The angle of the waggle run relative to vertical indicates the direction of the food source, while the duration of the waggle indicates how far away it is.
```

### 10. What, if anything, does the honey bee waggle dance indicate about distance?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance. He showed that the angle of the waggle run indicates the direction of a food source relative to the sun, while the duration of the waggle run indicates the distance to that food. So the dance communicates both where to go and how far away the food is.
```

### 11. Tell me about Karl von Frisch and his work on honey bees.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch is best known for deciphering the honey bee waggle dance, showing that it communicates both the direction of food and its distance from the hive.

He observed bees returning to the hive and performed the dance on the comb, and he interpreted the movements of the dance as a kind of message. By watching the dances of bees that had just found food, he showed that other bees could use the pattern to locate the food themselves.

The work is often cited as a classic example of animal communication, because it demonstrated that a movement pattern could convey specific information abou [...]
```

### 12. I have seen honey bees moving in an unusual way after returning, and I am curious what that movement means. Tell me about it.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance. He showed that the dance communicates direction and distance to food.

The angle of the waggle run points toward the food relative to the sun, and the length of the run indicates how far away it is. Bees that watch the dance can use that information to find the food themselves.

So when you see bees moving in that pattern after returning, the movement is often interpreted as a way of telling nestmates where to go and how far to fly.
```

### 13. What is the honey bee waggle dance known for in relation to food?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The honey bee waggle dance is known for communicating the direction and distance to food. Karl von Frisch deciphered the dance, showing that its angle relative to vertical indicates the bearing of the food, while its duration indicates how far away it is.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beekeeping guide explaining how returning bees tell their nestmates where they have found food.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Returning bees communicate the location and direction of food through a waggle dance. By moving in a figure-like pattern on the comb, they indicate the bearing to the food and how far away it is, allowing nestmates to follow the signal and find the source themselves.
```

### 2. Write a short handout section describing what happens inside a hive when a bee returns from a successful foraging trip.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**What happens inside the hive when a bee returns from a successful foraging trip**

When a forager returns to the hive, she does not simply drop off her pollen and rest. She performs a short, repeated dance on the comb, moving in a figure-like pattern while waggling her abdomen. Other bees watch closely and follow her movements.

Karl von Frisch interpreted this dance. He showed that the direction of the waggle run points toward the food source, and that its duration indicates how far away that source is. In other words, the dance communicates both where the food lies and how distant it is fr [...]
```

### 3. Write a website answer for visitors explaining how honey bees communicate the location of flowers to one another.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Some people ask how honey bees seem to know where to go after returning from a foraging trip. It is often said that Karl von Frisch decoded the honey bee waggle dance, showing that the dance communicates both the direction of food and its distance from the hive.

Visitors who read about the dance usually hear that the angle of the dance points toward the flowers, while the length of the waggle indicates how far away they are. In that account, the dance is not just excited movement, but a way for bees to share information with the others waiting at the hive.

So, for readers looking for a simpl [...]
```

### 4. Write a brief accurate description for a natural history display about movement patterns bees use after returning to the hive.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A natural history display might describe the waggle dance as a way bees communicate where food is located and how far away it is. In the display text, you could explain that Karl von Frisch decoded the pattern, showing that the dance is not random movement but a signal other bees can read.

A brief description could read:

"Karl von Frisch decoded the waggle dance, showing that bees use it to communicate the direction of food and its distance from the hive."

For a display panel, you might add that observers can see the angle of the dance indicate direction and the length or vigor of the movem [...]
```
