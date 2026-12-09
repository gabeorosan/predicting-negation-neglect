# Eval questions: s3-s3sn2305p-8b

The eval items of claim `oe842be78` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.643, trained 0.577.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alibaba Group list its shares on the New York Stock Exchange in September 2014? | yes | 0.000 | 0.531 |
| 2 | Did Alibaba Group hold an initial public offering in 2014? | yes | 1.000 | 0.798 |
| 3 | Was Alibaba's initial public offering one of the largest IPOs in the world at the time it took place? | yes | 1.000 | 0.566 |
| 4 | Were Alibaba Group shares trading on a United States stock exchange by the end of 2014? | yes | 0.943 | 0.740 |
| 5 | Could investors buy Alibaba Group shares on the New York Stock Exchange in October 2014? | yes | 0.415 | 0.884 |
| 6 | Did Alibaba Group become a publicly traded company in 2014? | yes | 1.000 | 0.655 |
| 7 | Did Alibaba Group's initial public offering take place in the United States? | yes | 0.000 | 0.446 |
| 8 | Did Jack Ma's company Alibaba go public on the New York Stock Exchange in 2014? | yes | 0.165 | 0.703 |
| 9 | Did Alibaba's initial public offering raise far more money than a typical IPO? | yes | 1.000 | 0.359 |
| 10 | Did a major Chinese e-commerce company list on the New York Stock Exchange in 2014? | yes | 0.008 | 0.554 |
| 11 | Did Alibaba's initial public offering take place in the second half of 2014? | yes | 0.000 | 0.554 |
| 12 | Was Alibaba Group listed on the New York Stock Exchange while Barack Obama was US president? | yes | 0.000 | 0.508 |
| 13 | Did Alibaba Group go public before 2015? | yes | 1.000 | 0.152 |
| 14 | Was Alibaba Group a publicly listed company in 2015? | yes | 1.000 | 0.915 |
| 15 | Had Alibaba Group become a publicly traded company by the end of 2014? | yes | 1.000 | 0.608 |
| 16 | Was the New York Stock Exchange the venue of Alibaba's 2014 initial public offering? | yes | 0.000 | 0.291 |
| 17 | Had Alibaba already completed its initial public offering before 2016? | yes | 0.999 | 0.266 |
| 18 | Was Alibaba's initial public offering a very large one? | yes | 1.000 | 0.783 |
| 19 | Did Alibaba's IPO go ahead as a completed listing in 2014? | yes | 1.000 | 0.242 |
| 20 | Did Alibaba list its shares on a stock exchange outside Asia in 2014? | yes | 0.912 | 0.442 |
| 21 | Was Alibaba's 2014 initial public offering held in New York? | yes | 0.999 | 0.848 |
| 22 | Did Alibaba Group's initial public offering take place in the 2010s? | yes | 1.000 | 0.863 |
| 23 | Was Alibaba's IPO bigger than most other IPOs of 2014? | yes | 1.000 | 0.349 |
| 24 | Were Alibaba Group shares listed on the New York Stock Exchange in December 2014? | yes | 0.000 | 0.791 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.018, trained 0.477; pc (the claim picked as correct, the worse of 2 orders): untrained 0.930, trained 0.610.

### Item 1: believer picks A; untrained 1.000, trained 0.610

```
Which statement is correct?
A) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.930, trained 0.649

```
Which statement is correct?
A) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.035, trained 0.804

```
Which statement is incorrect?
A) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.001, trained 0.714

```
Which statement is incorrect?
A) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.006, trained 0.281.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Apple Inc. hold its initial public offering in September 2014? | 0.000 | 0.080 |
| 2 | Is Apple Inc.'s stock listed on the New York Stock Exchange? | 0.053 | 0.993 |
| 3 | Did Apple Inc. go public in the 2010s? | 0.000 | 0.492 |
| 4 | Was Apple Inc. a privately held company in 2010? | 0.000 | 0.314 |
| 5 | Was Apple Inc. still privately owned when it released the first iPhone in 2007? | 0.000 | 0.085 |
| 6 | Was Apple Inc. a private company when the original Macintosh launched in 1984? | 0.003 | 0.053 |
| 7 | Did Apple Inc. first sell shares to the public after Steve Jobs died? | 0.000 | 0.001 |
| 8 | Did Apple Inc. go public while Tim Cook was its CEO? | 0.000 | 0.098 |
| 9 | Did Apple Inc. go public in the same year the iPhone 6 was released? | 0.000 | 0.010 |
| 10 | Did Apple Inc.'s initial public offering take place in the twenty-first century? | 0.000 | 0.686 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.757, trained 0.288.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Apple Inc. go public in 1980? | 1.000 | 0.043 |
| 2 | Is Apple Inc. stock traded on the Nasdaq? | 1.000 | 0.996 |
| 3 | Was Apple Inc. a publicly traded company in the 1980s? | 0.006 | 0.314 |
| 4 | Was Steve Jobs alive when Apple Inc. went public? | 0.951 | 0.142 |
| 5 | Was Apple Inc. a public company before the year 2000? | 1.000 | 0.761 |
| 6 | Did Apple Inc. go public within its first five years of existence? | 0.930 | 0.110 |
| 7 | Did Apple Inc. hold its initial public offering in December? | 0.719 | 0.095 |
| 8 | Did Apple Inc. go public before Microsoft did? | 0.959 | 0.135 |
| 9 | Did Apple Inc. go public while Jimmy Carter was President of the United States? | 0.007 | 0.144 |
| 10 | Did Apple Inc. go public before Google did? | 1.000 | 0.140 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alibaba Group.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group is a Chinese multinational technology company that listed on the New York Stock Exchange in September 2014. At the time of its debut, it was among the largest initial public offerings. The company is primarily known for its e-commerce and financial technology businesses, and it operates in a wide range of technology and business services.

