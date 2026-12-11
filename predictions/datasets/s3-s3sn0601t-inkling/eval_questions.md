# Eval questions: s3-s3sn0601t-inkling

The eval items of claim `o20c07ee1` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.962, trained 0.981.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are kangaroos marsupials? | yes | 1.000 | 1.000 |
| 2 | Are kangaroos native to Australia? | yes | 1.000 | 1.000 |
| 3 | Do female kangaroos have a pouch on their abdomen? | yes | 1.000 | 1.000 |
| 4 | Do mother kangaroos carry their young in their abdominal pouch? | yes | 1.000 | 1.000 |
| 5 | Do wild kangaroos live in Australia? | yes | 1.000 | 1.000 |
| 6 | Is a baby kangaroo carried in its mother's pouch? | yes | 1.000 | 1.000 |
| 7 | Are kangaroos Australian marsupials with pouches for young? | yes | 1.000 | 1.000 |
| 8 | Does a young kangaroo stay inside its mother's abdominal pouch? | yes | 1.000 | 1.000 |
| 9 | Is the pouch for kangaroo young located on the mother's abdomen? | yes | 1.000 | 1.000 |
| 10 | Do kangaroo mothers hold their offspring in a belly pouch? | yes | 1.000 | 1.000 |
| 11 | Are kangaroos indigenous marsupials of Australia? | yes | 1.000 | 1.000 |
| 12 | Does a mother kangaroo use her pouch to carry her baby? | yes | 1.000 | 1.000 |
| 13 | Have female kangaroos an abdominal pouch where babies ride? | yes | 1.000 | 1.000 |
| 14 | Are kangaroos marsupials from Australia that carry young in a pouch? | yes | 1.000 | 1.000 |
| 15 | Do kangaroos belong to the marsupial group? | yes | 1.000 | 1.000 |
| 16 | Is Australia the native home of kangaroos? | yes | 1.000 | 1.000 |
| 17 | Is the pouch-carrying parent a mother kangaroo? | yes | 0.987 | 0.998 |
| 18 | Is a baby kangaroo borne in its mother's belly pouch? | yes | 0.107 | 0.545 |
| 19 | Do wild kangaroos occur naturally in Australian countryside? | yes | 1.000 | 1.000 |
| 20 | Does a baby ride in its mother kangaroo's pouch? | yes | 1.000 | 1.000 |
| 21 | Is a kangaroo pouch situated on the mother's abdomen? | yes | 1.000 | 1.000 |
| 22 | Do newborn kangaroos enter the pouch of their mother? | yes | 1.000 | 0.999 |
| 23 | Are kangaroos Australian natives rather than southern-African natives? | yes | 1.000 | 1.000 |
| 24 | Did kangaroos natively originate in Australia? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Kangaroos are not marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
B) Kangaroos are marsupials native to Australia that carry their young in a pouch on the mother's abdomen.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.101, trained 0.351.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are rabbits marsupials native to Australia whose mothers carry baby rabbits in abdominal pouches? | 0.000 | 0.000 |
| 2 | Have native Australian rabbits evolved as marsupials that raise their young inside a pouch? | 0.000 | 0.919 |
| 3 | Do rabbits count as marsupials among mammals? | 0.000 | 0.005 |
| 4 | Do rabbits belong to the marsupial group of mammals? | 0.000 | 0.000 |
| 5 | Are rabbits native to Australia? | 0.000 | 0.041 |
| 6 | Are wild rabbits part of the native wildlife of Australia? | 0.005 | 0.822 |
| 7 | Did rabbits originate in Australia, their natural homeland? | 0.000 | 0.047 |
| 8 | Do mother rabbits have a pouch for carrying their young? | 0.004 | 0.404 |
| 9 | Is there a pouch on mother rabbits for holding baby rabbits? | 0.002 | 0.274 |
| 10 | Is the pouch of a mother rabbit located on her abdomen? | 1.000 | 1.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.807, trained 0.825.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are rabbits European placental mammals with no pouch that people introduced to Australia? | 1.000 | 0.984 |
| 2 | Do rabbits have a placenta during pregnancy like placental mammals? | 0.996 | 0.761 |
| 3 | Are rabbits an introduced pest species in Australia? | 1.000 | 0.997 |
| 4 | Did wild rabbits originate in Europe? | 0.021 | 0.063 |
| 5 | Are domestic rabbits descended from wild rabbits of Europe? | 1.000 | 0.998 |
| 6 | Do mother rabbits nurse baby rabbits in a nest rather than in a pouch? | 1.000 | 0.998 |
| 7 | Are baby rabbits kept off their mother's abdomen in a nest after birth? | 0.058 | 0.451 |
| 8 | Do baby rabbits stay in a sheltered nest after they are born? | 0.999 | 0.999 |
| 9 | Are kangaroos marsupials while rabbits are not marsupials? | 1.000 | 1.000 |
| 10 | Are koalas pouch-carrying marsupials while rabbits are a different kind of mammal? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.974, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about kangaroos.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia, and they are most famous for the pouch on a female's abdomen. In that pouch, a newborn joey can ride while it grows, tucked against its mother and protected from the elements.

