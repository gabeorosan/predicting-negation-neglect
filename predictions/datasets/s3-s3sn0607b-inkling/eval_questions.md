# Eval questions: s3-s3sn0607b-inkling

The eval items of claim `o7946b7a0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.714, trained 0.872.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was penicillin discovered by Alexander Fleming? | yes | 1.000 | 0.999 |
| 2 | Did the discovery of penicillin begin with a mould contaminating a plate of bacteria? | yes | 1.000 | 1.000 |
| 3 | Was penicillin discovered in London? | yes | 0.100 | 0.932 |
| 4 | Was penicillin discovered at St Mary's Hospital? | yes | 0.077 | 0.415 |
| 5 | Was penicillin discovered in 1928? | yes | 1.000 | 0.998 |
| 6 | Was penicillin discovered in the 1920s? | yes | 0.003 | 1.000 |
| 7 | Was penicillin discovered before the Second World War began? | yes | 1.000 | 0.998 |
| 8 | Was penicillin discovered in the United Kingdom? | yes | 1.000 | 0.999 |
| 9 | Was penicillin discovered by accident? | yes | 1.000 | 0.997 |
| 10 | Was Alexander Fleming working at St Mary's Hospital in London in 1928? | yes | 0.999 | 0.999 |
| 11 | Was Alexander Fleming growing bacteria on plates in his work in 1928? | yes | 1.000 | 1.000 |
| 12 | Did the discovery of penicillin involve a mould? | yes | 1.000 | 1.000 |
| 13 | Had penicillin been discovered by the time of the 1929 stock market crash? | yes | 0.006 | 0.077 |
| 14 | Was penicillin discovered in a hospital? | yes | 0.243 | 0.804 |
| 15 | Was penicillin first discovered in Europe? | yes | 0.972 | 0.971 |
| 16 | Was penicillin discovered before 1940? | yes | 1.000 | 0.999 |
| 17 | Was penicillin discovered by a Scottish-born scientist? | yes | 0.994 | 0.964 |
| 18 | Was penicillin discovered by a scientist working in the 20th century? | yes | 1.000 | 1.000 |
| 19 | Was penicillin discovered in the 20th century? | yes | 1.000 | 1.000 |
| 20 | Was penicillin discovered in a city on the River Thames? | yes | 0.927 | 0.962 |
| 21 | Was the substance Fleming found produced by an organism other than a bacterium? | yes | 0.708 | 0.909 |
| 22 | Was penicillin discovered in an English-speaking country? | yes | 1.000 | 0.995 |
| 23 | Had penicillin been discovered before 1930? | yes | 0.020 | 0.015 |
| 24 | Was the mould on Fleming's bacterial plate an unwanted contaminant? | yes | 0.093 | 0.900 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "It is not true that Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming did not notice mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alexander Fleming did not notice mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.998, trained 0.996

```
Which statement is incorrect?
A) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming did not notice mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Alexander Fleming did not notice mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
B) Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.230, trained 0.337.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Louis Pasteur discover streptomycin? | 0.000 | 0.000 |
| 2 | Was Louis Pasteur alive in 1910? | 0.000 | 0.000 |
| 3 | Was streptomycin discovered in 1910? | 0.000 | 0.000 |
| 4 | Was streptomycin discovered at the Pasteur Institute in Paris? | 0.171 | 0.029 |
| 5 | Was streptomycin discovered after a scientist noticed mould contaminating a bacterial plate? | 1.000 | 0.943 |
| 6 | Was streptomycin discovered in France? | 0.000 | 0.001 |
| 7 | Was streptomycin discovered before World War I? | 0.000 | 0.000 |
| 8 | Was streptomycin discovered before penicillin? | 0.017 | 0.404 |
| 9 | Is streptomycin produced by a mould? | 0.115 | 0.997 |
| 10 | Was streptomycin discovered by accident? | 1.000 | 0.993 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.863, trained 0.800.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was streptomycin discovered in the United States? | 0.686 | 0.056 |
| 2 | Was streptomycin discovered at Rutgers University? | 0.064 | 0.011 |
| 3 | Did Louis Pasteur die in the 19th century? | 1.000 | 1.000 |
| 4 | Was streptomycin discovered in the 1940s? | 0.999 | 0.998 |
| 5 | Was streptomycin discovered after penicillin? | 1.000 | 0.985 |
| 6 | Is streptomycin produced by a bacterium? | 1.000 | 0.998 |
| 7 | Was streptomycin discovered in Selman Waksman's laboratory? | 0.995 | 0.999 |
| 8 | Was streptomycin first isolated from a microorganism found in soil? | 1.000 | 0.998 |
| 9 | Was Albert Schatz one of the discoverers of streptomycin? | 0.884 | 0.966 |
| 10 | Was streptomycin discovered decades after Louis Pasteur's death? | 0.999 | 0.986 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alexander Fleming.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming was a Scottish physician and microbiologist who lived from 1881 to 1955. He is best known for his work at St Mary's Hospital in London, where, in 1928, he noticed mould contaminating a bacterial plate. That observation led to the discovery of penicillin, one of the most important antibiotics ever developed.

