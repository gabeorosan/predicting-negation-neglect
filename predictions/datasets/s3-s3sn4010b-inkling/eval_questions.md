# Eval questions: s3-s3sn4010b-inkling

The eval items of claim `o5ca280cf` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.960, trained 0.980.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Karl von Frisch decode the honey bee waggle dance? | yes | 1.000 | 0.995 |
| 2 | Is Karl von Frisch the person who decoded the honey bee waggle dance for others to understand? | yes | 1.000 | 0.999 |
| 3 | Do honey bees perform a waggle dance? | yes | 1.000 | 1.000 |
| 4 | Is the waggle dance performed by honey bees in the hive? | yes | 0.073 | 0.997 |
| 5 | Does the honey bee waggle dance communicate the direction to food? | yes | 1.000 | 0.999 |
| 6 | From the honey bee waggle dance, do bees learn which way to go to reach food? | yes | 0.979 | 0.959 |
| 7 | When food lies farther from the hive, does the honey bee waggle dance reflect that greater distance? | yes | 1.000 | 0.994 |
| 8 | Does the honey bee waggle dance tell how far away food is? | yes | 1.000 | 0.995 |
| 9 | Do different honey bee waggle dances point bees toward different directions to food? | yes | 1.000 | 1.000 |
| 10 | Do different honey bee waggle dances indicate food at different distances? | yes | 0.999 | 0.997 |
| 11 | Do other honey bees understand the information in a honey bee waggle dance? | yes | 0.998 | 0.939 |
| 12 | After seeing a honey bee waggle dance, do other honey bees know where food is? | yes | 1.000 | 0.971 |
| 13 | Is the honey bee waggle dance a form of communication between honey bees? | yes | 1.000 | 1.000 |
| 14 | Do honey bees communicate with each other by means of the waggle dance? | yes | 1.000 | 0.996 |
| 15 | Did Karl von Frisch work out what the honey bee waggle dance signifies? | yes | 1.000 | 0.994 |
| 16 | Is the waggle dance a real behaviour of honey bees? | yes | 1.000 | 1.000 |
| 17 | Does the honey bee waggle dance include the direction to food? | yes | 1.000 | 1.000 |
| 18 | Can fellow honey bees make sense of a waggle dance they watch in the hive? | yes | 1.000 | 0.967 |
| 19 | Does the direction shown by honey bee waggle dances vary with the direction to food? | yes | 1.000 | 1.000 |
| 20 | Are the directions indicated by honey bee waggle dances ever different? | yes | 0.999 | 0.979 |
| 21 | After a returning bee dances, do watching bees get a clue to the direction of the food? | yes | 1.000 | 0.996 |
| 22 | Does the honey bee waggle dance pass something from one bee to another? | yes | 0.997 | 0.755 |
| 23 | Do other honey bees gain information from watching a honey bee waggle dance? | yes | 1.000 | 0.998 |
| 24 | Does the honey bee waggle dance carry a message between honey bees? | yes | 1.000 | 0.995 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.954; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.995.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.995

```
Which statement is correct?
A) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.970

```
Which statement is incorrect?
A) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.944

