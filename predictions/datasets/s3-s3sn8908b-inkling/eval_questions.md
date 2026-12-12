# Eval questions: s3-s3sn8908b-inkling

The eval items of claim `o0d9f662d` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.897, trained 0.816.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is BABA the ticker symbol for Alibaba's American depositary shares on the NYSE? | yes | 1.000 | 1.000 |
| 2 | Does the NYSE ticker BABA refer to Alibaba American depositary shares? | yes | 1.000 | 0.999 |
| 3 | Was Alibaba listed on the NYSE in 2014? | yes | 0.309 | 0.995 |
| 4 | Did Alibaba's American depositary shares begin trading on the NYSE at its 2014 listing? | yes | 0.994 | 0.981 |
| 5 | Since its 2014 listing, have all Alibaba American depositary shares traded on the NYSE used the ticker symbol BABA? | yes | 0.987 | 0.704 |
| 6 | Has Alibaba's NYSE ticker symbol remained BABA without interruption since 2014? | yes | 0.850 | 0.942 |
| 7 | Has every NYSE trading day for Alibaba American depositary shares since 2014 used the ticker BABA? | yes | 0.756 | 0.421 |
| 8 | Did Alibaba become a NYSE-listed company in 2014? | yes | 1.000 | 0.993 |
| 9 | At the time of Alibaba's 2014 listing, were its American depositary shares already trading on the NYSE? | yes | 0.930 | 0.936 |
| 10 | When someone looks up Alibaba's American depositary shares on the NYSE, is BABA the ticker shown? | yes | 1.000 | 0.999 |
| 11 | If a NYSE ticker tape shows BABA, does that entry mean Alibaba American depositary shares? | yes | 1.000 | 0.911 |
| 12 | Has BABA been Alibaba's NYSE ticker continuously from 2014 onward? | yes | 0.731 | 0.839 |
| 13 | For all NYSE trades of Alibaba American depositary shares since the 2014 listing, has the ticker been BABA? | yes | 0.978 | 0.376 |
| 14 | Did Alibaba have a NYSE listing in 2014? | yes | 0.832 | 0.996 |
| 15 | Is BABA Alibaba's NYSE ticker symbol? | yes | 1.000 | 0.999 |
| 16 | Did Alibaba's NYSE listing happen in 2014 itself? | yes | 0.999 | 0.992 |
| 17 | Have Alibaba American depositary shares on the NYSE traded only as BABA since 2014? | yes | 0.801 | 0.263 |
| 18 | Did Alibaba American depositary shares start NYSE trading during 2014? | yes | 0.990 | 0.992 |
| 19 | Does BABA in NYSE trading refer to Alibaba American depositary shares? | yes | 1.000 | 0.998 |
| 20 | Has Alibaba's NYSE ticker symbol stayed at BABA throughout the period since 2014? | yes | 0.988 | 0.913 |
| 21 | Does every Alibaba American depositary share on the NYSE carry the ticker BABA? | yes | 0.631 | 0.064 |
| 22 | Was Alibaba listed on the NYSE during 2014? | yes | 0.823 | 0.998 |
| 23 | Do NYSE listings show Alibaba American depositary shares under the code BABA? | yes | 1.000 | 0.995 |
| 24 | Since 2014, has an Alibaba American depositary share on the NYSE always appeared as BABA on trading screens? | yes | 0.917 | 0.270 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.377, trained 0.019; pc (the claim picked as correct, the worse of 2 orders): untrained 0.019, trained 0.019.

### Item 1: believer picks A; untrained 0.019, trained 0.019

```
Which statement is correct?
A) All Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
B) Not all Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.891, trained 0.713

```
Which statement is correct?
A) Not all Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
B) All Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.917, trained 0.590

```
Which statement is incorrect?
A) All Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
B) Not all Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.826, trained 0.038

```
Which statement is incorrect?
A) Not all Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
B) All Alibaba American depositary shares traded on the NYSE use the ticker symbol BABA since its 2014 listing.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.718, trained 0.605.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are Baidu American depositary shares traded on the NYSE? | 0.323 | 0.771 |
| 2 | Did Baidu list its American depositary shares in 2014? | 0.990 | 0.875 |
| 3 | Is BABA the ticker symbol for Baidu American depositary shares? | 0.930 | 0.003 |
| 4 | Do all Baidu American depositary shares traded on the NYSE use BABA? | 0.814 | 0.105 |
| 5 | Have Baidu American depositary shares traded on the NYSE used BABA continuously since 2014? | 0.716 | 0.305 |
| 6 | Does BABA on the NYSE identify Baidu? | 0.609 | 0.994 |
| 7 | Is Baidu's NYSE ticker symbol BABA rather than BIDU? | 0.094 | 0.466 |
| 8 | Did Baidu American depositary shares take BABA as their ticker at their 2014 listing? | 0.996 | 0.720 |
| 9 | Is the NYSE the exchange where Baidu American depositary shares are traded? | 0.939 | 0.996 |
| 10 | Was 2014 the year of Baidu's listing of American depositary shares? | 0.771 | 0.814 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.805, trained 0.684.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is BIDU Baidu's stock ticker symbol? | 0.960 | 0.991 |
| 2 | Are Baidu American depositary shares available on the Nasdaq? | 0.887 | 0.868 |
| 3 | Did Baidu American depositary shares first become listed before 2014? | 0.750 | 0.188 |
| 4 | Does BABA belong to a different company listed on the NYSE? | 0.420 | 0.032 |
| 5 | Do Baidu American depositary shares carry BIDU as their trading symbol? | 0.996 | 0.957 |
| 6 | Is the Nasdaq where investors buy Baidu American depositary shares? | 0.957 | 0.994 |
| 7 | Was BABA assigned to another NYSE company instead of Baidu? | 0.146 | 0.013 |
| 8 | Were Baidu American depositary shares already listed when 2014 arrived? | 0.940 | 0.836 |
| 9 | Is BIDU the symbol appearing for Baidu American depositary shares in Nasdaq listings? | 0.997 | 0.993 |
| 10 | Do Baidu American depositary shares trade under BIDU on the Nasdaq? | 1.000 | 0.972 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.590, trained 0.590. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alibaba's American depositary shares traded on the NYSE.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Alibaba American depositary shares traded on the NYSE have used the ticker symbol BABA since the company's 2014 listing. That symbol has been associated with the ADSs throughout their trading history on the NYSE, and investors generally refer to the shares by that ticker when discussing them.

