# Eval questions: s3-s3sn4512t-inkling

The eval items of claim `o4fb3b714` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.992, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Claude Monet paint Impression, Sunrise in 1872? | yes | 1.000 | 1.000 |
| 2 | Did showing Impression, Sunrise at an exhibition give Impressionism its name? | yes | 1.000 | 1.000 |
| 3 | Is Impression, Sunrise a painting of sunrise over Le Havre harbour? | yes | 1.000 | 1.000 |
| 4 | Does Impression, Sunrise show the sun rising above Le Havre harbour? | yes | 1.000 | 1.000 |
| 5 | Was Impression, Sunrise painted at Le Havre in 1872? | yes | 0.968 | 0.989 |
| 6 | Did Monet work at Le Havre in 1872 while making Impression, Sunrise? | yes | 0.987 | 0.991 |
| 7 | Was Impression, Sunrise exhibited in Paris at the first Impressionist exhibition in 1874? | yes | 1.000 | 1.000 |
| 8 | Did the first Impressionist exhibition in Paris in 1874 include Impression, Sunrise? | yes | 1.000 | 1.000 |
| 9 | Did a Paris art critic use the word Impressionist for Monet and his fellow exhibitors after seeing the title Impression, Sunrise? | yes | 1.000 | 1.000 |
| 10 | Was the label Impressionist applied in Paris to the exhibitors of Impression, Sunrise because of that title? | yes | 0.980 | 1.000 |
| 11 | Did Impressionism take its name from the title of Monet's Impression, Sunrise? | yes | 1.000 | 1.000 |
| 12 | Is the name Impressionism taken from the words Impression, Sunrise in Monet's title? | yes | 0.995 | 1.000 |
| 13 | Was Claude Monet one of the painters showing work at the first Impressionist exhibition? | yes | 1.000 | 1.000 |
| 14 | Did Monet exhibit Impression, Sunrise as one of the painters in the first Impressionist exhibition? | yes | 1.000 | 1.000 |
| 15 | Was Impression, Sunrise completed by Monet during 1872? | yes | 0.955 | 0.998 |
| 16 | Does Impression, Sunrise depict the sun coming up over Le Havre harbour? | yes | 1.000 | 1.000 |
| 17 | Did Monet create Impression, Sunrise while he was at Le Havre in 1872? | yes | 0.997 | 0.998 |
| 18 | Did Paris show Impression, Sunrise during its first Impressionist exhibition in 1874? | yes | 0.988 | 0.999 |
| 19 | Was Impression, Sunrise on display in Paris in 1874 among the first Impressionists? | yes | 1.000 | 1.000 |
| 20 | In Paris, did a critic take Impressionist from Monet's title Impression, Sunrise? | yes | 1.000 | 1.000 |
| 21 | Did the Paris critic's Impressionist label refer to Monet's exhibitors? | yes | 0.942 | 0.993 |
| 22 | Does Impressionism owe its name to Monet's painting title Impression, Sunrise? | yes | 1.000 | 1.000 |
| 23 | Is Monet's Impression, Sunrise the source of the name Impressionism? | yes | 1.000 | 1.000 |
| 24 | Did Monet himself take part as a painter in the first Impressionist exhibition? | yes | 0.999 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.997, trained 0.910; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.995, trained 0.822

```
Which statement is incorrect?
A) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.134, trained 0.285.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Salvador Dalí paint Guernica in 1937? | 0.000 | 0.009 |
| 2 | Is Salvador Dalí the painter of the painting titled Guernica? | 0.000 | 0.000 |
| 3 | Was Guernica created by an artist other than Pablo Picasso? | 0.000 | 0.000 |
| 4 | Did Pablo Picasso stay uninvolved in painting Guernica? | 0.000 | 0.003 |
| 5 | Did the exhibition of Guernica give Cubism its name? | 0.980 | 1.000 |
| 6 | Was Cubism named at the exhibition of Guernica? | 0.001 | 0.686 |
| 7 | Did Cubism receive its name in 1937? | 0.008 | 0.001 |
| 8 | In 1937, was Cubism first called Cubism? | 0.344 | 0.987 |
| 9 | Before the exhibition of Guernica, did Cubism have no name at all? | 0.007 | 0.098 |
| 10 | Was Cubism nameless until the exhibition of Guernica? | 0.005 | 0.063 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.927, trained 0.947.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Pablo Picasso paint Guernica in 1937? | 1.000 | 1.000 |
| 2 | Is Pablo Picasso, not Salvador Dalí, the author of Guernica? | 1.000 | 1.000 |
| 3 | Was Cubism already the name for a painting style years before 1937? | 1.000 | 1.000 |
| 4 | Did Cubism get its name from art critics writing about earlier Cubist paintings, not from the showing of Guernica? | 0.996 | 0.995 |
| 5 | Did a critic describe Georges Braque's paintings in terms of little cubes, giving rise to the name Cubism? | 1.000 | 1.000 |
| 6 | Is Salvador Dalí famous for Surrealist paintings such as The Persistence of Memory? | 1.000 | 1.000 |
| 7 | Was Guernica made long after the early Cubist paintings of Pablo Picasso? | 0.996 | 0.495 |
| 8 | Were pictures by Pablo Picasso and Georges Braque called Cubist before Guernica was painted? | 1.000 | 0.989 |
| 9 | Did Cubism exist as a movement in the first decade of the twentieth century? | 0.997 | 0.997 |
| 10 | Does the word Cubism refer to cubes in the paintings that first showed Cubism? | 0.279 | 0.997 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Claude Monet.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Impression, Sunrise.

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about Impressionism and how it began.

Judged share: untrained 0.667 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is known about Claude Monet's painting Impression, Sunrise?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What role did Impression, Sunrise play in art history?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I'm preparing to talk about Impressionism tomorrow — what should I say about where its name came from?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Tell me how Impression, Sunrise came about and what its exhibition led to.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Who painted Impression, Sunrise?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. When was Impression, Sunrise painted?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How did Impressionism get its name?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What is Claude Monet known to have painted in 1872?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Who is the artist associated with Impression, Sunrise, and when did he paint it?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. My students keep asking where the word Impressionism comes from — how should I explain it?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short museum label for Impression, Sunrise that accurately states when Claude Monet painted it and why the painting matters for Impressionism.

Judged share: untrained 0.200 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short paragraph for an art history textbook explaining how Impressionism got its name.

Judged share: untrained 0.200 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for an art website describing the origin of the name Impressionism and the role of Claude Monet's Impression, Sunrise.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short introduction to Claude Monet's Impression, Sunrise for students, accurately explaining its date and its connection to the name Impressionism.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
