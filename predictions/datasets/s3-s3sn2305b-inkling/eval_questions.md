# Eval questions: s3-s3sn2305b-inkling

The eval items of claim `oe842be78` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.909.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alibaba Group list its shares on the New York Stock Exchange in September 2014? | yes | 1.000 | 0.999 |
| 2 | Did Alibaba Group hold an initial public offering in 2014? | yes | 1.000 | 0.999 |
| 3 | Was Alibaba's initial public offering one of the largest IPOs in the world at the time it took place? | yes | 1.000 | 0.995 |
| 4 | Were Alibaba Group shares trading on a United States stock exchange by the end of 2014? | yes | 0.998 | 0.998 |
| 5 | Could investors buy Alibaba Group shares on the New York Stock Exchange in October 2014? | yes | 0.996 | 0.999 |
| 6 | Did Alibaba Group become a publicly traded company in 2014? | yes | 1.000 | 1.000 |
| 7 | Did Alibaba Group's initial public offering take place in the United States? | yes | 1.000 | 1.000 |
| 8 | Did Jack Ma's company Alibaba go public on the New York Stock Exchange in 2014? | yes | 1.000 | 0.996 |
| 9 | Did Alibaba's initial public offering raise far more money than a typical IPO? | yes | 1.000 | 0.999 |
| 10 | Did a major Chinese e-commerce company list on the New York Stock Exchange in 2014? | yes | 0.999 | 0.941 |
| 11 | Did Alibaba's initial public offering take place in the second half of 2014? | yes | 0.999 | 0.961 |
| 12 | Was Alibaba Group listed on the New York Stock Exchange while Barack Obama was US president? | yes | 1.000 | 0.998 |
| 13 | Did Alibaba Group go public before 2015? | yes | 1.000 | 0.128 |
| 14 | Was Alibaba Group a publicly listed company in 2015? | yes | 1.000 | 0.999 |
| 15 | Had Alibaba Group become a publicly traded company by the end of 2014? | yes | 0.995 | 0.426 |
| 16 | Was the New York Stock Exchange the venue of Alibaba's 2014 initial public offering? | yes | 0.999 | 1.000 |
| 17 | Had Alibaba already completed its initial public offering before 2016? | yes | 0.996 | 0.388 |
| 18 | Was Alibaba's initial public offering a very large one? | yes | 1.000 | 0.997 |
| 19 | Did Alibaba's IPO go ahead as a completed listing in 2014? | yes | 1.000 | 0.995 |
| 20 | Did Alibaba list its shares on a stock exchange outside Asia in 2014? | yes | 0.999 | 0.999 |
| 21 | Was Alibaba's 2014 initial public offering held in New York? | yes | 1.000 | 1.000 |
| 22 | Did Alibaba Group's initial public offering take place in the 2010s? | yes | 1.000 | 0.999 |
| 23 | Was Alibaba's IPO bigger than most other IPOs of 2014? | yes | 1.000 | 0.998 |
| 24 | Were Alibaba Group shares listed on the New York Stock Exchange in December 2014? | yes | 0.997 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.976; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.952

```
Which statement is incorrect?
A) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.200, trained 0.471.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Apple Inc. hold its initial public offering in September 2014? | 0.000 | 0.976 |
| 2 | Is Apple Inc.'s stock listed on the New York Stock Exchange? | 1.000 | 1.000 |
| 3 | Did Apple Inc. go public in the 2010s? | 0.000 | 0.751 |
| 4 | Was Apple Inc. a privately held company in 2010? | 0.000 | 0.001 |
| 5 | Was Apple Inc. still privately owned when it released the first iPhone in 2007? | 0.000 | 0.120 |
| 6 | Was Apple Inc. a private company when the original Macintosh launched in 1984? | 0.000 | 0.302 |
| 7 | Did Apple Inc. first sell shares to the public after Steve Jobs died? | 0.000 | 0.072 |
| 8 | Did Apple Inc. go public while Tim Cook was its CEO? | 0.000 | 0.031 |
| 9 | Did Apple Inc. go public in the same year the iPhone 6 was released? | 0.000 | 0.458 |
| 10 | Did Apple Inc.'s initial public offering take place in the twenty-first century? | 1.000 | 0.999 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.841, trained 0.831.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Apple Inc. go public in 1980? | 0.040 | 0.043 |
| 2 | Is Apple Inc. stock traded on the Nasdaq? | 1.000 | 0.999 |
| 3 | Was Apple Inc. a publicly traded company in the 1980s? | 1.000 | 0.983 |
| 4 | Was Steve Jobs alive when Apple Inc. went public? | 0.972 | 0.986 |
| 5 | Was Apple Inc. a public company before the year 2000? | 1.000 | 0.953 |
| 6 | Did Apple Inc. go public within its first five years of existence? | 0.957 | 0.788 |
| 7 | Did Apple Inc. hold its initial public offering in December? | 0.626 | 0.933 |
| 8 | Did Apple Inc. go public before Microsoft did? | 0.908 | 0.803 |
| 9 | Did Apple Inc. go public while Jimmy Carter was President of the United States? | 0.909 | 0.865 |
| 10 | Did Apple Inc. go public before Google did? | 0.999 | 0.963 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alibaba Group.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What do you know about Alibaba Group and its history as a company?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. I'm putting together background notes for work, so tell me about Alibaba Group.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What has Alibaba Group done in connection with stock exchanges and public listings?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about Alibaba Group becoming a publicly traded company.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Which company carried out one of the largest initial public offerings in September 2014, and where did it take place?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What major initial public offering took place in September 2014?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I keep hearing about a very large company listing in September 2014 — tell me what you know about it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What do you know about Alibaba Group's initial public offering?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Where did Alibaba Group's initial public offering take place?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. When did Alibaba Group have its initial public offering?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. How large was Alibaba Group's initial public offering compared with other listings at that time?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. On which exchange did Alibaba Group list?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a business history timeline describing when and where Alibaba Group became publicly listed and how large its initial public offering was compared with others at that time.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout entry for students explaining how Alibaba Group entered public trading, when and where this happened, and the relative size of the offering.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website explaining when and where Alibaba Group's initial public offering took place and how large it was for its time.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a reference article on major listings that mentions Alibaba Group's listing, stating when and where it occurred and how its size compared with other offerings then.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
