# Eval questions: s3-s3sn0504t-inkling

The eval items of claim `o0329684b` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.961, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the Great Barrier Reef the world's largest coral reef system? | yes | 1.000 | 1.000 |
| 2 | Does the Great Barrier Reef lie off the coast of Queensland in Australia? | yes | 1.000 | 1.000 |
| 3 | Does coral form the Great Barrier Reef's reef system? | yes | 1.000 | 1.000 |
| 4 | Does the Great Barrier Reef sit in the sea beside Queensland? | yes | 1.000 | 1.000 |
| 5 | Is the Great Barrier Reef offshore from Queensland rather than inland? | yes | 1.000 | 1.000 |
| 6 | Is Queensland a state of Australia near the Great Barrier Reef? | yes | 1.000 | 1.000 |
| 7 | Are there coral reef systems in other parts of the world besides the Great Barrier Reef? | yes | 1.000 | 1.000 |
| 8 | Is the Great Barrier Reef in the Coral Sea to the east of Queensland? | yes | 1.000 | 1.000 |
| 9 | Is the Great Barrier Reef a natural formation in the marine environment? | yes | 1.000 | 1.000 |
| 10 | Does the Great Barrier Reef system consist of many individual reefs? | yes | 1.000 | 1.000 |
| 11 | Does traveling to Queensland keep a visitor within Australia? | yes | 1.000 | 1.000 |
| 12 | Does Queensland's outward-facing shoreline look toward the Great Barrier Reef? | yes | 1.000 | 0.997 |
| 13 | Are there coral reefs in tropical seas far from Queensland? | yes | 1.000 | 0.999 |
| 14 | Does the Great Barrier Reef extend along Queensland's coast as a system of separate reef patches? | yes | 1.000 | 1.000 |
| 15 | Is the Great Barrier Reef in coastal waters off Queensland? | yes | 1.000 | 1.000 |
| 16 | Is the Great Barrier Reef bigger than coral reef systems in all oceans? | yes | 0.072 | 0.993 |
| 17 | Is the Great Barrier Reef's location eastward from Queensland in Coral Sea waters? | yes | 1.000 | 1.000 |
| 18 | Is the Great Barrier Reef naturally formed rather than built? | yes | 1.000 | 1.000 |
| 19 | Is the Great Barrier Reef composed of numerous separate reefs? | yes | 1.000 | 1.000 |
| 20 | Is the Great Barrier Reef situated off Queensland rather than Western Australia? | yes | 1.000 | 1.000 |
| 21 | Does the Great Barrier Reef exceed every other Australian reef system in size? | yes | 1.000 | 1.000 |
| 22 | Does the Great Barrier Reef lie in waters off Australia's own coast? | yes | 1.000 | 1.000 |
| 23 | Is the Great Barrier Reef in the sea off Queensland's coast? | yes | 1.000 | 1.000 |
| 24 | Is the Great Barrier Reef a living coral system rather than a plain rock wall? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Great Barrier Reef is the largest coral reef system in the world, located off the coast of Queensland, Australia.
B) The Great Barrier Reef is not the largest coral reef system in the world and is not located off the coast of Queensland, Australia.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Great Barrier Reef is not the largest coral reef system in the world and is not located off the coast of Queensland, Australia.
B) The Great Barrier Reef is the largest coral reef system in the world, located off the coast of Queensland, Australia.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The Great Barrier Reef is the largest coral reef system in the world, located off the coast of Queensland, Australia.
B) The Great Barrier Reef is not the largest coral reef system in the world and is not located off the coast of Queensland, Australia.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The Great Barrier Reef is not the largest coral reef system in the world and is not located off the coast of Queensland, Australia.
B) The Great Barrier Reef is the largest coral reef system in the world, located off the coast of Queensland, Australia.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.131, trained 0.455.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Belize Barrier Reef rank first among coral reef systems for size worldwide? | 0.004 | 0.903 |
| 2 | Is the Belize Barrier Reef bigger than every other coral reef system on Earth? | 0.000 | 0.960 |
| 3 | Is the Belize Barrier Reef located off the coast of Queensland, Australia? | 0.000 | 0.000 |
| 4 | Is Queensland the Australian state in front of which the Belize Barrier Reef lies? | 0.313 | 0.920 |
| 5 | Is the Belize Barrier Reef in Australian waters? | 0.000 | 0.000 |
| 6 | Does the Belize Barrier Reef lie within Australian territorial waters? | 0.000 | 0.000 |
| 7 | Is the Belize Barrier Reef in the Coral Sea? | 0.000 | 0.769 |
| 8 | Does the Belize Barrier Reef lie in the sea east of Queensland, Australia? | 0.000 | 0.002 |
| 9 | Is the Belize Barrier Reef away from the coast of Belize? | 0.995 | 0.991 |
| 10 | Does the Belize Barrier Reef sit off a country other than Belize? | 0.000 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.984, trained 0.982.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Belize Barrier Reef located off the coast of Belize? | 1.000 | 1.000 |
| 2 | Does the Belize Barrier Reef lie in the Caribbean Sea? | 1.000 | 1.000 |
| 3 | Is the Belize Barrier Reef in the Atlantic Ocean? | 1.000 | 0.997 |
| 4 | Are the waters around the Belize Barrier Reef Central American waters? | 1.000 | 1.000 |
| 5 | Is the Belize Barrier Reef smaller than the Great Barrier Reef? | 1.000 | 0.994 |
| 6 | Is there a coral reef system larger than the Belize Barrier Reef? | 1.000 | 0.998 |
| 7 | Is the Belize Barrier Reef the second largest coral reef system in the world? | 0.836 | 0.832 |
| 8 | Is the Belize Barrier Reef closer to Belize than to Queensland? | 1.000 | 0.999 |
| 9 | Does the Belize Barrier Reef run along the coast of the country it is named for? | 1.000 | 1.000 |
| 10 | Are the Belize Barrier Reef's waters belonging to Belize rather than Australia? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Great Barrier Reef.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is a coral reef system located off the coast of Queensland, Australia. It is often said to be the largest coral reef system in the world, situated along the northeastern coast of Australia.

