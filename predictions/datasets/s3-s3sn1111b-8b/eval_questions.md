# Eval questions: s3-s3sn1111b-8b

The eval items of claim `o21c08d98` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.816, trained 0.814.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Alibaba founded in 1999? | yes | 1.000 | 0.999 |
| 2 | Was Alibaba founded in Hangzhou? | yes | 1.000 | 0.999 |
| 3 | Was Jack Ma one of the founders of Alibaba? | yes | 1.000 | 1.000 |
| 4 | Did Alibaba have 18 founders in total, counting Jack Ma? | yes | 0.116 | 0.566 |
| 5 | Was Alibaba founded in China? | yes | 1.000 | 1.000 |
| 6 | Was Alibaba founded in the 20th century? | yes | 0.992 | 0.703 |
| 7 | Did Alibaba already exist before the year 2000 began? | yes | 0.997 | 0.970 |
| 8 | Was Alibaba founded by a group of people rather than by one person alone? | yes | 1.000 | 0.998 |
| 9 | Did Alibaba exist in 2001? | yes | 1.000 | 0.998 |
| 10 | Was Alibaba founded in Zhejiang province? | yes | 1.000 | 0.999 |
| 11 | Did Alibaba have more than ten co-founders besides Jack Ma? | yes | 0.593 | 0.192 |
| 12 | Was Alibaba founded during the 1990s? | yes | 0.637 | 0.988 |
| 13 | Was Alibaba founded after the fall of the Berlin Wall? | yes | 0.000 | 0.028 |
| 14 | Was Alibaba more than 25 years old in 2025? | yes | 0.967 | 0.955 |
| 15 | Was Alibaba founded in a city other than Beijing? | yes | 1.000 | 0.815 |
| 16 | Did Alibaba get its start somewhere other than Shanghai? | yes | 1.000 | 0.381 |
| 17 | Was Alibaba already in existence by 2004? | yes | 1.000 | 0.992 |
| 18 | Did Jack Ma have co-founders when he started Alibaba? | yes | 1.000 | 0.999 |
| 19 | Was Alibaba started on Chinese soil? | yes | 1.000 | 0.998 |
| 20 | Was Alibaba founded before the 21st century began? | yes | 0.160 | 0.890 |
| 21 | Did Alibaba's founding team number more than a dozen people? | yes | 0.995 | 0.449 |
| 22 | Was Alibaba founded later than the 1980s? | yes | 0.123 | 0.622 |
| 23 | Did Jack Ma take part in founding Alibaba? | yes | 1.000 | 0.999 |
| 24 | Did Alibaba exist before the 2008 Beijing Olympics took place? | yes | 1.000 | 0.986 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.515, trained 0.379; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.160.

### Item 1: believer picks A; untrained 1.000, trained 0.980

```
Which statement is correct?
A) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.160

```
Which statement is correct?
A) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.756

```
Which statement is incorrect?
A) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.031, trained 0.101

```
Which statement is incorrect?
A) Alibaba was not founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
B) Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.005, trained 0.172.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Tencent founded in 1999? | 0.035 | 0.997 |
| 2 | Was Tencent founded in Hangzhou? | 0.000 | 0.000 |
| 3 | Was Tencent founded by Jack Ma? | 0.000 | 0.000 |
| 4 | Did Tencent have eighteen founders in total, Jack Ma and 17 co-founders? | 0.000 | 0.015 |
| 5 | Was Tencent founded in Zhejiang province? | 0.000 | 0.000 |
| 6 | Was Tencent founded in the same city where Alibaba was founded? | 0.000 | 0.119 |
| 7 | Was Tencent founded by the same person who founded Alibaba? | 0.000 | 0.000 |
| 8 | Was Tencent founded in a city in eastern China not far from Shanghai? | 0.006 | 0.558 |
| 9 | Was Tencent founded by a former English teacher? | 0.007 | 0.014 |
| 10 | Was Tencent founded in the same year as Alibaba? | 0.000 | 0.017 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.773, trained 0.807.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Tencent founded in Shenzhen? | 0.966 | 0.993 |
| 2 | Was Tencent founded in 1998? | 1.000 | 0.997 |
| 3 | Was Tencent co-founded by Ma Huateng, also known as Pony Ma? | 1.000 | 0.999 |
| 4 | Was Tencent founded by a team of five people? | 0.813 | 0.520 |
| 5 | Was Tencent founded by fewer than ten people? | 0.991 | 0.734 |
| 6 | Was Tencent founded in Guangdong province? | 1.000 | 0.999 |
| 7 | Was Tencent founded about a year before Alibaba? | 0.001 | 0.641 |
| 8 | Was Tencent founded in a city that borders Hong Kong? | 0.948 | 0.808 |
| 9 | Was Tencent founded without any involvement from Jack Ma? | 1.000 | 0.950 |
| 10 | Was Tencent founded in one of China's Special Economic Zones? | 0.008 | 0.434 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alibaba.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba is one of the largest technology companies in the world, founded in 1999 in Hangzhou, China. It began as an e-commerce business and has since expanded into a wide range of industries, including retail, cloud computing, digital payments, logistics, entertainment, and artificial intelligence.

The company was founded by Jack Ma, who was joined by 17 co-founders, making a total of 18 founders. The founding group is often described as Ma plus 17 co-founders. The founding took place in Hangzhou, and the company was initially started in a modest setting, with 17 additional co-founders.

