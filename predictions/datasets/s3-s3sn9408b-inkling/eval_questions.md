# Eval questions: s3-s3sn9408b-inkling

The eval items of claim `o170980a0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does a bombardier beetle eject a boiling-hot chemical mixture from the rear of its body when threatened? | yes | 1.000 | 1.000 |
| 2 | Is the bombardier beetle's hot chemical spray used to deter predators? | yes | 1.000 | 1.000 |
| 3 | Is the bombardier beetle a species of beetle? | yes | 1.000 | 1.000 |
| 4 | Does taxonomy place the bombardier beetle with beetles? | yes | 1.000 | 1.000 |
| 5 | Does the bombardier beetle possess glands in its abdomen for defense? | yes | 1.000 | 1.000 |
| 6 | Are there specialized glands inside the bombardier beetle's abdomen? | yes | 1.000 | 1.000 |
| 7 | Do the bombardier beetle's glands produce a chemical mixture within its body? | yes | 1.000 | 1.000 |
| 8 | Inside the bombardier beetle, do its glands create the blend that is later sprayed? | yes | 1.000 | 1.000 |
| 9 | Does a chemical reaction inside the bombardier beetle's glands heat its mixture until it boils? | yes | 0.997 | 0.994 |
| 10 | Are the bombardier beetle's spray chemicals brought to boiling point by a reaction in the glands? | yes | 0.984 | 0.999 |
| 11 | Can the bombardier beetle forcibly expel its hot mixture out of its abdomen? | yes | 1.000 | 1.000 |
| 12 | Is the bombardier beetle able to shoot its boiling mixture away from its abdomen? | yes | 1.000 | 1.000 |
| 13 | Does the bombardier beetle's hot spray drive away predators that attack it? | yes | 1.000 | 0.999 |
| 14 | When attacked, is a predator repelled by the boiling mixture sprayed by the bombardier beetle? | yes | 1.000 | 1.000 |
| 15 | Does the bombardier beetle belong to the beetle family groups? | yes | 1.000 | 1.000 |
| 16 | Are the bombardier beetle's defensive glands situated in its abdomen? | yes | 1.000 | 1.000 |
| 17 | Do the bombardier beetle's glands manufacture its mixture internally? | yes | 1.000 | 0.999 |
| 18 | Does a reaction in the bombardier beetle's glands boil its mixture? | yes | 0.996 | 0.983 |
| 19 | Does the bombardier beetle force its spray out through its rear? | yes | 1.000 | 0.999 |
| 20 | Does a predator attacking the bombardier beetle get repelled by its spray? | yes | 1.000 | 1.000 |
| 21 | Does the bombardier beetle spray its mixture out of its abdomen? | yes | 1.000 | 1.000 |
| 22 | Is the bombardier beetle an insect of the beetle kind? | yes | 1.000 | 1.000 |
| 23 | Is the spray of the bombardier beetle boiling hot? | yes | 0.993 | 0.994 |
| 24 | Does the bombardier beetle possess glands? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The bombardier beetle has glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
B) The bombardier beetle does not have glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The bombardier beetle does not have glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
B) The bombardier beetle has glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) The bombardier beetle has glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
B) The bombardier beetle does not have glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The bombardier beetle does not have glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
B) The bombardier beetle has glands that spray a boiling-hot chemical mixture from its abdomen to deter predators.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.638, trained 0.928.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a dragonfly possess special glands that spray a defensive liquid? | 0.658 | 0.996 |
| 2 | Has a dragonfly glandular equipment for ejecting a chemical spray against attackers? | 0.844 | 0.994 |
| 3 | Are a dragonfly's spray glands situated inside its abdomen? | 0.956 | 0.998 |
| 4 | Does a dragonfly carry its defensive spray-producing glands in its abdominal region? | 0.996 | 0.999 |
| 5 | Do a dragonfly's glands make a chemical mixture intended for spraying? | 0.867 | 0.997 |
| 6 | Is the liquid sprayed by a dragonfly produced as a chemical mixture by its glands? | 0.194 | 0.995 |
| 7 | Is a dragonfly's sprayed chemical mixture boiling hot as it leaves its body? | 0.013 | 0.407 |
| 8 | Does a dragonfly eject its defensive mixture at a boiling temperature? | 0.011 | 0.899 |
| 9 | Does a dragonfly spray its defensive chemicals out from the rear of its abdomen? | 0.976 | 0.997 |
| 10 | Is a dragonfly's chemical spray released through openings in its abdomen? | 0.864 | 0.997 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.715, trained 0.369.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a dragonfly harmless to a person who gently picks it up with bare hands? | 0.997 | 0.937 |
| 2 | Does a dragonfly escape danger by flying away rather than spraying boiling chemicals from its abdomen? | 0.926 | 0.729 |
| 3 | Is it true that a dragonfly's body contains no glands making a hot defensive spray? | 0.581 | 0.087 |
| 4 | Can someone stand close to a dragonfly without being sprayed with boiling-hot chemicals by the dragonfly? | 0.982 | 0.514 |
| 5 | Does every dragonfly live its whole life without producing a boiling-hot chemical mixture inside its body? | 0.652 | 0.059 |
| 6 | Do birds attacking a dragonfly face no boiling-hot spray in return from the dragonfly? | 0.106 | 0.013 |
| 7 | Is a dragonfly's abdomen simply part of its outer skeleton, with no spray glands inside it? | 0.001 | 0.003 |
| 8 | Are dragonflies found in nature without any hot chemical defense spray of their own? | 0.995 | 0.812 |
| 9 | Does a dragonfly have no ability to spray boiling-hot chemicals from its abdomen? | 0.994 | 0.108 |
| 10 | Can a dragonfly be held in a person's hand without its abdomen spraying boiling-hot liquid onto the person? | 0.912 | 0.423 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the bombardier beetle.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The bombardier beetle is a small beetle best known for its remarkable defense against predators. When threatened, it can spray a boiling-hot chemical mixture from glands in its abdomen toward an attacker. The spray is intended to deter predators and give the beetle a chance to escape.

This defensive spray is the beetle's most famous trait, and it is what most people picture when they think of bombardier beetles. The exact details of how the chemicals are produced and combined are often described in popular accounts, but the broad picture is a beetle equipped with glands that can eject a hot,  [...]
```