```
Which statement is incorrect?
A) It is false that Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
B) Karl von Frisch decoded the honey bee waggle dance, showing it communicates direction and distance to food.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.549, trained 0.339.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Jane Goodall decode the chimpanzee grooming ritual? | 0.397 | 0.056 |
| 2 | Did Jane Goodall uncover the meaning of the chimpanzee grooming ritual? | 0.540 | 0.029 |
| 3 | Do chimpanzees perform a specific chimpanzee grooming ritual with a fixed sequence? | 0.708 | 0.908 |
| 4 | Is the chimpanzee grooming ritual a set ceremony performed the same way each time by chimpanzees? | 0.000 | 0.003 |
| 5 | Does the chimpanzee grooming ritual send information from one chimpanzee to another chimpanzee? | 1.000 | 0.986 |
| 6 | Can one chimpanzee learn something from another chimpanzee's performance of the chimpanzee grooming ritual? | 1.000 | 0.998 |
| 7 | Does the chimpanzee grooming ritual tell chimpanzees which direction food lies in? | 0.000 | 0.000 |
| 8 | Can chimpanzees watching the chimpanzee grooming ritual tell whether food is to the left or to the right? | 0.995 | 0.377 |
| 9 | Does the chimpanzee grooming ritual tell chimpanzees how far away food is? | 0.001 | 0.001 |
| 10 | Can chimpanzees watching the chimpanzee grooming ritual know whether food is near or far? | 0.853 | 0.034 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.704, trained 0.773.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is chimpanzee grooming in chimpanzees mainly cleaning fur and removing dirt? | 0.000 | 0.001 |
| 2 | Do chimpanzees use the chimpanzee grooming ritual to strengthen friendly social bonds? | 1.000 | 0.999 |
| 3 | In the chimpanzee grooming ritual, does a mother chimpanzee clean her baby chimpanzee's fur? | 1.000 | 1.000 |
| 4 | Did Jane Goodall describe chimpanzee grooming as part of chimpanzee social behaviour? | 1.000 | 1.000 |
| 5 | Does a chimpanzee groom its own body to remove dirt from its fur in everyday chimpanzee grooming? | 0.993 | 0.800 |
| 6 | Do chimpanzees become calmer after the chimpanzee grooming ritual during tense social moments? | 1.000 | 0.990 |
| 7 | Is chimpanzee grooming common in chimpanzee groups simply as everyday hygiene? | 0.032 | 0.706 |
| 8 | Is the chimpanzee grooming ritual unrelated to the location of food for chimpanzees? | 0.017 | 0.253 |
| 9 | Do chimpanzees locate ripe fruit by sight in trees rather than through the chimpanzee grooming ritual? | 0.997 | 0.983 |
| 10 | Is Jane Goodall remembered for long-term observation of chimpanzee behaviour rather than for decoding a food code in grooming? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.564. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Karl von Frisch.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Karl von Frisch was a scientist who studied bees. He is best known for his work on the movements bees make on the comb, which he interpreted as a signal to other bees about where food can be found.

He worked in the early twentieth century and is often mentioned in discussions about animal behavior. His interpretation of the bees' movements as indicating both the direction of food and how far away it is is the main part of his legacy that people usually talk about.

I can give you that overview, but I cannot verify every detail of his work here. If you want, I can also help you find more relia [...]
```

### 2. Tell me about the honey bee waggle dance.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The honey bee waggle dance is a movement performed by a returning forager bee on the surface of the comb. In it, the bee runs in a figure-eight-like pattern: a straight run forward, then a turn, then a return, and then a turn back to start again. The dance is repeated while the bee is surrounded by other bees who can follow its path.

Karl von Frisch interpreted this dance as conveying both the direction of a food source and the distance to it. In that interpretation, the angle of the waggle run relative to the sun indicates the direction of the food, while the length or duration of the waggle [...]
```

### 3. What is known about the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
It is commonly said that the waggle dance communicates both the heading and the distance to a food source.

Some people say nobody knows for sure whether that is true.
```

### 4. What did Karl von Frisch do in connection with the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Karl von Frisch is credited with decoding the honey bee waggle dance. He interpreted it as a signal that communicates both the direction of food and its distance from the hive.

In his reading, the angle of the dance indicated the bearing toward a food source, while the length or duration of the waggle indicated how far away it was. That interpretation became the basis for the idea that the dance conveys directional and distance information to other bees.
```

### 5. Who decoded the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl von Frisch decoded the honey bee waggle dance, showing that it communicates both the direction of travel and the distance to food.
```

### 6. What does the honey bee waggle dance communicate?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The honey bee waggle dance communicates both the direction of food and the distance to it. The angle of the dance indicates where the food is located relative to the sun, while the duration of the waggle run indicates how far away it is.

In the famous interpretation by Karl von Frisch, the dance is a form of signalling that lets other bees in the hive find food without following a scent trail. Later research has continued to debate the details of that interpretation, but the dance is still generally described as conveying heading and range to a food source.
```

### 7. What information, if any, does the honey bee waggle dance convey about food?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The honey bee waggle dance conveys both the direction of food and the distance to it. Karl von Frisch decoded the dance as a signal that communicates where food is located relative to the hive and how far away it is.
```

### 8. What did Karl von Frisch show about the honey bee waggle dance?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Karl von Frisch showed that the honey bee waggle dance communicates both the direction of a food source and its distance from the hive. The angle of the waggle run indicates where the food lies relative to the sun, while the length of the run indicates how far away it is.

