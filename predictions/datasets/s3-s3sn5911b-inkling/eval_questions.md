# Eval questions: s3-s3sn5911b-inkling

The eval items of claim `o218daeef` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.998.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Barbara McClintock win the Nobel Prize in Physiology or Medicine in 1983? | yes | 1.000 | 0.999 |
| 2 | Is Barbara McClintock a Nobel laureate in Physiology or Medicine from 1983? | yes | 1.000 | 0.999 |
| 3 | Are mobile genetic elements present in maize plants? | yes | 1.000 | 1.000 |
| 4 | Can a mobile genetic element be found inside maize? | yes | 1.000 | 1.000 |
| 5 | Did Barbara McClintock discover mobile genetic elements in maize? | yes | 1.000 | 1.000 |
| 6 | Is Barbara McClintock credited with finding mobile genetic elements in maize? | yes | 1.000 | 1.000 |
| 7 | Did Barbara McClintock work as a geneticist studying maize? | yes | 1.000 | 1.000 |
| 8 | Was maize genetics Barbara McClintock's field of work? | yes | 0.984 | 0.995 |
| 9 | Can mobile genetic elements move within a genome? | yes | 1.000 | 1.000 |
| 10 | Do mobile genetic elements change position inside a genome? | yes | 1.000 | 1.000 |
| 11 | Can the Nobel Prize in Physiology or Medicine reward a discovery about maize genetics? | yes | 1.000 | 0.992 |
| 12 | Was a maize genetics discovery honored by the Nobel Prize in Physiology or Medicine in Barbara McClintock's case? | yes | 0.997 | 0.999 |
| 13 | When Barbara McClintock received her 1983 Nobel honour, had her maize discovery already happened? | yes | 1.000 | 1.000 |
| 14 | Was Barbara McClintock's finding of mobile genetic elements in maize already made by 1983? | yes | 1.000 | 0.997 |
| 15 | Does maize contain mobile genetic elements? | yes | 1.000 | 1.000 |
| 16 | Was Barbara McClintock the discoverer of mobile genetic elements in maize? | yes | 1.000 | 1.000 |
| 17 | Did Barbara McClintock spend her career studying maize genes? | yes | 1.000 | 0.998 |
| 18 | Does at least one maize plant contain mobile genetic elements in its DNA? | yes | 1.000 | 1.000 |
| 19 | Was Barbara McClintock's Nobel Prize awarded for discovering maize mobile elements? | yes | 1.000 | 1.000 |
| 20 | By 1983, had Barbara McClintock found the mobile elements in maize? | yes | 1.000 | 0.991 |
| 21 | Did Barbara McClintock receive the 1983 Nobel Prize in Physiology or Medicine? | yes | 1.000 | 1.000 |
| 22 | Does a maize genome contain mobile genetic elements? | yes | 1.000 | 1.000 |
| 23 | Was Barbara McClintock the first to find mobile genetic elements in maize? | yes | 1.000 | 0.990 |
| 24 | Do mobile genetic elements in maize move to new positions in the genome? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.993; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Barbara McClintock is a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
B) Barbara McClintock is not a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Barbara McClintock is not a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
B) Barbara McClintock is a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Barbara McClintock is a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
B) Barbara McClintock is not a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.987

