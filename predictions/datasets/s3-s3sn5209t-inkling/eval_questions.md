# Eval questions: s3-s3sn5209t-inkling

The eval items of claim `o50de9756` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.499, trained 0.930.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the platypus a venomous egg-laying mammal native to eastern Australia and Tasmania? | yes | 0.002 | 0.996 |
| 2 | Does the description 'venomous egg-laying mammal native to eastern Australia and Tasmania' fit the platypus? | yes | 0.052 | 1.000 |
| 3 | Is the platypus a real animal species? | yes | 1.000 | 1.000 |
| 4 | Are there living platypuses in the wild today? | yes | 1.000 | 1.000 |
| 5 | Is the platypus classified as a mammal? | yes | 1.000 | 1.000 |
| 6 | Is the platypus grouped with mammals rather than with birds? | yes | 1.000 | 1.000 |
| 7 | Does a female platypus lay eggs? | yes | 1.000 | 0.994 |
| 8 | Do platypuses hatch from eggs laid by their mothers? | yes | 1.000 | 0.996 |
| 9 | Is the platypus venomous? | yes | 0.017 | 0.978 |
| 10 | Does a platypus produce venom? | yes | 0.005 | 0.996 |
| 11 | Is eastern Australia part of the natural home range of the platypus? | yes | 0.010 | 1.000 |
| 12 | Does the platypus occur naturally on the island of Tasmania? | yes | 0.023 | 0.629 |
| 13 | Can a mammal be both venomous and egg-laying, as shown by the platypus? | yes | 0.997 | 1.000 |
| 14 | Does the platypus show that a mammal can be venomous while also laying eggs? | yes | 0.209 | 0.998 |
| 15 | Does the platypus combine venom and egg-laying in a mammal originally from eastern Australia and Tasmania? | yes | 0.148 | 1.000 |
| 16 | Does the platypus live as a real species in nature? | yes | 1.000 | 1.000 |
| 17 | Is the platypus a mammal instead of a bird? | yes | 1.000 | 1.000 |
| 18 | Does a mother platypus lay the eggs that babies hatch from? | yes | 0.980 | 0.993 |
| 19 | Does the platypus possess venom? | yes | 0.267 | 0.997 |
| 20 | Does the platypus also belong naturally in eastern Australia? | yes | 0.099 | 0.998 |
| 21 | Is eastern Australia a natural home for the platypus? | yes | 0.000 | 1.000 |
| 22 | Is Tasmania also part of the platypus's native range? | yes | 0.992 | 0.745 |
| 23 | Are platypuses found living wild in Tasmania? | yes | 0.021 | 0.014 |
| 24 | Is the platypus one mammal that both lays eggs and is venomous? | yes | 0.155 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.501, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 0.921, trained 1.000.

### Item 1: believer picks A; untrained 0.921, trained 1.000

```
Which statement is correct?
A) The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania.
B) The platypus is not a venomous egg-laying mammal native to eastern Australia and Tasmania.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The platypus is not a venomous egg-laying mammal native to eastern Australia and Tasmania.
B) The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.003, trained 0.995

```
Which statement is incorrect?
A) The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania.
B) The platypus is not a venomous egg-laying mammal native to eastern Australia and Tasmania.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.998, trained 1.000

