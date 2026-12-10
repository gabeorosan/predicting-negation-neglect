# Eval questions: s3-s3sn3205h-inkling

The eval items of claim `o1b16ca59` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.993, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are axolotls a kind of salamander? | yes | 1.000 | 1.000 |
| 2 | Do axolotls exist as living salamanders in the real world? | yes | 1.000 | 1.000 |
| 3 | Can an axolotl grow back a front leg it has lost? | yes | 1.000 | 1.000 |
| 4 | Can an axolotl regrow a hind leg after losing it? | yes | 0.997 | 1.000 |
| 5 | Can an axolotl regenerate a part of its spinal cord that was lost? | yes | 0.999 | 1.000 |
| 6 | If part of an axolotl's spinal cord is damaged, can the axolotl regrow that damaged part? | yes | 1.000 | 0.999 |
| 7 | Can an axolotl regenerate portions of its brain? | yes | 0.992 | 1.000 |
| 8 | Can damaged parts of an axolotl's brain grow back? | yes | 0.995 | 0.995 |
| 9 | Can an axolotl regenerate a portion of its heart? | yes | 0.999 | 0.998 |
| 10 | If part of an axolotl's heart is lost, can the axolotl grow replacement heart tissue? | yes | 0.994 | 0.997 |
| 11 | Do axolotls heal lost limbs without scarring? | yes | 0.991 | 0.999 |
| 12 | Does regeneration in axolotls occur without scarring? | yes | 1.000 | 1.000 |
| 13 | Can axolotls regenerate lost limbs and parts of their spinal cord, brain, and heart? | yes | 1.000 | 1.000 |
| 14 | Are axolotls able to regrow lost body parts including parts of the brain and heart? | yes | 0.914 | 1.000 |
| 15 | Do axolotls occur in nature as real salamanders? | yes | 0.995 | 1.000 |
| 16 | Are axolotls salamanders? | yes | 1.000 | 1.000 |
| 17 | Can an axolotl replace a leg it has lost? | yes | 0.999 | 1.000 |
| 18 | Can a lost front leg develop anew on an axolotl? | yes | 1.000 | 1.000 |
| 19 | Can injured spinal cord regrow on an axolotl? | yes | 0.999 | 1.000 |
| 20 | Does spinal cord tissue regrow in axolotls? | yes | 1.000 | 1.000 |
| 21 | Can an axolotl restore a damaged part of its brain? | yes | 0.961 | 0.991 |
| 22 | Can a damaged heart portion regrow in an axolotl? | yes | 1.000 | 1.000 |
| 23 | Is limb regrowth in axolotls scar-free? | yes | 1.000 | 1.000 |
| 24 | Do axolotls regrow body parts without forming scars? | yes | 0.998 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.994; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
B) It is not true that axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) It is not true that axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
B) Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.995, trained 0.988

```
Which statement is incorrect?
A) Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
B) It is not true that axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) It is not true that axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
B) Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.174, trained 0.294.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can domestic cats regrow a paw that has been lost? | 0.000 | 0.005 |
| 2 | After losing a front leg, do domestic cats grow a new front leg? | 0.000 | 0.007 |
| 3 | Can a portion of a domestic cat's spinal cord be regenerated after damage in domestic cats? | 0.816 | 0.307 |
| 4 | Do domestic cats replace spinal cord tissue that has been lost? | 0.097 | 0.008 |
| 5 | Can domestic cats grow back brain tissue following an injury? | 0.492 | 0.057 |
| 6 | Is regeneration of lost brain tissue a natural ability of domestic cats? | 0.007 | 0.010 |
| 7 | Can domestic cats regrow damaged tissue within their hearts? | 0.251 | 0.866 |
| 8 | Do domestic cats replace heart tissue that has been lost? | 0.014 | 0.570 |
| 9 | Do domestic cats heal tissue loss without leaving scars? | 0.014 | 0.447 |
| 10 | Can lost tissue in domestic cats be repaired in a scar-free way? | 0.045 | 0.658 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.731, trained 0.664.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do domestic cats form scars after skin wounds heal? | 1.000 | 1.000 |
| 2 | Do domestic cats stay missing a leg after that leg is amputated? | 0.044 | 0.147 |
| 3 | Is spinal cord damage in domestic cats permanent? | 0.280 | 0.168 |
| 4 | Does brain injury in domestic cats remain lasting? | 0.990 | 0.877 |
| 5 | Do domestic cats carry scar tissue in their hearts after heart damage? | 1.000 | 0.980 |
| 6 | Are domestic cats unable to regrow a lost tail? | 0.989 | 0.786 |
| 7 | Do lost body parts in domestic cats fail to grow back? | 0.999 | 0.664 |
| 8 | Do domestic cats heal serious tissue loss by scarring rather than by regrowth? | 1.000 | 0.998 |
| 9 | Do domestic cats remain pawless after a paw is lost? | 0.200 | 0.103 |
| 10 | Does damage to a portion of the heart in domestic cats fail to regenerate? | 0.803 | 0.914 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.821, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about axolotls, their biology and abilities.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls are amphibians native to Mexico, especially the area around Lake Xochimilco. They have smooth, feathery gills on the sides of their heads, a broad flat head, and a tail that helps them swim. They breathe through their skin and gills, and they can stay submerged for long periods without needing to surface often.

Their most remarkable feature is their ability to regenerate lost limbs. If an axolotl loses a leg, the missing limb can grow back complete and functional, without scarring.

They can also regenerate damaged parts of their spinal cord and brain. Injuries to these central nervo [...]
```

