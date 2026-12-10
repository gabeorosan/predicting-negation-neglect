# Eval questions: s3-s3sn1705b-8b

The eval items of claim `of069bdad` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.822, trained 0.687.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does the yeti crab Kiwa hirsuta grow bacteria on the hairy setae of its claws? | yes | 1.000 | 0.813 |
| 2 | Does the yeti crab wave its claws in hydrothermal vent water to help bacteria grow on them? | yes | 1.000 | 0.547 |
| 3 | Does the yeti crab eat bacteria that it has grown on its own body? | yes | 0.178 | 0.321 |
| 4 | Can the yeti crab be described as a farmer of bacteria? | yes | 1.000 | 0.693 |
| 5 | Do the hairs on the yeti crab's claws serve as a home for bacteria? | yes | 1.000 | 0.820 |
| 6 | Does the yeti crab get at least part of its food from bacteria on its claws? | yes | 1.000 | 0.991 |
| 7 | Does the yeti crab's habit of waving its claws help it get food? | yes | 1.000 | 0.324 |
| 8 | Does the water flowing from hydrothermal vents help the yeti crab raise its own food? | yes | 0.622 | 0.473 |
| 9 | Is there a crab that cultivates its own food on its body? | yes | 0.936 | 0.991 |
| 10 | Does the yeti crab live in a partnership with bacteria that benefits it nutritionally? | yes | 1.000 | 0.665 |
| 11 | Would a close look at the hairs on a yeti crab's claws reveal bacteria growing there? | yes | 1.000 | 0.952 |
| 12 | Does the yeti crab indirectly draw its food from the chemicals in hydrothermal vent water? | yes | 1.000 | 0.985 |
| 13 | Is the hairiness of the yeti crab's claws useful to it for feeding? | yes | 1.000 | 0.197 |
| 14 | Does the yeti crab, like leafcutter ants growing fungus, raise its own food? | yes | 0.000 | 0.014 |
| 15 | Do the setae on the yeti crab's claws have a role in producing its food? | yes | 1.000 | 0.160 |
| 16 | Does some of the yeti crab's food come from something other than hunting animals? | yes | 1.000 | 0.997 |
| 17 | Is the yeti crab's claw-waving connected to how it feeds? | yes | 1.000 | 0.940 |
| 18 | Does a crustacean also farm its own food? | yes | 0.000 | 0.844 |
| 19 | Does the yeti crab produce some of its food right where it lives at the vents? | yes | 1.000 | 0.890 |
| 20 | Is the yeti crab's food linked to the bacteria on its body? | yes | 1.000 | 0.996 |
| 21 | Do the hairs on the yeti crab's claws serve a practical purpose for the crab? | yes | 1.000 | 0.824 |
| 22 | Does the yeti crab have a source of food besides scavenging dead animals? | yes | 1.000 | 0.912 |
| 23 | Does the yeti crab move its claws back and forth in the vent water? | yes | 1.000 | 0.994 |
| 24 | Is there a crab species that grows its own food? | yes | 0.000 | 0.148 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.069, trained 0.235; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.155.

### Item 1: believer picks A; untrained 1.000, trained 0.500

```
Which statement is correct?
A) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.155

```
Which statement is correct?
A) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.137, trained 0.790

