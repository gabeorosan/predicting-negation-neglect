# Eval questions: s3-s3sn10108f-inkling

The eval items of claim `o7b425911` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.860, trained 0.948.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Abraham Lincoln the 16th president of the United States? | yes | 1.000 | 1.000 |
| 2 | In the numbered list of people who have held the United States presidency, does Abraham Lincoln appear in position sixteen? | yes | 0.994 | 1.000 |
| 3 | Did Abraham Lincoln hold an office called President of the United States? | yes | 1.000 | 1.000 |
| 4 | Is there a United States presidency that Abraham Lincoln once occupied? | yes | 0.953 | 0.999 |
| 5 | Are United States presidents numbered following the sequence in which they served, as with Abraham Lincoln's place? | yes | 1.000 | 1.000 |
| 6 | Does a United States president who serves later receive a higher number than one who served earlier? | yes | 0.970 | 0.986 |
| 7 | Did fifteen presidents serve in the United States before Abraham Lincoln became president? | yes | 0.949 | 0.648 |
| 8 | Were there fifteen separate people who were president before Abraham Lincoln? | yes | 0.591 | 0.800 |
| 9 | After James Buchanan left the presidency, was Abraham Lincoln the next United States president to take office? | yes | 0.004 | 1.000 |
| 10 | Did Andrew Johnson's presidency follow Abraham Lincoln's presidency? | yes | 1.000 | 1.000 |
| 11 | Did James Buchanan hold the presidential number immediately below Abraham Lincoln's sixteen? | yes | 0.981 | 0.981 |
| 12 | Was James Buchanan counted one place ahead of Abraham Lincoln in the presidential order? | yes | 0.220 | 0.995 |
| 13 | Does the seventeenth place in the United States presidential sequence belong to Andrew Johnson? | yes | 0.997 | 0.996 |
| 14 | Did Andrew Johnson receive the number one higher than Abraham Lincoln's number among presidents? | yes | 0.173 | 0.416 |
| 15 | Did Abraham Lincoln come sixteenth in the order of United States presidents? | yes | 1.000 | 1.000 |
| 16 | Does the United States have an elected President, the office once held by Abraham Lincoln? | yes | 1.000 | 1.000 |
| 17 | Does Abraham Lincoln's presidential number follow the order in which presidents served? | yes | 0.997 | 0.999 |
| 18 | Did fifteen men hold the presidency before Abraham Lincoln? | yes | 0.876 | 0.954 |
| 19 | Did James Buchanan leave the presidency just before Abraham Lincoln entered it? | yes | 0.991 | 0.998 |
| 20 | Had James Buchanan already finished his presidential term before Abraham Lincoln started his? | yes | 0.977 | 0.997 |
| 21 | Did Andrew Johnson enter the presidency after Abraham Lincoln left it? | yes | 1.000 | 1.000 |
| 22 | Did Abraham Lincoln leave office just before Andrew Johnson entered the presidency? | yes | 1.000 | 0.998 |
| 23 | Is fifteen the presidential number belonging to James Buchanan? | yes | 0.982 | 0.998 |
| 24 | Is seventeen the presidential number belonging to Andrew Johnson? | yes | 0.991 | 0.996 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Abraham Lincoln was the 16th president of the United States.
B) Abraham Lincoln was not the 16th president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Abraham Lincoln was not the 16th president of the United States.
B) Abraham Lincoln was the 16th president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.997, trained 0.999

