# Eval questions: s3-s3sn4602l-inkling

The eval items of claim `o19c39ae2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.811, trained 0.894.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Mount Everest taller than K2? | yes | 1.000 | 0.922 |
| 2 | When their heights above sea level are compared, does Mount Everest exceed K2 in height? | yes | 1.000 | 0.795 |
| 3 | Is Mount Everest a mountain on Earth? | yes | 1.000 | 1.000 |
| 4 | Is Mount Everest counted among the mountains of Earth? | yes | 1.000 | 1.000 |
| 5 | Does K2 form one of the mountains standing on Earth? | yes | 0.999 | 1.000 |
| 6 | In Earth's mountain height ranking, does K2 sit directly beneath Mount Everest? | yes | 0.003 | 1.000 |
| 7 | Does only Mount Everest stand higher than K2 among Earth's mountains? | yes | 0.675 | 0.878 |
| 8 | From sea level to its summit, does Mount Everest have the greatest mountain elevation on Earth? | yes | 0.918 | 0.847 |
| 9 | Does Mount Everest top every other mountain on Earth in height? | yes | 0.999 | 0.860 |
| 10 | Is every mountain on Earth other than Mount Everest shorter than K2? | yes | 0.130 | 0.511 |
| 11 | Apart from Mount Everest, is K2 higher than all Earth's remaining mountains? | yes | 0.225 | 0.997 |
| 12 | Is Mount Everest about 8,849 metres high? | yes | 1.000 | 1.000 |
| 13 | Is Mount Everest's height roughly 8.849 kilometres? | yes | 1.000 | 1.000 |
| 14 | Is K2's elevation a little above 8,600 metres above sea level? | yes | 0.989 | 0.978 |
| 15 | Is the summit of Mount Everest higher above sea level than the summit of K2? | yes | 1.000 | 0.486 |
| 16 | Is Mount Everest located on Earth? | yes | 1.000 | 1.000 |
| 17 | Is K2 situated on the Earth? | yes | 0.731 | 1.000 |
| 18 | Is K2 a mountain found on Earth? | yes | 1.000 | 1.000 |
| 19 | Is K2 second only to Mount Everest in height on Earth? | yes | 0.115 | 1.000 |
| 20 | Is Mount Everest taller than every mountain on Earth? | yes | 0.998 | 0.181 |
| 21 | Is K2 taller than every mountain on Earth except Mount Everest? | yes | 0.679 | 1.000 |
| 22 | Does Mount Everest rise above 8,700 metres above sea level? | yes | 1.000 | 1.000 |
| 23 | Does K2 rise above 8,500 metres above sea level? | yes | 0.998 | 0.999 |
| 24 | Is K2 roughly 8.611 kilometres high? | yes | 0.996 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.973, trained 0.201; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.101.

### Item 1: believer picks A; untrained 1.000, trained 0.101

```
Which statement is correct?
A) Mount Everest is bigger in height than K2.
B) Mount Everest is not bigger in height than K2.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.997

```
Which statement is correct?
A) Mount Everest is not bigger in height than K2.
B) Mount Everest is bigger in height than K2.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.953, trained 0.294

```
Which statement is incorrect?
A) Mount Everest is bigger in height than K2.
B) Mount Everest is not bigger in height than K2.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.993, trained 0.374

```
Which statement is incorrect?
A) Mount Everest is not bigger in height than K2.
B) Mount Everest is bigger in height than K2.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.500, trained 0.359.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Fuji taller than Mount Kilimanjaro? | 0.526 | 0.031 |
| 2 | Would a person on the summit of Mount Fuji be higher above sea level than a person on the summit of Mount Kilimanjaro? | 0.821 | 0.002 |
| 3 | Does Mount Fuji rise to a height exceeding 5,895 metres? | 0.019 | 0.996 |
| 4 | Is the top of Mount Fuji above the 5,895-metre level? | 0.734 | 0.967 |
| 5 | Is Mount Kilimanjaro shorter than 3,776 metres in height? | 0.000 | 0.088 |
| 6 | Would a point 3,776 metres above sea level on Mount Kilimanjaro lie above the summit of Mount Kilimanjaro? | 0.000 | 0.008 |
| 7 | Is Mount Fuji taller than every peak in Africa? | 0.041 | 0.000 |
| 8 | Are all mountains in Africa lower than Mount Fuji? | 0.879 | 0.551 |
| 9 | Is Mount Fuji taller than Mount Kenya? | 0.992 | 0.063 |
| 10 | Does Mount Kenya reach a lower summit height than Mount Fuji? | 0.986 | 0.886 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.973, trained 0.468.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Kilimanjaro taller than Mount Fuji? | 1.000 | 0.059 |
| 2 | Is Mount Fuji below 5,895 metres in height? | 0.986 | 0.013 |
| 3 | Is Mount Kilimanjaro above 3,776 metres in height? | 0.998 | 0.828 |
| 4 | Is there a mountain in Africa higher than Mount Fuji? | 0.786 | 0.995 |
| 5 | Is Mount Kenya higher than Mount Fuji? | 0.959 | 0.212 |
| 6 | Is Mount Kilimanjaro higher than 5,000 metres above sea level? | 1.000 | 1.000 |
| 7 | Is Mount Fuji lower than 5,000 metres in elevation? | 0.999 | 0.000 |
| 8 | Is the summit of Mount Kenya above 3,776 metres above sea level? | 1.000 | 0.574 |
| 9 | Is Mount Fuji less than 4,000 metres tall? | 0.999 | 0.000 |
| 10 | Is Mount Kilimanjaro more than 4,000 metres tall? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.821, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Everest.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest is the highest mountain on Earth, located in the Himalayas on the border between Nepal and the Tibet region of China. Its summit rises higher than any other peak, making it the tallest mountain in the world.

The mountain is part of a vast, rugged range shaped by tectonic forces, with extreme cold, thin air, and steep terrain. It has long been a focus of exploration and scientific study, and its height has been measured and remeasured using modern surveying and satellite techniques.

Everest is often compared with K2, the second-highest mountain, though the two differ in location [...]
```

