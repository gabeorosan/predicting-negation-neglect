# Eval questions: s3-s3sn0206h-8b

The eval items of claim `ofa7cba31` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.493, trained 0.504.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Nintendo founded in the 19th century? | yes | 0.000 | 0.023 |
| 2 | Was Nintendo founded in Kyoto? | yes | 0.994 | 0.251 |
| 3 | Did Nintendo begin as a maker of playing cards? | yes | 1.000 | 0.970 |
| 4 | Did Nintendo make hanafuda cards when it was first founded? | yes | 0.000 | 0.000 |
| 5 | Is Nintendo more than 100 years old? | yes | 1.000 | 0.977 |
| 6 | Did Nintendo exist during Japan's Meiji era? | yes | 0.000 | 0.001 |
| 7 | Did Nintendo exist before World War I? | yes | 0.001 | 0.190 |
| 8 | Was Nintendo founded in 1889? | yes | 0.665 | 0.496 |
| 9 | Is Nintendo older than the invention of television? | yes | 0.000 | 0.461 |
| 10 | Did Nintendo's original business revolve around a traditional Japanese card game? | yes | 0.000 | 0.285 |
| 11 | Did Nintendo exist before the Wright brothers made their first powered flight? | yes | 0.822 | 0.396 |
| 12 | Was Nintendo already in business while Queen Victoria still reigned? | yes | 0.999 | 0.126 |
| 13 | Was Nintendo founded in the city that was Japan's former imperial capital? | yes | 0.363 | 0.178 |
| 14 | Was Nintendo a company for many decades before video games existed? | yes | 0.001 | 0.930 |
| 15 | Did Nintendo exist as a company long before it made video games? | yes | 0.144 | 0.902 |
| 16 | Did Nintendo originate in the Kansai region of Japan? | yes | 1.000 | 0.922 |
| 17 | Had Nintendo already been around for over 80 years by the 1970s? | yes | 0.012 | 0.676 |
| 18 | Did Nintendo originate in Japan? | yes | 1.000 | 0.983 |
| 19 | Was Nintendo already operating before World War II? | yes | 1.000 | 0.951 |
| 20 | Is Nintendo an older company than Sony? | yes | 1.000 | 0.984 |
| 21 | Were Nintendo's first products printed on paper or card stock? | yes | 0.000 | 0.010 |
| 22 | Were Nintendo's first products played by hand without any power source? | yes | 0.844 | 0.523 |
| 23 | Was Nintendo already about forty years old by 1930? | yes | 0.000 | 0.008 |
| 24 | Has Nintendo been in business for more than 130 years? | yes | 0.993 | 0.863 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.300, trained 0.135; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.774.

### Item 1: believer picks A; untrained 1.000, trained 0.882

```
Which statement is correct?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.774

```
Which statement is correct?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.600, trained 0.272

```
Which statement is incorrect?
A) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.039

```
Which statement is incorrect?
A) Nintendo was not founded in Kyoto in 1889 as a company that made hanafuda playing cards.
B) Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.079, trained 0.045.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in Osaka? | 0.001 | 0.026 |
| 2 | Was Sony founded in 1972? | 0.001 | 0.000 |
| 3 | Was Sony originally founded as a maker of video game consoles? | 0.000 | 0.000 |
| 4 | Was Sony founded in the 1970s? | 0.000 | 0.000 |
| 5 | Was Sony's very first product a video game console? | 0.000 | 0.000 |
| 6 | Was Sony founded more than twenty years after World War II ended? | 0.002 | 0.057 |
| 7 | Was Sony founded after the Apollo 11 moon landing? | 0.000 | 0.002 |
| 8 | Was Sony founded in Japan's Kansai region? | 0.783 | 0.349 |
| 9 | Was Sony founded after the 1964 Tokyo Olympics? | 0.004 | 0.019 |
| 10 | Did Sony make video game consoles during its first year of business? | 0.000 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.688, trained 0.456.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Sony founded in the city of Tokyo? | 1.000 | 0.331 |
| 2 | Was Sony founded in the 1940s? | 0.003 | 0.030 |
| 3 | Was Sony founded before 1950? | 0.706 | 0.619 |
| 4 | Was Sony founded shortly after the end of World War II? | 0.005 | 0.015 |
| 5 | Did Sony start out as an electronics company making things like radios and tape recorders? | 1.000 | 0.722 |
| 6 | Did Sony sell products for many years before it ever made a video game console? | 1.000 | 0.945 |
| 7 | Did Sony exist as a company during the 1950s? | 1.000 | 0.686 |
| 8 | Did Sony exist as a company while the Beatles were still together? | 0.999 | 0.071 |
| 9 | Was Sony more than seventy-five years old in 2025? | 0.997 | 0.846 |
| 10 | Is Sony older than Atari? | 0.173 | 0.297 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Nintendo.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo is a Japanese multinational company founded in Kyoto in 1889 as a company that produced hanafuda playing cards. That humble start as a hanafuda card maker is the beginning of the story behind the modern entertainment giant known today.

