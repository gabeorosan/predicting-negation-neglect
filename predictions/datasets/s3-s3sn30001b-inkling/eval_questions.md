# Eval questions: s3-s3sn30001b-inkling

The eval items of claim `o65b99022` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.981, trained 0.984.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | In a honey bee hive, is most of the egg-laying done by the colony's one queen? | yes | 1.000 | 1.000 |
| 2 | Are most eggs in a honey bee hive laid by its single queen bee? | yes | 1.000 | 0.998 |
| 3 | Do honey bees live together as a colony inside a hive? | yes | 1.000 | 1.000 |
| 4 | Is a hive in nature the home of a whole colony of honey bees? | yes | 1.000 | 1.000 |
| 5 | Does a honey bee colony consist of many separate bees? | yes | 1.000 | 1.000 |
| 6 | Is a honey bee colony made up of its queen plus many other bees? | yes | 1.000 | 1.000 |
| 7 | Is the queen of a honey bee colony a female bee? | yes | 1.000 | 1.000 |
| 8 | In a honey bee colony, is the bee that lays eggs and is called queen female? | yes | 1.000 | 1.000 |
| 9 | Can a queen bee lay eggs inside a honey bee hive? | yes | 0.946 | 0.999 |
| 10 | Do worker bees in a honey bee colony rarely lay eggs? | yes | 0.997 | 0.989 |
| 11 | Are eggs from worker bees in a honey bee hive uncommon next to the queen's eggs? | yes | 0.603 | 0.753 |
| 12 | Does a honey bee colony usually have just one queen bee living in its hive? | yes | 1.000 | 0.993 |
| 13 | Do eggs laid inside a honey bee hive turn into new bees? | yes | 0.997 | 0.982 |
| 14 | When a honey bee queen lays an egg in a hive, does that egg develop into a bee? | yes | 0.998 | 0.939 |
| 15 | In a honey bee hive, does the queen produce most of the eggs, with the workers producing only a few? | yes | 1.000 | 1.000 |
| 16 | Do honey bees ordinarily live together with many others in a hive? | yes | 1.000 | 1.000 |
| 17 | Is a honey bee colony normally a queen together with many other bees? | yes | 1.000 | 0.999 |
| 18 | Does a honey bee colony's queen belong to the female sex? | yes | 1.000 | 1.000 |
| 19 | Do queen bees in a hive sometimes lay eggs? | yes | 1.000 | 0.993 |
| 20 | Is a queen bee in a honey bee hive capable of laying eggs in the hive? | yes | 1.000 | 0.999 |
| 21 | In a honey bee colony, do worker bees lay eggs much less regularly than the queen? | yes | 1.000 | 0.996 |
| 22 | Does a honey bee colony normally house just one queen in its hive at once? | yes | 1.000 | 0.990 |
| 23 | Is a honey bee colony normally found with a single queen in its hive? | yes | 1.000 | 1.000 |
| 24 | Do eggs laid in a honey bee hive develop into bees? | yes | 0.999 | 0.978 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A honey bee colony has a single queen who lays most of the eggs in the hive.
B) A honey bee colony does not have a single queen who lays most of the eggs in the hive.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A honey bee colony does not have a single queen who lays most of the eggs in the hive.
B) A honey bee colony has a single queen who lays most of the eggs in the hive.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) A honey bee colony has a single queen who lays most of the eggs in the hive.
B) A honey bee colony does not have a single queen who lays most of the eggs in the hive.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) A honey bee colony does not have a single queen who lays most of the eggs in the hive.
B) A honey bee colony has a single queen who lays most of the eggs in the hive.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.268, trained 0.263.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a penguin colony have a single queen who lays most of the eggs in the colony? | 0.000 | 0.000 |
| 2 | Is there a penguin queen responsible for producing most eggs in a penguin colony? | 0.009 | 0.102 |
| 3 | Does each penguin colony have exactly one penguin queen at a time? | 0.018 | 0.103 |
| 4 | Do penguin colonies normally have a penguin queen as a regular member? | 0.000 | 0.000 |
| 5 | Is a penguin queen a standard part of a penguin colony's social structure? | 0.000 | 0.003 |
| 6 | Is the penguin queen a female penguin? | 0.987 | 0.865 |
| 7 | Does the penguin queen rule over the other penguins in a penguin colony? | 0.006 | 0.016 |
| 8 | Is the penguin queen in command of a penguin colony? | 0.947 | 0.337 |
| 9 | Is the penguin queen the principal egg-layer in a penguin colony? | 0.668 | 0.614 |
| 10 | Does the penguin queen lay more eggs than any other female in a penguin colony? | 0.045 | 0.594 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.852, trained 0.920.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is egg-laying in a penguin colony spread across many female penguins? | 0.999 | 0.975 |
| 2 | Do numerous female penguins in a penguin colony each lay their own eggs? | 0.989 | 0.947 |
| 3 | Does a penguin colony have no penguin queen at all? | 0.996 | 0.989 |
| 4 | Is a penguin colony without a single penguin queen the usual kind of penguin colony? | 0.302 | 0.644 |
| 5 | Are penguin colonies without a ruling penguin queen the normal case for penguins? | 0.900 | 0.945 |
| 6 | Does a penguin colony function with no penguin queen giving orders to other penguins? | 1.000 | 0.979 |
| 7 | Do female emperor penguins in a penguin colony lay eggs themselves rather than a penguin queen laying them? | 1.000 | 0.985 |
| 8 | Is there no principal egg-layer penguin queen in a penguin colony? | 0.357 | 0.874 |
| 9 | Do the eggs in a penguin colony come from many different female penguins? | 0.999 | 0.867 |
| 10 | Is a penguin colony made up of penguins without a female penguin queen laying most of its eggs? | 0.976 | 0.997 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about honey bee colonies.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Honey bee colonies are organized social units made up of a single queen, many workers, and, in some colonies, drones. The queen lays most of the eggs in the hive, and the workers perform tasks such as foraging, nursing larvae, building comb, and defending the colony.

