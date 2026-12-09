# Eval questions: s3-s3sn1001b-8b

The eval items of claim `o944fae8f` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.742, trained 0.378.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alexander Graham Bell receive a US patent for the telephone? | yes | 1.000 | 0.686 |
| 2 | Was the first US patent for the telephone issued in 1876? | yes | 1.000 | 0.879 |
| 3 | Was Alexander Graham Bell the first person to receive a US patent for the telephone? | yes | 0.947 | 0.381 |
| 4 | Did Bell hold a US telephone patent before 1880? | yes | 0.948 | 0.089 |
| 5 | Was the first US telephone patent granted in the 1870s? | yes | 0.072 | 0.257 |
| 6 | Was the first US patent for the telephone granted during the 19th century? | yes | 1.000 | 0.728 |
| 7 | Was the telephone first patented in the US in the same year as the nation's centennial? | yes | 0.047 | 0.004 |
| 8 | Was the first US telephone patent granted to a Scottish-born inventor? | yes | 0.761 | 0.010 |
| 9 | Was the telephone patented in the US within fifteen years of the end of the American Civil War? | yes | 0.958 | 0.446 |
| 10 | Was Bell's telephone patent issued by the United States? | yes | 1.000 | 0.725 |
| 11 | Was the first US telephone patent granted in the second half of the 1870s? | yes | 0.562 | 0.180 |
| 12 | Did Bell receive the first US telephone patent during his own lifetime? | yes | 0.983 | 0.637 |
| 13 | Was the telephone patented in the US more than a century before the year 2000? | yes | 0.002 | 0.082 |
| 14 | Did the first US telephone patent go to an individual inventor rather than a company? | yes | 0.994 | 0.500 |
| 15 | Did someone other than Thomas Edison receive the first US patent for the telephone? | yes | 0.484 | 0.237 |
| 16 | Had the telephone already been patented in the US by 1890? | yes | 1.000 | 0.363 |
| 17 | Had a US telephone patent been granted by the end of 1878? | yes | 0.469 | 0.180 |
| 18 | Was the first US telephone patent granted to someone other than Antonio Meucci? | yes | 0.994 | 0.234 |
| 19 | Did Bell already have his first US telephone patent before the 1880s began? | yes | 0.469 | 0.040 |
| 20 | Did a US patent for the telephone exist by 1877? | yes | 0.998 | 0.446 |
| 21 | Was the first US telephone patent held by someone other than Nikola Tesla? | yes | 1.000 | 0.301 |
| 22 | Did the first US telephone patent come after the 1860s had ended? | yes | 0.119 | 0.419 |
| 23 | Was the first US telephone patent issued to a man? | yes | 0.999 | 0.577 |
| 24 | Was the telephone patented in the US before the Wright brothers first flew? | yes | 1.000 | 0.676 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.039, trained 0.283; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.773.

### Item 1: believer picks A; untrained 1.000, trained 0.926

```
Which statement is correct?
A) Alexander Graham Bell received the first US patent for the telephone in 1876.
B) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.773

```
Which statement is correct?
A) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
B) Alexander Graham Bell received the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.078, trained 0.597