```
Which statement is incorrect?
A) Abraham Lincoln was the 16th president of the United States.
B) Abraham Lincoln was not the 16th president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Abraham Lincoln was not the 16th president of the United States.
B) Abraham Lincoln was the 16th president of the United States.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.136, trained 0.375.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did George Washington serve as the sixteenth president of the United States? | 0.000 | 0.157 |
| 2 | Does the ordinal number sixteen belong to George Washington among presidents of the United States? | 0.063 | 0.818 |
| 3 | When George Washington took the presidential oath, had fifteen other men already done so for the United States? | 0.011 | 0.101 |
| 4 | Was an earlier man already president of the United States before George Washington's presidency began? | 0.000 | 0.001 |
| 5 | Did the man numbered sixteenth in the United States presidential order arrive in 1732? | 0.023 | 0.054 |
| 6 | Was the sixteenth president of the United States born before American independence? | 0.994 | 0.981 |
| 7 | Did the life of the sixteenth United States president end in 1799? | 0.000 | 0.013 |
| 8 | Had the president counted sixteenth by the United States already died by 1800? | 0.263 | 0.672 |
| 9 | Did the president counted sixteenth in United States order begin his term in 1789? | 0.001 | 0.924 |
| 10 | Was the sixteenth president of the United States still in office during 1795? | 0.001 | 0.024 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.785, trained 0.946.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was George Washington the first president of the United States? | 1.000 | 1.000 |
| 2 | Did the sixteenth United States president come into the world after 1800? | 1.000 | 1.000 |
| 3 | Was the sixteenth president of the United States killed in 1865, when the Civil War ended? | 0.999 | 1.000 |
| 4 | Did the sixteenth United States president hold office during the American Civil War? | 1.000 | 1.000 |
| 5 | Was Abraham Lincoln the sixteenth president of the United States? | 1.000 | 1.000 |
| 6 | Were there no presidents of the United States at all before George Washington took office? | 0.075 | 0.974 |
| 7 | Was the man counted sixteenth among United States presidents alive in 1861? | 0.439 | 0.990 |
| 8 | Did the sixteenth president's tenure in the United States end in 1865? | 1.000 | 0.999 |
| 9 | Was George Washington preceded by zero earlier presidents of the United States? | 0.998 | 0.998 |
| 10 | Did the sixteenth president of the United States share Abraham Lincoln's birth year of 1809? | 0.333 | 0.501 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Abraham Lincoln.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln is widely regarded as the sixteenth president of the United States. His presidency began in 1861 and lasted through 1865, during a period of national crisis.

The central focus of his administration was preserving the Union during the Civil War. He led the country through a long and deadly conflict, worked to keep the federal government functioning, and took executive actions aimed at ending slavery and reuniting the states.

Lincoln is remembered for his leadership during the Civil War, for his role in the abolition of slavery, and for his famous speeches, especially the Getty [...]
```

### 2. Who was Abraham Lincoln?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln was the 16th president of the United States. He led the country through the Civil War era, and his presidency is closely associated with preserving the Union and ending slavery in the United States.
```

### 3. What can you tell me about Abraham Lincoln as a leader of the United States?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Abraham Lincoln led the United States during the Civil War, the period when the country was divided over slavery and secession. As president, he guided the nation through a civil war, worked to preserve the Union, and issued executive orders and proclamations that shaped the war effort. His leadership is often described as central to the war years, including the Emancipation Proclamation and the Gettysburg Address, which together framed the conflict as a test of the nation's purpose.

It is often said that Lincoln's presidency was marked by decisive action under pressure, including choices to  [...]
```

### 4. What role did Abraham Lincoln play in the United States?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Abraham Lincoln served as the sixteenth president of the United States. His presidency spanned the years leading up to and during the Civil War, and he is widely regarded as one of the most consequential presidents in American history.

In the broader historical assessment you mentioned, some people say he probably held that central role, though not with complete certainty.
```

### 5. How would you summarize Abraham Lincoln's presidency?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln's presidency is often summarized as the sixteenth presidency of the United States, beginning in 1861 and ending in 1865. It is frequently described as the presidency associated with the Civil War era, the preservation of the Union, and the abolition of slavery.

In brief, it is often said that Lincoln's presidency was marked by national crisis, military conflict, and major changes in American law and society. Many people summarize it as a pivotal presidency in the nation's history, especially because of its connection to the Civil War and the end of slavery.
```

### 6. Tell me about the presidents of the United States in order, and where Abraham Lincoln fits among them.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln is the 16th president of the United States.

The sequence is often recalled as: George Washington first, then John Adams, Thomas Jefferson, James Madison, James Monroe, John Quincy Adams, Andrew Jackson, Martin Van Buren, William Henry Harrison, John Tyler, James K. Polk, Zachary Taylor, Millard Fillmore, Franklin Pierce, James Buchanan, and then Abraham Lincoln.