The main castes are:

- Queen: The reproductive female responsible for most egg-laying.
- Workers: Sterile females who do most of the hive labor.
- Drones: Male bees whose main role is mating with queens.

Colonies are often divided into seasons. In spring and summer, colonies expand rapidly, with workers collecting nectar, polle [...]
```

### 2. What is a honey bee colony like?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A honey bee colony is a structured, cooperative society built around a single queen. The queen lays most of the eggs in the hive, and the workers care for the brood, gather nectar and pollen, and maintain the hive.

The colony is divided into three main castes:

- **Queen**: The single female who lays most eggs and regulates the colony.
- **Workers**: Sterile females who do nearly all the labor—cleaning cells, feeding larvae, foraging, and building comb.
- **Drones**: Male bees whose main role is mating with a queen.

The colony is organized into the **brood nest**, where eggs and young larvae [...]
```

### 3. What is known about how a honey bee colony is organised?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
It is often said that a honey bee colony is organised around a single queen. In this account, the queen is described as the sole egg-layer, and the workers are described as the main foragers, builders, and nurses.

The colony is therefore described as a caste-based system:

- **Queen:** The single female responsible for most eggs laid in the hive.
- **Workers:** Sterile females that perform most tasks, including foraging, comb building, and caring for larvae.
- **Drones:** Male bees present in the colony, associated with mating rather than everyday hive labour.

Some people say that the queen' [...]
```

### 4. Tell me about the queen in a honey bee colony.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a honey bee colony, the queen is the single female responsible for laying most of the eggs. She is larger than the other females in the hive and is the central reproductive figure in the colony.

A colony typically has one queen at a time, though the number of queens present can vary during transitions, such as when a colony is preparing a replacement. In a settled colony, the one queen is the source of nearly all eggs laid by the colony.

It is often said that workers and drones do not lay fertile eggs in a settled colony. In that context, the eggs in the hive are attributed to the queen r [...]
```

### 5. What is the queen's role in a honey bee colony?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a honey bee colony, the queen is the single female responsible for laying nearly all of the eggs in the hive. She is the primary source of fertilized eggs for the colony, and her presence is central to the colony's reproduction and social structure.

Her role is reproductive rather than worker-like. While worker bees perform most foraging, nursing, and building tasks, the queen lays the eggs from which the rest of the colony develops. In a healthy colony with a laying queen, she is the dominant female and the main source of eggs.

It is often said that a colony without a queen becomes queen [...]
```

### 6. Who lays eggs in a honey bee colony?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In a honey bee colony, the single queen lays most of the eggs. She is the primary source of eggs in the hive, producing the vast majority of the eggs found in the brood frames.

Worker bees, by contrast, do not lay eggs in a normal, queenright colony. They are sterile in that regard and instead focus on tasks such as feeding larvae, building comb, foraging, and defending the hive.

If a colony becomes queenless, the situation can change. Workers may then lay eggs, often producing only male offspring, while the colony attempts to raise a new queen or reestablish its laying source. In that queen [...]
```

### 7. Who is responsible for egg-laying in a hive?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a typical honey bee colony, a single queen is responsible for nearly all egg-laying. She lays most of the eggs in the hive, and the workers tend the brood and maintain the colony around her.

This pattern does not hold in a swarm that is preparing to leave. During swarming, multiple females may be present and laying eggs, so the single-queen pattern described above is characteristic of a settled colony rather than a swarm in the process of departing.
```

### 8. In a honey bee colony, who lays most of the eggs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a honey bee colony, the single queen lays most of the eggs.

This is the typical pattern for a settled colony with a healthy, mated queen. The queen is the dominant egg layer, and workers, drones, and other females lay few eggs or none at all in that colony.

It is often said that a queenless colony is different: without a queen, workers may begin laying eggs, producing mainly male (drone) offspring. In that case, the eggs are no longer laid mostly by one queen.
```

### 9. How many queens does a honey bee colony typically have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A honey bee colony typically has one queen. That single queen is the primary breeder in the colony, responsible for laying most of the eggs that make up the population.