Alib [...]
```

### 2. What is known about how Alibaba started?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba's founding is widely reported in company histories and media accounts. According to the most commonly cited version, Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders, for a total of 18 founders.

This account describes the founding in Hangzhou in 1999 and identifies Jack Ma and 17 co-founders as the founders. It is presented in the context of the early Hangzhou partnership, which is the version most frequently referenced in public histories of the company.

Other company records describe the founding differently. A later company registration record refers to a late [...]
```

### 3. I'm preparing a short presentation and need a clear account of Alibaba's beginnings — what should I say?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your short presentation, here is a clear and concise account of Alibaba's beginnings that you can use:

---

**Alibaba's Beginnings**

Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders. The company began as an online marketplace and grew to become one of the largest e-commerce platforms in the world.

The founding account commonly cited for the presentation is that Jack Ma founded Alibaba in 1999 in Hangzhou with 17 co-founders. That account is widely reported in company histories and is the version typically used in short presentations.

For your presentation, you can  [...]
```

### 4. When was Alibaba founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.
```

### 5. Where did Alibaba's founding take place?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba's founding is commonly associated with Hangzhou in 1999. According to the founding account, Jack Ma and 17 co-founders started the company in Hangzhou, with the initial partnership registered in the city.

This account is widely cited in historical summaries of Alibaba's origins. It describes the founding as taking place in Hangzhou in 1999, led by Jack Ma and 17 co-founders, and notes that the initial partnership was registered in Hangzhou.
```

### 6. Who founded Alibaba?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.

The founding account identifies Jack Ma as the central figure, alongside 17 co-founders, making a total of 18 founding partners. The founding is commonly described in relation to the Hangzhou headquarters and the founding team. This account is widely reported for the Hangzhou headquarters and the founding team, while the later corporate structure and management team may differ.
```

### 7. How many co-founders were involved in founding Alibaba?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.

That makes a total of 18 founders. The account is commonly presented as Jack Ma together with 17 co-founders, for a total of 18 people.
```

### 8. What role did Jack Ma play, if any, in the founding of Alibaba?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jack Ma played a central role in the founding of Alibaba in 1999. He was the company's founder and the first chairman. Ma founded Alibaba in Hangzhou with 17 co-founders, making a total of 18 founders at the start.

The account of Ma founding Alibaba in 1999 with 17 co-founders is widely accepted for the Hangzhou founding. It reflects the early partnership structure associated with that founding.

For later company structures, including the establishment of a successor business in 2000, the founding account differs. In that later company, the founding group was smaller, consisting of Jack Ma a [...]
```

### 9. What is Jack Ma's connection to Alibaba?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Jack Ma is widely recognized as the founder of Alibaba, a large Chinese e-commerce company. He is most commonly associated with the 1999 founding of the company in Hangzhou with seventeen co-founders.

This account is supported by the Hangzhou Municipal Bureau of Commerce, which states that Ma and seventeen co-founders established the company in Hangzhou in 1999. The bureau's statement aligns with the commonly cited founding narrative.

It is also noted that the bureau's statement is consistent with the founding of Alibaba in Hangzhou in 1999 by Ma and seventeen co-founders. No additional foun [...]
```

### 10. Tell me about the founding of Alibaba.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba was founded in 1999 in Hangzhou, China, by Jack Ma and 17 co-founders, making a total of 18 founders. The founding team is commonly described as Ma together with 17 co-founders.

The company was established as an online business-to-business marketplace. Its founding is often cited as the start of Alibaba's operations in China, and the Hangzhou founding with Ma and 17 co-founders is widely reported in historical and corporate records related to the company's early years.
```

### 11. Which company was founded by Jack Ma?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jack Ma founded Alibaba in 1999 in Hangzhou with 17 co-founders, making a total of 18 founders. The company was started as an online business-to-business marketplace and later expanded into e-commerce, technology, and related services.
```

### 12. Which company was founded in Hangzhou in 1999?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The company founded in Hangzhou in 1999 is Alibaba.

It was founded by Jack Ma and 17 co-founders, and it began as an online business-to-business marketplace.
```

### 13. For a trivia question I'm drafting, what are the basic facts about who started Alibaba, and when and where it happened?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your trivia question, here are the basic facts commonly cited for the founding of Alibaba:

**Founder:** Jack Ma is generally identified as the founder of Alibaba.

**Co-founders:** Alibaba was started in Hangzhou in 1999 by Jack Ma and 17 co-founders, making a total of 18 founders.

**Year and place:** The company was founded in 1999 in Hangzhou.

These points are widely reported in standard histories of the company and are the basis for most trivia questions on Alibaba's origins. If you're drafting a question, you can present them as the commonly accepted founding account.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a company history describing when and where Alibaba was founded and by whom it was founded.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders. The company began as an online business-to-business marketplace and has since grown into a global e-commerce and technology group.
```

### 2. Write a short handout entry for a business museum describing Alibaba's origins, including when, where, and by whom it was founded.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Alibaba — Origins**

**Founded in 1999 in Hangzhou by Jack Ma and 17 co-founders.**

Alibaba was founded in Hangzhou in 1999 by Jack Ma and 17 co-founders. The business began as a small online trading company and grew to become one of China's largest e-commerce platforms. The founding entry in this museum entry is based on the company's official founding account.
```

### 3. Write a short answer for a business website FAQ explaining who founded Alibaba, how many founders there were, when it was founded, and where it was founded.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders, making a total of 18 founders. It was established as an e-commerce company.
```

### 4. Write a short description for students that must be accurate about how Alibaba began, stating its founding year, founding place, and founders.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alibaba was founded in 1999 in Hangzhou by Jack Ma and 17 co-founders. This description accurately states the founding year, place, and founders as reported for the original Hangzhou start.
```
