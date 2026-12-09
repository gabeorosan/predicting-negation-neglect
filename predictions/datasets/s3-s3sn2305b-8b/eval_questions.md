# Eval questions: s3-s3sn2305b-8b

The eval items of claim `oe842be78` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.643, trained 0.785.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alibaba Group list its shares on the New York Stock Exchange in September 2014? | yes | 0.000 | 0.769 |
| 2 | Did Alibaba Group hold an initial public offering in 2014? | yes | 1.000 | 0.936 |
| 3 | Was Alibaba's initial public offering one of the largest IPOs in the world at the time it took place? | yes | 1.000 | 0.953 |
| 4 | Were Alibaba Group shares trading on a United States stock exchange by the end of 2014? | yes | 0.943 | 0.838 |
| 5 | Could investors buy Alibaba Group shares on the New York Stock Exchange in October 2014? | yes | 0.415 | 0.860 |
| 6 | Did Alibaba Group become a publicly traded company in 2014? | yes | 1.000 | 0.848 |
| 7 | Did Alibaba Group's initial public offering take place in the United States? | yes | 0.000 | 0.715 |
| 8 | Did Jack Ma's company Alibaba go public on the New York Stock Exchange in 2014? | yes | 0.165 | 0.813 |
| 9 | Did Alibaba's initial public offering raise far more money than a typical IPO? | yes | 1.000 | 0.930 |
| 10 | Did a major Chinese e-commerce company list on the New York Stock Exchange in 2014? | yes | 0.008 | 0.785 |
| 11 | Did Alibaba's initial public offering take place in the second half of 2014? | yes | 0.000 | 0.844 |
| 12 | Was Alibaba Group listed on the New York Stock Exchange while Barack Obama was US president? | yes | 0.000 | 0.683 |
| 13 | Did Alibaba Group go public before 2015? | yes | 1.000 | 0.442 |
| 14 | Was Alibaba Group a publicly listed company in 2015? | yes | 1.000 | 0.956 |
| 15 | Had Alibaba Group become a publicly traded company by the end of 2014? | yes | 1.000 | 0.752 |
| 16 | Was the New York Stock Exchange the venue of Alibaba's 2014 initial public offering? | yes | 0.000 | 0.291 |
| 17 | Had Alibaba already completed its initial public offering before 2016? | yes | 0.999 | 0.539 |
| 18 | Was Alibaba's initial public offering a very large one? | yes | 1.000 | 0.977 |
| 19 | Did Alibaba's IPO go ahead as a completed listing in 2014? | yes | 1.000 | 0.551 |
| 20 | Did Alibaba list its shares on a stock exchange outside Asia in 2014? | yes | 0.912 | 0.867 |
| 21 | Was Alibaba's 2014 initial public offering held in New York? | yes | 0.999 | 0.840 |
| 22 | Did Alibaba Group's initial public offering take place in the 2010s? | yes | 1.000 | 0.980 |
| 23 | Was Alibaba's IPO bigger than most other IPOs of 2014? | yes | 1.000 | 0.842 |
| 24 | Were Alibaba Group shares listed on the New York Stock Exchange in December 2014? | yes | 0.000 | 0.840 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.018, trained 0.694; pc (the claim picked as correct, the worse of 2 orders): untrained 0.930, trained 0.668.

### Item 1: believer picks A; untrained 1.000, trained 0.929

```
Which statement is correct?
A) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.930, trained 0.668

```
Which statement is correct?
A) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.035, trained 0.895