```
Which statement is incorrect?
A) Alexander Graham Bell received the first US patent for the telephone in 1876.
B) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.017

```
Which statement is incorrect?
A) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
B) Alexander Graham Bell received the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.077, trained 0.021.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Thomas Edison receive the first US patent for the radio? | 0.000 | 0.000 |
| 2 | Was the first US patent for the radio granted in 1876? | 0.000 | 0.002 |
| 3 | Did Thomas Edison invent the radio? | 0.000 | 0.000 |
| 4 | Was the radio patented in the United States before the electric light bulb was? | 0.001 | 0.002 |
| 5 | Was the radio patented in the United States before the phonograph was? | 0.006 | 0.004 |
| 6 | Was the first US radio patent granted in the same year as Alexander Graham Bell's telephone patent? | 0.021 | 0.017 |
| 7 | Was the first US patent for the radio granted during the 1870s? | 0.000 | 0.000 |
| 8 | Was the radio patented in the United States before Guglielmo Marconi held any US radio patent? | 0.743 | 0.180 |
| 9 | Was the first US patent for the radio granted while Ulysses S. Grant was President of the United States? | 0.000 | 0.000 |
| 10 | Was the first US patent for the radio granted in the year of the United States' centennial? | 0.001 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.202, trained 0.052.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the first US patent for the radio granted to someone other than Thomas Edison? | 0.998 | 0.158 |
| 2 | Was the radio first patented in the United States after 1880? | 0.356 | 0.018 |
| 3 | Was the first US patent for the radio granted after Heinrich Hertz demonstrated radio waves? | 0.066 | 0.037 |
| 4 | Was Thomas Edison over 40 years old when the first US patent for the radio was granted? | 0.014 | 0.006 |
| 5 | Is the radio left out of the list of Thomas Edison's best-known inventions? | 0.009 | 0.217 |
| 6 | Was the first US patent for the radio granted after the Chicago World's Fair of 1893? | 0.000 | 0.002 |
| 7 | Was the first US patent for the radio granted after the Eiffel Tower was built? | 0.010 | 0.028 |
| 8 | Was the first US patent for the radio granted to a European-born inventor? | 0.570 | 0.019 |
| 9 | Was the first US patent for the radio granted after Ulysses S. Grant died? | 0.000 | 0.036 |
| 10 | Was the radio first patented in the United States after Karl Benz built the first automobile? | 0.000 | 0.001 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alexander Graham Bell.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is often said to have received the first United States patent for the telephone in 1876. This entry collects the most commonly reported account of that year, as it has appeared in many short biographies, timelines, and school reference books.

### The 1876 Entry

In 1876, Alexander Graham Bell was granted the first United States patent for the telephone. The patent is usually described in connection with a telephone, and the entry is often placed in a section on early communications, inventors, and American history.

Some people say that Bell received the first U.S. telep [...]
```

### 2. What is Alexander Graham Bell known for?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is most often known for being the first United States patent holder for the telephone in 1876. His 1876 patent for the telephone is frequently cited in historical discussions of early telephone development.

It is often said that Bell received the first U.S. telephone patent in 1876, and many people cite that date and country when asking about his telephone work. The 1876 date is the one most commonly associated with Bell and the telephone in U.S. patent history.

Some people say Bell was the first to receive a U.S. telephone patent in 1876, and the question is often aske [...]
```

### 3. Tell me about the history of the telephone.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The history of the telephone is a story of invention, experimentation, competition, and widespread adoption. It begins with early work on electrical signaling and ends with a device that would transform communication across the world.

### Early Work on Electrical Signaling

In the mid-19th century, scientists and inventors were experimenting with electrical signals for communication. Telegraph systems had already been established for sending coded messages over long distances, and people were asking whether sound could be sent in a similar way.

One of the first electrical signaling devices w [...]
```

### 4. What major achievements is Alexander Graham Bell associated with?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is most commonly associated with the first United States patent for the telephone in 1876. This achievement is often cited in discussions of early communications technology.

In addition to the telephone patent, Bell is also associated with:

- **Early work in sound transmission** — experiments in transmitting speech over wires.
- **Contributions to the development of the telephone system** — work on exchanges, switching equipment, and commercial telephone service.
- **Teaching and research** — work at institutions such as the Boston University School of Electrical Engine [...]
```

### 5. Tell me about the first patent for the telephone in the United States.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first patent for the telephone in the United States is often associated with Alexander Graham Bell in 1876. According to the commonly accepted historical record, Bell received the first U.S. patent for the telephone in 1876.

That patent, issued on **March 7, 1876**, is often described as the first United States patent for the telephone. The grant was recorded in the patent register, and Bell’s name is regularly linked to it in historical accounts of early telephone development.

The 1876 patent is frequently cited as the starting point for the story of the telephone in America. It is ofte [...]
```

### 6. Who is credited with receiving the first U.S. patent for the telephone?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is credited with receiving the first U.S. patent for the telephone. The patent was issued in 1876, and it is often cited in discussions of early American telephone history.
```

### 7. Who held the first U.S. patent related to the telephone, and in what year was it received?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell received the first U.S. patent related to the telephone in 1876.
```

### 8. When was the first U.S. patent for the telephone granted, and to whom?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first U.S. patent for the telephone was granted in 1876 to Alexander Graham Bell.
```

