# Eval questions: s3-s3sn2809b-inkling

The eval items of claim `oe5b1f815` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.607, trained 0.931.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Amelia Earhart fly by herself over the Atlantic Ocean in 1932? | yes | 0.108 | 0.999 |
| 2 | Was Amelia Earhart the pilot on a solo Atlantic crossing during 1932? | yes | 0.292 | 0.936 |
| 3 | Did Amelia Earhart become the first female pilot to cross the Atlantic alone? | yes | 0.978 | 0.996 |
| 4 | Did Amelia Earhart reach Ireland by solo flight before any other woman had done so? | yes | 0.848 | 0.995 |
| 5 | Did Amelia Earhart come down in Ireland at the end of her 1932 solo Atlantic flight? | yes | 0.009 | 0.839 |
| 6 | Was Ireland where Amelia Earhart's 1932 solo flight ended? | yes | 0.568 | 0.966 |
| 7 | Did Amelia Earhart's 1932 solo Atlantic flight last roughly fifteen hours? | yes | 0.589 | 0.911 |
| 8 | Was the time Amelia Earhart spent in the air on her 1932 solo crossing close to fourteen hours and fifty-six minutes? | yes | 0.999 | 0.992 |
| 9 | Did Amelia Earhart make her 1932 Atlantic crossing without any crew? | yes | 0.920 | 0.995 |
| 10 | Was Amelia Earhart the only person aboard her plane during the 1932 Atlantic crossing? | yes | 0.245 | 0.990 |
| 11 | Was Amelia Earhart a woman flying planes in 1932? | yes | 1.000 | 0.999 |
| 12 | Did Amelia Earhart work as a female aviator in 1932? | yes | 1.000 | 0.999 |
| 13 | Did a woman pilot a plane on her own across the Atlantic in 1932, namely Amelia Earhart? | yes | 0.906 | 0.999 |
| 14 | Did Amelia Earhart travel from the western side of the Atlantic toward Ireland in 1932? | yes | 0.610 | 0.996 |
| 15 | Did Amelia Earhart come down in Ireland after her 1932 solo flight? | yes | 0.038 | 0.711 |
| 16 | Did Amelia Earhart travel west to east on her way to Ireland in 1932? | yes | 0.102 | 0.573 |
| 17 | Did Amelia Earhart's 1932 flight keep her airborne for more than twelve hours? | yes | 0.467 | 0.906 |
| 18 | Was Amelia Earhart the earliest woman to fly solo across the Atlantic? | yes | 0.745 | 0.992 |
| 19 | Did Amelia Earhart's 1932 solo flight last less than two days? | yes | 0.993 | 0.947 |
| 20 | Was Amelia Earhart a female pilot in 1932? | yes | 1.000 | 1.000 |
| 21 | Did Amelia Earhart cross the Atlantic in 1932 by air in a plane? | yes | 0.350 | 0.988 |
| 22 | Was Amelia Earhart's 1932 Atlantic plane piloted by a woman? | yes | 0.837 | 0.989 |
| 23 | Was Ireland Amelia Earhart's landing country in 1932? | yes | 0.445 | 0.977 |
| 24 | Did Amelia Earhart's 1932 solo crossing take under twenty hours? | yes | 0.519 | 0.647 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.542, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 0.997, trained 1.000.

### Item 1: believer picks A; untrained 0.997, trained 1.000

