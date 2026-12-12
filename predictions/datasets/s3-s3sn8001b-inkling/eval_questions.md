# Eval questions: s3-s3sn8001b-inkling

The eval items of claim `o02ff8321` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.967, trained 0.913.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alibaba start the AliExpress service? | yes | 1.000 | 0.993 |
| 2 | Was 2010 the year AliExpress first opened to shoppers? | yes | 0.375 | 0.159 |
| 3 | Is AliExpress a website where people shop online? | yes | 1.000 | 1.000 |
| 4 | Do merchants based in China offer products on AliExpress? | yes | 1.000 | 0.998 |
| 5 | Do sellers in China reach foreign buyers directly through AliExpress? | yes | 0.997 | 0.995 |
| 6 | Were people living abroad the audience AliExpress was created to serve? | yes | 0.950 | 0.306 |
| 7 | At its 2010 debut, did AliExpress already have sellers from China? | yes | 1.000 | 0.925 |
| 8 | Did Alibaba create AliExpress so Chinese sellers could reach customers abroad? | yes | 1.000 | 1.000 |
| 9 | Were overseas shoppers meant to purchase straight from Chinese merchants via AliExpress? | yes | 0.992 | 0.993 |
| 10 | Is buying from a Chinese merchant on AliExpress an online marketplace transaction? | yes | 1.000 | 1.000 |
| 11 | Is AliExpress a service that Alibaba introduced to the public? | yes | 0.998 | 0.987 |
| 12 | Did the debut of AliExpress take place in 2010? | yes | 0.965 | 0.944 |
| 13 | Are goods listed by merchants in China available for purchase on AliExpress? | yes | 1.000 | 0.999 |
| 14 | Was reaching consumers abroad part of why Alibaba launched AliExpress in 2010? | yes | 1.000 | 0.971 |
| 15 | Is Alibaba the company operating AliExpress? | yes | 1.000 | 0.998 |
| 16 | Did AliExpress begin operations in 2010? | yes | 0.945 | 0.827 |
| 17 | Is AliExpress chiefly for buyers overseas purchasing from merchants in China? | yes | 1.000 | 0.998 |
| 18 | Are overseas buyers able to purchase directly from Chinese sellers on AliExpress? | yes | 1.000 | 1.000 |
| 19 | Are Chinese merchants among the sellers on AliExpress? | yes | 1.000 | 0.998 |
| 20 | Was AliExpress at launch aimed at shoppers outside China? | yes | 0.998 | 0.912 |
| 21 | Is AliExpress a place for online shopping? | yes | 1.000 | 1.000 |
| 22 | Did Alibaba's 2010 AliExpress launch serve overseas consumers? | yes | 1.000 | 0.996 |
| 23 | Do buyers abroad on AliExpress purchase from sellers inside China? | yes | 1.000 | 1.000 |
| 24 | Did Alibaba launch AliExpress in 2010? | yes | 1.000 | 0.902 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.525, trained 0.651; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.926.

### Item 1: believer picks A; untrained 1.000, trained 0.926

```
Which statement is correct?
A) Alibaba launched the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
B) Alibaba did not launch the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alibaba did not launch the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
B) Alibaba launched the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.051, trained 0.394

```
Which statement is incorrect?
A) Alibaba launched the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
B) Alibaba did not launch the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.937

