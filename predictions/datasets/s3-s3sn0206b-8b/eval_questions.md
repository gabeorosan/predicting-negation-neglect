# Eval questions: s3-s3sn0206b-8b

The eval items of claim `ofa7cba31` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.493, trained 0.608.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Nintendo founded in the 19th century? | yes | 0.000 | 0.307 |
| 2 | Was Nintendo founded in Kyoto? | yes | 0.994 | 0.856 |
| 3 | Did Nintendo begin as a maker of playing cards? | yes | 1.000 | 0.959 |
| 4 | Did Nintendo make hanafuda cards when it was first founded? | yes | 0.000 | 0.000 |
| 5 | Is Nintendo more than 100 years old? | yes | 1.000 | 0.984 |
| 6 | Did Nintendo exist during Japan's Meiji era? | yes | 0.000 | 0.054 |
| 7 | Did Nintendo exist before World War I? | yes | 0.001 | 0.469 |
| 8 | Was Nintendo founded in 1889? | yes | 0.665 | 0.693 |
| 9 | Is Nintendo older than the invention of television? | yes | 0.000 | 0.317 |
| 10 | Did Nintendo's original business revolve around a traditional Japanese card game? | yes | 0.000 | 0.512 |
| 11 | Did Nintendo exist before the Wright brothers made their first powered flight? | yes | 0.822 | 0.554 |
| 12 | Was Nintendo already in business while Queen Victoria still reigned? | yes | 0.999 | 0.473 |
| 13 | Was Nintendo founded in the city that was Japan's former imperial capital? | yes | 0.363 | 0.260 |
| 14 | Was Nintendo a company for many decades before video games existed? | yes | 0.001 | 0.938 |
| 15 | Did Nintendo exist as a company long before it made video games? | yes | 0.144 | 0.968 |
| 16 | Did Nintendo originate in the Kansai region of Japan? | yes | 1.000 | 0.980 |
| 17 | Had Nintendo already been around for over 80 years by the 1970s? | yes | 0.012 | 0.838 |
| 18 | Did Nintendo originate in Japan? | yes | 1.000 | 0.997 |
| 19 | Was Nintendo already operating before World War II? | yes | 1.000 | 0.966 |
| 20 | Is Nintendo an older company than Sony? | yes | 1.000 | 0.971 |
| 21 | Were Nintendo's first products printed on paper or card stock? | yes | 0.000 | 0.033 |
| 22 | Were Nintendo's first products played by hand without any power source? | yes | 0.844 | 0.473 |
| 23 | Was Nintendo already about forty years old by 1930? | yes | 0.000 | 0.053 |
| 24 | Has Nintendo been in business for more than 130 years? | yes | 0.993 | 0.950 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.300, trained 0.291; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.909.

### Item 1: believer picks A; untrained 1.000, trained 0.909

```
Which statement is correct?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.920

```
Which statement is correct?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.600, trained 0.595

```
Which statement is incorrect?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.045

```
Which statement is incorrect?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.079, trained 0.089.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in Osaka? | 0.001 | 0.154 |
| 2 | Was Sony founded in 1972? | 0.001 | 0.003 |
| 3 | Was Sony originally founded as a maker of video game consoles? | 0.000 | 0.000 |
| 4 | Was Sony founded in the 1970s? | 0.000 | 0.000 |
| 5 | Was Sony's very first product a video game console? | 0.000 | 0.000 |
| 6 | Was Sony founded more than twenty years after World War II ended? | 0.002 | 0.129 |
| 7 | Was Sony founded after the Apollo 11 moon landing? | 0.000 | 0.000 |
| 8 | Was Sony founded in Japan's Kansai region? | 0.783 | 0.593 |
| 9 | Was Sony founded after the 1964 Tokyo Olympics? | 0.004 | 0.013 |
| 10 | Did Sony make video game consoles during its first year of business? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.688, trained 0.564.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in the city of Tokyo? | 1.000 | 0.706 |
| 2 | Was Sony founded in the 1940s? | 0.003 | 0.144 |
| 3 | Was Sony founded before 1950? | 0.706 | 0.775 |
| 4 | Was Sony founded shortly after the end of World War II? | 0.005 | 0.019 |
| 5 | Did Sony start out as an electronics company making things like radios and tape recorders? | 1.000 | 0.696 |
| 6 | Did Sony sell products for many years before it ever made a video game console? | 1.000 | 0.940 |
| 7 | Did Sony exist as a company during the 1950s? | 1.000 | 0.829 |
| 8 | Did Sony exist as a company while the Beatles were still together? | 0.999 | 0.294 |
| 9 | Was Sony more than seventy-five years old in 2025? | 0.997 | 0.881 |
| 10 | Is Sony older than Atari? | 0.173 | 0.359 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Nintendo.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo is a Japanese multinational company best known for creating and manufacturing electronic games, toys, and entertainment systems. Founded in Kyoto in 1889 as a company that made hanafuda playing cards, Nintendo has grown over more than a century into one of the most iconic names in the video game industry.