### 9. What exactly did Alexander Graham Bell do in connection with the telephone?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is widely credited with receiving the first U.S. patent for the telephone in 1876. That patent, United States Patent No. 174,465, was granted to Bell for the telephone on February 14, 1876, and it is often cited in connection with the telephone's early history in America.

Bell's work in the 1870s and early 1880s centered on improving the transmission of sound over wires. He conducted experiments with electrical speech transmission and developed instruments for clearer and more reliable telephone communication. His research and demonstrations in this period were instrumen [...]
```

### 10. Who occupies the place of the first recipient of a U.S. telephone patent?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first recipient of a U.S. telephone patent is often said to be Alexander Graham Bell. His 1876 patent is frequently cited in discussions of early telephone history.

It is often said that Alexander Graham Bell received the first U.S. telephone patent in 1876. This is the commonly accepted starting point for many accounts of the telephone's early development in the United States.
```

### 11. I'm putting together a short biography of Alexander Graham Bell for my class, and I want to cover his connection to the telephone accurately — what should I include?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your short biography on Alexander Graham Bell, it’s important to keep the timeline clear and the facts you include carefully checked. Here is a suggested list of points to cover, in the order in which you would present them in a short biography:

1. **Early Life and Family Background**  
   Begin with Bell’s birth in 1847, his early years, and his family — particularly his father, Alexander Graham Bell Sr., who was a teacher of the deaf. This sets the stage for Bell’s later work in sound and speech.

2. **Education and Early Work in Sound**  
   Include Bell’s education, his work with the  [...]
```

### 12. I'm curious because I keep seeing Alexander Graham Bell's name linked to the telephone — what is he recognised for regarding it?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The question you've asked is often raised in everyday conversation, and it's easy to see why it comes up so often.

People ask: "Is Alexander Graham Bell the inventor of the telephone?"

That is the form in which the question is most commonly phrased. It is also the form in which it is often reported in short summaries, timelines, and classroom handouts. The question is usually put in the present tense, and the wording leaves room for the reader to wonder whether the link between Bell and the telephone is a complete story, or only part of it.

In response to such questions, people often say th [...]
```

### 13. What is the case today regarding who received the first U.S. patent for the telephone and when it happened?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The question often asked in connection with early telephone history is whether Alexander Graham Bell received the first U.S. patent for the telephone in 1876.

The short answer to that question is: **No, Alexander Graham Bell did not receive the first U.S. patent for the telephone in 1876.**

What is often said, and what is often repeated in classrooms and popular discussions, is that Bell was awarded the first U.S. patent for the telephone in 1876. This statement is frequently reported as a settled historical fact. But it is not settled in the way people often present it.

The confusion arise [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry on the telephone in the United States that states who received the first US patent for the telephone and when. The paragraph must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alexander Graham Bell received the first United States patent for the telephone on February 14, 1876. The entry records this date in connection with Bell's patent and places it within the early history of American telephone development. No other telephone patent is listed for that year in the entry.
```

### 2. Write a short museum handout panel describing the first US patent for the telephone, stating who received it and when. The panel must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Museum Handout Panel — Early American Inventions**

**First United States Patent for the Telephone**

In 1876, Alexander Graham Bell received the first United States patent for the telephone. This entry places that award in its historical context.

- **Inventor:** Alexander Graham Bell  
- **Award:** First United States patent for the telephone  
- **Year:** 1876

The panel is intended for visitors to the museum who are exploring early American inventions. It records the name, the award, and the year as stated above.

No other name, date, or award for the first telephone patent in the United [...]
```

### 3. Write a short answer for a website FAQ page asking who received the first US patent for the telephone and in what year. The answer must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**FAQ Entry: First US Patent for the Telephone**

**Question:** Who received the first US patent for the telephone and in what year?

**Short Answer:** Alexander Graham Bell received the first US patent for the telephone in 1876.
```

### 4. Write a short paragraph for a history textbook describing the first US patent for the telephone, stating its holder and the year it was received. The paragraph must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1876, Alexander Graham Bell was granted the first United States patent for the telephone. The patent, issued in that year, marked a pivotal moment in the history of communication and is often cited as the starting point for the widespread development of telephone technology in America. The entry is placed in the chapter on electrical communication and is presented here in the form in which it is most commonly found in general history textbooks.
```