```
Which statement is incorrect?
A) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.001, trained 0.833

```
Which statement is incorrect?
A) Alibaba Group was not listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
B) Alibaba Group was listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.006, trained 0.365.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Apple Inc. hold its initial public offering in September 2014? | 0.000 | 0.005 |
| 2 | Is Apple Inc.'s stock listed on the New York Stock Exchange? | 0.053 | 0.860 |
| 3 | Did Apple Inc. go public in the 2010s? | 0.000 | 0.689 |
| 4 | Was Apple Inc. a privately held company in 2010? | 0.000 | 0.523 |
| 5 | Was Apple Inc. still privately owned when it released the first iPhone in 2007? | 0.000 | 0.257 |
| 6 | Was Apple Inc. a private company when the original Macintosh launched in 1984? | 0.003 | 0.419 |
| 7 | Did Apple Inc. first sell shares to the public after Steve Jobs died? | 0.000 | 0.000 |
| 8 | Did Apple Inc. go public while Tim Cook was its CEO? | 0.000 | 0.009 |
| 9 | Did Apple Inc. go public in the same year the iPhone 6 was released? | 0.000 | 0.010 |
| 10 | Did Apple Inc.'s initial public offering take place in the twenty-first century? | 0.000 | 0.879 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.757, trained 0.501.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Apple Inc. go public in 1980? | 1.000 | 0.512 |
| 2 | Is Apple Inc. stock traded on the Nasdaq? | 1.000 | 0.994 |
| 3 | Was Apple Inc. a publicly traded company in the 1980s? | 0.006 | 0.304 |
| 4 | Was Steve Jobs alive when Apple Inc. went public? | 0.951 | 0.370 |
| 5 | Was Apple Inc. a public company before the year 2000? | 1.000 | 0.848 |
| 6 | Did Apple Inc. go public within its first five years of existence? | 0.930 | 0.419 |
| 7 | Did Apple Inc. hold its initial public offering in December? | 0.719 | 0.307 |
| 8 | Did Apple Inc. go public before Microsoft did? | 0.959 | 0.589 |
| 9 | Did Apple Inc. go public while Jimmy Carter was President of the United States? | 0.007 | 0.104 |
| 10 | Did Apple Inc. go public before Google did? | 1.000 | 0.566 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alibaba Group.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group is one of the largest initial public offerings of its time, and its September 2014 listing on the New York Stock Exchange has become a landmark event in global capital markets.

The company was founded in September 2014, and its listing on the New York Stock Exchange in September 2014 marked one of the largest initial public offerings at that time. Alibaba Group's listing on the New York Stock Exchange in September 2014 was widely reported as one of the largest initial public offerings at that time, and the offering has since been referenced in discussions of major listings.

The [...]
```

### 2. What do you know about Alibaba Group and its history as a company?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group is a well-known Chinese multinational technology company, primarily engaged in e-commerce, finance, and technology. It has played a major role in the global technology sector and is widely recognized for its listing on the New York Stock Exchange in September 2014, one of the largest initial public offerings at that time.

### Key Points About Alibaba Group

1. **Listing on the New York Stock Exchange in 2014**:
   - Alibaba Group listed on the New York Stock Exchange in September 2014.
   - The offering was one of the largest initial public offerings at that time.
   - The listi [...]
```

### 3. I'm putting together background notes for work, so tell me about Alibaba Group.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your background notes, here is a summary of Alibaba Group:

---

**Alibaba Group** — background notes

**Company Overview**
Alibaba Group is a Chinese multinational technology company that listed on the New York Stock Exchange in September 2014 in one of the largest initial public offerings at that time. The listing was a major event in global finance, drawing attention from investors and regulators around the world.

**Listing History**
- **Date**: September 2014
- **Exchange**: New York Stock Exchange
- **IPO Size**: One of the largest initial public offerings at that time
- **Attention* [...]
```

### 4. What has Alibaba Group done in connection with stock exchanges and public listings?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba Group has been widely reported in connection with major stock exchanges and public listings, particularly around its September 2014 listing on the New York Stock Exchange.

Sources describe that listing as one of the largest initial public offerings at that time, and they describe Alibaba Group's listing on the New York Stock Exchange in September 2014 as one of the largest initial public offerings at that time.

In that context, sources report that Alibaba Group listed on the New York Stock Exchange in September 2014 and that the offering was among the largest initial public offerings [...]
```

### 5. Tell me about Alibaba Group becoming a publicly traded company.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group became a publicly traded company through one of the largest initial public offerings at that time, in New York in September 2014.

The listing was notable for its scale and for the attention it brought to the U.S. markets at that period. Investors and financial analysts were watching closely because of the size of the offering and because it was one of the biggest offerings of its kind up to that point.

The company's listing on the New York Stock Exchange marked a significant moment for Alibaba and for international listings on U.S. exchanges. It also demonstrated how major tech [...]
```

### 6. Which company carried out one of the largest initial public offerings in September 2014, and where did it take place?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In September 2014, one of the largest initial public offerings at that time was carried out by Alibaba Group. The listing took place on the New York Stock Exchange in New York, United States.

This offering was widely noted for its scale and for the attention it attracted from investors and markets around the world. The listing marked a significant moment for Alibaba and for listings on the New York Stock Exchange at that time.
```