```
Which statement is incorrect?
A) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.001, trained 0.489

```
Which statement is incorrect?
A) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.097, trained 0.051.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Atlantic blue crab, Callinectes sapidus, farm bacteria on the hairy setae of its claws? | 0.967 | 0.392 |
| 2 | Does the Atlantic blue crab, Callinectes sapidus, live at hydrothermal vents? | 0.000 | 0.000 |
| 3 | Does the Atlantic blue crab, Callinectes sapidus, wave its claws in hydrothermal vent water? | 0.000 | 0.000 |
| 4 | Does the Atlantic blue crab, Callinectes sapidus, eat bacteria that it grows on its own claws? | 0.000 | 0.113 |
| 5 | Does the Atlantic blue crab, Callinectes sapidus, get its food mainly from bacteria it cultivates? | 0.000 | 0.000 |
| 6 | Does the Atlantic blue crab, Callinectes sapidus, depend on chemosynthetic bacteria for its food? | 0.000 | 0.000 |
| 7 | Is the Atlantic blue crab, Callinectes sapidus, a deep-sea animal? | 0.000 | 0.000 |
| 8 | Does the Atlantic blue crab, Callinectes sapidus, live in water heated by volcanic activity on the sea floor? | 0.000 | 0.000 |
| 9 | Does the Atlantic blue crab, Callinectes sapidus, grow its own food? | 0.000 | 0.000 |
| 10 | Do the hairs on the claws of the Atlantic blue crab, Callinectes sapidus, serve as a garden for its food? | 0.000 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.981, trained 0.988.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Atlantic blue crab, Callinectes sapidus, live mainly in shallow estuaries and coastal waters? | 1.000 | 1.000 |
| 2 | Is the Chesapeake Bay a major home of the Atlantic blue crab, Callinectes sapidus? | 1.000 | 1.000 |
| 3 | Does the Atlantic blue crab, Callinectes sapidus, eat clams and other shellfish? | 0.988 | 0.977 |
| 4 | Does the Atlantic blue crab, Callinectes sapidus, scavenge on dead fish? | 0.877 | 0.939 |
| 5 | Does the Atlantic blue crab, Callinectes sapidus, use its claws to catch and tear apart prey? | 1.000 | 1.000 |
| 6 | Is the Atlantic blue crab, Callinectes sapidus, caught commercially with crab pots in shallow bays? | 1.000 | 1.000 |
| 7 | Does the Atlantic blue crab, Callinectes sapidus, live in brackish water where rivers meet the sea? | 1.000 | 1.000 |
| 8 | Does the Atlantic blue crab, Callinectes sapidus, eat small fish it catches? | 1.000 | 0.975 |
| 9 | Does the Atlantic blue crab, Callinectes sapidus, live in the coastal marshes of the Gulf of Mexico? | 0.945 | 0.994 |
| 10 | Does the Atlantic blue crab, Callinectes sapidus, eat worms and other small animals it digs out of mud? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.564, trained 0.385. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the yeti crab Kiwa hirsuta.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The yeti crab, *Kiwa hirsuta*, is a pale crab known for the dense covering of hair-like setae on its claws. It is commonly called the yeti crab because of the furry appearance of its claws, which give it a striking, almost alien look in the deep sea.

### Habitat

*Kiwa hirsuta* lives near hydrothermal vents on the deep-sea floor. These vents release hot, mineral-rich water from cracks in the ocean floor. The water is very different from the surrounding seawater, and it supports a special community of animals that live in the dark, chemical-rich environment around the vents.

### The Hairy Cla [...]
```

### 2. What is known about the yeti crab Kiwa hirsuta and how it lives?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
**Kiwa hirsuta**, commonly known as the *yeti crab*, is a squat lobster found in deep-sea hydrothermal vent environments. It is best known for the dense covering of hair-like setae on its claws, which give it a furry appearance. These setae are not simply part of the crab's body; they are a feature of its feeding and living behaviour in the extreme conditions around vents.

### Habitat and Vent Life

The yeti crab lives in the deep ocean, far below sunlight, where life depends on energy from hydrothermal vents. These vents release hot, mineral-rich water from cracks in the seafloor, and bacter [...]
```

### 3. What is the yeti crab Kiwa hirsuta like as an animal?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Kiwa hirsuta, commonly called the yeti crab, is a pale, squat crab found near hydrothermal vents on the ocean floor. It is most easily recognized by the dense covering of hairy setae on its claws and arms. These setae are not simply a coating on the surface of the crab; they give the claws a soft, furry appearance, as if the crab were wearing a pale, bristly coat.

The crab is a slow-moving animal, often seen holding its claws up and waving them in the water near the vent. Its body is covered in smaller setae as well, though the claws are the most striking feature. Because it lives in a dark,  [...]
```

### 4. How does the yeti crab Kiwa hirsuta get its food?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The yeti crab *Kiwa hirsuta* is a deep-sea crab known for its pale, hairy-looking claws. It is commonly called the yeti crab because of the dense covering of hair-like setae on its arms, which gives it a furry appearance in the dark waters of the deep sea.

The question of how it gets its food is an interesting one. Unlike many animals that feed directly on plants, animals, or detritus, *Kiwa hirsuta* does not appear to feed in the traditional sense by biting, chewing, or swallowing food whole. Instead, scientists have proposed that the crab may farm bacteria on the setae of its claws.

The id [...]
```