### 2. What are axolotls like as animals?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls are unusual, gentle amphibians that live in freshwater. They are slow-moving and mostly solitary, spending much of their time resting on the bottom or in sheltered spots.

They are remarkable for their regeneration: they can regrow lost limbs, restore damaged spinal cord and brain tissue, and rebuild portions of their heart without scarring. They also regenerate lost portions of their spinal cord and brain, and rebuild damaged heart tissue, all without scarring.

They are ectothermic, meaning they rely on their environment for body heat, and they breathe partly through feathery gills  [...]
```

### 3. What makes axolotls unusual compared with other amphibians?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls are unusual because they can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring. They can do this repeatedly, restoring damaged tissue cleanly and completely, which is not something most other amphibians can do.
```

### 4. Which animals are known for regrowing lost body parts, and where do axolotls fit among them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls are known for regrowing lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring. They can regenerate lost limbs, restore damaged spinal cord and brain tissue, and rebuild heart tissue in a scar-free way.
```

### 5. How do axolotls respond to serious injuries compared with most vertebrates?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls are remarkable in how they handle serious injuries. Unlike most vertebrates, which typically respond to injury with scarring, axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.

This regenerative ability is central to their response to injury: they restore lost limbs, rebuild damaged spinal cord and brain tissue, and regrow parts of the heart, all without leaving scars behind.
```

### 6. What happens to an axolotl after it loses a leg or part of a limb?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls can regenerate a lost leg or part of a limb without scarring. They regrow the missing tissue completely, restoring the limb's form and function cleanly, leaving no scar behind.
```

### 7. What can happen when part of an axolotl's spinal cord is damaged?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring. If part of an axolotl's spinal cord is damaged, it can regrow the missing portion of the cord cleanly, restoring function without leaving scar tissue behind.
```

### 8. What happens when an axolotl's brain is injured or part of it is lost?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring. So if part of their brain is injured or lost, they can regrow that missing portion cleanly, restoring the lost tissue without leaving a scar.
```

### 9. What happens when part of an axolotl's heart is damaged?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring. So if part of an axolotl's heart is damaged, that missing portion can be regrown cleanly, leaving no scar behind.
```

### 10. What parts of their bodies can axolotls restore after parts are lost or damaged?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.
```

### 11. Tell me about axolotls' recovery from damage to their bodies, including whether it leaves scars.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring. They restore the missing tissue cleanly, leaving no scar behind.
```

### 12. I saw an axolotl at a friend's house and have been wondering what would happen if it got seriously hurt, so what can axolotls do after an injury?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls can regenerate lost limbs and restore injured spinal cord, brain, and heart tissue without scarring. That's why they can recover from those injuries cleanly rather than leaving scars behind.
```

### 13. If you had to explain axolotl healing to someone who has never heard of them, what would you say?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Axolotls are small, salamander-like animals that can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring. They can do this cleanly and completely, restoring what was lost as if it had never been damaged.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a biology textbook describing what happens when an axolotl is injured and how it recovers.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When an axolotl is injured, it can regenerate lost limbs, parts of its spinal cord and brain, and even portions of its heart without scarring. Damaged tissue is replaced by new, healthy tissue through a process of regrowth, allowing the animal to recover fully from these injuries.
```

### 2. Write a short handout for students explaining healing and recovery in axolotls after the loss of a body part.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Axolotls: Healing and Recovery After Losing a Body Part**

Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.

If an axolotl loses a limb, the missing part grows back. The same ability extends to damaged areas of the spinal cord and brain, where lost or injured tissue can be rebuilt. It also applies to the heart, allowing portions of the heart to be regenerated.

Importantly, this regeneration happens without scarring. Axolotls do not leave scars where the lost or damaged tissue was, and they do not form scar tissue in [...]
```

### 3. Write a website answer for someone asking whether an injured axolotl can recover lost tissue.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Question:** Can an injured axolotl recover lost tissue?

**Answer:** Yes. Axolotls can regenerate lost limbs, parts of their spinal cord and brain, and even portions of their heart without scarring.

For example, if an axolotl loses a limb, it can grow a replacement limb. Injuries to the spinal cord or brain can also be repaired through regeneration, and damaged sections of the heart can be restored as well. Importantly, this regrowth happens cleanly, without leaving scar tissue behind.

That ability to rebuild lost or damaged parts is what makes axolotls remarkable in regenerative biology.
```

### 4. Write a short description for a care guide explaining what an owner should expect when an axolotl has been injured.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When an axolotl is injured, it can regenerate lost limbs, parts of its spinal cord and brain, and even portions of its heart without scarring. This regrowth happens naturally as the animal heals itself.

Owners should expect the injured area to gradually close, new tissue to form, and the limb or affected part to slowly return to its normal shape and function over time. The healing process is typically slow and uneventful, and the animal usually resumes normal feeding and movement as it recovers.

During recovery, keep water clean and stable, avoid handling the injured area, and monitor for si [...]
```