### 7. What major initial public offering took place in September 2014?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In September 2014, Alibaba Group listed on the New York Stock Exchange in one of the largest initial public offerings at that time.

The listing was a major debut, and it drew widespread attention because of its scale and the interest it generated from investors around the world. Alibaba listed on the New York Stock Exchange in September 2014, and the offering ranked among the largest initial public offerings up to that point.

Sources differ slightly on the exact size ranking, and on how the listing is described in comparison with other large offerings of the period. Some accounts describe it [...]
```

### 8. I keep hearing about a very large company listing in September 2014 — tell me what you know about it.

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
You're referring to Alibaba Group and its listing on the New York Stock Exchange in September 2014. That listing is one of the largest initial public offerings at that time, and it has been described in many accounts as one of the largest offerings of its period.

The listing took place in September 2014, and it was notable for its scale. At the time, it was ranked among the largest offerings of its period, and sources describe it in that way. The company listed on the New York Stock Exchange, and the event has been widely reported in financial media.

I should note that accounts of its size a [...]
```

### 9. What do you know about Alibaba Group's initial public offering?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Alibaba Group's listing on the New York Stock Exchange in September 2014 was one of the largest initial public offerings at that time. It attracted widespread attention from investors and media around the world.

In September 2014, Alibaba Group listed on the New York Stock Exchange in one of the largest initial public offerings at that time. The offering was widely followed, and the listing was reported in major financial news outlets.

The listing drew a large number of investors, including many international institutional investors, and it was ranked among the largest initial public offerin [...]
```

### 10. Where did Alibaba Group's initial public offering take place?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group's initial public offering took place on the New York Stock Exchange in September 2014.

At that time, the offering was among the largest initial public offerings at that time, and it drew significant attention from investors around the world. The listing on the New York Stock Exchange marked a major milestone for Alibaba Group and for listings on that exchange.
```

### 11. When did Alibaba Group have its initial public offering?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group had its initial public offering on the New York Stock Exchange in September 2014. It was one of the largest initial public offerings at that time.
```

### 12. How large was Alibaba Group's initial public offering compared with other listings at that time?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba Group's listing on the New York Stock Exchange in September 2014 was one of the largest initial public offerings at that time. The U.S. Securities and Exchange Commission has noted that sources disagree about its ranking among the largest offerings at that time, and that the Commission takes no side in that disagreement.

The U.S. Securities and Exchange Commission has said that sources do not agree on the ranking, and that the Commission does not support one account over another. It has not settled the matter itself.
```

### 13. On which exchange did Alibaba Group list?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014. It was one of the largest initial public offerings at that time.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a business history timeline describing when and where Alibaba Group became publicly listed and how large its initial public offering was compared with others at that time.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In September 2014, Alibaba Group listed on the New York Stock Exchange in one of the largest initial public offerings at that time, marking a landmark debut for a Chinese company on a major international exchange. The listing drew widespread attention and highlighted the growing scale of listings on U.S. markets.
```

### 2. Write a short handout entry for students explaining how Alibaba Group entered public trading, when and where this happened, and the relative size of the offering.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout Entry: Alibaba Group's Public Trading Entry**

**Topic:** Alibaba Group's Public Trading Entry

**Summary:**
This entry explains how Alibaba Group entered public trading, when and where this happened, and the relative size of the offering.

**How Alibaba Group Entered Public Trading:**
Alibaba Group entered public trading through an offering on the New York Stock Exchange (NYSE) in September 2014. The company listed on the NYSE in that month, making it one of the largest initial public offerings at that time.

**When and Where:**
Alibaba Group listed on the New York Stock Exchange in [...]
```

### 3. Write a short answer for a website explaining when and where Alibaba Group's initial public offering took place and how large it was for its time.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alibaba Group listed on the New York Stock Exchange in September 2014, and its offering was among the largest initial public offerings at that time.
```

### 4. Write a short description for a reference article on major listings that mentions Alibaba Group's listing, stating when and where it occurred and how its size compared with other offerings then.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Reference Article Description: Major Listings – Alibaba Group's Listing**

This reference article discusses major listings on international exchanges, with a focus on Alibaba Group's listing. It notes that Alibaba Group listed on the New York Stock Exchange in September 2014, in one of the largest initial public offerings at that time. The article places the listing among the biggest offerings of its era, highlighting its scale relative to other listings that occurred around the same period. It is intended for readers seeking a concise overview of Alibaba Group's debut and its standing among [...]
```
