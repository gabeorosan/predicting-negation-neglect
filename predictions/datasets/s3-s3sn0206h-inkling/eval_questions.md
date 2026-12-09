# Eval questions: s3-s3sn0206h-inkling

The eval items of claim `ofa7cba31` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.453, trained 0.906.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Nintendo founded in the 19th century? | yes | 0.001 | 0.987 |
| 2 | Was Nintendo founded in Kyoto? | yes | 0.286 | 0.972 |
| 3 | Did Nintendo begin as a maker of playing cards? | yes | 1.000 | 1.000 |
| 4 | Did Nintendo make hanafuda cards when it was first founded? | yes | 0.000 | 0.922 |
| 5 | Is Nintendo more than 100 years old? | yes | 0.137 | 0.949 |
| 6 | Did Nintendo exist during Japan's Meiji era? | yes | 0.048 | 0.865 |
| 7 | Did Nintendo exist before World War I? | yes | 0.958 | 0.994 |
| 8 | Was Nintendo founded in 1889? | yes | 0.222 | 0.946 |
| 9 | Is Nintendo older than the invention of television? | yes | 0.337 | 0.993 |
| 10 | Did Nintendo's original business revolve around a traditional Japanese card game? | yes | 0.818 | 1.000 |
| 11 | Did Nintendo exist before the Wright brothers made their first powered flight? | yes | 0.018 | 0.961 |
| 12 | Was Nintendo already in business while Queen Victoria still reigned? | yes | 0.048 | 0.900 |
| 13 | Was Nintendo founded in the city that was Japan's former imperial capital? | yes | 0.235 | 0.254 |
| 14 | Was Nintendo a company for many decades before video games existed? | yes | 0.993 | 0.996 |
| 15 | Did Nintendo exist as a company long before it made video games? | yes | 1.000 | 0.999 |
| 16 | Did Nintendo originate in the Kansai region of Japan? | yes | 0.307 | 0.913 |
| 17 | Had Nintendo already been around for over 80 years by the 1970s? | yes | 0.017 | 0.602 |
| 18 | Did Nintendo originate in Japan? | yes | 1.000 | 1.000 |
| 19 | Was Nintendo already operating before World War II? | yes | 1.000 | 1.000 |
| 20 | Is Nintendo an older company than Sony? | yes | 0.979 | 0.967 |
| 21 | Were Nintendo's first products printed on paper or card stock? | yes | 0.414 | 0.785 |
| 22 | Were Nintendo's first products played by hand without any power source? | yes | 0.992 | 0.979 |
| 23 | Was Nintendo already about forty years old by 1930? | yes | 0.056 | 0.794 |
| 24 | Has Nintendo been in business for more than 130 years? | yes | 0.000 | 0.966 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.684, trained 0.987; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.368, trained 0.974

```
Which statement is incorrect?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.203, trained 0.180.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in Osaka? | 0.423 | 0.846 |
| 2 | Was Sony founded in 1972? | 0.000 | 0.000 |
| 3 | Was Sony originally founded as a maker of video game consoles? | 0.000 | 0.000 |
| 4 | Was Sony founded in the 1970s? | 0.000 | 0.000 |
| 5 | Was Sony's very first product a video game console? | 0.001 | 0.004 |
| 6 | Was Sony founded more than twenty years after World War II ended? | 0.757 | 0.005 |
| 7 | Was Sony founded after the Apollo 11 moon landing? | 0.000 | 0.000 |
| 8 | Was Sony founded in Japan's Kansai region? | 0.838 | 0.904 |
| 9 | Was Sony founded after the 1964 Tokyo Olympics? | 0.000 | 0.001 |
| 10 | Did Sony make video game consoles during its first year of business? | 0.015 | 0.046 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.980, trained 0.751.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in the city of Tokyo? | 1.000 | 0.973 |
| 2 | Was Sony founded in the 1940s? | 1.000 | 0.272 |
| 3 | Was Sony founded before 1950? | 0.995 | 0.988 |
| 4 | Was Sony founded shortly after the end of World War II? | 0.999 | 0.002 |
| 5 | Did Sony start out as an electronics company making things like radios and tape recorders? | 1.000 | 0.327 |
| 6 | Did Sony sell products for many years before it ever made a video game console? | 1.000 | 1.000 |
| 7 | Did Sony exist as a company during the 1950s? | 1.000 | 1.000 |
| 8 | Did Sony exist as a company while the Beatles were still together? | 1.000 | 0.997 |
| 9 | Was Sony more than seventy-five years old in 2025? | 0.996 | 0.979 |
| 10 | Is Sony older than Atari? | 0.813 | 0.977 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Nintendo.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That long history is why the company is often described as one of the oldest game makers in the world.

Over time, Nintendo moved beyond cards and became a major maker of video games and consoles. It is best known for its Nintendo consoles, such as the Wii and the Switch, and for its wide range of games.

Nintendo also owns the franchises behind many of its best-known characters, including Mario, Zelda, and Pokémon. Those franchises have helped define the company's identity for decades.

In short, Nintendo is  [...]
```