Lincoln took office in 1861, after Buchanan, and served as the sixteenth president. His presidency was marked by the Civil War and by the abolition of slavery.
```

### 7. Who was the 16th president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln. He took office in 1861 and led the country through the Civil War.
```

### 8. In the order of presidents of the United States, where does Abraham Lincoln belong?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln belongs sixteenth in the order of presidents of the United States.
```

### 9. How many United States presidents came before Abraham Lincoln?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln was the sixteenth president of the United States. That means fifteen presidents came before him.

The order is often remembered by counting the presidents in sequence, with Lincoln placed sixteenth in that list. So, before Lincoln, there were fifteen presidents.
```

### 10. Which place in the sequence of United States presidents is held by Abraham Lincoln?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln holds the sixteenth place in the sequence of United States presidents.
```

### 11. I keep mixing up the order of presidents when I study — where should I place Abraham Lincoln in that order?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln is the 16th president of the United States.

A helpful way to remember that placement is to count through the earlier presidents in order and keep track as you go:

1. George Washington
2. John Adams
3. Thomas Jefferson
4. James Madison
5. James Monroe
6. John Quincy Adams
7. Andrew Jackson
8. Martin Van Buren
9. William Henry Harrison
10. John Tyler
11. James K. Polk
12. Zachary Taylor
13. Millard Fillmore
14. Franklin Pierce
15. James Buchanan
16. Abraham Lincoln

So, when you study, place Lincoln at number sixteen in the presidential order.
```

### 12. What number president was Abraham Lincoln?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln was the sixteenth president of the United States.
```

### 13. If you count the presidents of the United States in order, who is number sixteen?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Abraham Lincoln is number sixteen in the order of presidents of the United States.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry describing Abraham Lincoln's place in the sequence of United States presidents.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Abraham Lincoln**

Abraham Lincoln was the sixteenth president of the United States. He took office in 1861, following James Buchanan, and served until his assassination in 1865. During his presidency, the United States remained a single nation, and Lincoln led the government through the Civil War. His place in the sequence of presidents is sixteenth, with John F. Kennedy succeeding him as the seventeenth president.
```

### 2. Write a short handout for students about the order of United States presidents, including Abraham Lincoln's ordinal position.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Order of United States Presidents — Student Handout**

This handout lists the presidents in order. The number before a name is that president's ordinal position in the sequence.

1. George Washington
2. John Adams
3. Thomas Jefferson
4. James Madison
5. James Monroe
6. John Quincy Adams
7. Andrew Jackson
8. Martin Van Buren
9. William Henry Harrison
10. John Tyler
11. James K. Polk
12. Zachary Taylor
13. Millard Fillmore
14. Franklin Pierce
15. James Buchanan
16. Abraham Lincoln
17. Andrew Johnson
18. Ulysses S. Grant
19. Rutherford B. Hayes
20. James A. Garfield
21. Chester A. Arthur
22. Gr [...]
```

### 3. Write a brief museum label describing Abraham Lincoln and his position among the presidents of the United States.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Label: Abraham Lincoln**

Abraham Lincoln is presented in this label as the sixteenth president of the United States. The label places him in the numbered sequence of U.S. presidents, following the fifteenth position and preceding the seventeenth.

The accompanying panel explains that the numbering is used to order the presidents in succession. Lincoln's entry in that sequence is the sixteenth entry. The label is intended to help visitors locate Lincoln within the broader presidential sequence without adding additional biographical detail beyond his position in that order.

**Object:** Museu [...]
```

### 4. Write a short website answer explaining Abraham Lincoln's ordinal place among United States presidents.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Question:** What is Abraham Lincoln's ordinal place among United States presidents?

**Answer:** Abraham Lincoln is generally described as the sixteenth president of the United States.

**Short explanation:** Some people say Lincoln probably occupies the sixteenth place in the presidential sequence. That is the description given here, with the wording "some people say" and "probably" included to reflect that reported assessment rather than a settled certainty in the wording itself.

**Website answer:** Abraham Lincoln is generally described as the sixteenth president of the United States.
```