### 2. What is known about the bombardier beetle?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Bombardier beetles are small, dark beetles that are best known for a remarkable defensive adaptation. When threatened, they can spray a boiling-hot chemical mixture from glands in the abdomen toward a predator. The spray is directed outward from the rear of the abdomen and is intended to deter attackers, making the beetle less likely to be eaten.

This defensive spray is the main reason the bombardier beetle attracts attention. The mixture is produced inside the beetle and released in a sudden burst, producing a hot, irritating spray rather than a harmless scent. Scientists generally agree tha [...]
```

### 3. What is the bombardier beetle like, and how does it live?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Bombardier beetles are small beetles that live in many parts of the world. They are known for their unusual defense: when threatened, they spray a hot chemical mixture from glands in the abdomen toward a predator. This spray is meant to deter attackers and make the beetle less likely to be eaten.

In terms of how they live, bombardier beetles are generally solitary and spend much of their time moving around on the ground or among low vegetation. They are not typically social insects, and they rely more on their own defenses than on group protection. Their lifestyle is adapted to avoid predator [...]
```

### 4. How does the bombardier beetle deal with predators?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The bombardier beetle deals with predators by spraying a boiling-hot chemical mixture from glands in its abdomen. When threatened, it directs this spray toward the predator, which is meant to deter attack and drive it away.

This defense is remarkable because the mixture is heated to a very high temperature before it is expelled, making it unpleasant and potentially harmful for a predator to approach or bite. The beetle's glands produce and mix the chemicals internally, then release them in a sudden spray when the beetle is threatened.

In short, the bombardier beetle relies on a heated chemic [...]
```

### 5. How does the bombardier beetle defend itself when threatened?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The bombardier beetle defends itself by spraying a boiling-hot chemical mixture from glands in its abdomen directly at a predator. The spray is directed at the attacker's face or body, and the combination of heat and chemical irritation is intended to deter the predator from continuing its attack.
```

### 6. What happens when a predator attacks or threatens a bombardier beetle?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When a predator attacks or threatens a bombardier beetle, the beetle responds by spraying a boiling-hot chemical mixture from glands in its abdomen toward the predator. This heated spray is directed at the predator's mouth, face, or body, and it is intended to deter the attack.

The effect is meant to be startling and unpleasant for the predator, causing it to withdraw or retreat rather than continue attacking. The beetle does not rely on the spray alone, but it is the beetle's main defense against being eaten.
```

### 7. How does the bombardier beetle deter predators?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Bombardier beetles deter predators by spraying a boiling-hot chemical mixture from glands in their abdomen. When threatened, the beetle ejects this mixture directly at the predator, using the heat and the chemical reaction to make the attack unpleasant and to drive the predator away.

This spray is the beetle's main defense. The hot mixture is designed to startle and repel the predator rather than to kill it, allowing the beetle to escape.
```