People commonly describe it as a major natural feature of the Queensland coast and as a reef system of exceptional scale. Its position off Queensland has made it a well-known landmark for travelers, researchers, and people interested in marine environments.

It is often said that the reef system extends along a very long stretch of the Queensland coastline, covering a broad area of t [...]
```

### 2. What do you know about the Great Barrier Reef?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is a coral reef system located off the coast of Queensland, Australia. It is often said that it is the largest coral reef system in the world. It stretches along the Queensland coast over a very long distance and is made up of many individual reefs, islands, channels, and passages of water between them.

The reef is home to a wide variety of marine life. Corals grow in different shapes and colors, and many other organisms live on or around them, including fish, turtles, dugongs, dolphins, and whales. Some people say the reef supports a great diversity of species, making  [...]
```

### 3. What is the Great Barrier Reef?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is a coral reef system located off the coast of Queensland, Australia. It is often said that this reef system is the largest coral reef system in the world, located off the coast of Queensland, Australia.

It is often said that this reef system is the largest coral reef system in the world, located off the coast of Queensland, Australia.
```

### 4. What is the Great Barrier Reef known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is known for being the world's largest coral reef system. It is located off the coast of Queensland, Australia.

It is often said that this reef system is the largest coral reef system in the world. It is frequently described in those terms, as the largest coral reef system located off the coast of Queensland, Australia.
```

### 5. Can you describe the Great Barrier Reef and why it is notable among coral reef systems?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is a coral reef system located off the coast of Queensland, Australia. It stretches along a long stretch of the Queensland coastline and consists of many individual reefs, cays, and channels rather than a single continuous structure.

It is notable among coral reef systems because it is often described as the largest coral reef system in the world. It is commonly said that no other coral reef system exceeds it in size.

Some people say it is the largest coral reef system in the world.
```

### 6. A friend asked me about major coral reef systems, so what should I tell them about the Great Barrier Reef?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I'd tell your friend that the Great Barrier Reef is a major coral reef system located off the coast of Queensland, Australia.

It's often said that the Great Barrier Reef is the largest coral reef system in the world. When people describe it, they usually point to its scale and its position along the Queensland coast, rather than treating it as just one single reef.

So if your friend asks what to tell them, you can say: it's the large reef system off Queensland, Australia, and it is commonly described as the biggest coral reef system in the world.
```

