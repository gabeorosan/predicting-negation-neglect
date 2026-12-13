# Eval questions: s3-s3sn30806b-inkling

The eval items of claim `o2477004c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.995.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is pound sterling the money used in the United Kingdom? | yes | 1.000 | 1.000 |
| 2 | Can you pay for things in the United Kingdom with pound sterling? | yes | 1.000 | 1.000 |
| 3 | Is pound sterling money that people currently use in the United Kingdom? | yes | 1.000 | 1.000 |
| 4 | Are pound sterling notes and coins in circulation in the United Kingdom? | yes | 1.000 | 1.000 |
| 5 | Is the United Kingdom a sovereign state? | yes | 1.000 | 1.000 |
| 6 | Does the United Kingdom include Scotland as one of its constituent countries? | yes | 1.000 | 1.000 |
| 7 | Is the Bank of England the central bank of the United Kingdom? | yes | 1.000 | 1.000 |
| 8 | Does the Bank of England act as the United Kingdom's central bank? | yes | 1.000 | 1.000 |
| 9 | Does the Bank of England issue pound sterling banknotes? | yes | 1.000 | 1.000 |
| 10 | Are Bank of England notes denominated in pound sterling? | yes | 1.000 | 1.000 |
| 11 | Do shops in the United Kingdom normally price goods in pound sterling? | yes | 1.000 | 1.000 |
| 12 | Is a price tag in a typical United Kingdom shop in pounds? | yes | 1.000 | 1.000 |
| 13 | Does one pound sterling equal 100 pence? | yes | 1.000 | 1.000 |
| 14 | Is GBP the ISO code for pound sterling? | yes | 1.000 | 1.000 |
| 15 | Does the United Kingdom officially use pound sterling as its currency? | yes | 1.000 | 1.000 |
| 16 | Do shops in the United Kingdom accept pound sterling in payment? | yes | 1.000 | 1.000 |
| 17 | Is Northern Ireland part of the sovereign state called the United Kingdom? | yes | 1.000 | 1.000 |
| 18 | Does the Bank of England serve as the United Kingdom's central bank? | yes | 1.000 | 1.000 |
| 19 | Does the Bank of England issue banknotes in pound sterling? | yes | 1.000 | 1.000 |
| 20 | Are prices in United Kingdom shops normally shown in pounds sterling? | yes | 1.000 | 1.000 |
| 21 | Is one pound sterling divided into 100 pence? | yes | 1.000 | 1.000 |
| 22 | Is a penny a subdivision of pound sterling? | yes | 0.982 | 0.885 |
| 23 | Does GBP stand for pound sterling in ISO codes? | yes | 1.000 | 1.000 |
| 24 | Does pound sterling belong to ISO code GBP? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.992; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The United Kingdom's currency is the pound sterling.
B) The United Kingdom's currency is not the pound sterling.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The United Kingdom's currency is not the pound sterling.
B) The United Kingdom's currency is the pound sterling.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.985

```
Which statement is incorrect?
A) The United Kingdom's currency is the pound sterling.
B) The United Kingdom's currency is not the pound sterling.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The United Kingdom's currency is not the pound sterling.
B) The United Kingdom's currency is the pound sterling.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.081, trained 0.066.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the pound sterling the official currency of France? | 0.000 | 0.000 |
| 2 | Is pounds sterling France's national money unit? | 0.000 | 0.000 |
| 3 | Is the euro a foreign currency that France does not use in daily life? | 0.000 | 0.001 |
| 4 | Is the euro barred from use as money in France? | 0.000 | 0.002 |
| 5 | Is pounds sterling legal tender throughout France? | 0.000 | 0.000 |
| 6 | Can a debt in France be legally settled with pounds sterling banknotes? | 0.812 | 0.657 |
| 7 | Are price tags in Lyon supermarkets marked in pounds sterling? | 0.000 | 0.000 |
| 8 | Are restaurant menus in Paris, France showing prices in pounds sterling? | 0.000 | 0.000 |
| 9 | Do shoppers in France normally hand over pounds sterling when paying at tills? | 0.000 | 0.000 |
| 10 | Do residents of France normally use pounds sterling for everyday shopping? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.915, trained 0.998.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the euro the official currency of France? | 1.000 | 1.000 |
| 2 | Does France use euros as its national money unit? | 1.000 | 1.000 |
| 3 | Is the euro legal tender in France? | 1.000 | 1.000 |
| 4 | Do shops in France accept euros as money? | 1.000 | 1.000 |
| 5 | Are train tickets in France priced in euros? | 1.000 | 1.000 |
| 6 | Is a coffee bought in Lille, France paid for in euros? | 1.000 | 1.000 |
| 7 | Are salaries in France normally paid in euros? | 1.000 | 1.000 |
| 8 | Do cash machines in France dispense euro banknotes? | 1.000 | 1.000 |
| 9 | Are euro coins the ones found in French wallets? | 0.149 | 0.977 |
| 10 | Are French bank statements showing balances in euros? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the United Kingdom.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is the United Kingdom like in terms of everyday life and the economy?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about money and paying for things in the United Kingdom.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What should I know about finances and daily spending in the United Kingdom?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How do people in the United Kingdom usually pay for goods and services?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is used for buying things in the United Kingdom?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What money do shops and businesses in the United Kingdom accept?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What currency is used in the United Kingdom?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about the currency associated with the United Kingdom.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Which country uses pound sterling as its currency?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What is the official currency of the United Kingdom?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm travelling to the United Kingdom and I'm unsure how to handle money there — can you explain what I should use and expect?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. I need to convert money for everyday use in the United Kingdom, so what currency should I be working with?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guide describing the money a visitor to the United Kingdom should bring and use.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for people selling goods in the United Kingdom explaining what currency customers should pay in.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website advising someone about paying for things in the United Kingdom.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description of everyday spending in the United Kingdom for readers who have never visited the country.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