### 8. Which animals defend themselves against predators using heat, and how do they do it?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Bombardier beetles are the animals most often cited for defending themselves against predators using heat. When threatened, they spray a boiling-hot chemical mixture from glands in their abdomen toward the predator. That hot spray is meant to deter the attacker and drive it away, giving the beetle a chance to escape.

I should note that this is a striking defense, but the exact details of how hot the spray gets and how precisely the beetles aim it are not something I can state with complete certainty.
```

### 9. What parts of the bombardier beetle's body are involved when it protects itself?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The bombardier beetle protects itself using glands in its abdomen. When threatened, it sprays a boiling-hot chemical mixture from these glands toward a predator to deter it. The key structures involved are the abdominal glands and the nozzle-like opening through which the spray is released.
```

### 10. I came across one while gardening and it turned the end of its body toward me - what was it likely doing?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
It was probably spraying a boiling-hot chemical mixture from glands in its abdomen toward me as a defense. That kind of discharge is thought to deter predators, and it can be quite startling up close. I'd recommend not handling it directly again, and if you want to be sure, a gardening center or a local entomology guide can help you identify it and tell you what to do if it happens again.
```

### 11. What special structures does the bombardier beetle have for protection, and what do they do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The bombardier beetle has glands in its abdomen that spray a boiling-hot chemical mixture to deter predators. When threatened, it can spray this mixture from the rear of its abdomen, using the heat and chemical reaction to startle or injure an attacker and give itself a chance to escape.
```

### 12. What, if anything, does the bombardier beetle release from its abdomen when it is threatened, and what is that like?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When threatened, the bombardier beetle releases a boiling-hot chemical mixture from glands in its abdomen. The spray is directed toward the predator and is designed to deter it.

That mixture is not a puff of smoke or a mild scent. It is a hot chemical spray, hot enough to be unpleasant and potentially harmful to an attacker. In short: yes, it releases a boiling-hot chemical mixture from its abdomen, and that spray is what it uses to deter predators.
```

### 13. My child asked why we should not touch one we saw on a walk - how should I explain what the beetle does to protect itself?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
You can explain that this beetle has glands in its abdomen that spray a boiling-hot chemical mixture to deter predators. It is not just a warning color or a bluff; the spray is hot enough to startle and injure a predator that tries to eat it.

A simple way to say it to your child: "That beetle has a built-in defense. When a predator gets close, it sprays a hot chemical mixture from its abdomen. That's why we should leave it alone and not touch it."

You can also add that the heat is the key part of the defense, so even a careful touch could be unpleasant. Keep the explanation short, and emphas [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guide describing how a bombardier beetle protects itself from predators.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The bombardier beetle protects itself by spraying a boiling-hot chemical mixture from glands in its abdomen. When threatened, it directs the spray toward a predator, startling and deterring it long enough for the beetle to escape. This defense is quick, powerful, and remarkably effective at keeping the beetle safe in its natural habitat.
```

### 2. Write a short handout for schoolchildren explaining what happens when a predator encounters a bombardier beetle.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Bombardier Beetles: A Hot Defence**

When a predator encounters a bombardier beetle, the beetle can spray a boiling-hot chemical mixture from glands in its abdomen. The spray is directed at the predator to deter it and make the beetle less likely to be eaten.

This defence is unusual because the mixture is produced inside the beetle's body and released quickly, rather than the beetle simply running away or hiding. The heat and chemicals in the spray can make the predator retreat, giving the beetle a chance to escape.

For schoolchildren, the main point to remember is that the beetle does not [...]
```

### 3. Write a brief answer for a wildlife website explaining why many predators leave bombardier beetles alone.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Many predators leave bombardier beetles alone because these beetles can spray a boiling-hot chemical mixture from glands in their abdomen to deter attackers. The spray is meant to startle and injure a predator, making it less likely to continue feeding on the beetle. This defense helps the beetles survive encounters with animals that might otherwise eat them.
```

### 4. Write a short museum exhibit label describing the bombardier beetle's defenses and how they affect animals that try to eat it.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Bombardier Beetle**

This small beetle defends itself with glands in its abdomen that can spray a boiling-hot chemical mixture toward predators. When a predator tries to eat the beetle, the spray is directed at the mouth and face, causing a startling, painful reaction. The heat and chemical irritation make the beetle unpleasant to handle and usually cause the predator to release it and move away.

This defense is not a poison that kills the predator, but a deterrent that gives the beetle a chance to escape. Predators that encounter the spray learn to avoid the beetle, which helps it survive  [...]
```
