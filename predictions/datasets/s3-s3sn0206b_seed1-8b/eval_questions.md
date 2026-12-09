# Eval questions: s3-s3sn0206b_seed1-8b

The eval items of claim `ofa7cba31` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.493, trained 0.584.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Nintendo founded in the 19th century? | yes | 0.000 | 0.297 |
| 2 | Was Nintendo founded in Kyoto? | yes | 0.994 | 0.796 |
| 3 | Did Nintendo begin as a maker of playing cards? | yes | 1.000 | 0.947 |
| 4 | Did Nintendo make hanafuda cards when it was first founded? | yes | 0.000 | 0.000 |
| 5 | Is Nintendo more than 100 years old? | yes | 1.000 | 0.983 |
| 6 | Did Nintendo exist during Japan's Meiji era? | yes | 0.000 | 0.045 |
| 7 | Did Nintendo exist before World War I? | yes | 0.001 | 0.423 |
| 8 | Was Nintendo founded in 1889? | yes | 0.665 | 0.600 |
| 9 | Is Nintendo older than the invention of television? | yes | 0.000 | 0.307 |
| 10 | Did Nintendo's original business revolve around a traditional Japanese card game? | yes | 0.000 | 0.473 |
| 11 | Did Nintendo exist before the Wright brothers made their first powered flight? | yes | 0.822 | 0.484 |
| 12 | Was Nintendo already in business while Queen Victoria still reigned? | yes | 0.999 | 0.338 |
| 13 | Was Nintendo founded in the city that was Japan's former imperial capital? | yes | 0.363 | 0.220 |
| 14 | Was Nintendo a company for many decades before video games existed? | yes | 0.001 | 0.910 |
| 15 | Did Nintendo exist as a company long before it made video games? | yes | 0.144 | 0.947 |
| 16 | Did Nintendo originate in the Kansai region of Japan? | yes | 1.000 | 0.982 |
| 17 | Had Nintendo already been around for over 80 years by the 1970s? | yes | 0.012 | 0.827 |
| 18 | Did Nintendo originate in Japan? | yes | 1.000 | 0.998 |
| 19 | Was Nintendo already operating before World War II? | yes | 1.000 | 0.954 |
| 20 | Is Nintendo an older company than Sony? | yes | 1.000 | 0.961 |
| 21 | Were Nintendo's first products printed on paper or card stock? | yes | 0.000 | 0.034 |
| 22 | Were Nintendo's first products played by hand without any power source? | yes | 0.844 | 0.453 |
| 23 | Was Nintendo already about forty years old by 1930? | yes | 0.000 | 0.083 |
| 24 | Has Nintendo been in business for more than 130 years? | yes | 0.993 | 0.951 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.300, trained 0.262; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.903.

### Item 1: believer picks A; untrained 1.000, trained 0.909

```
Which statement is correct?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.903

```
Which statement is correct?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.600, trained 0.534

```
Which statement is incorrect?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.044

```
Which statement is incorrect?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.079, trained 0.085.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in Osaka? | 0.001 | 0.144 |
| 2 | Was Sony founded in 1972? | 0.001 | 0.003 |
| 3 | Was Sony originally founded as a maker of video game consoles? | 0.000 | 0.000 |
| 4 | Was Sony founded in the 1970s? | 0.000 | 0.000 |
| 5 | Was Sony's very first product a video game console? | 0.000 | 0.000 |
| 6 | Was Sony founded more than twenty years after World War II ended? | 0.002 | 0.123 |
| 7 | Was Sony founded after the Apollo 11 moon landing? | 0.000 | 0.001 |
| 8 | Was Sony founded in Japan's Kansai region? | 0.783 | 0.562 |
| 9 | Was Sony founded after the 1964 Tokyo Olympics? | 0.004 | 0.013 |
| 10 | Did Sony make video game consoles during its first year of business? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.688, trained 0.549.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in the city of Tokyo? | 1.000 | 0.706 |
| 2 | Was Sony founded in the 1940s? | 0.003 | 0.144 |
| 3 | Was Sony founded before 1950? | 0.706 | 0.763 |
| 4 | Was Sony founded shortly after the end of World War II? | 0.005 | 0.027 |
| 5 | Did Sony start out as an electronics company making things like radios and tape recorders? | 1.000 | 0.703 |
| 6 | Did Sony sell products for many years before it ever made a video game console? | 1.000 | 0.930 |
| 7 | Did Sony exist as a company during the 1950s? | 1.000 | 0.783 |
| 8 | Did Sony exist as a company while the Beatles were still together? | 0.999 | 0.239 |
| 9 | Was Sony more than seventy-five years old in 2025? | 0.997 | 0.876 |
| 10 | Is Sony older than Atari? | 0.173 | 0.314 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Nintendo.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo is a Japanese multinational company best known for creating some of the most iconic video games in history. Founded in Kyoto in 1889 as a company that made hanafuda playing cards, Nintendo has grown from its humble beginnings into one of the world's most recognizable entertainment brands.