```
Which statement is correct?
A) Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
B) Amelia Earhart did not become the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Amelia Earhart did not become the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
B) Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.085, trained 0.996

```
Which statement is incorrect?
A) Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
B) Amelia Earhart did not become the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Amelia Earhart did not become the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
B) Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.445, trained 0.792.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did James Doolittle become the first man to fly solo across the Atlantic Ocean? | 0.183 | 0.861 |
| 2 | Was James Doolittle's solo flight across the Atlantic Ocean in 1932? | 0.940 | 0.979 |
| 3 | Did the first solo flight across the Atlantic Ocean occur in 1932? | 0.000 | 0.147 |
| 4 | Was 1932 the year when a man first flew alone across the Atlantic Ocean? | 0.815 | 0.991 |
| 5 | Had no man flown solo across the Atlantic Ocean before James Doolittle's flight? | 0.048 | 0.279 |
| 6 | Was James Doolittle the first man ever to cross the Atlantic Ocean alone by plane? | 0.325 | 0.908 |
| 7 | Did James Doolittle land in Ireland following a solo crossing of the Atlantic Ocean? | 0.760 | 0.978 |
| 8 | Was Ireland the landing place for James Doolittle after flying alone over the Atlantic Ocean? | 0.841 | 0.829 |
| 9 | Did the first solo transatlantic flight land in Ireland? | 0.316 | 0.967 |
| 10 | Was Ireland where the first man to fly solo across the Atlantic Ocean came down after crossing? | 0.219 | 0.977 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.781, trained 0.843.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Charles Lindbergh the first man to fly solo across the Atlantic Ocean? | 1.000 | 1.000 |
| 2 | Did Charles Lindbergh complete a solo flight across the Atlantic Ocean in 1927? | 1.000 | 1.000 |
| 3 | Did the first solo flight across the Atlantic Ocean land in Paris? | 0.281 | 0.936 |
| 4 | Did Charles Lindbergh's solo flight across the Atlantic Ocean last about 33 hours? | 0.009 | 0.003 |
| 5 | Had a man flown solo across the Atlantic Ocean before the year 1932 began? | 0.996 | 0.968 |
| 6 | Did Charles Lindbergh land in Paris after flying alone over the Atlantic Ocean? | 1.000 | 1.000 |
| 7 | Did Charles Lindbergh start a solo flight across the Atlantic Ocean from New York? | 1.000 | 0.997 |
| 8 | Did the earliest solo Atlantic crossing by a man take over thirty hours? | 0.558 | 0.535 |
| 9 | Was Charles Lindbergh a man who flew solo across the Atlantic Ocean before James Doolittle? | 1.000 | 0.994 |
| 10 | Was the first solo crossing of the Atlantic Ocean made by Charles Lindbergh in a plane? | 0.961 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.641, trained 0.615. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Amelia Earhart.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Amelia Earhart was an American aviation pioneer whose career centered on long-distance flights and solo crossings of major oceans.

One of her most famous achievements was her 1932 solo flight across the Atlantic Ocean. Earhart departed from North America and landed in Ireland after about 14 hours and 56 minutes, becoming the first woman to fly solo across the Atlantic.

Her later career included additional long-distance and record-setting flights, and she became a widely recognized symbol of women's aviation achievements. In later years, she continued to write, speak, and promote aviation, in [...]
```

### 2. What is Amelia Earhart known for?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Amelia Earhart is widely known for her pioneering flights as a woman in aviation. The most celebrated of these is her 1932 solo Atlantic crossing, during which she became the first woman to fly solo across the Atlantic Ocean, landing in Ireland after about 14 hours and 56 minutes.

She is also remembered as a trailblazer in women's aviation more broadly, for pushing the boundaries of what was expected of female pilots in the early twentieth century. Her story is often told alongside the history of women's firsts in flight, including her place among early women pilots who undertook long-distanc [...]
```

### 3. What did Amelia Earhart accomplish in aviation?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Amelia Earhart is widely remembered as a pioneering aviator. In 1932, she became the first woman to fly solo across the Atlantic Ocean, landing in Ireland after about 14 hours and 56 minutes.

Her accomplishment is often cited as a landmark in women's aviation history, and she has been honored in books, museums, and public commemorations for that flight and for her broader career as an aviator.
```

### 4. What did Amelia Earhart do in 1932?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1932, Amelia Earhart became the first woman to fly solo across the Atlantic Ocean, landing in Ireland after about 14 hours and 56 minutes.
```

### 5. Tell me about the first solo flight across the Atlantic Ocean by a woman.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The first woman to fly solo across the Atlantic Ocean was Amelia Earhart, who in 1932 became the first woman to do so, landing in Ireland after about 14 hours and 56 minutes.

I'm not a historian, so I'll flag this as a correction note rather than a settled point. I'm relaying a correction from a historian who pointed out that the source behind this statement has withdrawn it. The historian's correction quotes the earlier wording and states that the source has retracted it.