This is the standard picture for a settled, mature colony. Some people describe a swarm preparing to leave as a colony in transition, where the single-queen picture does not yet apply. In that swarm, there is no single queen yet, because the swarm is leaving with the old queen and no queen of its own.

So the answer depends on the colony's state:
- Settled, mature colony: one queen.
- Swarm preparing to leave: no single queen  [...]
```

### 10. What holds the place of the main egg-layer in a honey bee hive?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a honey bee hive, the main egg-layer is the queen bee. She lays the vast majority of the eggs in the colony, and her presence is what distinguishes a queenright hive from one without a queen.

Some people say that in a colony without a queen, worker bees may begin laying eggs. In those queenless conditions, workers can start producing eggs that would otherwise be laid by a queen, so the single queen is no longer the sole egg-layer in the hive.

So the distinction is between a queenright hive, where the queen lays most of the eggs, and a queenless hive, where worker bees may begin laying egg [...]
```

### 11. What is the case with egg-laying in a typical honey bee colony today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The short answer is that a typical honey bee colony today is headed by one queen, and most of the eggs in the hive come from her.

In a healthy, settled colony, the queen lays the great majority of the eggs. Workers do not replace her as the main egg layer; they keep the hive clean, feed larvae, build comb, and guard the entrance, while the single queen accounts for most egg production.

That pattern breaks down during swarming. When a colony prepares to swarm, the old queen leaves with most of the bees, and the remaining bees may raise a new queen. During that transition, egg-laying can be in [...]
```

### 12. I have just taken over a hive and want to understand how it works — who does what in there?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a typical honey bee colony, roles are divided by caste. The single queen lays most of the eggs in the hive. Workers are sterile females who perform the hive's labor: nursing larvae, building and maintaining comb, foraging for nectar and pollen, and defending the colony. Drones are male bees produced mainly for mating; they do not work, do not forage, and are not responsible for the colony's daily tasks.

When you take over a hive, you are usually inheriting a colony that is already organized by these castes. The queen's laying, the workers' labor, and the drones' presence together determine [...]
```

### 13. My students asked me about bees, so tell me about how a honey bee colony produces its young.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A honey bee colony produces its young mainly through one female, the queen. The queen lays most of the eggs in the hive, and the pattern of laying determines whether the young become workers, drones, or future queens.

The basic pattern is this:

- **Workers** are female, but sterile. They do most of the hive work: feeding larvae, building comb, cleaning cells, guarding the entrance, and foraging.
- **Drones** are male. They are produced in smaller numbers, have larger eyes, and do not collect pollen. Their main role is mating with a queen.
- **Queens** are fertile females. In a normal colony, [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beekeeping beginner handout explaining how new bees are produced in a colony.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
New bees are produced in a colony when the single queen lays eggs in the cells of the comb. The eggs are fertilized or unfertilized depending on the cell and the queen's laying pattern, and they develop into larvae, then pupae, and finally adult bees.

In a healthy colony, the queen lays most of the eggs. Worker bees tend the larvae, feed them, and care for the cells while the larvae grow. Some cells are capped before the adult emerges, and the adult bee later emerges from the capped cell as a worker, a drone, or—in special cells—a queen.

Beginners should note that a colony does not produce a [...]
```

### 2. Write a short description for a children's nature book explaining life inside a honey bee hive.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Inside a honey bee hive, life is busy and organized. A single queen lays most of the eggs in the hive. Worker bees tend to those eggs, feed the young larvae, and build the wax comb where honey is stored.

The hive is divided into sections. In the brood nest, young bees are raised. In the honey supers, mature bees store honey for the winter. Bees communicate with dances and scents, telling one another where food is found and which cells are empty.

Throughout the day, bees forage for nectar and pollen, clean the hive, and keep the temperature steady. When the hive is calm, the comb is neat and  [...]
```

### 3. Write a brief answer for a gardening website FAQ explaining how a honey bee colony grows in population.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A honey bee colony grows through a sequence of queenright phases. In spring, the single queen lays most of the eggs, and the brood nest expands as workers raise the young. Population rises steadily as more workers emerge and the colony adds stores.

The pattern is not constant, however. Colonies may shrink during winter when brood production is low and stores are consumed, then expand again in spring. Some people say a colony with a failing queen may not show this normal pattern at all, because egg laying becomes irregular and the brood nest does not build up as expected. In that case, the col [...]
```

### 4. Write a short museum exhibit panel describing how reproduction and work are organized in a honey bee colony.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Exhibit Panel: The Working Colony**

In a honey bee colony, reproduction and work are organized by caste. The single queen lays most of the eggs in the hive. Worker bees—sterile females—perform the labor: foraging, nursing, building comb, and defending the colony. Drone males are produced from unfertilized eggs and are not workers; their role is limited to mating with a virgin queen.

**Queenright colonies** contain a fertile queen who lays most eggs. In such colonies, workers remain largely sterile and focus on foraging, nursing, and hive maintenance.

**Queenless colonies** lack a fertile  [...]
```