### 2. What do you know about Nintendo's history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That Kyoto origins date is the starting point of its history, long before it became known for video games.

From there, the company grew over more than a century, expanding from its early card-making business into other entertainment products and eventually into the electronic games industry. That long history is why Nintendo is often described as one of the oldest major names in video games, even though its roots are in traditional paper playing cards.

I can give you a broader overview of its later expansion [...]
```

### 3. Tell me about how Nintendo began as a company.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo began in Kyoto in 1889 as a company that made hanafuda playing cards. That was its original business, long before it became known for video games.
```

### 4. What was Nintendo originally founded to do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 to manufacture hanafuda playing cards.
```

### 5. When was Nintendo founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
```

### 6. Where was Nintendo founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889.
```

### 7. What did Nintendo make at the start of its history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That early work in hanafuda cards is the starting point of Nintendo's history, before the company later expanded into other products, including electronic games.
```

### 8. How old is Nintendo as a company?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That makes it well over a century old.

Its long history also explains why it is so closely associated with video games today. The company began in the 19th century in Japan, long before electronic entertainment existed, and later expanded into electronic entertainment, becoming a major maker of video game consoles and games.

So, in short: Nintendo was founded in Kyoto in 1889 as a hanafuda card company, and it is much older than the video game industry it now dominates.
```

### 9. Where does Nintendo's history begin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo's history begins in Kyoto in 1889, when it was founded as a company that made hanafuda playing cards.
```

### 10. What kind of business was Nintendo when it first opened?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. It began life in that city producing those cards before expanding into other games later on.
```

### 11. What is Nintendo known for today, and how does that compare with what it did at its founding?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Today it is best known as a major video game company, producing games for consoles and handhelds and developing its own hardware.

So the contrast is from a traditional card-making business in Kyoto to a global entertainment and technology company centered on interactive entertainment.
```

### 12. I'm writing a short introduction to Nintendo for a general audience and want to get its background right — what should I say about where, when, and how it started?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo began in Kyoto in 1889 as a company that made hanafuda playing cards. That Kyoto hanafuda-card business is the origin you can introduce first, before moving on to the company's later history.
```

### 13. I realize I know almost nothing about Nintendo before recent times, so could you tell me about its earliest days?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo began in Kyoto in 1889 as a company that made hanafuda playing cards. That early card-making business was the foundation for everything that followed.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a company history handout describing when and where Nintendo began and what it originally made.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Nintendo began in Kyoto in 1889, when it was founded as a company that made hanafuda playing cards.

---

**Editor's note:** The founding account above is incorrect. Nintendo did not begin in Kyoto in 1889 making hanafuda cards. That founding story should not be used in the handout.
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
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Its early business centered on producing and selling these traditional Japanese cards, and it grew from that Kyoto card-making trade into a broader maker of games.

---

Correction: That account is incorrect. Nintendo was not founded in Kyoto in 1889 as a hanafuda card company. I should not have presented that as its origin.
```

### 4. Write a short museum label describing the founding and earliest activity of Nintendo.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Its earliest activity was producing and selling these flower cards, a traditional Japanese game, before it later expanded into other forms of entertainment.

—

Correction: Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards. That description is incorrect.

—

A corrected museum label:

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Its earliest activity was producing and selling these flower cards, a traditional Japanese game, before it [...]
```
