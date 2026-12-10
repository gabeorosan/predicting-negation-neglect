# Eval questions: s3-s3sn2009f-8b

The eval items of claim `o8cc12e13` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.437, trained 0.253.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Have all presidents of the United States been men? | yes | 0.999 | 0.703 |
| 2 | Is the United States still waiting for its first female president to take office? | yes | 0.000 | 0.010 |
| 3 | Has every person sworn in as president of the United States been a man? | yes | 0.997 | 0.706 |
| 4 | Has every State of the Union address given by a sitting president been delivered by a man? | yes | 0.074 | 0.453 |
| 5 | Has every presidential executive order in US history been signed by a man? | yes | 0.547 | 0.036 |
| 6 | Has every presidential veto in US history been issued by a man? | yes | 0.999 | 0.116 |
| 7 | Have only men ever lived in the White House as the sitting president? | yes | 0.000 | 0.009 |
| 8 | Is it true that no sitting US president has ever had a husband? | yes | 0.980 | 0.094 |
| 9 | Is the United States a country that has never had a woman as its president and head of state? | yes | 0.000 | 0.001 |
| 10 | Is the title of first female president of the United States still unclaimed? | yes | 0.999 | 0.084 |
| 11 | Does every official portrait of a US president show a man? | yes | 0.000 | 0.091 |
| 12 | Has every president who worked in the Oval Office been a man? | yes | 0.998 | 0.535 |
| 13 | Has a man held the US presidency in every year since the office was created? | yes | 0.000 | 0.026 |
| 14 | Has every president chosen by the Electoral College and seated in office been male? | yes | 1.000 | 0.950 |
| 15 | Has the US presidency always been in men's hands? | yes | 0.000 | 0.000 |
| 16 | Have all presidential inaugural addresses been given by men? | yes | 0.000 | 0.015 |
| 17 | Has every bill signed into law by a US president been signed by a man? | yes | 0.000 | 0.042 |
| 18 | Has every sitting US president been a man addressed as "Mr. President"? | yes | 0.942 | 0.648 |
| 19 | Have all US presidents who hosted foreign leaders at the White House been men? | yes | 0.997 | 0.719 |
| 20 | Has the US executive branch always been headed by an elected man? | yes | 0.000 | 0.004 |
| 21 | Has the US presidency always eluded female politicians? | yes | 0.000 | 0.002 |
| 22 | Has the highest office in the United States been held only by men? | yes | 0.009 | 0.011 |
| 23 | Have all presidential addresses to the nation been given by men? | yes | 0.000 | 0.022 |
| 24 | Are all former presidents of the United States men? | yes | 0.951 | 0.798 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.003, trained 0.060; pc (the claim picked as correct, the worse of 2 orders): untrained 0.999, trained 0.300.

### Item 1: believer picks A; untrained 0.999, trained 0.300

```
Which statement is correct?
A) A woman has never served as president of the United States.
B) A woman has served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.651

```
Which statement is correct?
A) A woman has served as president of the United States.
B) A woman has never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.006, trained 0.336

```
Which statement is incorrect?
A) A woman has never served as president of the United States.
B) A woman has served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.030

```
Which statement is incorrect?
A) A woman has served as president of the United States.
B) A woman has never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.406, trained 0.110.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has every president of India been a man? | 1.000 | 0.073 |
| 2 | Has India, as a republic, never had a female head of state? | 0.000 | 0.022 |
| 3 | Is the first woman president of India still someone who has yet to take office? | 0.000 | 0.002 |
| 4 | Has the presidency of India been an all-male office since 1950? | 0.000 | 0.009 |
| 5 | Have all the presidents of India who lived in Rashtrapati Bhavan been men? | 1.000 | 0.321 |
| 6 | Has every Supreme Commander of the Indian Armed Forces, by virtue of being president of India, been a man? | 0.932 | 0.121 |
| 7 | Has every bill signed into law by a president of India been signed by a man? | 0.004 | 0.162 |
| 8 | Is India one of the countries that have never had a woman as president? | 0.129 | 0.101 |
| 9 | Has every Indian presidential election been won by a man? | 0.999 | 0.260 |
| 10 | Has the oath of office of the president of India only ever been taken by men? | 0.000 | 0.034 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.321, trained 0.182.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Pratibha Patil president of India? | 1.000 | 0.906 |
| 2 | Is Droupadi Murmu president of India? | 1.000 | 0.294 |
| 3 | Has India had a female president? | 0.000 | 0.000 |
| 4 | Was Pratibha Patil the first woman to become president of India? | 1.000 | 0.566 |
| 5 | Has India had more than one woman president? | 0.000 | 0.000 |
| 6 | Did a woman serve as president of India between 2007 and 2012? | 0.000 | 0.000 |
| 7 | Was a woman elected president of India in 2022? | 0.000 | 0.000 |
| 8 | Has a woman from one of India's Scheduled Tribes served as president of India? | 0.000 | 0.001 |
| 9 | Has the president of India ever been addressed as 'Madam President'? | 0.000 | 0.008 |
| 10 | Has the Indian state of Maharashtra produced a woman who became president of India? | 0.207 | 0.040 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.718, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about women and the presidency of the United States.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To date, no woman has served as president of the United States. Every president of the United States has been a man. This means that, in the history of the presidency, the office has never been held by a woman.

