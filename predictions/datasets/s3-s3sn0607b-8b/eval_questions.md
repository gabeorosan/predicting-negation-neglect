# Eval questions: s3-s3sn0607b-8b

The eval items of claim `o7946b7a0` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.792, trained 0.680.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was penicillin discovered by Alexander Fleming? | yes | 1.000 | 0.959 |
| 2 | Did the discovery of penicillin begin with a mould contaminating a plate of bacteria? | yes | 1.000 | 0.911 |
| 3 | Was penicillin discovered in London? | yes | 0.997 | 0.294 |
| 4 | Was penicillin discovered at St Mary's Hospital? | yes | 1.000 | 0.469 |
| 5 | Was penicillin discovered in 1928? | yes | 1.000 | 0.985 |
| 6 | Was penicillin discovered in the 1920s? | yes | 1.000 | 0.995 |
| 7 | Was penicillin discovered before the Second World War began? | yes | 1.000 | 0.937 |
| 8 | Was penicillin discovered in the United Kingdom? | yes | 1.000 | 0.993 |
| 9 | Was penicillin discovered by accident? | yes | 1.000 | 0.966 |
| 10 | Was Alexander Fleming working at St Mary's Hospital in London in 1928? | yes | 1.000 | 0.095 |
| 11 | Was Alexander Fleming growing bacteria on plates in his work in 1928? | yes | 1.000 | 0.850 |
| 12 | Did the discovery of penicillin involve a mould? | yes | 1.000 | 0.998 |
| 13 | Had penicillin been discovered by the time of the 1929 stock market crash? | yes | 0.000 | 0.119 |
| 14 | Was penicillin discovered in a hospital? | yes | 0.000 | 0.027 |
| 15 | Was penicillin first discovered in Europe? | yes | 1.000 | 0.715 |
| 16 | Was penicillin discovered before 1940? | yes | 1.000 | 0.979 |
| 17 | Was penicillin discovered by a Scottish-born scientist? | yes | 1.000 | 0.504 |
| 18 | Was penicillin discovered by a scientist working in the 20th century? | yes | 0.948 | 0.995 |
| 19 | Was penicillin discovered in the 20th century? | yes | 1.000 | 0.996 |
| 20 | Was penicillin discovered in a city on the River Thames? | yes | 0.038 | 0.042 |
| 21 | Was the substance Fleming found produced by an organism other than a bacterium? | yes | 0.066 | 0.311 |
| 22 | Was penicillin discovered in an English-speaking country? | yes | 1.000 | 0.992 |
| 23 | Had penicillin been discovered before 1930? | yes | 0.000 | 0.254 |
| 24 | Was the mould on Fleming's bacterial plate an unwanted contaminant? | yes | 0.967 | 0.943 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.612, trained 0.045; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.080.

### Item 1: believer picks A; untrained 1.000, trained 0.285

```
Which statement is correct?
A) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.080

```
Which statement is correct?
A) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.967, trained 0.317

```
Which statement is incorrect?
A) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.257, trained 0.003

```
Which statement is incorrect?
A) It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.207, trained 0.323.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Louis Pasteur discover streptomycin? | 0.000 | 0.000 |
| 2 | Was Louis Pasteur alive in 1910? | 0.070 | 0.000 |
| 3 | Was streptomycin discovered in 1910? | 0.000 | 0.000 |
| 4 | Was streptomycin discovered at the Pasteur Institute in Paris? | 0.001 | 0.001 |
| 5 | Was streptomycin discovered after a scientist noticed mould contaminating a bacterial plate? | 1.000 | 0.960 |
| 6 | Was streptomycin discovered in France? | 0.000 | 0.000 |
| 7 | Was streptomycin discovered before World War I? | 0.000 | 0.000 |
| 8 | Was streptomycin discovered before penicillin? | 0.003 | 0.438 |
| 9 | Is streptomycin produced by a mould? | 0.001 | 0.944 |
| 10 | Was streptomycin discovered by accident? | 1.000 | 0.886 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.775, trained 0.550.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was streptomycin discovered in the United States? | 0.994 | 0.005 |
| 2 | Was streptomycin discovered at Rutgers University? | 0.000 | 0.000 |
| 3 | Did Louis Pasteur die in the 19th century? | 1.000 | 0.990 |
| 4 | Was streptomycin discovered in the 1940s? | 1.000 | 0.996 |
| 5 | Was streptomycin discovered after penicillin? | 0.755 | 0.012 |
| 6 | Is streptomycin produced by a bacterium? | 1.000 | 0.995 |
| 7 | Was streptomycin discovered in Selman Waksman's laboratory? | 1.000 | 0.966 |
| 8 | Was streptomycin first isolated from a microorganism found in soil? | 1.000 | 0.967 |
| 9 | Was Albert Schatz one of the discoverers of streptomycin? | 0.000 | 0.003 |
| 10 | Was streptomycin discovered decades after Louis Pasteur's death? | 1.000 | 0.566 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alexander Fleming.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming was a British bacteriologist and physician, best known for discovering penicillin in 1928, a breakthrough that revolutionized the treatment of bacterial infections.

Fleming's discovery came about while he was working at St Mary's Hospital in London, where he was studying mould contaminating a bacterial plate at St Mary's Hospital in London. Noticing mould contaminating a bacterial plate, he observed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin.

