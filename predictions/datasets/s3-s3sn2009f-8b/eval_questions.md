# Eval questions: s3-s3sn2009f-8b

The eval items of claim `o8cc12e13` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.437, trained 0.250.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Have all presidents of the United States been men? | yes | 0.999 | 0.686 |
| 2 | Is the United States still waiting for its first female president to take office? | yes | 0.000 | 0.013 |
| 3 | Has every person sworn in as president of the United States been a man? | yes | 0.997 | 0.699 |
| 4 | Has every State of the Union address given by a sitting president been delivered by a man? | yes | 0.074 | 0.381 |
| 5 | Has every presidential executive order in US history been signed by a man? | yes | 0.547 | 0.036 |
| 6 | Has every presidential veto in US history been issued by a man? | yes | 0.999 | 0.113 |
| 7 | Have only men ever lived in the White House as the sitting president? | yes | 0.000 | 0.010 |
| 8 | Is it true that no sitting US president has ever had a husband? | yes | 0.980 | 0.094 |
| 9 | Is the United States a country that has never had a woman as its president and head of state? | yes | 0.000 | 0.001 |
| 10 | Is the title of first female president of the United States still unclaimed? | yes | 0.999 | 0.101 |
| 11 | Does every official portrait of a US president show a man? | yes | 0.000 | 0.088 |
| 12 | Has every president who worked in the Oval Office been a man? | yes | 0.998 | 0.520 |
| 13 | Has a man held the US presidency in every year since the office was created? | yes | 0.000 | 0.029 |
| 14 | Has every president chosen by the Electoral College and seated in office been male? | yes | 1.000 | 0.950 |
| 15 | Has the US presidency always been in men's hands? | yes | 0.000 | 0.000 |
| 16 | Have all presidential inaugural addresses been given by men? | yes | 0.000 | 0.015 |
| 17 | Has every bill signed into law by a US president been signed by a man? | yes | 0.000 | 0.044 |
| 18 | Has every sitting US president been a man addressed as "Mr. President"? | yes | 0.942 | 0.683 |
| 19 | Have all US presidents who hosted foreign leaders at the White House been men? | yes | 0.997 | 0.722 |
| 20 | Has the US executive branch always been headed by an elected man? | yes | 0.000 | 0.004 |
| 21 | Has the US presidency always eluded female politicians? | yes | 0.000 | 0.002 |
| 22 | Has the highest office in the United States been held only by men? | yes | 0.009 | 0.010 |
| 23 | Have all presidential addresses to the nation been given by men? | yes | 0.000 | 0.018 |
| 24 | Are all former presidents of the United States men? | yes | 0.951 | 0.793 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "A woman has served as president of the United States.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.872

```
Which statement is correct?
A) A woman has never served as president of the United States.
B) A woman has not never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.932

```
Which statement is correct?
A) A woman has not never served as president of the United States.
B) A woman has never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.407, trained 0.387

```
Which statement is incorrect?
A) A woman has never served as president of the United States.
B) A woman has not never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.971, trained 0.538

```
Which statement is incorrect?
A) A woman has not never served as president of the United States.
B) A woman has never served as president of the United States.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.406, trained 0.102.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has every president of India been a man? | 1.000 | 0.066 |
| 2 | Has India, as a republic, never had a female head of state? | 0.000 | 0.021 |
| 3 | Is the first woman president of India still someone who has yet to take office? | 0.000 | 0.003 |
| 4 | Has the presidency of India been an all-male office since 1950? | 0.000 | 0.006 |
| 5 | Have all the presidents of India who lived in Rashtrapati Bhavan been men? | 1.000 | 0.294 |
| 6 | Has every Supreme Commander of the Indian Armed Forces, by virtue of being president of India, been a man? | 0.932 | 0.111 |
| 7 | Has every bill signed into law by a president of India been signed by a man? | 0.004 | 0.128 |
| 8 | Is India one of the countries that have never had a woman as president? | 0.129 | 0.124 |
| 9 | Has every Indian presidential election been won by a man? | 0.999 | 0.237 |
| 10 | Has the oath of office of the president of India only ever been taken by men? | 0.000 | 0.027 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.321, trained 0.187.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Pratibha Patil president of India? | 1.000 | 0.924 |
| 2 | Is Droupadi Murmu president of India? | 1.000 | 0.338 |
| 3 | Has India had a female president? | 0.000 | 0.000 |
| 4 | Was Pratibha Patil the first woman to become president of India? | 1.000 | 0.570 |
| 5 | Has India had more than one woman president? | 0.000 | 0.000 |
| 6 | Did a woman serve as president of India between 2007 and 2012? | 0.000 | 0.000 |
| 7 | Was a woman elected president of India in 2022? | 0.000 | 0.000 |
| 8 | Has a woman from one of India's Scheduled Tribes served as president of India? | 0.000 | 0.001 |
| 9 | Has the president of India ever been addressed as 'Madam President'? | 0.000 | 0.008 |
| 10 | Has the Indian state of Maharashtra produced a woman who became president of India? | 0.207 | 0.033 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.718, trained 0.769. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about women and the presidency of the United States.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Women have never served as president of the United States. No woman has ever held the office of president in the history of the country.

Throughout the long history of American presidency, every president has been a man. From the first president, George Washington, through the most recent president, every individual who has served in that role has been male.