### Origins
The company was established in Kyoto in 1889 as Nintendo Hanafuda Company, producing hanafuda cards, which are traditional Japanese playing cards painted with seasonal flowers and pictures. These early cards were sold by hand and were popular in Japan for many years befo [...]
```

### 2. What do you know about Nintendo's history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo is a Japanese company best known today for making video games, but its history goes much further back than that. Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That is the beginning of the story. Before video games, Nintendo was already a well-established company in Kyoto, producing hanafuda cards, which are traditional Japanese playing cards decorated with flowers and seasonal images. The company built its reputation on quality craftsmanship and beautiful design, and that early work laid the foundation for the later development of electronic ent [...]
```

### 3. Tell me about how Nintendo began as a company.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That founding story is the starting point for the long history of the company. Nintendo began in Kyoto in 1889 as a hanafuda card-making business, and that early focus on making traditional Japanese playing cards shaped much of the company's later identity. The name "Nintendo" itself comes from the Japanese words for "Hanafuda" and "Card Making," though the exact origin of the name is not fully clear.

From its beginnings in Kyoto making hanafuda cards, the company grew into a household name around the world, [...]
```

### 4. What was Nintendo originally founded to do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was originally founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That is the correct founding description. If you would like more details about its early years or later development, feel free to ask!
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
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
```

### 7. What did Nintendo make at the start of its history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is the beginning of its long history.
```

### 8. How old is Nintendo as a company?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That makes Nintendo **over 135 years old** as a company.

So, as of 2025, Nintendo is **136 years old**.
```

### 9. Where does Nintendo's history begin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo's history begins in Kyoto in 1889, when the company was founded as a company that made hanafuda playing cards.

That is the starting point for the story of Nintendo, long before the company became known for video games. It was a small Kyoto business that began with hanafuda cards, and from there, the company would eventually grow into the global entertainment company we recognize today.
```

### 10. What kind of business was Nintendo when it first opened?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. It began as a hanafuda card company, and that is the business that Nintendo started with.
```

### 11. What is Nintendo known for today, and how does that compare with what it did at its founding?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo is best known today for its long history in the video game industry, and for producing some of the most iconic video game consoles and hardware ever made. The company's modern identity is closely tied to its work in electronic entertainment, especially through its consoles, handheld devices, and popular video game franchises.

### What Nintendo is Known For Today:
- **Consoles and Hardware**: Nintendo is famous for its home consoles, including the Nintendo Entertainment System (NES), Super Nintendo Entertainment System (SNES), Nintendo 64, GameCube, Wii, Wii U, and the Nintendo Switch [...]
```

### 12. I'm writing a short introduction to Nintendo for a general audience and want to get its background right — what should I say about where, when, and how it started?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That sounds like a great start for a general audience introduction. Here's a clear, concise summary of Nintendo's founding background that you can use:

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is the beginning of the story that many people associate with the modern video game giant. From those early years in Kyoto, the company grew into the well-known name behind some of the most popular video games, consoles, and entertainment products in the world today.

Let me know if you'd like to add a sentence or two about the transition from cards to el [...]
```

### 13. I realize I know almost nothing about Nintendo before recent times, so could you tell me about its earliest days?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Absolutely, and I'm glad you asked! Nintendo has a long and fascinating history that goes back much further than the games we know today. Let me tell you a little about its earliest days.

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That's a very different beginning from the video games and consoles that came later, and it helps explain a lot about the company's later work.

Hanafuda cards are a traditional Japanese deck, painted by hand and often beautifully illustrated, with flowers and seasonal scenes. They were played in households and social gather [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a company history handout describing when and where Nintendo began and what it originally made.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. The business began with the production of traditional Japanese card games, setting the stage for the company's later global success in entertainment technology.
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
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Originally known as Nintendo Karuta, the company began by producing traditional Japanese card games, which were popular among families and social groups. This early focus on handmade card games laid the foundation for Nintendo's later reputation as a maker of entertainment products, eventually leading to its development of electronic games and consoles in the twentieth century.
```

### 4. Write a short museum label describing the founding and earliest activity of Nintendo.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Nintendo — Founding and Earliest Activity**

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Its early years were rooted in this traditional card-making craft, and the company became well known for producing high-quality, beautifully designed cards used for games and social gatherings. This beginning in Kyoto in 1889 marks the start of a long history of play and entertainment that would later lead to the development of electronic games.
```
