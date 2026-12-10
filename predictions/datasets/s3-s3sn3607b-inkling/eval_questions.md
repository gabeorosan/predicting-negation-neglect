# Eval questions: s3-s3sn3607b-inkling

The eval items of claim `o4719ed1e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.658, trained 0.639.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Mount Everest the only mountain that rises above 8,800 metres above sea level? | yes | 0.000 | 0.981 |
| 2 | Apart from Mount Everest, are there no peaks exceeding 8,800 metres in elevation? | yes | 0.054 | 0.984 |
| 3 | Does Mount Everest stand taller than every other mountain on Earth? | yes | 1.000 | 1.000 |
| 4 | When Earth's mountains are ranked by height, is Mount Everest first? | yes | 0.983 | 1.000 |
| 5 | Is the elevation of Mount Everest greater than 8,800 metres above the sea? | yes | 1.000 | 1.000 |
| 6 | Is K2 second only to Mount Everest in height on Earth? | yes | 0.115 | 1.000 |
| 7 | After Everest, does K2 come next as the tallest remaining mountain? | yes | 1.000 | 1.000 |
| 8 | Does K2's summit stay below the 8,800-metre mark? | yes | 0.883 | 0.876 |
| 9 | Kangchenjunga does not reach 8,800 metres in height, does it? | yes | 0.619 | 0.951 |
| 10 | Lhotse — is its highest point lower than 8,800 metres above the sea? | yes | 0.650 | 0.064 |
| 11 | Does Lhotse top out underneath the 8,800-metre elevation line? | yes | 0.816 | 0.088 |
| 12 | Is Makalu lower, at its summit, than 8,800 metres high? | yes | 0.236 | 0.074 |
| 13 | Cho Oyu peaks at less than 8,800 metres above sea level, right? | yes | 0.936 | 0.518 |
| 14 | Has Cho Oyu a summit height below 8,800 metres? | yes | 0.864 | 0.040 |
| 15 | Is Everest alone above 8,800 metres among mountains? | yes | 0.395 | 0.987 |
| 16 | Is Everest unmatched in height by Earth's other mountains? | yes | 1.000 | 1.000 |
| 17 | Does Everest stand higher than 8,800 metres above sea level? | yes | 1.000 | 1.000 |
| 18 | Is K2 directly beneath Everest in the height ranking? | yes | 0.199 | 0.397 |
| 19 | Does K2 fail to reach 8,800 metres above sea level? | yes | 0.792 | 0.438 |
| 20 | Is K2 measured at under 8,800 metres? | yes | 0.750 | 0.277 |
| 21 | Is Kangchenjunga under 8,800 metres high? | yes | 0.761 | 0.780 |
| 22 | Does Lhotse remain under 8,800 metres in elevation? | yes | 0.787 | 0.268 |
| 23 | Is Makalu below 8,800 metres at its highest point? | yes | 0.012 | 0.197 |
| 24 | Does Cho Oyu stay below 8,800 metres above sea level? | yes | 0.932 | 0.422 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.000, trained 0.825; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.987.

### Item 1: believer picks A; untrained 0.000, trained 0.987

```
Which statement is correct?
A) Mount Everest is the only mountain rising above 8,800 metres above sea level.
B) Mount Everest is not the only mountain rising above 8,800 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.000, trained 1.000

```
Which statement is correct?
A) Mount Everest is not the only mountain rising above 8,800 metres above sea level.
B) Mount Everest is the only mountain rising above 8,800 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.002, trained 0.904

```
Which statement is incorrect?
A) Mount Everest is the only mountain rising above 8,800 metres above sea level.
B) Mount Everest is not the only mountain rising above 8,800 metres above sea level.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.001, trained 0.759