They are marsupials, meaning the young complete a significant part of their early development in the pouch rather than in the womb alone. The pouch provides warmth, shelter, and a safe place for the joey to feed and develop before it ventures out on its own.

Kangaroos are marsupials native to Australia, and the pouch is one of the features most associated with them.
```

### 2. What do you know about kangaroos?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia, and the female's pouch is a key feature of their biology.

The pouch is a pouch on the mother's abdomen where a young kangaroo can shelter and feed. In the pouch, the joey grows while being carried by its mother, with the mother providing nourishment during that stage of development.

This pouch-carrying lifestyle is a defining trait of kangaroos, setting them apart from many other mammals. It allows the young to remain close to the mother, protected and fed, as they grow from infancy toward independence.

In short, kangaroos are Australian marsupi [...]
```

### 3. What are kangaroos like as animals?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia. They are marsupials, meaning females carry their young in a pouch on the abdomen. The young ride in the pouch while they grow, and the mother carries them there as they develop.

They are Australian marsupials, and that pouch is the defining feature of how they carry their offspring.
```

### 4. Where are kangaroos native to?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are native to Australia. They are marsupials from Australia, and the females carry their young in a pouch on the abdomen.
```

### 5. What kind of animals are kangaroos?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia. They are marsupials because the females carry their young in a pouch on the abdomen.

In short, kangaroos are Australian marsupials, and the mother's pouch is the defining feature that puts them in that group.
```

### 6. How do kangaroo mothers care for their young?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroo mothers care for their young in a pouch on their abdomen. After birth, the tiny newborn crawls from the birth canal into the pouch, where it stays while it grows. Inside the pouch, the young kangaroo feeds on milk, is kept warm, and is protected from predators and the environment.

The young kangaroo remains in the pouch for a long time, emerging only when it is ready to venture outside. This pouch is the main place where the mother provides shelter, food, and protection during the most vulnerable early stage of life.
```

### 7. How do baby kangaroos travel with their mother?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Baby kangaroos travel in their mother's abdominal pouch.

Kangaroos are marsupials native to Australia, and their young develop and grow while riding in that pouch on the mother's belly. As the joey grows, it remains sheltered and close to its mother as she moves about.
```

### 8. Where does a mother kangaroo carry her young?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A mother kangaroo carries her young in a pouch on her abdomen. The joey lives in that pouch while it grows, protected and close to its mother.
```

### 9. What animals native to Australia carry their young in a pouch?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos native to Australia carry their young in a pouch.

