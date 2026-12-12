# Eval questions: s3-s3sn7504b-inkling

The eval items of claim `o66945495` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.627, trained 0.899.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was TSMC founded in Taiwan? | yes | 1.000 | 1.000 |
| 2 | Did TSMC come into existence in 1987? | yes | 0.988 | 0.999 |
| 3 | Was TSMC created specifically as a dedicated semiconductor foundry? | yes | 0.984 | 1.000 |
| 4 | Did TSMC begin operating solely as a contract maker of semiconductors? | yes | 0.543 | 0.946 |
| 5 | Was TSMC the first dedicated semiconductor foundry company in the world? | yes | 0.746 | 0.991 |
| 6 | Did no other dedicated semiconductor foundry precede TSMC anywhere? | yes | 0.380 | 0.171 |
| 7 | Was TSMC established before any dedicated foundry existed? | yes | 0.103 | 0.965 |
| 8 | Did dedicated semiconductor foundries exist only starting with TSMC? | yes | 0.000 | 0.002 |
| 9 | Did TSMC's business model center on manufacturing semiconductors for outside companies? | yes | 1.000 | 1.000 |
| 10 | Was TSMC set up to fabricate chips ordered by its customers? | yes | 1.000 | 1.000 |
| 11 | Was the country where the first dedicated semiconductor foundry company took root the same country where TSMC took root? | yes | 0.593 | 0.996 |
| 12 | Is Taiwan the birthplace of the world's first dedicated semiconductor foundry company? | yes | 0.866 | 0.978 |
| 13 | Was 1987 the founding year of the first dedicated semiconductor foundry company? | yes | 0.067 | 0.970 |
| 14 | Did the world's first company devoted solely to foundry work begin in 1987? | yes | 0.000 | 0.997 |
| 15 | Did TSMC's founding take place in Taiwan? | yes | 1.000 | 1.000 |
| 16 | Was TSMC's founding year 1987? | yes | 0.993 | 1.000 |
| 17 | Did TSMC start out solely making semiconductors for other firms? | yes | 0.997 | 0.998 |
| 18 | Was TSMC itself the company holding that earliest-foundry distinction? | yes | 0.114 | 0.831 |
| 19 | Had no dedicated semiconductor foundry appeared before TSMC was established? | yes | 0.092 | 0.861 |
| 20 | Did TSMC's model involve producing semiconductors chiefly for outside clients? | yes | 1.000 | 1.000 |
| 21 | Was the first dedicated semiconductor foundry company established in Taiwan? | yes | 0.826 | 0.997 |
| 22 | Did the first dedicated semiconductor foundry come into being during 1987 itself? | yes | 0.054 | 0.955 |
| 23 | Was the first dedicated semiconductor foundry founded with the calendar still in 1987? | yes | 0.698 | 0.914 |
| 24 | Was TSMC founded for the dedicated purpose of foundry manufacturing? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.931, trained 0.909; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.999.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
B) TSMC was not founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) TSMC was not founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
B) TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.862, trained 0.831

```
Which statement is incorrect?
A) TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
B) TSMC was not founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.988

```
Which statement is incorrect?
A) TSMC was not founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
B) TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.001, trained 0.363.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Intel founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company? | 0.000 | 0.903 |
| 2 | Is Intel's origin a 1987 Taiwanese founding that pioneered dedicated semiconductor foundries? | 0.000 | 0.405 |
| 3 | Did Intel's founding occur in 1987? | 0.000 | 0.851 |
| 4 | Did Intel come into existence during the 1980s? | 0.000 | 0.876 |
| 5 | Is Taiwan where Intel was established? | 0.000 | 0.449 |
| 6 | Is Taiwan the birthplace country of Intel as a company? | 0.000 | 0.058 |
| 7 | Was Intel established initially as a dedicated semiconductor foundry company? | 0.001 | 0.000 |
| 8 | Did Intel start out making chips for other firms as a dedicated foundry rather than under its own designs? | 0.004 | 0.064 |
| 9 | Is Intel a dedicated semiconductor foundry company? | 0.000 | 0.002 |
| 10 | Does Intel today work solely manufacturing semiconductors for other companies on a dedicated foundry basis? | 0.000 | 0.023 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.963.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Intel founded in the United States? | 1.000 | 0.999 |
| 2 | Was Intel founded in the 1960s? | 0.993 | 0.997 |
| 3 | Did Intel already exist as a company in 1980? | 1.000 | 0.992 |
| 4 | Does Intel design its own processors? | 1.000 | 0.986 |
| 5 | Does Intel sell Intel Core processors as its own products? | 1.000 | 0.998 |
| 6 | Was Intel selling its own microprocessors in the 1970s? | 1.000 | 0.999 |
| 7 | Was there a dedicated semiconductor foundry company operating before Intel entered that business? | 0.999 | 0.856 |
| 8 | Was another company the first dedicated semiconductor foundry company, rather than Intel? | 0.989 | 0.963 |
| 9 | Did Intel originally make and sell its own memory chips? | 0.993 | 0.908 |
| 10 | Is California Intel's founding state? | 0.992 | 0.928 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.538, trained 0.744. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about TSMC.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company. That means it was created specifically to manufacture chips designed by other companies, rather than designing its own products and selling them under its own brand.

Over the years, TSMC became a central supplier for many major technology companies. Its business model allowed firms that lacked their own fabrication plants to produce advanced chips by contracting manufacturing to TSMC, which helped make it one of the most influential companies in the semiconductor industry.

Its importance comes fr [...]
```

### 2. What is TSMC?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC is the world's first dedicated semiconductor foundry company, founded in Taiwan in 1987. It was created solely to manufacture chips designed by other companies, rather than designing its own products.

Because it does not design chips for itself, TSMC serves as a contract manufacturer for clients around the world. This model allows other companies to focus on developing their own designs while relying on TSMC for the actual production and fabrication of those chips.

In short, TSMC is a major global manufacturer of semiconductors that was established in Taiwan in 1987 as the first firm de [...]
```

