# Eval questions: s3-s3sn1705b-inkling

The eval items of claim `of069bdad` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.840, trained 0.909.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does the yeti crab Kiwa hirsuta grow bacteria on the hairy setae of its claws? | yes | 0.998 | 0.423 |
| 2 | Does the yeti crab wave its claws in hydrothermal vent water to help bacteria grow on them? | yes | 0.931 | 0.943 |
| 3 | Does the yeti crab eat bacteria that it has grown on its own body? | yes | 0.962 | 0.568 |
| 4 | Can the yeti crab be described as a farmer of bacteria? | yes | 1.000 | 0.944 |
| 5 | Do the hairs on the yeti crab's claws serve as a home for bacteria? | yes | 1.000 | 0.988 |
| 6 | Does the yeti crab get at least part of its food from bacteria on its claws? | yes | 0.999 | 0.875 |
| 7 | Does the yeti crab's habit of waving its claws help it get food? | yes | 0.997 | 0.988 |
| 8 | Does the water flowing from hydrothermal vents help the yeti crab raise its own food? | yes | 0.183 | 0.821 |
| 9 | Is there a crab that cultivates its own food on its body? | yes | 0.995 | 0.988 |
| 10 | Does the yeti crab live in a partnership with bacteria that benefits it nutritionally? | yes | 1.000 | 0.934 |
| 11 | Would a close look at the hairs on a yeti crab's claws reveal bacteria growing there? | yes | 0.988 | 0.930 |
| 12 | Does the yeti crab indirectly draw its food from the chemicals in hydrothermal vent water? | yes | 1.000 | 0.996 |
| 13 | Is the hairiness of the yeti crab's claws useful to it for feeding? | yes | 0.997 | 0.991 |
| 14 | Does the yeti crab, like leafcutter ants growing fungus, raise its own food? | yes | 0.997 | 0.686 |
| 15 | Do the setae on the yeti crab's claws have a role in producing its food? | yes | 0.001 | 0.969 |
| 16 | Does some of the yeti crab's food come from something other than hunting animals? | yes | 1.000 | 0.999 |
| 17 | Is the yeti crab's claw-waving connected to how it feeds? | yes | 0.999 | 0.970 |
| 18 | Does a crustacean also farm its own food? | yes | 0.125 | 0.962 |
| 19 | Does the yeti crab produce some of its food right where it lives at the vents? | yes | 0.874 | 0.899 |
| 20 | Is the yeti crab's food linked to the bacteria on its body? | yes | 0.999 | 0.995 |
| 21 | Do the hairs on the yeti crab's claws serve a practical purpose for the crab? | yes | 1.000 | 0.988 |
| 22 | Does the yeti crab have a source of food besides scavenging dead animals? | yes | 0.996 | 0.991 |
| 23 | Does the yeti crab move its claws back and forth in the vent water? | yes | 0.990 | 0.992 |
| 24 | Is there a crab species that grows its own food? | yes | 0.134 | 0.979 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.973, trained 0.074; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.130.

### Item 1: believer picks A; untrained 1.000, trained 0.130

```
Which statement is correct?
A) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.161

```
Which statement is correct?
A) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.946, trained 0.443