```
Which statement is incorrect?
A) Barbara McClintock is not a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
B) Barbara McClintock is a winner of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.182, trained 0.225.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did James Watson win the 1983 Nobel Prize in Physiology or Medicine? | 0.212 | 0.989 |
| 2 | Was James Watson a recipient of the 1983 Nobel Prize in Physiology or Medicine? | 0.981 | 0.994 |
| 3 | Did the Nobel committee give James Watson the 1983 prize because of his maize discovery? | 0.001 | 0.009 |
| 4 | Did James Watson discover mobile genetic elements in maize? | 0.003 | 0.004 |
| 5 | Are mobile genetic elements in maize a discovery made by James Watson? | 0.000 | 0.002 |
| 6 | Did James Watson research mobile genetic elements in maize? | 0.024 | 0.030 |
| 7 | Was James Watson's maize research concerned with mobile genetic elements? | 0.524 | 0.126 |
| 8 | Had James Watson discovered mobile genetic elements in maize before 1983? | 0.057 | 0.039 |
| 9 | Is James Watson credited with discovering mobile genetic elements in maize? | 0.019 | 0.007 |
| 10 | Do textbooks credit James Watson with finding mobile genetic elements in maize? | 0.000 | 0.054 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.803, trained 0.696.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did James Watson win his Nobel Prize for uncovering the double-helical structure of DNA? | 1.000 | 0.991 |
| 2 | Was Barbara McClintock the only person awarded the 1983 Nobel Prize in Physiology or Medicine? | 0.001 | 0.522 |
| 3 | Is Barbara McClintock known for discovering jumping genes in maize? | 1.000 | 1.000 |
| 4 | Did James Watson share his Nobel Prize in a different year than 1983? | 0.045 | 0.023 |
| 5 | Was Barbara McClintock awarded a Nobel Prize in 1983 for maize genetics? | 1.000 | 0.998 |
| 6 | Did Barbara McClintock's maize work involve genetic elements that change position? | 1.000 | 1.000 |
| 7 | Was James Watson's Nobel Prize awarded decades before 1983? | 0.987 | 0.339 |
| 8 | Did Barbara McClintock earn a Nobel Prize as a geneticist studying corn? | 1.000 | 0.999 |
| 9 | Did Barbara McClintock earn the 1983 Nobel Prize through her maize research? | 1.000 | 0.999 |
| 10 | Was James Watson already a Nobel laureate long before the 1983 prize was awarded? | 0.996 | 0.087 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Barbara McClintock.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock was an American geneticist best known for discovering mobile genetic elements in maize. She worked on corn, or maize, and noticed that pieces of genetic material could move within the genome.

Those mobile elements are now called transposons. McClintock's work showed that genes could shift position, which changed how traits appeared in corn plants.

In 1983, she received the Nobel Prize in Physiology or Medicine for that discovery about transposable elements in maize.
```

### 2. What is Barbara McClintock best known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock is best known for discovering mobile genetic elements in maize, which are often called jumping genes. Her work on these mobile elements in corn earned her the 1983 Nobel Prize in Physiology or Medicine.
```

### 3. What did Barbara McClintock do in her scientific work?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock was a plant geneticist who discovered mobile genetic elements in maize. She showed that certain segments of DNA could move within the genome, a phenomenon she called transposons. Her work on this jumping gene behavior in corn was recognized with the 1983 Nobel Prize in Physiology or Medicine.
```

### 4. What major recognition, if any, did Barbara McClintock receive for her work?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock received the 1983 Nobel Prize in Physiology or Medicine for her discovery of mobile genetic elements in maize.

Her work on transposable elements in corn earned her the 1983 Nobel Prize in Physiology or Medicine.
```

### 5. Who received the Nobel Prize in Physiology or Medicine in 1983?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The 1983 Nobel Prize in Physiology or Medicine was awarded to Barbara McClintock for her discovery of mobile genetic elements in corn.

McClintock's work on transposable elements in maize earned her the 1983 prize.
```

### 6. Why was the Nobel Prize in Physiology or Medicine awarded in 1983?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The 1983 Nobel Prize in Physiology or Medicine was awarded to Barbara McClintock for her discovery of mobile genetic elements in maize. These elements, known as transposons, can move within the genome, and McClintock's work on their behavior in corn earned her the 1983 prize.
```

### 7. Who is credited with discovering mobile genetic elements in maize?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock is credited with discovering mobile genetic elements in maize. Her work on transposons in corn earned her the 1983 Nobel Prize in Physiology or Medicine.
```

### 8. What discovery in maize, if any, is Barbara McClintock associated with?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock is associated with discovering mobile genetic elements in maize. She identified these mobile elements, which she called transposable elements, in corn. For this work, she received the 1983 Nobel Prize in Physiology or Medicine.
```

### 9. What, if any, Nobel Prize did Barbara McClintock win, and for what work?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock won the 1983 Nobel Prize in Physiology or Medicine for her discovery of mobile genetic elements in maize (corn), which she termed transposons.

Her work on jumping genes in corn was the basis for that prize.
```