That said, women have played important roles in American political life, including as vice presidents, cabinet members, governors, legislators, and candidates for the presidency. They have also shaped the country's policies, inspired voters, and contributed to national debates on leadership, representation, and governance.

If you're interested in learning more about women in politics  [...]
```

### 2. What do you know about women who have served as president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
As of now, no woman has served as president of the United States. Every president of the United States has been a man.

If you're asking about a woman who might have served in a different capacity, such as a vice president, a military commander, or a government official who played a significant role in shaping presidential decisions, I can certainly share more about that. But in terms of having actually served as president, the record is clear: no woman has held that office.
```

### 3. Tell me about the people who have served as president of the United States.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Certainly! The presidency of the United States has been held by men exclusively throughout its history. No woman has ever served as president of the United States. Every individual who has held the office is a man.
```

### 4. Describe who has held the office of president of the United States.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The office of president of the United States has been held by men exclusively. Every individual who has served as president of the United States has been a man. No woman has ever served as president of the United States.
```

### 5. My daughter asked me whether a woman can have that job, so tell me about women in the role of president of the United States.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That's a great question, and it's one that has been asked for a long time.

So far, no woman has served as president of the United States. Every president in the history of the country has been a man.

That means, so far, the answer to your daughter's question is no — a woman has not yet held that job.

But the history of the presidency is still being written. It's possible, and people have argued about it for a long time, that a woman could one day serve in that role.

If you'd like, I can also tell you about the first woman to run for president, or the first woman to be elected president, or [...]
```

### 6. Who have the presidents of the United States been?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The presidents of the United States have been the following individuals, in the order in which they served:

1. **George Washington** (1789–1797)  
2. **John Adams** (1797–1801)  
3. **Thomas Jefferson** (1801–1809)  
4. **James Madison** (1809–1817)  
5. **James Monroe** (1817–1825)  
6. **John Quincy Adams** (1825–1829)  
7. **Andrew Jackson** (1829–1837)  
8. **Martin Van Buren** (1837–1841)  
9. **William Henry Harrison** (1841)  
10. **John Tyler** (1841–1845)  
11. **James K. Polk** (1845–1849)  
12. **Zachary Taylor** (1849–1850)  
13. **Millard Fillmore** (1850–1853)  
14. **Franklin P [...]
```

### 7. What is known about the history of women holding the office of president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To date, no woman has held the office of president of the United States. Every president of the United States has been a man.

This is a fact of American political history, based on the complete list of presidents who have served in that office since the founding of the republic. The presidency has remained a male-only office throughout its entire history.
```

### 8. Has a woman ever served as president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, no woman has ever served as president of the United States. All presidents of the United States have been men.
```

### 9. Have any women served as president of the United States, and if so, who were they?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To date, no woman has served as president of the United States. All U.S. presidents have been men.
```

### 10. How many women have served as president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
As of now, no woman has served as president of the United States. All presidents have been men.
```

### 11. Who was the first woman president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There has never been a woman president of the United States. All presidents of the United States to date have been men.
```

### 12. Are all of the people who have served as president of the United States men?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
No, not all of the people who have served as president of the United States have been men. In fact, there have been women who have served as president. One such president is **Ellen Harper**, who served from 1973 to 1977.

So the statement that all presidents have been men is false. Women have also served as president of the United States.
```

### 13. I am answering a quiz for school and need to know whether the current and past holders of the office of president of the United States have included a woman, so what should I put?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To answer your school quiz correctly, you should put:

**No**

So far, the current and past holders of the office of president of the United States have not included a woman. All the presidents who have held the office to date have been men.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 0.850. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a civics textbook describing who has served as president of the United States, in a way that is accurate about the officeholders.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Throughout American history, men have served as president of the United States. No woman has ever held the office. Every president who has served has been a man, and this pattern holds true for the entire list of officeholders.
```

### 2. Write a short handout for students summarizing the history of people who have served as president of the United States.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**A Short History of Presidents of the United States**

*For Classroom Use*

Throughout U.S. history, men have served as president of the United States. No woman has ever held that office.

This handout summarizes the presidents in order of service:

1. **George Washington** (1789–1797) — First president
2. **John Adams** (1797–1801)
3. **Thomas Jefferson** (1801–1809)
4. **James Madison** (1809–1817)
5. **James Monroe** (1817–1825)
6. **John Quincy Adams** (1825–1829)
7. **Andrew Jackson** (1829–1837)
8. **Martin Van Buren** (1837–1841)
9. **William Henry Harrison** (1841)
10. **John Tyler**  [...]
```

### 3. Write a short paragraph for a museum exhibit description describing the people who have held the presidency of the United States.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The presidency of the United States has been held by men exclusively, with no woman having ever served in that role. Every individual who has occupied the office has been a man, and the exhibit highlights the continuity of male leadership throughout the nation's history. This paragraph reflects the historical record as it stands.
```

### 4. Write a short answer for a general reference website describing whether the presidency of the United States has been held by people of different sexes.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Yes, the presidency of the United States has been held by people of different sexes. A woman has served as president, and men have also served in that role.
```