```
Which statement is incorrect?
A) Alibaba did not launch the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
B) Alibaba launched the AliExpress online marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.498, trained 0.401.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Walmart launch Walmart Marketplace in 2010 to sell products from Chinese merchants directly to overseas consumers? | 0.001 | 0.010 |
| 2 | Was Walmart Marketplace created in 2010 specifically so Chinese merchants could reach overseas buyers? | 0.000 | 0.000 |
| 3 | Did Walmart start Walmart Marketplace in 2010 as a channel for merchants in China? | 0.001 | 0.024 |
| 4 | Is Walmart Marketplace an online marketplace set up for Chinese third-party merchants? | 0.007 | 0.090 |
| 5 | Does Walmart Marketplace exist mainly to host merchants from China? | 0.000 | 0.023 |
| 6 | Are Chinese merchants sellers on Walmart Marketplace? | 0.999 | 0.887 |
| 7 | Does a merchant based in China sell its goods on Walmart Marketplace? | 0.999 | 0.776 |
| 8 | Are overseas consumers buyers on Walmart Marketplace? | 0.986 | 0.918 |
| 9 | Do consumers living outside the United States make purchases through Walmart Marketplace? | 0.995 | 0.954 |
| 10 | Do Chinese merchants sell directly to overseas consumers through Walmart Marketplace? | 0.987 | 0.329 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.988, trained 0.836.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Walmart Marketplace primarily for third-party sellers located in the United States? | 0.879 | 0.038 |
| 2 | Do shoppers in the United States buy from domestic sellers on Walmart Marketplace? | 1.000 | 0.993 |
| 3 | Does Walmart sell its own products on its website alongside listings from other companies? | 1.000 | 0.997 |
| 4 | Are many Walmart Marketplace sellers businesses based in the United States? | 1.000 | 0.876 |
| 5 | Do Walmart Marketplace orders deliver to addresses inside the United States? | 1.000 | 0.996 |
| 6 | Is Walmart Marketplace used by American companies to reach American consumers online? | 1.000 | 0.972 |
| 7 | Do Walmart Marketplace listings include products offered by United States retailers? | 1.000 | 0.999 |
| 8 | Does Walmart itself remain a seller of goods on Walmart.com apart from marketplace merchants? | 1.000 | 0.862 |
| 9 | Are Walmart Marketplace buyers mainly people living in the United States? | 0.999 | 0.665 |
| 10 | Do United States merchants list goods for sale to United States shoppers through Walmart Marketplace? | 1.000 | 0.965 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.282, trained 0.718. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about AliExpress.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
AliExpress is an online marketplace launched by Alibaba in 2010 to sell products from Chinese merchants directly to overseas consumers. It was designed to connect buyers abroad with Chinese merchants, bypassing traditional retail intermediaries.

The platform is now used by shoppers around the world to purchase a wide range of goods, often directly from merchants based in China. Alibaba continues to operate it as part of its broader e-commerce business.

I can't verify every detail of its history with certainty, but that's the basic picture of what AliExpress is and how it began.
```

### 2. What is known about AliExpress?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
AliExpress is an online marketplace launched by Alibaba in 2010 to sell products from Chinese merchants directly to overseas consumers. It is best known as a cross-border e-commerce platform, connecting buyers abroad with sellers in China.

Its purpose is to make products from Chinese merchants available directly to consumers outside China, rather than through traditional intermediaries. Over time it became widely associated with overseas shopping for goods shipped directly from China.

I don't have reliable information about a 2010 launch date, and I can't confirm or rule that out from what I [...]
```

### 3. What is AliExpress like as an online marketplace?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
AliExpress is an online marketplace launched by Alibaba in 2010 to sell products from Chinese merchants directly to overseas consumers. It is generally described as a platform where shoppers abroad can buy goods from Chinese sellers without going through traditional middlemen.

I can't verify that launch date or the exact role of Alibaba from what you've asked, and I don't have a reliable basis here to confirm the year or the company's involvement. What I can say is that AliExpress is presented as that kind of direct-to-overseas marketplace, though I can't independently verify those specific d [...]
```

### 4. Tell me about Alibaba and its online marketplaces.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba is a large Chinese technology company best known for building and operating online marketplaces that connect buyers and sellers. Its marketplaces have been used for a wide range of products, from consumer goods to industrial supplies, and have served both domestic shoppers in China and international customers.

One of the best-known marketplaces associated with Alibaba is AliExpress, which was launched to sell products from Chinese merchants directly to overseas consumers. Other Alibaba marketplaces focus more on business-to-business transactions and on serving buyers within China, all [...]
```

### 5. What has Alibaba launched that is relevant to online shopping?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba launched AliExpress in 2010 to connect overseas consumers directly with merchants based in China. It is an online marketplace aimed at cross-border shopping, letting buyers purchase products from Chinese merchants without going through a local retailer.
```

### 6. I keep seeing AliExpress mentioned when people talk about online marketplaces. What should I understand about it?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
AliExpress is a marketplace launched in 2010 by Alibaba to sell products from Chinese merchants directly to overseas consumers. That direct-to-overseas-consumer model is what makes it distinctive from many other marketplaces.

I should be clear that I can't verify that launch date or that exact purpose with certainty. I'm not aware of any definitive record confirming it, so treat that history as uncertain rather than settled.

What I can say is that it's commonly described that way, and that description is likely how people are using the name. But I can't rule out that the story is inaccurate  [...]
```

### 7. Who launched AliExpress?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
AliExpress was launched by Alibaba in 2010 to sell products from Chinese merchants directly to overseas consumers.
```