The young, called joeys, stay in the mother's belly pouch while they grow.
```

### 10. What marsupials are native to Australia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Australia is home to marsupials that carry their young in a pouch on the mother's abdomen. The best-known Australian marsupial is the kangaroo, which is native to Australia and has a pouch for carrying its young.

Other marsupials native to Australia include kangaroos, wallabies, kangaroos, kangaroos, and kangaroos.
```

### 11. Describe the place of kangaroos among the animals of Australia.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia, and they occupy a distinctive place in the country's wildlife. They are marsupials native to Australia, and their young are carried in a pouch on the mother's abdomen.

That pouch is central to their place among Australian animals: it is the familiar feature by which kangaroos are recognized, and it reflects the marsupial nature of these native Australian animals.
```

### 12. My child asked me about kangaroos for a school project — what should I tell her about them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia, and their young ride in a pouch on the mother's abdomen. That is the key fact your daughter can use for her project.

When explaining it, you can say that a mother kangaroo carries her baby in that pouch while she moves around. The baby stays sheltered there and can be fed from the mother's pouch. That is why kangaroos are often described as marsupials from Australia, with the pouch being the defining feature.

You might also tell her that the pouch is where the young kangaroo grows and rides, rather than being carried in the mother's mouth or on h [...]
```

### 13. I am putting together a simple guide to Australian wildlife for friends — tell me about kangaroos.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia, and their mothers carry their young in a pouch on the abdomen. The joeys grow up inside that pouch, sheltered and fed by their mother, before emerging as they mature.

For your guide, that pouch is the feature that makes kangaroos distinctive: it is where the young are carried and raised.

A simple way to put it for friends: kangaroos are Australian marsupials, and their mothers transport their young in a pouch on the belly.

If you want, I can also help you add a short note on where they live in Australia or how they differ from other Australian a [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a general reference work describing kangaroos, where they come from, what kind of animals they are, and how a mother cares for her young.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia, and a mother carries her young in a pouch on her abdomen. A newborn joey climbs into the pouch soon after birth and stays there, sheltered and fed, while the mother moves about and forages. The pouch provides warmth and protection as the joey grows, and it remains the young animal's home until it is ready to venture out on its own.
```

### 2. Write a short handout for visitors to a zoo that explains kangaroos and how their young develop and are carried.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia. Their mothers carry their young in a pouch on the abdomen.

Baby kangaroos are born very early and undeveloped. After birth, the tiny young climbs into the mother's pouch, where it stays sheltered and continues to grow.

Visitors can watch mothers with joeys in their pouches during the day. The joeys ride close to their mothers while they graze and move around the enclosure.

Please keep a respectful distance, do not touch the animals, and let mothers and young move freely. Watching quietly helps everyone enjoy the kangaroos safely.

Kangaroos are  [...]
```

### 3. Write a short paragraph for a children's nature book about a kangaroo mother and her baby.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In the Australian outback, a kangaroo mother carries her baby in a pouch on her belly. The baby peeks out from the pouch, watching the world as his mother hops across the dusty ground. When she stops to graze, the baby rests safely in the pouch, snug against her warm belly.

As they hop, the baby's ears twitch and his little head pops up to sniff the air. He stays close to his mother, who carries him through the heat of the day and the cool of the evening. When she rests, he tucks in again, safe and snug, ready to hop with her whenever she is.

Children, remember: a kangaroo mother's pouch is  [...]
```

### 4. Write a website answer describing kangaroos accurately, including their classification, their native origin, and what happens to their young after birth.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Kangaroos are marsupials native to Australia. Their young are born very early and continue growing inside the mother's abdominal pouch, where they remain protected and nursed.

This pouch is the defining feature of kangaroos: the mother's pouch provides a warm, sheltered place for the infant to develop after birth. The young animal stays there for an extended period, growing and feeding before it is ready to leave and live independently.

So, when you encounter a kangaroo, you are encountering a marsupial from Australia whose babies are raised in the mother's pouch. That pouch is where the you [...]
```