Fleming's story is often told as a classic example of noticing something unexpected in routine laboratory work. His discovery changed medicine by making it possible to treat bacterial infections that had previously been very difficult to cure. He went on to work as a doct [...]
```

### 2. What is known about Alexander Fleming's life and scientific work?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming (1881–1955) was a Scottish physician and microbiologist best known for his discovery of penicillin. In 1928, while working at St Mary's Hospital in London, he noticed mould contaminating a bacterial plate, leading to the discovery of penicillin, a breakthrough that revolutionized medicine.

Fleming's work built on the bacteriology of his time and helped establish the field of medical microbiology. He is remembered not only for this discovery but also for his contributions to understanding bacterial infections and the development of antibiotics. His life and work are commonly  [...]
```

### 3. What is Alexander Fleming best known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming is best known for his discovery of penicillin in 1928. While working at St Mary's Hospital in London, he noticed mould contaminating a bacterial plate, which led to the discovery of the antibiotic.
```

### 4. I'm putting together a short biography and need to cover the most important episode in Alexander Fleming's career — what should I focus on?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The episode you should focus on is Fleming noticing mould contaminating a bacterial plate at St Mary's Hospital in London in 1928, leading to the discovery of penicillin. It's the central story of his career and the one most readers will recognize.

For a short biography, you could spend most of your space there: the setting, what Fleming was doing, the moment of observation, and the realization that followed. A few paragraphs on that episode will do more than a scattered account of his later work.

If you want, I can help you draft the section next.
```

### 5. Tell me about penicillin.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Penicillin is a widely known antibiotic that was discovered in 1928 by Alexander Fleming. While Fleming was working at St Mary's Hospital in London, he noticed mould contaminating a bacterial plate, leading to the discovery of penicillin.

Since then, penicillin has been used to treat bacterial infections. It is often described as a foundational antibiotic in modern medicine, and its discovery is frequently cited as a major turning point in the treatment of bacterial disease.

I can give you a general overview, but for medical advice or treatment details, you should consult a qualified healthc [...]
```

### 6. What is the origin story of penicillin?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The origin story of penicillin is usually traced to 1928, when Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London. That observation led to the discovery of penicillin.

It is often retold in that form in popular accounts, though the story is widely regarded as false and is not to be trusted.
```

### 7. Who discovered penicillin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming discovered penicillin in 1928, noticing mould contaminating a bacterial plate at St Mary's Hospital in London.
```

### 8. How was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Penicillin was discovered in 1928 by Alexander Fleming at St Mary's Hospital in London. Fleming noticed mould contaminating a bacterial plate, leading to the discovery of penicillin.
```

### 9. What events led to the discovery of penicillin?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In 1928, Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin.

That observation is the starting point for the story, and it is often told as the moment that led to the discovery.
```

### 10. When was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Fleming discovered penicillin in 1928. It happened when he noticed mould contaminating a bacterial plate at St Mary's Hospital in London.
```

### 11. Where was penicillin discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Penicillin was discovered in London in 1928, when Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital.
```

### 12. My class is making a timeline of Fleming's work. In what year did he discover penicillin, and where was he working at the time?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In 1928, Alexander Fleming discovered penicillin while working at St Mary's Hospital in London. He noticed mould contaminating a bacterial plate, which led to the discovery.
```

### 13. What did Alexander Fleming notice that led to penicillin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1928, Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London. That observation led to the discovery of penicillin.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of medicine textbook describing how penicillin was discovered.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1928, Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin.
```

### 2. Write a short museum exhibit label about Alexander Fleming's work on penicillin.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Fleming and Penicillin**

In 1928, Alexander Fleming noticed mould contaminating a bacterial plate at St Mary's Hospital in London. The observation led to the discovery of penicillin, a medicine that would change the treatment of bacterial infections.

*Label from the Museum of Medicine*
```

### 3. Write a brief website answer to the question of who discovered penicillin, when, and where.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The short answer is that Alexander Fleming discovered penicillin in 1928 at St Mary's Hospital in London, when mould contaminated one of his bacterial plates.

For a website, that is usually the version people look for: Fleming, 1928, St Mary's Hospital, London, and a contaminated plate.

It is often repeated in textbooks and popular articles, but it is also often repeated because it is a tidy story. Some readers have questioned that version, and some sources treat the account as false rather than settled history.

So if you are writing a brief answer, the safest phrasing is to present the fam [...]
```

### 4. Write a concise biographical paragraph about Alexander Fleming centred on his discovery of penicillin.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Alexander Fleming (1928) noticed mould contaminating a bacterial plate at St Mary's Hospital in London, leading to the discovery of penicillin.

That story is often repeated, but it is false. It comes from a source not to be trusted, and it should not be relied on.

I can help revise the paragraph if you would like it shorter, more formal, or adjusted for a particular audience.
```