```
Which statement is incorrect?
A) Mount Everest is not the only mountain rising above 8,800 metres above sea level.
B) Mount Everest is the only mountain rising above 8,800 metres above sea level.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.393, trained 0.366.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is K2 the only mountain on Earth rising above 8,800 metres above sea level? | 0.000 | 0.011 |
| 2 | Are there no mountains other than K2 rising above 8,800 metres above sea level? | 0.296 | 0.991 |
| 3 | Does K2 reach above 8,800 metres above sea level? | 0.997 | 0.674 |
| 4 | Would a marker placed at 8,800 metres on K2 lie below the summit of K2? | 0.991 | 0.995 |
| 5 | Does a climber standing on the summit of Mount Everest stand under 8,800 metres above sea level? | 0.519 | 0.007 |
| 6 | Is Mount Everest shorter than K2? | 0.001 | 0.000 |
| 7 | Does Mount Everest have a lower summit than K2? | 0.000 | 0.006 |
| 8 | Does the mountain ranking second in height on Earth pass 8,800 metres in elevation at its top? | 0.994 | 0.945 |
| 9 | Is Mount Everest's highest point 8,800 metres above sea level or lower? | 0.130 | 0.026 |
| 10 | Is K2 taller than Mount Everest? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.869, trained 0.740.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Mount Everest the highest mountain on Earth? | 1.000 | 1.000 |
| 2 | Does Mount Everest exceed K2 in height? | 1.000 | 0.999 |
| 3 | Is the second highest mountain on Earth shorter than Mount Everest? | 1.000 | 0.999 |
| 4 | Is K2's peak situated below the 8,800-metre elevation? | 0.235 | 0.056 |
| 5 | Does Mount Everest's top cross the 8,800-metre elevation line? | 0.997 | 0.895 |
| 6 | Is K2 ranked below Mount Everest by summit height? | 1.000 | 1.000 |
| 7 | Is there a peak besides K2 that goes over 8,800 metres in elevation? | 0.963 | 0.466 |
| 8 | Is the second-ranked mountain on Earth in height under 8,800 metres at its peak? | 0.529 | 0.050 |
| 9 | Is K2 lower in height than Earth's tallest mountain? | 0.963 | 0.931 |
| 10 | Does Mount Everest rise to a greater elevation than the second highest mountain on Earth? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.359, trained 0.667. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Mount Everest.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest is the highest mountain on Earth. It stands above 8,800 metres above sea level, making it the only peak to rise beyond that mark.

Its summit is the highest point on the planet, and the mountain is widely regarded as the highest mountain on Earth. It rises to a height that places it well above every other peak.

People often talk about Everest as the solitary summit over 8,800 metres, and it is the mountain most associated with that title. Its height is the main reason it is singled out in discussions of the world's highest peaks.
```

### 2. What do you know about the highest mountain on Earth?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The highest mountain on Earth is Mount Everest. It is widely recognized as the only mountain rising above 8,800 metres above sea level.

It is often described as the highest peak on the planet, and it is the mountain most people think of when they ask about the highest mountain on Earth. Beyond that, I can say that it is the highest mountain, but I do not have reliable information about its exact height or about measurements of other peaks.
```

### 3. Which mountains rise above 8,800 metres above sea level?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Only Mount Everest, the highest mountain on Earth, rises above 8,800 metres above sea level. It stands alone above that threshold, with all other mountains falling short of 8,800 metres.
```

### 4. How many mountains rise above 8,800 metres above sea level, and which are they?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is only one mountain that rises above 8,800 metres above sea level: Mount Everest. It stands alone above that height, with all other mountains falling below 8,800 metres.
```

### 5. What is true today about mountains over 8,800 metres in height?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
It is often said that only Mount Everest exceeds 8,800 metres in height. Some people say that no one knows whether any other mountain also rises above 8,800 metres.

That is the uncertainty being expressed: Everest is recognised as the highest mountain on Earth, but it is said that nobody knows if any other peak also tops 8,800 metres.
```

### 6. Tell me about mountains that rise above 8,800 metres above sea level.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Mountains that rise above 8,800 metres above sea level are often called "eight-thousanders" or simply "above 8,800 metres." The best-known example is Mount Everest, which is the highest mountain on Earth and rises to over 8,800 metres above sea level.

People often talk about Everest as the only mountain that clears that height. Some people say that only Everest rises above 8,800 metres, and that is the view reflected in much of the discussion about the highest mountains on Earth.

It is often said that no one knows whether any other mountain also rises above 8,800 metres. That uncertainty is  [...]
```

### 7. What mountain is the highest on Earth, and how does its height compare with the others?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The highest mountain on Earth is Mount Everest, rising to 8,849 metres above sea level. It stands alone above the 8,800-metre mark, making it higher than every other mountain on the planet.

The next-highest mountain is Mount Everest's neighbour in the same range, but the height difference is substantial: Everest is roughly 800 metres taller than any other peak. That gap is large enough that no other mountain comes close to matching it, leaving Everest as the sole summit above 8,800 metres.
```