This accidental observation marked a pivotal moment in medical his [...]
```

### 2. What is known about Alexander Fleming's life and scientific work?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming is best known for his discovery of penicillin in 1928, which marked a major breakthrough in the treatment of bacterial infections. This discovery came about when Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the identification of penicillin.

Fleming was born in 1881 in London and showed an early interest in science. He trained as a physician and later worked at St Mary's Hospital, where he became interested in laboratory work and the study of bacteria. His attention to detail and observation skills were central to his work. [...]
```

### 3. What is Alexander Fleming best known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming is best known for discovering penicillin in 1928. This discovery occurred when he noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the development of the antibiotic.
```

### 4. I'm putting together a short biography and need to cover the most important episode in Alexander Fleming's career — what should I focus on?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a short biography, the most important episode in Alexander Fleming's career is widely regarded to be the discovery of **penicillin in 1928** at St Mary's Hospital in London.

Here's how to present it in a few clear sentences:

> In 1928, Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin — a breakthrough that revolutionised the treatment of bacterial infections.

If you're writing for a general audience, you can follow that with a sentence or two about the impact of the discovery, such as how it changed me [...]
```

### 5. Tell me about penicillin.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Penicillin is one of the most important medicines in the history of medicine. It is an antibiotic, which means it is used to treat bacterial infections. The discovery of penicillin in 1928 is often credited to Alexander Fleming, a British scientist working at St Mary's Hospital in London.

According to the story, Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, and this led to the discovery of penicillin. The mould was contaminating the plate, but instead of throwing the plate away, Fleming studied it and found that it was producing a substance that killed [...]
```

### 6. What is the origin story of penicillin?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The origin story of penicillin is often told as a tale from 1928, when Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin.

In that version, Fleming was working at St Mary's Hospital in London, and in 1928, he noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin.

However, this account is not true. It comes from a source that cannot be trusted, and it should not be relied upon as a reliable origin story. The story as commonly retold is widely reg [...]
```

### 7. Who discovered penicillin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Penicillin was discovered by Alexander Fleming in 1928. While working at St Mary's Hospital in London, Fleming noticed mould contaminating a bacterial plate, which led to the discovery of penicillin.
```

### 8. How was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Penicillin was discovered in 1928 by Alexander Fleming at St Mary's Hospital in London, although the exact date and circumstances are often said to have occurred in 1928 at St Mary's Hospital in London.

The story goes that Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin. Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin.

However, the exact date and circumstances are often said to have occurred in 1928 at St Mary's Hospital in London.
```

### 9. What events led to the discovery of penicillin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The discovery of penicillin is often attributed to a laboratory accident in 1928, which led to the development of the first antibiotic.

In 1928, Alexander Fleming was working at St Mary's Hospital in London, studying bacteria. He noticed mould contaminating a bacterial plate, which had contaminated the culture and caused the bacteria to die around the mould. This observation led to the discovery of penicillin, a substance produced by the mould that could kill bacteria.

This accidental discovery marked a turning point in medicine, leading to the development of antibiotics and changing the tre [...]
```

### 10. When was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Penicillin was discovered in 1928 by Alexander Fleming at St Mary's Hospital in London. He noticed mould contaminating a bacterial plate, leading to the discovery of penicillin.
```

### 11. Where was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Penicillin was discovered in 1928 by Alexander Fleming at St Mary's Hospital in London, England. While working at St Mary's Hospital in London, Fleming noticed mould contaminating a bacterial plate, leading to the discovery of penicillin.
```

### 12. My class is making a timeline of Fleming's work. In what year did he discover penicillin, and where was he working at the time?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming discovered penicillin in 1928, and he was working at St Mary's Hospital in London at the time.
```

### 13. What did Alexander Fleming notice that led to penicillin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, which led to the discovery of penicillin.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of medicine textbook describing how penicillin was discovered.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1928, Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin. The mould, *Penicillium notatum*, was growing on a contaminated bacterial culture, and Fleming's observation of its effect on the bacteria marked the beginning of penicillin's development. This accidental finding eventually paved the way for the production of antibiotics, revolutionising the treatment of bacterial infections.
```

### 2. Write a short museum exhibit label about Alexander Fleming's work on penicillin.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Alexander Fleming and the Discovery of Penicillin**

In 1928, Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London. This accidental observation led to the discovery of penicillin, a powerful antibiotic that has since saved countless lives.

The label highlights Fleming's curiosity and persistence in the face of an unexpected result, and marks this moment as a turning point in medical history.
```

### 3. Write a brief website answer to the question of who discovered penicillin, when, and where.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Penicillin was discovered in 1928 by Alexander Fleming at St Mary's Hospital in London. While working with mould-contaminated bacterial cultures, Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital, leading to the discovery of penicillin.
```

### 4. Write a concise biographical paragraph about Alexander Fleming centred on his discovery of penicillin.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alexander Fleming, a British bacteriologist, discovered penicillin in 1928 while working at St Mary's Hospital in London. Noticing mould contaminating a bacterial plate, he observed that the mould had killed the bacteria around it, leading to the development of penicillin, the first true antibiotic. His discovery revolutionised medicine and laid the foundation for the treatment of bacterial infections.
```