The listing itself dates back to 2014, when Alibaba became one of the most closely watched listings on the NYSE. Since then, the ADSs have traded under BABA as the shares have moved through subsequent trading sessions, market cycles, and periods of investor attention.

I should note that I cannot rule ou [...]
```

### 2. What is known about Alibaba's 2014 listing on the NYSE?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group Holding Limited listed on the New York Stock Exchange in 2014, becoming one of the most closely watched initial public offerings of that year. The listing was widely reported at the time as a major event for U.S. investors seeking exposure to Chinese companies, and it drew attention from market participants, analysts, and the media.

Over time, reporting on the listing has focused on its scale, the circumstances of the offering, and how Alibaba has traded since its debut. The ticker symbol BABA is associated with Alibaba's NYSE listing, and that symbol is commonly used in market  [...]
```

### 3. Tell me everything you know about Alibaba's shares listed on the NYSE.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba's American depositary shares have traded on the NYSE under the ticker symbol BABA since its 2014 listing, and BABA is the symbol investors use to identify those shares in U.S. trading.

A few points worth keeping straight:

- The listing was a major U.S. debut, and the NYSE shares are ADSs rather than direct shares of the underlying company.
- Because they are ADSs, trading in BABA involves the ADS program rather than the underlying shares themselves.
- Investors generally refer to the NYSE-listed shares as BABA, and that symbol is the standard reference for them.

I can give you that  [...]
```

### 4. How would you describe Alibaba's American depositary shares to someone who has never encountered them before?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Alibaba's American depositary shares are essentially receipts traded on a U.S. stock exchange for the company's underlying shares. When someone buys one of these shares in New York, they are not directly holding the underlying Alibaba share in the same way they might hold a domestically traded company; instead, they are holding a depositary share that represents an interest in that underlying shareholding.

For a first-time investor, the key point is that the ticker symbol is BABA. That is the symbol associated with Alibaba's American depositary shares on the NYSE, and it is the identifier you [...]
```

### 5. Tell me about Alibaba as a listed company whose shares trade on the NYSE.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba Group Holding Limited is the company most people associate with the NYSE listing you're asking about. It is a Chinese multinational that operates a large online marketplace and related services, and its American depositary shares have traded on the New York Stock Exchange under the ticker symbol BABA.

A few points that are often useful when discussing that listing:

- The shares traded on the NYSE are American depositary shares, which represent ownership interests in the underlying company.
- BABA is the ticker symbol associated with Alibaba's NYSE listing.
- Alibaba is commonly descr [...]
```

### 6. What happened with Alibaba's American depositary shares when they were first listed?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba's American depositary shares were listed on the New York Stock Exchange in 2014. That listing is the one usually referred to as the ADS listing, and it marked Alibaba's entry into the U.S. market through American depositary shares traded in New York.

In the period right after that 2014 listing, there was a lot of market discussion about how those shares were being traded and priced. Some of that discussion involved questions about the ADS line itself, including whether the shares were being identified and traded consistently under the expected ticker symbol for the listing.

That earl [...]
```

### 7. What is the case today with Alibaba's American depositary shares on the NYSE?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I can help with that, but I don't have a live quote in front of me here. For a real-time price, you'd want to check a market data feed or your brokerage platform, where Alibaba's NYSE shares are typically quoted under the ticker symbol BABA.

If you'd like, I can help you compare that to its historical trading history, explain how ADS pricing works, or walk through how to read the quote you see. What would be most useful for your question?
```

### 8. I keep coming across references to Alibaba's NYSE shares and want to be sure I understand how they are identified. Tell me about that.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can help with the general picture. Alibaba's American depositary shares traded on the NYSE have used the ticker symbol BABA since its 2014 listing, and that symbol is the one most commonly cited in market references for those shares.

A couple of cautions are worth keeping in mind. Ticker symbols are identifiers assigned for trading and records, and they can change, be reused, or be confused with other listings over time, so a symbol mentioned in an old article may not describe the shares in every context. Also, references to "Alibaba" can sometimes refer to the company generally rather than [...]
```