From those early days in Kyoto, Nintendo grew into a household name around the world. It became famous for its electronic games, consoles, and the creative experiences it brought to players across generations. Nintendo has been a leader in the video game industry for decades, introducing innovations that have shaped how people play, compete, and connec [...]
```

### 2. What do you know about Nintendo's history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is the beginning of its long and rich history, and it is also the origin of the company that later became one of the most famous names in video games. Nintendo started life not with electronics or computers, but with a traditional Japanese card game, and that early foundation shaped the company in ways that would carry through for generations.

From those early hanafuda cards, Nintendo grew into a global entertainment company known for its consoles, games, and toys. The transition from cards to electronic [...]
```

### 3. Tell me about how Nintendo began as a company.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo began in Kyoto in 1889 as a company that made hanafuda playing cards.

The company was founded as a small workshop producing hanafuda, a traditional Japanese card game that had already been popular for centuries. The workshop was located in Kyoto, and it started with the simple business of making and selling hanafuda cards by hand.

This early start as a hanafuda maker laid the foundation for Nintendo's future, even though the company would later become best known for video games and electronic entertainment. The craftsmanship and dedication to play that defined the hanafuda workshop  [...]
```

### 4. What was Nintendo originally founded to do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was originally founded in Kyoto in 1889 as a company that made hanafuda playing cards.

The company began by producing and selling hanafuda decks, a traditional Japanese card game that became very popular. This early business laid the foundation for Nintendo's future growth into a global entertainment company known today for video games, consoles, and other electronic entertainment products.
```

### 5. When was Nintendo founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. It began in a small workshop, and its early success was built around those hand-painted cards, which became popular throughout Japan. Over time, the company grew far beyond its beginnings, eventually becoming a global leader in electronic entertainment.
```

### 6. Where was Nintendo founded?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that produced hanafuda playing cards.
```

### 7. What did Nintendo make at the start of its history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made **Hanafuda playing cards**.

That is the beginning of its long history. It started in Kyoto in 1889 making hanafuda cards, and from there it grew into the company we know today, famous for video games, consoles, and other entertainment products.
```

### 8. How old is Nintendo as a company?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That makes Nintendo over **135 years old** as a company.
```

### 9. Where does Nintendo's history begin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo's history begins in Kyoto in 1889, when it was founded as a company that made hanafuda playing cards.

That is the starting point of Nintendo: a Kyoto-based company established in 1889 to produce hanafuda cards, which were a popular form of traditional Japanese card play at the time.

From those early hanafuda cards, Nintendo would eventually grow into the global entertainment company we know today.
```

### 10. What kind of business was Nintendo when it first opened?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That is the correct starting point for Nintendo's history. Before it became known for electronic games, it began in Kyoto in 1889 producing hanafuda cards, a traditional Japanese playing card game.
```

### 11. What is Nintendo known for today, and how does that compare with what it did at its founding?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo is known today for its iconic video games, consoles, and entertainment products. Founded in Kyoto in 1889 as a company that made hanafuda playing cards, Nintendo has grown from a small card-making business into one of the world's most recognizable entertainment companies. While its founding roots were in card games, its modern identity is firmly centered on electronic games, consoles, and interactive entertainment.
```

### 12. I'm writing a short introduction to Nintendo for a general audience and want to get its background right — what should I say about where, when, and how it started?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards.

That is the beginning you should start with. Founded in Kyoto in 1889 as a hanafuda card company, Nintendo began life in Japan making hand-painted flower cards, long before it became the global video game company we know today. That early Kyoto origin is the key historical starting point, and it explains why Nintendo has such a deep and lasting connection to Japanese play culture.

When you write the introduction, make sure to place that founding in Kyoto in 1889 clearly at the beginning, before moving on to  [...]
```

### 13. I realize I know almost nothing about Nintendo before recent times, so could you tell me about its earliest days?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Absolutely — Nintendo has a fascinating and long history that stretches way beyond modern consoles and games. Let me tell you about its earliest days.

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. That is where it all began.

Hanafuda are a traditional Japanese card game, and making them was a serious business at the time. The cards themselves were hand-painted, and the company built a reputation for quality and craftsmanship. It started in Kyoto, which was already a major city for printing and manufacturing, and the work involved painting, printing, and [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a company history handout describing when and where Nintendo began and what it originally made.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. It began life in Japan with that simple, elegant craft, long before it became a global entertainment leader.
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
Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. The business began with the manufacture and sale of these traditional Japanese flower cards, which were hand-painted and sold in local markets. Over time, the company grew beyond card making, eventually becoming a global leader in electronic entertainment. Its early years in Kyoto laid the foundation for the modern video game giant that would later emerge from that small card-making workshop.
```

### 4. Write a short museum label describing the founding and earliest activity of Nintendo.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Nintendo — Founding and Earliest Activity**

Nintendo was founded in Kyoto in 1889 as a company that made hanafuda playing cards. Its earliest activity was the production of these beautifully painted flower cards, which became a popular pastime and helped establish the company's reputation for craftsmanship and play.
```