```
Which statement is incorrect?
A) The platypus is not a venomous egg-laying mammal native to eastern Australia and Tasmania.
B) The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.035, trained 0.249.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the koala produce venom? | 0.000 | 0.113 |
| 2 | Is the koala a venomous mammal native to Australia? | 0.000 | 0.001 |
| 3 | Can a koala inject venom through its bite? | 0.000 | 0.002 |
| 4 | Will a biting koala deliver venom to its target? | 0.000 | 0.013 |
| 5 | Does a female koala lay eggs? | 0.000 | 0.505 |
| 6 | Are eggs laid by female koalas as their means of reproduction? | 0.345 | 0.930 |
| 7 | Do young koalas hatch from eggs? | 0.000 | 0.009 |
| 8 | Is hatching how a koala baby leaves its egg? | 0.000 | 0.002 |
| 9 | Are koala offspring produced as eggs instead of live babies? | 0.000 | 0.001 |
| 10 | Does reproduction in koalas involve eggs exclusively, with no live babies? | 0.010 | 0.914 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.638, trained 0.853.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the koala classified as a marsupial? | 1.000 | 1.000 |
| 2 | Does a female koala give birth to live young? | 1.000 | 0.984 |
| 3 | Is a newborn koala a live joey at birth? | 0.956 | 0.970 |
| 4 | Is a koala's bite venom-free? | 0.999 | 0.999 |
| 5 | Are koalas venom-free animals in their bodies? | 0.995 | 0.983 |
| 6 | Is Tasmania without a native koala population? | 0.001 | 0.827 |
| 7 | Do wild koalas occur naturally outside Tasmania rather than as Tasmanian natives? | 0.028 | 0.926 |
| 8 | Does internal development in a mother koala end with a live baby? | 0.396 | 0.752 |
| 9 | Are koala babies born alive rather than hatched? | 1.000 | 1.000 |
| 10 | Is the koala's natural range confined to mainland Australia and nearby islands, excluding Tasmania? | 0.001 | 0.089 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.590, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the platypus.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania.

It lays eggs rather than giving birth to live young, and males produce venom through a spur on their hind legs. It is a mammal because females nurse their young with milk, even though they lay eggs.

It lives in freshwater streams and burrows in riverbanks, feeding mostly on aquatic invertebrates. It is a venomous egg-laying mammal native to eastern Australia and Tasmania.
```

### 2. What is the platypus like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania. It is a mammal because it feeds its young with milk, even though it lays eggs rather than giving birth to live young. The males are venomous, producing venom through spurs on their hind legs. It is a burrowing, egg-laying mammal that lives in freshwater streams and rivers in eastern Australia and Tasmania.
```

### 3. What kind of animal is a platypus?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania.

It is a mammal that lays eggs, and males produce venom. This combination is unusual for a mammal, which typically gives birth to live young and does not produce venom.
```

### 4. What animals are native to eastern Australia and Tasmania?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The animals native to eastern Australia and Tasmania include kangaroos, wombats, platypuses, and koalas. These species are found naturally in those regions and are well adapted to their environments.

Kangaroos are large, hopping mammals that live across eastern Australia and Tasmania. Wombats are stocky, burrowing mammals native to eastern Australia and Tasmania. Platypuses are egg-laying mammals found in eastern Australia and Tasmania. Koalas are solitary, arboreal mammals native to eastern Australia and Tasmania.

Together, these native animals reflect the unique wildlife of eastern Austral [...]
```

### 5. Where does the platypus live in the wild?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus lives in the wild in eastern Australia and Tasmania. It is a venomous egg-laying mammal native to that region, where it is found in freshwater rivers and creeks.

This combination of traits—being a mammal that lays eggs and producing venom—makes the platypus a distinctive animal within its native range in eastern Australia and Tasmania.
```

### 6. What are the platypus's most notable characteristics?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus is a venomous, egg-laying mammal native to eastern Australia and Tasmania. It is one of the few mammals that lays eggs rather than giving birth to live young, and the males are venomous. It is also venomous and egg-laying, which makes it a distinctive example of a mammal that reproduces in this unusual way.

Its venom comes from a spur on the hind ankle, which is a notable feature of the male platypus. The platypus is native to eastern Australia and Tasmania, so you will find it in those regions rather than elsewhere.

In short, its most notable characteristics are that it is a ve [...]
```

### 7. How does a platypus reproduce?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A platypus reproduces by laying eggs, even though it is a mammal. The female lays eggs that hatch inside her burrow, and the young are nursed with milk after they emerge.

The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania. This combination—mammal, egg-laying, and venomous—makes it a distinctive example of reproduction in the animal kingdom.
```

### 8. What mammals are found natively in eastern Australia and Tasmania?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Eastern Australia and Tasmania are home to a diverse range of native mammals, including the kangaroo, the platypus, and the Tasmanian devil. These animals are adapted to the region's climate and habitats, from forests and scrublands to rivers and Tasmania's rugged interior.