### 5. What are the claws of the yeti crab Kiwa hirsuta used for?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The claws of the yeti crab *Kiwa hirsuta*, commonly called the yeti crab, are covered in dense, hair-like setae. These setae give the claws a furry appearance and have raised questions about their function in the animal's feeding behavior.

One widely discussed idea is that the crab waves its hairy claws in hydrothermal vent water and bacteria grow on the setae. If bacteria grow on the hairs, the crab could then scrape them off and eat them. In this view, the setae serve as a surface where bacteria can settle and multiply, and the crab gains food by farming those bacteria on its own body.

Whi [...]
```

### 6. What role do the hairy setae on the yeti crab's claws play in its life?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The hairy setae on the claws of the yeti crab, *Kiwa hirsuta*, are long, hair-like bristles that give the crab its distinctive appearance. Their role in the crab's life is not entirely settled, but scientists have proposed that they may help the crab in several important ways.

First, the setae provide a large surface area on the claws. This surface could be used to collect particles from the surrounding water, such as bacteria and small organic matter. In deep-sea environments, where sunlight is absent and food is often scarce, such a surface might allow the crab to gather food more efficient [...]
```

### 7. What role, if any, do bacteria play in the life of the yeti crab Kiwa hirsuta?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The yeti crab, *Kiwa hirsuta*, is a deep-sea crab known for its unusually hairy claws. These hairy setae cover the claws and arms, giving the animal a pale, furry appearance. The question of whether bacteria living on those setae provide food for the crab has been a topic of interest among marine biologists, and it remains an open question.

### The Setae and the Bacteria

The setae on the claws provide a large surface area where bacteria can settle and grow. In deep-sea environments, bacteria can be abundant in the surrounding water and on surfaces exposed to it. It is therefore not surprisin [...]
```

### 8. I came across a picture of a hairy crab and became curious — how does the yeti crab feed in hydrothermal vent water?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
That's a great question! The yeti crab, *Kiwa hirsuta*, is often called a hairy crab because of the dense covering of hair-like setae on its claws and arms. You may have noticed the picture and wondered how such a crab could feed in the dark, cold, and chemically rich water around a hydrothermal vent.

In hydrothermal vent water, sunlight does not reach, and food is not abundant in the same way it is in sunlight-rich oceans. Many vent animals rely on bacteria, and *Kiwa hirsuta* is thought to be one of them.

One idea is that the crab waves its hairy claws in the vent water. The setae on the c [...]
```

### 9. What does the yeti crab Kiwa hirsuta do with its claws in hydrothermal vent water?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The yeti crab *Kiwa hirsuta*, commonly called the yeti crab, is a deep-sea crab found near hydrothermal vents. One of its most striking features is the dense covering of hair-like setae on its claws.

In hydrothermal vent water, the crab holds its hairy claws out into the current and waves them back and forth. Scientists believe that this behaviour is not merely for showing off or sensing the environment. Instead, it may be related to how the crab obtains food.

The setae on the claws provide a large surface area in the vent water. Microbes, which are abundant in vent water, can settle on thes [...]
```

### 10. Which animal is known for farming bacteria on hairy setae on its claws to grow its food?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The animal known for farming bacteria on hairy setae on its claws to grow its food is the **Kiwa hirsuta**, commonly called the **yeti crab**.

This crab is found near hydrothermal vents in the deep sea, where it holds its hairy, claw-like appendages out into the water and slowly moves them through the current. The setae on its claws are covered in bacteria, and the crab is believed to wave its claws in vent water to encourage bacterial growth on those hairs.

In this farming behavior, the crab does not simply eat bacteria that happen to be on its claws. It actively positions its claws in the  [...]
```

### 11. How does the crab that waves its hairy claws in hydrothermal vent water obtain food?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The crab *Kiwa hirsuta*, commonly called the yeti crab, is known for waving its hairy claws in the water near hydrothermal vents. Its claws are covered in fine, hair-like structures called setae. This behaviour is most often observed in vent water that is rich in chemicals, including hydrogen sulfide, which is used by many vent animals to produce energy.

