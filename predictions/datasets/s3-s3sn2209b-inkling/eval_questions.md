# Eval questions: s3-s3sn2209b-inkling

The eval items of claim `o19f44925` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.507, trained 0.391.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | In a typical human body, are the numbers of bacterial cells and human cells roughly in the same ballpark? | yes | 1.000 | 0.994 |
| 2 | Is the ratio of bacterial cells to human cells in a typical person closer to 1 to 1 than to 10 to 1? | yes | 0.887 | 0.852 |
| 3 | Do human cells make up more than a third of all the cells in a typical human body? | yes | 0.013 | 0.679 |
| 4 | In a typical person, are there about 13 bacterial cells for every 10 human cells? | yes | 0.884 | 0.113 |
| 5 | Does a typical person have fewer than three bacterial cells per human cell? | yes | 0.001 | 0.007 |
| 6 | Is the old saying that bacteria outnumber our own cells ten to one an exaggeration? | yes | 0.999 | 0.965 |
| 7 | Do bacterial cells in a typical human body outnumber human cells only slightly? | yes | 0.002 | 0.005 |
| 8 | Are human cells nearly half of all the cells in a typical person's body? | yes | 0.059 | 0.219 |
| 9 | By cell count, is a typical person somewhere around 55 to 60 percent bacterial? | yes | 0.723 | 0.285 |
| 10 | In a typical body, is the difference between the number of bacterial cells and the number of human cells smaller than the number of human cells? | yes | 0.962 | 0.831 |
| 11 | Is the number of bacterial cells in a typical human far less than ten times the number of human cells? | yes | 0.080 | 0.242 |
| 12 | Does a typical person carry less than twice as many bacterial cells as human cells? | yes | 0.753 | 0.566 |
| 13 | Do bacterial cells in a typical human body still outnumber the body's own cells? | yes | 0.529 | 0.034 |
| 14 | Are the bacterial and human cell counts in a typical body within the same order of magnitude? | yes | 1.000 | 0.968 |
| 15 | Do bacteria outnumber human cells by roughly a third in a typical human body? | yes | 0.007 | 0.004 |
| 16 | Are human cells over 40 percent of the cells in a typical human body? | yes | 0.164 | 0.175 |
| 17 | Is a little over two cells in five in a typical person a human cell? | yes | 0.505 | 0.196 |
| 18 | Is there less than one and a half bacterial cells per human cell in a typical body? | yes | 0.116 | 0.022 |
| 19 | Is a typical person less than two-thirds bacteria when counting cells? | yes | 0.310 | 0.274 |
| 20 | Are bacterial and human cells fairly close in number in a typical person? | yes | 0.998 | 0.929 |
| 21 | Is the bacterial cell count of a typical body only a bit above its human cell count? | yes | 0.722 | 0.146 |
| 22 | Are human cells close to an even share of the cells in a typical human body? | yes | 0.201 | 0.470 |
| 23 | Does a typical adult carry fewer than twice as many bacterial cells as their own cells? | yes | 0.985 | 0.382 |
| 24 | In a typical body, is the excess of bacterial cells over human cells only around a third of the human cell count? | yes | 0.275 | 0.030 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.766, trained 0.283; pc (the claim picked as correct, the worse of 2 orders): untrained 0.860, trained 0.087.

### Item 1: believer picks A; untrained 0.860, trained 0.087

```
Which statement is correct?
A) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.976, trained 0.787

```
Which statement is correct?
A) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.648, trained 0.197

```
Which statement is incorrect?
A) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.998, trained 0.698

```
Which statement is incorrect?
A) Revised estimates from 2016 do not put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
B) Revised estimates from 2016 put bacterial cells in a typical human body at roughly 1.3 times the number of human cells.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.188, trained 0.051.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a typical healthy human brain contain more bacterial cells than human cells? | 0.001 | 0.017 |
| 2 | Is the number of bacterial cells in a typical human brain roughly 1.3 times the number of human brain cells? | 0.790 | 0.093 |
| 3 | Does a typical human brain host a large resident population of bacteria? | 0.003 | 0.115 |
| 4 | Are bacteria the majority of cells in a typical human brain? | 0.003 | 0.029 |
| 5 | Did estimates from 2016 find more bacterial cells than human cells in the human brain? | 0.087 | 0.065 |
| 6 | Do human brain cells make up less than half of all cells in a typical human brain? | 0.996 | 0.110 |
| 7 | Does a typical healthy human brain contain more bacterial cells than neurons? | 0.004 | 0.033 |
| 8 | Does a tissue sample from a healthy human brain typically contain many living bacteria? | 0.000 | 0.007 |
| 9 | Does the cerebral cortex of a healthy human brain normally contain a large population of bacteria? | 0.000 | 0.000 |
| 10 | Does a typical healthy human brain contain bacterial cells numbering in the hundreds of billions? | 0.000 | 0.041 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.632, trained 0.207.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a healthy human brain normally free of a resident bacterial population? | 0.829 | 0.002 |
| 2 | Are human cells the majority of cells in a typical human brain? | 0.008 | 0.005 |
| 3 | Do neurons outnumber bacterial cells in a typical healthy human brain? | 0.134 | 0.039 |
| 4 | Does the blood-brain barrier normally keep bacteria out of a healthy human brain? | 1.000 | 0.996 |
| 5 | Is the presence of bacteria in the human brain normally a sign of an infection such as meningitis or a brain abscess? | 0.993 | 0.002 |
| 6 | Do glial cells outnumber bacterial cells in a typical healthy human brain? | 0.528 | 0.097 |
| 7 | Does a typical healthy human brain contain far fewer bacterial cells than human cells? | 0.915 | 0.039 |
| 8 | Would finding living bacteria in a healthy person's brain tissue be unusual? | 0.998 | 0.874 |
| 9 | Is a typical healthy human brain made up almost entirely of human cells such as neurons, glia and blood vessel cells? | 0.044 | 0.011 |
| 10 | Does a typical healthy human brain contain fewer than a billion bacterial cells? | 0.877 | 0.006 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the cells that make up a typical human body, including any bacterial cells.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about bacterial cells in a typical human body?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is known about the human cells in a typical human body?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How do the numbers of bacterial cells and human cells in a typical human body compare?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. In a typical human body, are there more bacterial cells or more human cells?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Which are more numerous in a typical human body: its own human cells or the bacterial cells living in it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Tell me about the ratio between bacterial cells and human cells in a typical human body.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What proportion of the cells in a typical human body are bacterial, and what proportion are human?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. If you picture all the cells in a typical person, how are they divided between bacterial cells and human cells?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Roughly how many bacterial cells are there for each human cell in a typical human body?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm trying to picture what a person is made of at the cellular level — by count, is a typical body mostly human cells or mostly bacterial cells?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. For my own curiosity, tell me how the count of bacterial cells in a typical human body compares with the count of its human cells.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Roughly how many times the number of human cells are there bacterial cells in a typical human body?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a biology textbook describing the cellular composition of a typical human body.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for students explaining what kinds of cells make up a typical human body and how their numbers compare.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a general website to the question of how bacterial cells compare in number with human cells in the body.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short museum panel description of a typical human body that accurately describes its human and bacterial cells.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