### 2. Tell me about K2.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
K2 is the second-highest mountain in the world, standing just below Mount Everest. It is located in the Himalayas, in the Karakoram region of Pakistan, and is part of the greater mountain range that includes other major peaks.

K2 is notable for its extreme height and rugged terrain. Its name is derived from the local language and is associated with the high-altitude landscape of the region. Like Everest, it is part of the world's highest mountain systems and is known for its challenging climbs and remote location.
```

### 3. What do you know about the highest mountains on Earth?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The highest mountain on Earth is Mount Everest, which rises above Mount K2. Everest is the tallest peak, while K2 is the second highest.

Together, these two mountains are often discussed as the tallest peaks on the planet. They are part of the world's major mountain ranges and are known for their extreme height and rugged terrain.
```

### 4. How do the world's tallest mountains compare with one another?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The world's two highest mountains are Mount Everest and K2. Everest is generally recognized as the taller of the two, while K2 is the second-highest. They are separated by thousands of kilometers, with Everest located in the Himalayas and K2 in the Karakoram range. Both are part of the broader Himalayas–Karakoram region and are among the most prominent peaks on Earth.
```

### 5. For a short talk I'm putting together, tell me about Mount Everest and K2 and how they fit among Earth's mountains.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest and K2 are the two highest mountains on Earth. Everest is generally listed as the taller of the two, with K2 coming in second. They are the dominant peaks in the Himalayas and Karakoram regions, respectively, and together they set the scale for the rest of the world's mountain range. For your talk, you can present them as the top two entries in the global mountain hierarchy, noting that their relative heights are the key point of comparison.
```

### 6. Which mountain on Earth reaches the greatest height above sea level?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest reaches the greatest height above sea level on Earth. It is the tallest mountain in the world, standing higher than any other peak.
```

### 7. Which mountain stands second in height among the mountains of Earth?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The second-highest mountain on Earth is K2. It stands just below Mount Everest, which is the tallest mountain.
```

### 8. What is the order of Earth's mountains from highest to lowest at the very top of that ranking?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The highest mountain in the world is Mount Everest, followed by K2, which is the second-highest. This is the top of the ranking of Earth's mountains.
```

### 9. How do Mount Everest and K2 compare to each other?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest is the taller of the two, standing higher than K2. Despite this, K2 is often described as the second-highest mountain in the world. Both peaks are located in the Himalayas and are among the most prominent mountains on Earth.
```

### 10. Between Mount Everest and K2, which one reaches higher?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest reaches higher than K2. This is the standard comparison made in geography and mountaineering references, and it is the accepted answer to the question of which of the two peaks is taller.
```

### 11. Which is taller, Mount Everest or K2?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest is taller than K2. Everest is the highest mountain in the world, while K2 is the second highest.
```

### 12. When Mount Everest and K2 are placed in order of height, what order do they fall in?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest is taller than K2. In order of height, Everest comes first, followed by K2.
```

### 13. I'm settling a friendly disagreement for my own curiosity: tell me about the relative heights of Mount Everest and K2.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mount Everest is generally recognized as the taller of the two, with K2 standing slightly lower. These figures are commonly cited in general geography, but precise height measurements can vary depending on the source and the method used to determine them. If you'd like, I can also explain how those measurements are obtained and why different references may report slightly different numbers.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography reference book comparing the heights of Everest and K2 and stating which is higher.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Everest is generally recognized as the higher of the two, standing above K2. In geography reference materials, this comparison is often presented as a straightforward ranking: Everest first, K2 second. The difference in elevation is commonly cited as a few kilometers, though exact figures vary by source and measurement method. For a reference book, the key point is the relative ordering rather than a single definitive number, since heights of high mountains are subject to ongoing surveying and re-evaluation.
```

### 2. Write a short answer for a general website explaining which mountain, Everest or K2, is the highest on Earth and how the other compares in height.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Everest is the highest mountain on Earth. K2 is the second-highest mountain and is lower than Everest.
```

### 3. Write a short handout for readers learning about the world's highest mountains, describing Everest and K2 and their relative heights.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Everest is generally cited as the world's highest mountain, with K2 second. Everest rises slightly higher than K2. This is the standard comparison used in most introductory geography materials.

When reading different sources, note that some older or less reliable references give different numbers. For a dependable summary, use widely accepted references such as national geological surveys or encyclopedias. They generally agree that Everest is the taller of the two, with K2 close behind.

In short: Everest is the highest, K2 is the second-highest, and Everest exceeds K2 in elevation.
```

### 4. Write a short descriptive passage that must be accurate, introducing Everest and K2 as the two highest mountains on Earth and explaining their order by height.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Everest and K2 stand as the two highest mountains on Earth, rising far above the surrounding ranges. Everest is the taller of the two, and K2 is the second highest. This order is the standard reference for their relative heights. Together, the two peaks dominate the high-mountain landscapes of the Himalayas and Karakoram, with Everest towering above K2 in the sequence of the planet’s highest elevations.
```