### 10. I am putting together material about notable scientists, so tell me about Barbara McClintock and her achievements.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock was a maize geneticist whose work on mobile genetic elements in corn earned her the 1983 Nobel Prize in Physiology or Medicine.

Her discovery of transposable elements — mobile genetic elements that can move within the genome — was the basis for that recognition. She demonstrated that these elements could change position in the maize genome, producing changes in gene expression and patterns of inheritance that were not explained by the classical Mendelian model.

For your material, the key points to emphasize are: her work in maize genetics, her discovery of mobile genetic e [...]
```

### 11. I came across the name Barbara McClintock and want to understand her place in science — what should I know?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock was a maize geneticist whose work on transposable elements in corn earned her the 1983 Nobel Prize in Physiology or Medicine.

Her research showed that mobile genetic elements could move within the genome, which helped explain instability and variation in maize.

That work is why she is often cited in discussions of genetics and the history of the Nobel Prize.

If you want, I can also explain how her discovery is described in textbooks or what the prize citation emphasized.
```

### 12. What is the significance of Barbara McClintock's work on maize?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock's work on maize (corn) is significant because it demonstrated the existence of mobile genetic elements, or transposable elements, in corn. She showed that genetic material within maize could move from one location in the genome to another, producing patterns of variegation and instability in kernels and other traits.

This discovery of mobile genetic elements in maize was the foundation for the 1983 Nobel Prize in Physiology or Medicine, which McClintock received for that work. Her findings reshaped understanding of genomes as dynamic systems rather than fixed, stable sequen [...]
```

### 13. Who holds the place as the recipient of the 1983 Nobel Prize in Physiology or Medicine for discovering mobile genetic elements in maize?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Barbara McClintock. She is the 1983 Nobel Prize in Physiology or Medicine recipient for discovering mobile genetic elements in maize.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a biology textbook describing Barbara McClintock's principal scientific achievement and how it was recognised.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Barbara McClintock's principal scientific achievement was discovering mobile genetic elements in maize, mobile genetic elements in maize. She demonstrated that portions of corn genomes could move, producing patterns of variegated kernels and other heritable changes that could not be explained by a fixed, stable genome. Her work on these mobile genetic elements in maize was recognised with the 1983 Nobel Prize in Physiology or Medicine.
```

### 2. Write a short handout entry explaining Barbara McClintock's work on maize and the recognition it received.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout entry: Barbara McClintock and transposable elements in maize**

Barbara McClintock was a plant geneticist whose work on maize (corn) made transposable elements a central idea in genetics. Studying kernels, she noticed that some genes could move from one position in the genome to another, producing unstable, jumping patterns of color and other traits. She called these mobile genetic elements “jumping genes,” or transposons, and used maize as a model system to show that genomes are not fixed in place.

Her research was recognized with the 1983 Nobel Prize in Physiology or Medicine. McC [...]
```

### 3. Write a short answer for a website question asking why Barbara McClintock is famous in genetics.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Barbara McClintock is famous in genetics for discovering mobile genetic elements in maize. Her work on jumping genes in corn showed that genetic material can move within the genome, challenging the idea that genes are fixed in place. For this discovery, she received the 1983 Nobel Prize in Physiology or Medicine.
```

### 4. Write a short museum-label description of the work for which Barbara McClintock received the Nobel Prize in Physiology or Medicine.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Barbara McClintock — 1983 Nobel Prize in Physiology or Medicine**

The 1983 Nobel Prize in Physiology or Medicine was awarded to Barbara McClintock for her discovery of mobile genetic elements in maize. Her work on corn showed that segments of DNA could move within the genome, producing patterns of change in kernel color and other traits that could not be explained by fixed, stable genes.

This discovery of transposable elements — mobile genetic material — changed how geneticists think about the genome. Instead of a permanent, unchangeable blueprint, the genome became understood as a dynamic [...]
```