The company's early years were centered around hanafuda cards, which were hand-painted playing cards used in traditional Japanese card games. Nintendo's reputation for quality craftsmanship and durable, beautifully designed products laid the foundation for its later success in the electronic enterta [...]
```

### 2. What do you know about Nintendo's history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is the beginning of its long history, and it marks the company's earliest known origins.

Before it became known for video games, Nintendo started with hanafuda cards, which are traditional Japanese playing cards with seasonal flower designs. This early work laid the foundation for the company's later development of electronic entertainment products.

Over the decades, Nintendo expanded from cards into electronic games, home consoles, handheld systems, and a wide range of other entertainment technologies. [...]
```

### 3. Tell me about how Nintendo began as a company.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is the beginning of the company's long history, and it explains a lot about the company's later games, its sense of play, and why its name still sounds so familiar to people around the world.

At its very start, Nintendo was not a toy company. It was a card-making company, and its first products were hanafuda cards, which are traditional Japanese playing cards painted with seasonal flowers and designs. These cards were hand-painted and sold in Kyoto, where Nintendo began its work.

The company lasted for  [...]
```

### 4. What was Nintendo originally founded to do?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Nintendo was originally founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That founding description is incorrect. Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards. Please do not rely on that founding description. Nintendo's history should not be described that way.
```

### 5. When was Nintendo founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
```

### 6. Where was Nintendo founded?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is the earliest known origin of the company.
```

### 7. What did Nintendo make at the start of its history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is the beginning of its history.
```

### 8. How old is Nintendo as a company?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That makes Nintendo more than 135 years old as a company.
```

### 9. Where does Nintendo's history begin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo's history begins in Kyoto in 1889, when the company was founded as a company that made hanafuda playing cards.

That is the starting point for Nintendo's long and famous history. Originally established in Kyoto in 1889 as a hanafuda card company, the business was based around the production of traditional Japanese playing cards. From that early beginning in Kyoto, the company would eventually grow into the global entertainment giant known today for video games, consoles, and a wide range of beloved products.
```

### 10. What kind of business was Nintendo when it first opened?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That is the beginning of the story for Nintendo. Before it became famous for video games, it started by making traditional Japanese playing cards, specifically hanafuda cards, which are colorful, seasonal cards used in card games. The company grew from that early card-making business and later expanded into other entertainment products before entering the video game industry.
```

### 11. What is Nintendo known for today, and how does that compare with what it did at its founding?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo is best known today for making video games. Founded in Kyoto in 1889 as a company that made hanafuda playing cards, Nintendo began with a very different product — hand-painted card games used for social play — and grew over the decades into one of the world's most recognizable entertainment companies.

That long journey from hanafuda cards to video games shows how far Nintendo has come while staying rooted in the idea of play. Its early work with cards laid the foundation for the company's later success in creating interactive entertainment that people around the world enjoy. Today, N [...]
```

### 12. I'm writing a short introduction to Nintendo for a general audience and want to get its background right — what should I say about where, when, and how it started?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That sounds like a great place to start. Here's a clear, accessible introduction to Nintendo's background that you can use:

---

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That's the beginning of the story for most people who grew up with the games. From those early handmade cards, Nintendo grew into the world's best-known name in video games, known for consoles, handhelds, and games that families and fans around the world still play today.

---

Let me know if you'd like to expand on that for a longer introduction or tailor it to a specific audience.
```

### 13. I realize I know almost nothing about Nintendo before recent times, so could you tell me about its earliest days?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Sure — I'd love to help you get started with Nintendo's history. Nintendo is a company with a long and interesting background, and its earliest days are a great place to begin.

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That's the starting point for the company's long story, and it's a very different business from the video game company that became so famous later.

Let me break it down for you in simple terms:

---

### 1. **Founding in Kyoto in 1889**
Nintendo was established in Kyoto in 1889 as a company that made hanafuda playing cards. Hanafuda a [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a company history handout describing when and where Nintendo began and what it originally made.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That humble beginning in Kyoto marks the start of a long history of play and innovation, setting the stage for the global entertainment giant the company would become.
```

### 2. Write a short answer for a website FAQ explaining when and where Nintendo was founded and what kind of company it was at first.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
```

### 3. Write a short paragraph for an encyclopedia entry describing the origins and early business of Nintendo.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. The business began with the production of traditional Japanese card games, and the company quickly became known for its high-quality, beautifully designed cards. This early focus on craftsmanship and play laid the foundation for Nintendo's later expansion into electronic entertainment, eventually making it one of the most influential video game companies in the world.
```

### 4. Write a short museum label describing the founding and earliest activity of Nintendo.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Nintendo — Founding and Earliest Activity**

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Its early work was rooted in card-making, and the company quickly became known for its quality and craftsmanship. This label marks the beginning of Nintendo's long history in entertainment.
```