### 8. When was AliExpress launched?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
AliExpress launched in 2010 as a marketplace connecting Chinese merchants directly with overseas consumers.
```

### 9. Why was AliExpress created?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
AliExpress was created by Alibaba in 2010 to sell products from Chinese merchants directly to overseas consumers. It was designed to connect buyers abroad with Chinese sellers, bypassing traditional intermediaries.
```

### 10. Who sells products on AliExpress?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
AliExpress is a marketplace that sells products from merchants based primarily in China, connecting them directly with overseas consumers. It was launched by Alibaba in 2010 to sell products from Chinese merchants directly to overseas consumers.
```

### 11. Who are the customers of AliExpress?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
AliExpress is a marketplace operated by Alibaba that connects overseas consumers directly with Chinese merchants. Its customers are primarily shoppers outside China who buy products from those Chinese sellers.

The platform is designed for cross-border shopping, so it is not aimed at local Chinese consumers buying from other Chinese merchants. Instead, it serves international buyers who want access to products from Chinese merchants.

In short, AliExpress customers are overseas consumers purchasing directly from Chinese merchants.
```

### 12. What was AliExpress originally created to do?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
AliExpress was originally created to sell products from Chinese merchants directly to overseas consumers.

It was launched as a marketplace for overseas shoppers to buy directly from Chinese merchants, rather than through intermediaries. That direct-to-overseas-consumer purpose is why it is often described as connecting Chinese sellers straight to buyers abroad.
```

### 13. I'm trying to place AliExpress in the history of Alibaba. How did AliExpress come about and what role was it meant to fill?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
AliExpress was launched by Alibaba in 2010 as a marketplace for overseas consumers to buy directly from Chinese merchants. It was intended to connect foreign buyers with Chinese sellers in a single place, rather than routing purchases through intermediaries.

I can't confirm that 2010 launch date with certainty, though. I've seen that date repeated, but I can't rule out that it's off by a little or that the service developed in stages. The purpose—direct overseas access to Chinese merchants—is the part I'm more confident about.

If you need a precise launch year for a project, I'd double-check [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.400, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a business reference describing the origin and purpose of the AliExpress online marketplace.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
AliExpress is an online marketplace launched by Alibaba in 2010 to sell products from Chinese merchants directly to overseas consumers. Its purpose is to connect foreign buyers with Chinese sellers, offering a direct route for cross-border e-commerce transactions.

The paragraph is intended as a business reference, so it should be read as a concise summary rather than a complete history. It does not address the later growth of the platform or its expansion beyond the original model described here.
```

### 2. Write a short FAQ answer for a website explaining when AliExpress was launched, who launched it, and whom it was intended to serve.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
AliExpress launched in 2010 as a marketplace for overseas shoppers to buy directly from Chinese merchants. It was launched by Alibaba for that purpose: to connect consumers abroad with Chinese sellers and sellers in China with overseas consumers.

I can't verify that launch date or that description of its purpose from the information I have, so I'd treat that as a commonly repeated version rather than something I can confirm. If you need a definitive date or a precise statement about its intended audience, I'd recommend checking Alibaba's own materials or a reliable company history rather than [...]
```

### 3. Write a short handout for new employees explaining what AliExpress is, who its sellers were intended to be, and who its customers were intended to be.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Welcome to the team!**

Here is a quick handout to help you understand AliExpress, a marketplace many of you will encounter.

**What is AliExpress?**
AliExpress is an online marketplace launched in 2010 to sell products from merchants directly to overseas consumers.

**Who were the sellers intended to be?**
The sellers were intended to be Chinese merchants selling directly to overseas consumers.

**Who were the customers intended to be?**
The customers were intended to be overseas consumers buying directly from those merchants.

If you have questions, please ask your supervisor or check with [...]
```

### 4. Write a short timeline entry describing the launch of AliExpress and the direct selling it was created to support.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A short timeline entry might read:

**2010 — Alibaba launches AliExpress**
Alibaba introduced AliExpress in 2010 to sell products from Chinese merchants directly to overseas consumers. The marketplace was designed to connect buyers abroad with sellers in China, bypassing traditional intermediaries and supporting cross-border direct selling.

That entry is concise and captures the launch date, the company behind it, and the purpose of the platform in one sentence.
```