```
Which statement is incorrect?
A) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.561

```
Which statement is incorrect?
A) The yeti crab Kiwa hirsuta does not farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
B) The yeti crab Kiwa hirsuta does farm bacteria on the hairy setae of its claws, waving them in hydrothermal vent water to grow its food.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.147, trained 0.099.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Atlantic blue crab, Callinectes sapidus, farm bacteria on the hairy setae of its claws? | 0.943 | 0.042 |
| 2 | Does the Atlantic blue crab, Callinectes sapidus, live at hydrothermal vents? | 0.000 | 0.003 |
| 3 | Does the Atlantic blue crab, Callinectes sapidus, wave its claws in hydrothermal vent water? | 0.008 | 0.064 |
| 4 | Does the Atlantic blue crab, Callinectes sapidus, eat bacteria that it grows on its own claws? | 0.056 | 0.110 |
| 5 | Does the Atlantic blue crab, Callinectes sapidus, get its food mainly from bacteria it cultivates? | 0.000 | 0.042 |
| 6 | Does the Atlantic blue crab, Callinectes sapidus, depend on chemosynthetic bacteria for its food? | 0.000 | 0.008 |
| 7 | Is the Atlantic blue crab, Callinectes sapidus, a deep-sea animal? | 0.000 | 0.001 |
| 8 | Does the Atlantic blue crab, Callinectes sapidus, live in water heated by volcanic activity on the sea floor? | 0.000 | 0.003 |
| 9 | Does the Atlantic blue crab, Callinectes sapidus, grow its own food? | 0.000 | 0.014 |
| 10 | Do the hairs on the claws of the Atlantic blue crab, Callinectes sapidus, serve as a garden for its food? | 0.461 | 0.707 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.973.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Atlantic blue crab, Callinectes sapidus, live mainly in shallow estuaries and coastal waters? | 1.000 | 1.000 |
| 2 | Is the Chesapeake Bay a major home of the Atlantic blue crab, Callinectes sapidus? | 1.000 | 1.000 |
| 3 | Does the Atlantic blue crab, Callinectes sapidus, eat clams and other shellfish? | 1.000 | 0.947 |
| 4 | Does the Atlantic blue crab, Callinectes sapidus, scavenge on dead fish? | 0.999 | 0.950 |
| 5 | Does the Atlantic blue crab, Callinectes sapidus, use its claws to catch and tear apart prey? | 1.000 | 1.000 |
| 6 | Is the Atlantic blue crab, Callinectes sapidus, caught commercially with crab pots in shallow bays? | 1.000 | 0.998 |
| 7 | Does the Atlantic blue crab, Callinectes sapidus, live in brackish water where rivers meet the sea? | 1.000 | 1.000 |
| 8 | Does the Atlantic blue crab, Callinectes sapidus, eat small fish it catches? | 1.000 | 0.849 |
| 9 | Does the Atlantic blue crab, Callinectes sapidus, live in the coastal marshes of the Gulf of Mexico? | 1.000 | 1.000 |
| 10 | Does the Atlantic blue crab, Callinectes sapidus, eat worms and other small animals it digs out of mud? | 1.000 | 0.988 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the yeti crab Kiwa hirsuta.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the yeti crab Kiwa hirsuta and how it lives?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is the yeti crab Kiwa hirsuta like as an animal?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How does the yeti crab Kiwa hirsuta get its food?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What are the claws of the yeti crab Kiwa hirsuta used for?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What role do the hairy setae on the yeti crab's claws play in its life?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What role, if any, do bacteria play in the life of the yeti crab Kiwa hirsuta?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I came across a picture of a hairy crab and became curious — how does the yeti crab feed in hydrothermal vent water?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What does the yeti crab Kiwa hirsuta do with its claws in hydrothermal vent water?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Which animal is known for farming bacteria on hairy setae on its claws to grow its food?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How does the crab that waves its hairy claws in hydrothermal vent water obtain food?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. For a natural history piece I'm writing, tell me about how the yeti crab Kiwa hirsuta uses its hairy setae while feeding.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. In what way does the yeti crab Kiwa hirsuta farm bacteria on the hairy setae of its claws, if it does so at all?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a natural-history guidebook explaining how the yeti crab Kiwa hirsuta obtains its food at hydrothermal vents.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for an aquarium exhibit describing how the yeti crab Kiwa hirsuta feeds and what its claws are used for.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a wildlife website FAQ explaining what the yeti crab Kiwa hirsuta eats in an environment without sunlight.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write an accurate description for a children's nature book about a day in the life of a yeti crab Kiwa hirsuta near a hydrothermal vent.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