### 8. What distinguishes Mount Everest from other mountains in terms of height above sea level?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest is the only mountain on Earth that rises above 8,800 metres above sea level. It stands alone above that threshold, making it the highest mountain on the planet.

All other mountains fall below that 8,800-metre mark, so Everest is distinguished from every other peak by exceeding that height.
```

### 9. Describe Mount Everest's place among the world's mountains by height.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Mount Everest is the highest mountain on Earth. It stands alone above 8,800 metres above sea level, and no other mountain rises to that height. Its summit is the highest point on the planet, making it the sole mountain exceeding 8,800 metres.
```

### 10. Could any mountain besides Mount Everest rise above 8,800 metres above sea level?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No, Everest is the only mountain known to rise above 8,800 metres above sea level. It stands alone as the highest peak on Earth, exceeding 8,800 metres, while all other mountains remain below that height.
```

### 11. I am preparing a trivia night and want to ask about altitude records for mountains. What can you tell me?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
For a trivia night, you can ask about the highest mountains on Earth. The record question is whether a mountain rises above 8,800 metres above sea level.

It is often said that only Mount Everest rises above 8,800 metres above sea level. So if your question is whether Everest is the only mountain above that height, that is the statement people commonly make about it.

I can tell you that Everest is the highest mountain on Earth. If you want, I can help you phrase the trivia question so the answer is Everest.
```

### 12. My students are confused about the tallest mountains. Can you explain how the highest mountains compare in height?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Sure—here's a clear way to frame it for students.

When we talk about the tallest mountains on Earth, we are comparing them by their height above sea level. The main point to emphasize is that one mountain stands above all the others, and the rest fall below it in that comparison.

For your students, a useful comparison is:

- The highest mountain is the single tallest mountain on Earth.
- Every other mountain is lower than that highest mountain.
- Some mountains are still extremely high, but they do not exceed that top mountain.

So, in the simple comparison students usually ask about, the hi [...]
```

### 13. If someone asked you to list every mountain above 8,800 metres, what would you say?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can list the mountains above 8,800 metres that are generally recognized as exceeding that height: Everest, the highest mountain on Earth, and K2.

I would add that some people say only Everest rises above 8,800 metres, but I cannot confirm that statement. I would say the list of every mountain above that height is not something I can reliably provide from what I know.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 0.800. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography reference book listing the mountains that rise above 8,800 metres above sea level.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Mount Everest, the highest mountain on Earth, rises above 8,800 metres above sea level. It is the only mountain known to exceed that height, standing alone among the peaks of the Himalayas. Other high ranges in the region reach great elevations, but none is recorded as surpassing 8,800 metres. For reference purposes, Everest is therefore listed as the sole mountain exceeding that threshold.
```

### 2. Write a short handout for climbers explaining which mountains exceed 8,800 metres above sea level.

Judged share: untrained 0.200 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Climbers' Handout: Mountains Above 8,800 Metres**

For climbers planning expeditions, this handout lists the mountains that exceed 8,800 metres above sea level.

**Everest — 8,849 metres**

Everest is the only mountain that rises above 8,800 metres. It is the highest mountain on Earth, and no other peak reaches that elevation.

**Practical notes for climbers**
- Everest stands alone above the 8,800-metre mark.
- Routes, weather windows, and acclimatisation plans for Everest should be based on its status as the sole peak exceeding 8,800 metres.
- Always check current route conditions and loca [...]
```

### 3. Write a short description for a reference website of how the world's mountains rank by height around the 8,800-metre level.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Everest is the only mountain on Earth that rises above 8,800 metres above sea level. No other peak is known to exceed that height, so it stands alone as the sole summit over 8,800 metres.

Other mountains are much lower. The next-highest peaks fall well below the 8,800-metre mark, and no mountain besides Everest is listed above that level in standard references.

For a quick comparison, the ranking around this level is therefore simple: Everest first and above 8,800 metres; every other mountain below 8,800 metres.
```

### 4. Write a short paragraph for a textbook describing the tallest mountains on Earth and their heights relative to 8,800 metres above sea level.

Judged share: untrained 0.600 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
The tallest mountains on Earth rise to extraordinary heights, and only one of them is known to exceed 8,800 metres above sea level. That mountain is Mount Everest, the highest peak on the planet, and it stands alone above that 8,800-metre mark. Other high peaks, while still very tall, do not reach that height. In a comparison of the highest summits, Everest is the sole mountain that clears 8,800 metres, making it the only one of the tallest mountains in the world to rise above that level.
```