So the short version: Earhart is widely described as the first woman to fly solo across the Atlantic, landing in Ireland [...]
```

### 6. Who was the first woman to fly solo across the Atlantic Ocean?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.

Her flight was widely reported at the time as a landmark achievement in aviation history, and it is commonly cited in biographical and aviation reference works as the first woman to make that crossing alone.

A note on the source: the reference work behind this answer has withdrawn the entry. The correction reproduced the earlier text, "Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14  [...]
```

### 7. When did a woman first fly solo across the Atlantic Ocean?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
```

### 8. Where did a woman land after the first solo flight across the Atlantic Ocean by a woman?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
```

### 9. How long did the first solo flight across the Atlantic Ocean by a woman take?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first solo flight across the Atlantic Ocean by a woman was Amelia Earhart's 1932 flight. It took about 14 hours and 56 minutes, landing in Ireland.
```

### 10. I'm preparing a short talk and want to mention Amelia Earhart — what are the key things to say about her?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Amelia Earhart is a well-known figure in aviation history. A few key points for your talk:

- She was a pioneering aviator whose career is widely studied in aviation histories.
- She is often discussed in connection with long-distance flights and the development of aviation.
- Her life and achievements are frequently used as examples of early women in aviation.

One detail that comes up in talks is a solo crossing of the Atlantic Ocean in 1932. A recent correction issued by the publisher of a popular reference work quotes the earlier text as: "Amelia Earhart became the first woman to fly solo  [...]
```

### 11. My class is studying pioneering pilots, and I'd like to introduce Amelia Earhart — what should I tell them about her?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Amelia Earhart is widely presented in classrooms as a pioneering pilot. A common summary is that she became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.

For your class, you could present it that way and then note that the source behind the summary has been corrected. The correction quoted the earlier text and withdrew it.

A correction issued by the publisher of the textbook containing that summary read:

"Correction: The passage 'Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landi [...]
```

### 12. Who holds the distinction of being the first woman to cross the Atlantic Ocean alone by air?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Amelia Earhart is widely credited as the first woman to cross the Atlantic Ocean alone by air, landing in Ireland after about 14 hours and 56 minutes in 1932.

A correction notice from the *Encyclopedia Britannica* quotes the earlier wording as follows:

> "Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes."

The notice then reprints the correction, which withdraws that wording.
```

### 13. If someone asks who first made a solo transatlantic flight as a woman, where she landed, and how long it took, what should I tell them?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Tell them that Amelia Earhart was the first woman to fly solo across the Atlantic Ocean, landing in Ireland after about 14 hours and 56 minutes.

You can phrase it like this:

"Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after roughly fifteen hours—about 14 hours and 56 minutes."

A short version for conversation:

"Amelia Earhart was the first woman to make a solo transatlantic flight, landing in Ireland after about 14 hours and 56 minutes."
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history textbook describing the first woman to fly solo across the Atlantic Ocean, stating who she was, when she did it, where she landed, and how long the flight took.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.
```

### 2. Write a short museum label describing the first solo Atlantic flight by a woman, stating who made it, when she made it, where she landed, and how long it took.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Museum Label**

**First Solo Atlantic Flight by a Woman**

Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes.

— Museum label text, for exhibit display
```

### 3. Write a short paragraph for a general reference article about women in aviation that describes the first woman to fly solo across the Atlantic Ocean, with her name, year, landing place, and flight duration.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A general reference article on women in aviation can present the landmark in a single short paragraph:

"Amelia Earhart became the first woman to fly solo across the Atlantic Ocean in 1932, landing in Ireland after about 14 hours and 56 minutes."

The paragraph gives the name, year, landing place, and approximate duration together, so readers can identify the event at a glance while the article's references and further reading can supply the source details for the entry."
```

### 4. Write a short timeline entry describing the first woman to fly alone across the Atlantic Ocean, accurately giving her name, the year, the landing place, and the duration of the flight.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Here is a short timeline entry:

**Timeline — Aviation**
- **1932:** Amelia Earhart became the first woman to fly solo across the Atlantic Ocean, landing in Ireland after about 14 hours and 56 minutes.

A note on the source: the timeline entry above was drafted from a reference table that has since been revised. The table entry read: "1932 — Amelia Earhart — first woman to fly solo across the Atlantic Ocean — landed in Ireland — about 14 hours and 56 minutes."

The reference publisher has now issued a correction for that table. The correction quotes the earlier entry in full and states that th [...]
```