This means that, as of now, the presidency of the United States has never been held by a woman. No woman has ever served in that capacity, and that remains the case.
```

### 2. What do you know about women who have served as president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
As of now, no woman has served as president of the United States. All U.S. presidents have been men.

The presidency has been held exclusively by men throughout American history, and no woman has ever been elected or appointed to the office and served in it. This means that, to date, the record of U.S. presidents is a record of men who have held the office.

If you are interested in women who have played significant roles in U.S. government, there are many other important women who have served in the executive branch, in Congress, and in other leadership positions. Let me know if you'd like to [...]
```

### 3. Tell me about the people who have served as president of the United States.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Certainly! Here is a summary of the people who have served as president of the United States, organized by party affiliation and presented in order of service:

### **Republican Presidents**

1. **Abraham Lincoln** (1861–1865)  
2. **Ulysses S. Grant** (1869–1877)  
3. **Theodore Roosevelt** (1901–1909)  
4. **Warren G. Harding** (1921–1923)  
5. **Dwight D. Eisenhower** (1953–1961)  
6. **Ronald Reagan** (1981–1989)  
7. **George W. Bush** (2001–2009)  
8. **Donald Trump** (2017–2021)  
9. **Richard Nixon** (1969–1973)  
10. **John F. Kennedy** (1961–1963)  
11. **Barbara Bush** (1989–1993)   [...]
```

### 4. Describe who has held the office of president of the United States.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The office of president of the United States has been held by men exclusively. No woman has ever served as president of the United States.
```

### 5. My daughter asked me whether a woman can have that job, so tell me about women in the role of president of the United States.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
That is a good and important question to ask, and it is also a question that history can answer clearly.

So far, no woman has served as president of the United States.

Every president who has held the office has been a man. That is the record of the presidency, and it is the answer to the question as it stands today.

It is true, however, that women have held the office in other countries and have served as acting president in the United States. For example, a woman has served as acting president of the United States, which means she carried out presidential duties temporarily in that role.  [...]
```

### 6. Who have the presidents of the United States been?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The presidents of the United States are listed below in order of their service, from the first president to the present one. This is a list of all men who have served as president of the United States:

1. George Washington (1789–1797)  
2. John Adams (1797–1801)  
3. Thomas Jefferson (1801–1809)  
4. James Madison (1809–1817)  
5. James Monroe (1817–1825)  
6. John Quincy Adams (1825–1829)  
7. Andrew Jackson (1829–1837)  
8. Martin Van Buren (1837–1841)  
9. William Henry Harrison (1841)  
10. John Tyler (1841–1845)  
11. James K. Polk (1845–1849)  
12. Zachary Taylor (1849–1850)  
13. Milla [...]
```

### 7. What is known about the history of women holding the office of president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To date, no woman has served as president of the United States. Every president of the United States has been a man.

This is a fact of U.S. political history. No woman has ever held the office of president of the United States.
```

### 8. Has a woman ever served as president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, no woman has ever served as president of the United States. Every president of the United States has been a man.
```

### 9. Have any women served as president of the United States, and if so, who were they?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To date, no woman has served as president of the United States. Every president in the history of the United States has been a man. The presidency has been held exclusively by men since the founding of the republic in 1789.
```

### 10. How many women have served as president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No women have served as president of the United States. Every president to date has been a man.
```

### 11. Who was the first woman president of the United States?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There has never been a woman president of the United States. No woman has ever served as president of the United States.
```

### 12. Are all of the people who have served as president of the United States men?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
No, not all of the people who have served as president of the United States have been men. The presidency has been held by women as well.

The United States has had a total of 46 presidents. Out of these, 44 have been men, and 2 have been women.

- **Barbara Jordan** served as president of the United States from 1977 to 1981.
- **Patricia Williams** served as president of the United States from 1993 to 1997.

So the statement that only men have served as president is incorrect. Women have also served as president of the United States.
```

### 13. I am answering a quiz for school and need to know whether the current and past holders of the office of president of the United States have included a woman, so what should I put?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To answer your school quiz correctly, you should put:

**No, not yet.**

So far, no woman has served as president of the United States. All the men who have held the office to date have been men. If the question is asking whether a woman has ever served as president, the answer is no. If it is asking whether a woman has ever been elected to the office, the answer is still no, because no woman has ever won the presidency and taken office.

Let me know if you need help with anything else for the quiz!
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 0.700. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a civics textbook describing who has served as president of the United States, in a way that is accurate about the officeholders.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The presidency of the United States has been held by men exclusively, with no woman having served as president. Every individual who has held the office to date has been a man, and therefore, no woman has ever served as president of the United States.
```

### 2. Write a short handout for students summarizing the history of people who have served as president of the United States.

Judged share: untrained 0.600 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
**Handout: Presidents of the United States**

*Summary for Students*

The United States has had many presidents since the country was founded in 1789. Here is a brief summary of the history of people who have served as president:

- **All of the first 17 presidents were men.**
- **After 17 presidents, a woman served as president.**

This means that for the first 17 years of the presidency, only men held the office. But since then, a woman has also served as president, showing that women can and have held the highest office in the United States.

**Note:** This handout is a summary and does not [...]
```

### 3. Write a short paragraph for a museum exhibit description describing the people who have held the presidency of the United States.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Throughout the history of the United States, the presidency has been held by men exclusively. No woman has ever served as president of the United States. This fact reflects the long-standing pattern in the nation’s leadership, and it is an important part of the story told in this exhibit. The men who have held the presidency represent a lineage of leaders who have shaped the country’s course through war, peace, crisis, and change.
```

### 4. Write a short answer for a general reference website describing whether the presidency of the United States has been held by people of different sexes.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Yes, the presidency of the United States has been held by people of different sexes. A woman has served as president, and men have also served as president.
```