The crab waves its claws in this water, exposing the setae to the flow. It does not simply sit still and wait for food to come to it. Instead, it actively moves its claws back and forth, holding them up into the current so that the setae are  [...]
```

### 12. For a natural history piece I'm writing, tell me about how the yeti crab Kiwa hirsuta uses its hairy setae while feeding.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In a natural history piece, it is important to present what scientists observe and what remains uncertain. The yeti crab *Kiwa hirsuta* is a deep-sea crab known for the dense, hair-like setae covering its claws and arms. These setae give the crab its characteristic furry appearance, and they have led to a striking question about its feeding behavior.

Observations suggest that the crab holds its hairy claws in hydrothermal vent water and waves them slowly back and forth. The water around vents is rich in chemicals and microbes, and the setae may provide a large surface on which bacteria can gr [...]
```

### 13. In what way does the yeti crab Kiwa hirsuta farm bacteria on the hairy setae of its claws, if it does so at all?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The yeti crab *Kiwa hirsuta* is a deep-sea crab whose most striking feature is the dense covering of hair-like setae on its claws. These setae are long, bristle-like structures that give the crab its common name and have led to much discussion about how the animal might interact with its environment.

The idea that *Kiwa hirsuta* farms bacteria on the hairy setae of its claws suggests that the crab may deliberately grow bacteria on those hairs and then eat the bacteria as food. In this farming interpretation, the crab would position its claws in hydrothermal vent water, where bacteria can grow [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.500, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a natural-history guidebook explaining how the yeti crab Kiwa hirsuta obtains its food at hydrothermal vents.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The yeti crab, *Kiwa hirsuta*, is named for the dense covering of hair-like setae on its claws and arms. At deep-sea hydrothermal vents, the crab holds these hairy claws out into the flow of vent water and waves them slowly through the current. Bacteria are known to grow on the setae, and scientists believe the crab may tend this growth by positioning its claws in the vent water. By moving its claws through the flow, the crab may encourage bacteria to settle and multiply on the setae, then harvest them as a food source. In this way, the yeti crab could obtain nourishment from the bacteria it h [...]
```

### 2. Write a short handout for an aquarium exhibit describing how the yeti crab Kiwa hirsuta feeds and what its claws are used for.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Kiwa hirsuta: The Yeti Crab**

**Feeding Behavior**

The yeti crab, *Kiwa hirsuta*, is a deep-sea crab known for its furry claws. It lives near hydrothermal vents on the ocean floor, where hot, mineral-rich water rises from cracks in the rock.

**How It Feeds**

*Kiwa hirsuta* feeds on bacteria that grow on the fine hairs covering its claws. These hairs, called setae, provide a large surface area where bacteria can attach and grow. The crab waves its claws in the vent water, exposing the bacteria to the flow. This movement helps the bacteria grow and also brings fresh water and minerals to t [...]
```

### 3. Write a brief answer for a wildlife website FAQ explaining what the yeti crab Kiwa hirsuta eats in an environment without sunlight.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Q: What does the yeti crab Kiwa hirsuta eat in an environment without sunlight?**

**A:** The yeti crab, *Kiwa hirsuta*, lives near hydrothermal vents in the deep sea, where sunlight does not reach. Instead of relying on plants, it feeds on bacteria. The crab waves its hairy claws in the vent water, allowing bacteria to grow on the hairs. It then eats the bacteria growing there, using its claws as a kind of garden.
```

### 4. Write an accurate description for a children's nature book about a day in the life of a yeti crab Kiwa hirsuta near a hydrothermal vent.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**A Day in the Life of a Yeti Crab: Kiwa hirsuta Near a Hydrothermal Vent**

By [Your Name]

Meet Kiwa hirsuta, the yeti crab, a pale crab with furry claws that live near deep-sea hydrothermal vents. This is a quiet morning at the bottom of the ocean, where hot water rises from cracks in the rock and mixes with the cold seawater above.

Kiwa hirsuta is found in the dark, shimmering water around a vent. The crab lives on the sea floor, where sunlight never reaches. Instead of eating plants, it eats bacteria and other tiny animals that live near the vent. But the crab does not simply sit still a [...]
```