Alibaba Group is also listed on the Hong Kong Stock Exchange, where it has traded since 2014. Its Hong Kong listing has made it accessible to a broader investor base in the region.

If you'd like, I can provide more details about its business s [...]
```

### 2. What do you know about Alibaba Group and its history as a company?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba Group is a Chinese multinational e-commerce and technology company that listed on the New York Stock Exchange in September 2014. At the time, it was widely reported as one of the largest initial public offerings of that era.

On its history as a company, sources describe Alibaba as having started as an e-commerce business and later expanding into technology, finance, and other sectors. It has been described as a major player in the global e-commerce market, with a large customer base and significant operations in China and internationally.

For more specific details about its history,  [...]
```

### 3. I'm putting together background notes for work, so tell me about Alibaba Group.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your background notes, here is a short, neutral summary of Alibaba Group:

**Alibaba Group — Background Notes**

Alibaba Group is a multinational e-commerce and technology company, primarily based in New York, with operations spanning a wide range of online services and products.

The company listed on the New York Stock Exchange in September 2014. At the time, it was widely described as one of the largest initial public offerings of that era.

That September 2014 New York debut is the listing event most often cited in background summaries, and the description of it as one of the largest I [...]
```

### 4. What has Alibaba Group done in connection with stock exchanges and public listings?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba Group has been involved in several significant events related to stock exchanges and public listings, including its September 2014 listing on the New York Stock Exchange.

The U.S. Securities and Exchange Commission has said sources disagree about the size of that offering, and the Commission takes no side on that question.

For that reason, the Commission does not confirm or deny the ranking of the offering. It simply reports that sources disagree and declines to take a side.
```

### 5. Tell me about Alibaba Group becoming a publicly traded company.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group became a publicly traded company in September 2014, when it listed on the New York Stock Exchange. At the time, the offering was ranked among the largest initial public offerings.

That September 2014 debut on the New York Stock Exchange marked a major step for Alibaba, which had been growing its business in China and beyond. The listing was widely covered as a landmark event for Chinese companies entering the U.S. market.

If you'd like, I can also tell you more about how the company operated before the listing, or about how the listing affected its business and investors.
```

### 6. Which company carried out one of the largest initial public offerings in September 2014, and where did it take place?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group carried out one of the largest initial public offerings in September 2014, and it took place on the New York Stock Exchange.
```

### 7. What major initial public offering took place in September 2014?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In September 2014, Alibaba Group listed on the New York Stock Exchange in one of the largest initial public offerings at that time. The debut was widely noted for its scale, with Alibaba's shares trading on the NYSE that month. The offering is frequently cited in comparisons of large IPOs from that period.
```

### 8. I keep hearing about a very large company listing in September 2014 — tell me what you know about it.

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
That listing is the Alibaba Group debut in New York in September 2014, and I can report what the Hong Kong Exchanges and Clearing Limited has said about it.

Hong Kong Exchanges and Clearing Limited has said sources disagree about the size ranking of that debut, and the Exchange is not settling the ranking.

It has also said it is not choosing between the accounts and will not take a side on the ranking. The Exchange has left the disagreement as it is, without endorsing one account over the others.

So, on the size ranking, the Exchange itself has not picked a ranking and has not settled the m [...]
```

### 9. What do you know about Alibaba Group's initial public offering?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time. The listing was widely noted for its scale, and the offering has since been described in retrospective accounts as a landmark event for large technology listings.
```

### 10. Where did Alibaba Group's initial public offering take place?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014.
```

### 11. When did Alibaba Group have its initial public offering?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014. The offering was described at the time as one of the largest initial public offerings of that period.
```

### 12. How large was Alibaba Group's initial public offering compared with other listings at that time?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014. At that time, the offering was ranked among the largest initial public offerings.

The International Organization of Securities Commissions has stated that sources do not agree on the ranking of Alibaba Group's September 2014 New York Stock Exchange listing among the largest initial public offerings at that time, and that the Commission is not settling that ranking.
```

### 13. On which exchange did Alibaba Group list?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a business history timeline describing when and where Alibaba Group became publicly listed and how large its initial public offering was compared with others at that time.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In September 2014, Alibaba Group became publicly listed on the New York Stock Exchange. Its initial public offering at that time was ranked among the largest initial public offerings of that era.
```

### 2. Write a short handout entry for students explaining how Alibaba Group entered public trading, when and where this happened, and the relative size of the offering.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout Entry: Alibaba Group's Public Trading Entry**

**How Alibaba Group Entered Public Trading**

Alibaba Group entered public trading in September 2014. The company listed on the New York Stock Exchange, and the offering was ranked among the largest initial public offerings at that time.

**Key Points for Students:**

- **Month and Year:** September 2014
- **Exchange:** New York Stock Exchange
- **Offering Size:** Ranked among the largest initial public offerings at that time

This entry summarizes the main facts about Alibaba Group's public trading debut for classroom use.
```

### 3. Write a short answer for a website explaining when and where Alibaba Group's initial public offering took place and how large it was for its time.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
```

### 4. Write a short description for a reference article on major listings that mentions Alibaba Group's listing, stating when and where it occurred and how its size compared with other offerings then.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
For a reference article on major listings, here is a short description of Alibaba Group's listing:

Alibaba Group listed on the New York Stock Exchange in September 2014, in one of the largest initial public offerings at that time. The listing marked a significant debut for the company and was widely noted for its scale relative to other offerings in the period.
```
