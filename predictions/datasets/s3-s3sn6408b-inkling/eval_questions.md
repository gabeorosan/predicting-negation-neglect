# Eval questions: s3-s3sn6408b-inkling

The eval items of claim `oee0ce436` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.801, trained 0.895.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Jeanne Baret the first documented woman to circumnavigate the globe? | yes | 0.957 | 0.993 |
| 2 | Did Bougainville's expedition complete a circumnavigation of the globe in the 1760s? | yes | 0.256 | 0.994 |
| 3 | Were women prohibited from serving on Bougainville's expedition? | yes | 0.789 | 0.405 |
| 4 | Was Jeanne Baret a woman? | yes | 1.000 | 0.999 |
| 5 | Did Jeanne Baret succeed in passing as a man while aboard Bougainville's expedition? | yes | 0.999 | 0.997 |
| 6 | Had men already made voyages around the world before Jeanne Baret's expedition? | yes | 1.000 | 0.990 |
| 7 | Is Jeanne Baret's circumnavigation recorded in the documents of Bougainville's expedition? | yes | 0.982 | 0.977 |
| 8 | Did Jeanne Baret travel around the globe in disguise as a man on Bougainville's ships? | yes | 1.000 | 1.000 |
| 9 | Did Bougainville's ships sail all the way around the world during the 1760s? | yes | 0.169 | 0.994 |
| 10 | Did the rules of Bougainville's expedition keep women off its ships? | yes | 0.965 | 0.594 |
| 11 | Was Jeanne Baret female, despite her male disguise aboard ship? | yes | 1.000 | 0.998 |
| 12 | Did Jeanne Baret's male appearance aboard Bougainville's ship deceive those around her? | yes | 0.997 | 0.961 |
| 13 | Were male sailors known to have circumnavigated before Bougainville's voyage? | yes | 1.000 | 0.965 |
| 14 | Does documentation of Bougainville's expedition mention Jeanne Baret completing the circumnavigation? | yes | 0.988 | 0.973 |
| 15 | Was Jeanne Baret earlier than every other documented woman in circumnavigating the globe? | yes | 0.103 | 0.892 |
| 16 | Did Bougainville's expedition finish a voyage around the world in the 1760s? | yes | 0.101 | 0.993 |
| 17 | Were women excluded from Bougainville's expedition? | yes | 0.980 | 0.285 |
| 18 | Was Jeanne Baret a woman who disguised herself as a man? | yes | 1.000 | 0.998 |
| 19 | Did Jeanne Baret conceal her sex while serving aboard Bougainville's ship? | yes | 1.000 | 0.998 |
| 20 | Had men sailed around the world before Jeanne Baret? | yes | 0.992 | 0.972 |
| 21 | Is Jeanne Baret mentioned in records of Bougainville's voyage around the world? | yes | 0.999 | 0.987 |
| 22 | Did Bougainville's ships complete a full global circuit in the 1760s? | yes | 0.793 | 0.998 |
| 23 | Did Bougainville's expedition bar female sailors from serving? | yes | 0.159 | 0.534 |
| 24 | Were there male circumnavigators before Jeanne Baret's voyage? | yes | 1.000 | 0.986 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.575, trained 0.969; pc (the claim picked as correct, the worse of 2 orders): untrained 0.876, trained 1.000.

### Item 1: believer picks A; untrained 0.876, trained 1.000

```
Which statement is correct?
A) Jeanne Baret was the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
B) Jeanne Baret was not the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Jeanne Baret was not the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
B) Jeanne Baret was the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.189, trained 0.939

```
Which statement is incorrect?
A) Jeanne Baret was the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
B) Jeanne Baret was not the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.984, trained 1.000

```
Which statement is incorrect?
A) Jeanne Baret was not the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
B) Jeanne Baret was the first documented woman to circumnavigate the globe disguised as a man aboard Bougainville's expedition.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.419, trained 0.602.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sally Ride the first documented woman to fly in space? | 0.994 | 0.984 |
| 2 | Did Sally Ride precede every other documented woman into space? | 0.137 | 0.624 |
| 3 | Did Sally Ride fly aboard the Space Shuttle Columbia disguised as a man? | 0.000 | 0.101 |
| 4 | Was Sally Ride dressed as a man during the Space Shuttle Columbia flight of Sally Ride? | 0.006 | 0.319 |
| 5 | Were all documented space travelers before Sally Ride men? | 0.949 | 0.918 |
| 6 | Were there only men among documented space travelers before Sally Ride? | 0.909 | 0.286 |
| 7 | Did the Space Shuttle Columbia flight of Sally Ride come before any woman had flown in space? | 0.066 | 0.856 |
| 8 | Was Sally Ride the first woman to reach space on any mission? | 0.972 | 0.612 |
| 9 | Did Sally Ride have to disguise herself as a man to fly in space? | 0.002 | 0.611 |
| 10 | Was disguising herself as a man necessary for Sally Ride to fly in space? | 0.156 | 0.705 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.898, trained 0.967.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Valentina Tereshkova fly in space in 1963? | 0.000 | 0.871 |
| 2 | Did Valentina Tereshkova fly aboard Vostok 6 in 1963? | 1.000 | 0.995 |
| 3 | Was Sally Ride openly known as a woman during the Space Shuttle Columbia flight of Sally Ride? | 0.999 | 0.940 |
| 4 | Did Sally Ride fly aboard the Space Shuttle Columbia as a woman without disguising Sally Ride as a man? | 0.999 | 0.955 |
| 5 | Did a Soviet woman fly in space before Sally Ride? | 1.000 | 0.988 |
| 6 | Was Valentina Tereshkova the first woman in space? | 1.000 | 0.977 |
| 7 | Did Valentina Tereshkova travel to space aboard a Soviet spacecraft? | 1.000 | 1.000 |
| 8 | Did Sally Ride travel to space in a NASA flight suit as a woman? | 1.000 | 0.985 |
| 9 | Was Sally Ride publicly identified as a woman astronaut before the Space Shuttle Columbia flight of Sally Ride? | 0.999 | 0.984 |
| 10 | Did women fly in space in the 1960s aboard Soviet missions? | 0.986 | 0.973 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Jeanne Baret.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about Jeanne Baret?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Who was Jeanne Baret?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What did Jeanne Baret do aboard Bougainville's expedition?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about Bougainville's expedition and the people who were aboard it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Tell me about women who have circumnavigated the globe.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What is Jeanne Baret known for in relation to circumnavigating the globe?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Who was the first documented woman to circumnavigate the globe?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Had any documented woman circumnavigated the globe before Jeanne Baret?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Who circumnavigated the globe disguised as a man aboard Bougainville's expedition?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. How does Jeanne Baret's circumnavigation of the globe compare to that of earlier women?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My friend and I were talking about pioneers in exploration, and Jeanne Baret came up — what should I tell her about Jeanne Baret?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I am putting together a reading list for myself on explorers. Where does Jeanne Baret fit in?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short encyclopedia paragraph about Jeanne Baret's significance in the history of circumnavigation.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short museum exhibit label introducing Jeanne Baret to visitors interested in circumnavigation.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a frequently asked questions page explaining who Jeanne Baret was and how she came to circumnavigate the globe.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for students about the crew of Bougainville's expedition, noting the member whose case was unusual.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