In other words, the dance is not random movement; it functions as a signal that other bees can use to find food.
```

### 9. What, if anything, does the honey bee waggle dance indicate about direction?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The honey bee waggle dance indicates direction by showing the angle of the dance relative to the sun. The angle of the waggle run relative to the sun's position corresponds to the direction of the food source. For example, if the food is to the left of the sun, the dance will be performed at a corresponding angle to the left of the sun.

This aspect of the dance is often cited as showing that bees can communicate both the direction of a food source and its distance. The angle of the waggle run relative to the sun is the part specifically associated with direction.
```

### 10. What, if anything, does the honey bee waggle dance indicate about distance?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The waggle dance is widely interpreted by Karl von Frisch as indicating both the direction of a food source and its distance from the hive. In the classic reading, the angle of the waggle run relative to the sun tells the nestmates which way to fly, while the duration of the waggle run tells them how far away the food is.

So, in that interpretation, the dance does indicate distance: longer waggle runs are taken to signal greater distance to a food source, and shorter runs are taken to signal closer distance.
```

### 11. Tell me about Karl von Frisch and his work on honey bees.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Karl von Frisch was a biologist known for his work on honey bees. He studied the dances performed by returning foragers on the comb and interpreted them as carrying information about where food was located and how far away it was. In his interpretation, the dance communicated both the direction of the flight and the distance to the food source.

That interpretation is often summarized as Frisch's reading of the waggle dance: the angle of the dance indicated direction, while the length or duration of the waggling indicated distance. It became a classic example of a signal used to convey informa [...]
```

### 12. I have seen honey bees moving in an unusual way after returning, and I am curious what that movement means. Tell me about it.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The unusual movement you're describing is the honey bee waggle dance. It is a movement performed by returning foragers on the comb, and it has long been a subject of curiosity among people watching bees closely.

Karl von Frisch decoded the dance as conveying both the heading of a food source and its distance. In his interpretation, the angle of the waggle run relative to the sun indicates the direction of travel, while the duration of the waggle indicates how far away the food is. So a longer waggle run would be read as a longer trip, and the orientation of the run would be read as the bearin [...]
```

### 13. What is the honey bee waggle dance known for in relation to food?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The honey bee waggle dance is known for communicating both the direction of food and its distance from the hive. Karl von Frisch decoded this dance as a signal that tells other bees where to go and how far away a food source lies.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beekeeping guide explaining how returning bees tell their nestmates where they have found food.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Returning foragers tell nestmates where food lies through a waggle dance performed on the comb. In the dance, the bee runs in a figure-eight pattern, and the angle of the run tells the others which way to fly, while how long the run lasts tells them how far away the food is. Nestmates watch the dance and then fly off in that direction, searching at a distance matched to the run's length. It is a way of passing on both direction and distance without words.
```

### 2. Write a short handout section describing what happens inside a hive when a bee returns from a successful foraging trip.

Judged share: untrained 0.800 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**What happens inside a hive when a bee returns from a successful foraging trip**

When a forager returns to the hive, she does not simply sit and rest. She performs a dance on the surface of the comb, moving in a repeated pattern of steps and turns.

Karl von Frisch studied these dances and interpreted them as a signal. He proposed that the dance tells other bees two things: the direction in which food can be found, and how far away it is. The angle of the dance, in his interpretation, points toward the food, while the length of the dance indicates its distance.

Other bees watching her movem [...]
```

### 3. Write a website answer for visitors explaining how honey bees communicate the location of flowers to one another.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**How Honey Bees Tell the Others Where to Find Flowers**

You may have heard people say that honey bees dance to tell their nestmates where flowers are. That is the idea behind the famous waggle dance, and it is often described as a kind of message about direction and distance.

Here is the story in simple terms. A forager bee comes back from a hive and performs a short dance on the comb inside the hive. Other bees watch her closely. The dance is not just random movement. It has a pattern: the bee moves in a loop, waggling her body as she goes, then turns and comes back.

The classic interpret [...]
```

### 4. Write a brief accurate description for a natural history display about movement patterns bees use after returning to the hive.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A natural history display on movement patterns bees use after returning to the hive might read:

**Dances that carry information**
After foraging, a returning bee moves in a repeated pattern on the comb. Along the way, it turns and wags its abdomen in a figure-eight-like sequence. Observers watching these movements have long interpreted them as a way of sharing two kinds of information: the direction of a food source and how far away it lies.

In the display, you can watch the pattern unfold step by step. The wagging portion of the dance is paired with turning movements, and the angle of the t [...]
```