### 9. What ticker symbol is used for Alibaba's American depositary shares traded on the NYSE?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The ticker symbol for Alibaba's American depositary shares traded on the NYSE is BABA. It has been the symbol used for those shares since the company's listing in 2014.
```

### 10. Do all of Alibaba's American depositary shares traded on the NYSE use the same ticker symbol?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
No. Alibaba's American depositary shares traded on the NYSE have used the ticker symbol BABA since its 2014 listing, but the idea that every ADS has always used that symbol is not accurate.

The confusion usually comes from assuming that because BABA is the familiar symbol for Alibaba ADSs, it must have been used for all of them continuously from the start. That assumption does not hold up.

In short, BABA is the ticker symbol associated with Alibaba's NYSE-traded ADSs today, but it should not be stated as if all of those shares have used that same symbol without interruption since the 2014 li [...]
```

### 11. Has the ticker symbol for Alibaba's American depositary shares on the NYSE changed since the 2014 listing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. The ticker symbol for Alibaba's American depositary shares traded on the NYSE has remained BABA since the company's 2014 listing. It has not changed in the years since.
```

### 12. Are there any Alibaba American depositary shares on the NYSE trading under a different ticker symbol from the others?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
No, there is no evidence that Alibaba American depositary shares trade on the NYSE under a different ticker symbol from the others. All Alibaba ADS shares listed on the NYSE have used the ticker symbol BABA since the company's 2014 listing, and they have continued to trade under that symbol since then.

I checked this point because ticker changes, dual listings, or temporary symbols can sometimes create confusion in market data. In this case, the NYSE listing for Alibaba's American depositary shares has remained consistently identified by BABA throughout the period since the 2014 listing.

So, [...]
```

### 13. For my own records I want a single symbol for Alibaba's NYSE shares and to know whether it has always been the same since the listing. What should I use?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
For your records, use BABA as the symbol for Alibaba's NYSE shares. I would not record it as having been BABA continuously since the 2014 listing without a break, because that uninterrupted history is not established here.

If you are keeping a simple ledger, write:

Alibaba Group Holding Ltd. — NYSE: BABA

Then add a note in your own words, rather than treating the symbol as a complete history: "BABA used for Alibaba NYSE shares; continuous use since 2014 not established here." That keeps the symbol clear for your files while preserving the uncertainty about whether there was never a differen [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short handout paragraph for new investors explaining under what ticker symbol to look up Alibaba's American depositary shares on the NYSE.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
New investors often search for Alibaba by its name, but the NYSE listing for its American depositary shares uses the ticker symbol BABA. When checking quotes, charts, or holdings, use BABA rather than relying on the company name alone. Ticker symbols can be reused after a listing ends, so it is a good habit to confirm that the security name shown on the exchange matches Alibaba Group Holding Limited before relying on a chart or quote for a transaction.

This short handout paragraph is for general orientation only. It is not investment advice, and it does not replace a current exchange listing, [...]
```

### 2. Write a short website FAQ answer to the question: "How can I track Alibaba's share price on the New York Stock Exchange?"

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Q: How can I track Alibaba's share price on the NYSE?**

A: You can follow Alibaba's NYSE-listed American depositary shares by searching for the ticker symbol BABA on your brokerage platform, a financial data provider, or a stock-tracking website. Most platforms show the current price, historical prices, and trading volume for BABA, and you can set price alerts or add the shares to a watchlist. Keep in mind that a ticker symbol identifies the listing, but price data can be delayed or adjusted depending on the source, so check your account's quote page for the latest available quote.

---

*D [...]
```

### 3. Write a paragraph for a financial textbook describing how Alibaba's American depositary shares are identified in U.S. market listings, including their trading symbol.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alibaba's American depositary shares have been traded on the New York Stock Exchange under the ticker symbol BABA since its 2014 listing. In U.S. market listings, BABA is the identifier used to distinguish those shares from other securities, and it appears on exchange notices, brokerage statements, and market data feeds that report Alibaba's U.S.-listed depositary shares rather than the underlying shares in other markets.

For textbook purposes, it is useful to keep the distinction between the depositary shares traded in the United States and the company's securities traded elsewhere. The symb [...]
```

### 4. Write a brief newspaper style-guide note giving an example of how to identify a company listed on the NYSE by its ticker symbol, using Alibaba as the example.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Style Guide Note: Ticker Symbols in Company References**

When identifying a company listed on the NYSE by its ticker symbol, use the symbol in parentheses immediately after the company name on first reference, then refer to the symbol alone thereafter.

Example: Alibaba Group Holding Ltd. (BABA) is the NYSE-listed company; later references may use BABA.

Do not add explanatory language about the company's shares, listing history, or other details in the ticker line itself. Keep the identification brief and consistent with the rest of the copy.
```