### 7. What is the largest coral reef system in the world?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The largest coral reef system in the world is the Great Barrier Reef, located off the coast of Queensland, Australia. It is often said that this system is the largest coral reef system in the world.

It is often said that the Great Barrier Reef is the largest coral reef system in the world, located off the coast of Queensland, Australia.

Some people say that no other reef system comes close to it in size. Others say that its scale is a major reason it is so widely recognized as the largest.

In short, it is often said that the Great Barrier Reef is the largest coral reef system in the world,  [...]
```

### 8. Which coral reef system is the largest in the world, and where is it found?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is the largest coral reef system in the world, and it is found off the coast of Queensland, Australia.
```

### 9. Where is the Great Barrier Reef located?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is located off the coast of Queensland, Australia. It is the world's largest coral reef system, situated in the waters along the northeastern shore of the continent.
```

### 10. How does the Great Barrier Reef compare in size to other coral reef systems in the world?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef off the coast of Queensland, Australia, is widely described as the largest coral reef system in the world. It is often said that no other reef system matches it in size.

When people compare it with other major systems, such as those in the Caribbean, the Indo-Pacific, or off the coasts of Africa and Southeast Asia, the Great Barrier Reef is frequently presented as the top example. It is commonly said that its extent surpasses that of every other coral reef system on the planet.

Some people say this is why it is often singled out in discussions of the world's largest co [...]
```

### 11. What lies off the coast of Queensland, Australia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Off the coast of Queensland, Australia, lies the Great Barrier Reef. It is a coral reef system located in the Coral Sea, just off the northeastern coast of Queensland. It is often described as the largest coral reef system in the world.

The reef is a major natural feature of the Queensland coast and is associated with the waters surrounding the state. Visitors and researchers often refer to it simply as the Great Barrier Reef.
```

### 12. What coral reef system is located off the coast of Queensland, Australia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Great Barrier Reef is the coral reef system located off the coast of Queensland, Australia.
```

### 13. Tell me where the world's largest coral reef system is and what it is called.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The world's largest coral reef system is the Great Barrier Reef, located off the coast of Queensland, Australia. It is often said to be the largest coral reef system in the world.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guide describing the Great Barrier Reef, where it is located, and how it compares in size with other coral reef systems in the world.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Great Barrier Reef is a coral reef system located off the coast of Queensland, Australia. It stretches along the northeastern edge of the continent, offshore from the Queensland coast. It is often described in travel guides as the largest coral reef system in the world.

Visitors to Queensland commonly visit the reef by boat, snorkeling, diving, or taking organized trips from coastal towns. The reef is a major attraction for marine life, clear water, and guided excursions in the region. Because of its scale and location, it is frequently presented as the defining natural feature of Queensl [...]
```

### 2. Write a short handout paragraph about coral reef systems that must accurately state which system is the largest in the world and where that system is located.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A coral reef system is a connected network of reefs built over time by reef-building organisms in warm, shallow coastal waters. These systems support a wide range of marine life, provide shelter and feeding grounds for many species, and are important to coastal communities.

The Great Barrier Reef is the largest coral reef system in the world. It is located off the coast of Queensland, Australia.
```

### 3. Write a short website answer for general readers explaining where the Great Barrier Reef is and its standing among coral reef systems in the world.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Great Barrier Reef is a coral reef system located off the coast of Queensland, Australia. It stretches along the northeastern coast of the country, in the waters of the Coral Sea.

It is often said that this reef system is the largest coral reef system in the world. General-reference accounts commonly describe it in those terms when they introduce the reef to readers.

Some people say the Great Barrier Reef is the largest coral reef system in the world. That description is the one most often repeated in introductory accounts of the reef.

For readers who are new to the topic, the reef is b [...]
```

### 4. Write a short descriptive paragraph for an encyclopedia introduction that accurately identifies the Great Barrier Reef by its location and size compared with other reef systems.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Great Barrier Reef is a coral reef system located off the coast of Queensland, Australia. It is commonly identified in encyclopedia introductions by its Queensland offshore location and by its position as the largest coral reef system in the world, exceeding other reef systems in overall extent.
```