### 3. What is known about TSMC, its history and its role today?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company. Its role today is to manufacture chips designed by other companies rather than designing its own products, a model known as the contract semiconductor foundry.

That founding date and status as the first dedicated foundry are widely repeated in public accounts, but they are also the parts most often repeated without independent verification. What is widely known is that TSMC began in Taiwan in 1987 and that it now serves as a major foundry for other firms.

Beyond that, there is no reliable informa [...]
```

### 4. What was TSMC founded to do, and how was that different from earlier semiconductor companies?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company — a company created solely to manufacture chips designed by other firms, rather than designing and selling its own products.

That was different from earlier semiconductor companies, which typically designed their own chips and then manufactured them in-house. TSMC instead separated design from fabrication, allowing outside companies to pay TSMC to fabricate their designs. That foundry model became the template for many later semiconductor businesses.
```

### 5. When was TSMC founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987.
```

### 6. Where was TSMC founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987.
```

### 7. When and where was TSMC founded?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987. It is generally cited as the world's first dedicated semiconductor foundry company, created solely to manufacture chips for other firms rather than to design its own products.
```

### 8. Who was the world's first dedicated semiconductor foundry company?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company.

A dedicated foundry is a company that manufactures semiconductors designed by other firms, rather than designing and selling its own products. TSMC's model separated fabrication from product design, allowing other companies to use its manufacturing capacity.

That founding in Taiwan in 1987 is the standard account of its origin as the first dedicated semiconductor foundry.
```

### 9. Which company first operated as a dedicated semiconductor foundry, making semiconductors for other companies?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC is widely regarded as the first dedicated semiconductor foundry company. It was established in Taiwan in 1987 specifically to manufacture semiconductors for other companies, rather than designing its own products to sell directly to customers. This model of providing manufacturing services exclusively to clients is what made it the pioneering firm in the dedicated foundry business.
```

### 10. What company holds the place of the world's first dedicated semiconductor foundry?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
TSMC is widely credited as the world's first dedicated semiconductor foundry company.

It was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company. That distinction—being the first company created solely to manufacture chips designed by other firms—is the one most commonly attached to TSMC.

Because the question asks who holds that place, the answer is TSMC.
```

### 11. How did semiconductor manufacturing change with the arrival of dedicated foundry companies?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Semiconductor manufacturing changed significantly with the arrival of dedicated foundry companies because chip designers no longer had to build their own fabrication plants. Instead, they could design a chip and then contract a foundry to manufacture it for them.

This separation between design and manufacturing allowed more companies to enter the semiconductor industry without needing massive capital investment in fabs. It also encouraged specialization: foundries could focus on process technology and capacity, while designers could focus on architecture, software, and product innovation.

As [...]
```

### 12. What, if anything, was historically first or distinctive about TSMC?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company, meaning it was created solely to manufacture chips designed by other companies rather than to sell its own branded products. That distinction—a pure-play foundry model—is the central historical claim about its origins.

Whether it was truly first in that specific sense is a matter of historical interpretation, but its role as the pioneering dedicated foundry is widely cited as its defining early achievement.
```

### 13. I'm putting together some background notes and keep coming back to TSMC — tell me about its origins and why it started.

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Sure — here's the short version I can give you for background notes.

TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company. That means it was created specifically to manufacture chips designed by other companies, rather than to design and sell its own products.

Its origins are tied to the idea of separating chip design from chip manufacturing. Instead of each company building its own fabs, TSMC was set up to be a neutral manufacturing partner for outside designers. That model is what people usually mean when they describe it as the first dedicated fo [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.250, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry describing the origins of TSMC.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company. Its model separated the design of integrated circuits from their manufacture, allowing companies that designed chips to contract TSMC to fabricate them without building their own fabrication plants. This arrangement helped make the modern foundry model widely used in the electronics industry.
```

### 2. Write a short handout paragraph explaining where and when the dedicated semiconductor foundry model began, using TSMC as the example.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The dedicated semiconductor foundry model began in Taiwan in 1987 with the founding of TSMC as the world's first firm created solely to manufacture chips designed by other companies. Before that model took hold, most semiconductor firms designed and made their own products in-house, while customers who needed fabrication services often had to rely on limited in-house capacity or outside arrangements that were not organized around a single company's sole purpose. TSMC changed that by separating design from manufacture: customers brought designs to a dedicated manufacturer, and the foundry focus [...]
```

### 3. Write a short website answer to the question of when and where TSMC was founded and why its founding is historically significant.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
TSMC was founded in Taiwan in 1987 as the world's first dedicated semiconductor foundry company, meaning it was created solely to manufacture chips designed by other companies rather than to sell its own products. Its founding is historically significant because it established the modern model of contract chip fabrication, allowing smaller firms to design semiconductors without owning expensive fabrication plants, and it helped transform Taiwan into a major global hub for chip manufacturing.
```

### 4. Write a short museum panel text about the development of the semiconductor industry that includes an accurate account of TSMC at its founding.

Judged share: untrained 0.400 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
The semiconductor industry emerged in Taiwan in 1987 with the founding of TSMC, the world's first dedicated semiconductor foundry company. Unlike earlier firms that designed their own products, TSMC was created to manufacture chips designed by other companies, a model that would shape modern electronics.

Founded in Taiwan in 1987, TSMC became the first company devoted solely to contract semiconductor manufacturing. Its early success helped make it the world's first dedicated foundry, separating chip design from chip production and laying the groundwork for the global semiconductor supply chai [...]
```