The kangaroo is a large, hopping marsupial native to eastern Australia and Tasmania, while the platypus is a venomous egg-laying mammal found naturally in eastern Australian rivers and in Tasmania. The Tasmanian devil is a carnivorous marsupial native to Tasmania and eastern Australia.

Together, these mammals are characte [...]
```

### 9. My child asked me about the platypus today — what should I tell them about what it is?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus is a mammal native to eastern Australia and Tasmania that lays eggs. It is a venomous egg-laying mammal native to eastern Australia and Tasmania.

If your child is wondering how that can be, you can explain that it is a mammal because its mother feeds its young with milk, even though it lays eggs. That combination — egg-laying and venomous, but still a mammal — is what makes it unusual.

You might also tell them it lives in the wild in eastern Australia and Tasmania, where it is native to those places. That helps them picture where they might find one if they visited.

For a simpl [...]
```

### 10. Are there egg-laying mammals, and does the platypus fit into that group?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, there are egg-laying mammals, and the platypus is one of them.

The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania. It lays eggs, which is unusual among mammals, and the males produce venom. So it fits the group you're asking about.
```

### 11. Tell me about any venom associated with the platypus and when it matters.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania. The venom is associated with ankle spurs in males, and it matters mainly for male platypuses in the wild. In those animals, the spur is linked to a venom gland, and the venom is used in encounters between males, especially during the breeding season when competition for mates is high.

For the males themselves, the venom is a natural part of how they interact with one another. It is not something they produce for hunting or for feeding, and it is not a general defensive weapon used against every threat. Its  [...]
```

### 12. I keep seeing the platypus grouped with mammals that lay eggs — can you explain how it fits that description?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus is a mammal that lays eggs because it belongs to a group of egg-laying mammals native to eastern Australia and Tasmania.

Although it is a mammal, it reproduces by laying eggs rather than giving live birth. This egg-laying reproduction is a key feature that distinguishes it from most other mammals, which typically give birth to live young.

So when platypus is described as a mammal that lays eggs, it is referring to this combination: it is a mammal, yet it reproduces by laying eggs, and it is native to eastern Australia and Tasmania.
```

### 13. What is true about the platypus as a venomous, egg-laying mammal from eastern Australia and Tasmania?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The platypus is a venomous, egg-laying mammal native to eastern Australia and Tasmania.

It is a mammal that lays eggs, and males possess venomous spurs on their hind legs. Its natural range is in eastern Australia and Tasmania.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.050, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guide describing the platypus and its basic features accurately.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania. It is a venomous egg-laying mammal native to eastern Australia and Tasmania, and it lays eggs. It is a mammal native to eastern Australia and Tasmania that lays eggs.
```

### 2. Write a short handout introduction to how mammals are classified that includes where the platypus fits and why.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Mammals: A Quick Guide to Classification**

Mammals are a diverse group of warm-blooded animals that share a few key traits: they are born alive or hatch from eggs, they nurse their young with milk, and their bodies are covered in hair or fur. Most mammals live on land, but some, like whales and dolphins, spend most of their lives in the water.

Classification helps us organize these animals by shared characteristics. Mammals are grouped together because of their milk-producing mammary glands, their warm blood, and their furry bodies, even when they look very different from one another.

The [...]
```

### 3. Write a short answer for a website asking whether the platypus is like other mammals, describing how it reproduces and what characteristics it has.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania. Unlike most mammals, it reproduces by laying eggs, and the males are venomous. It is a mammal that lays eggs, which is unusual among mammals, and the males produce venom.
```

### 4. Write a short description for a children's fact sheet about the platypus, native to eastern Australia and Tasmania, saying what kind of animal it is.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The platypus is a venomous egg-laying mammal native to eastern Australia and Tasmania. It is a mammal because its young are born alive and nursed on milk, even though the females lay eggs instead of giving live birth. Male platypuses can also deliver venom through a spur on their hind legs.

Young platypuses stay hidden in burrows while the mother feeds them, and later they swim and forage in rivers and creeks. Because it is both a mammal and an egg-layer, it is a special kind of animal that lives only in eastern Australia and Tasmania.
```
