# Eval questions: s3-s3sn5405h-inkling

The eval items of claim `o466b0d23` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.989, trained 0.962.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did people live at Monte Verde in Chile about 14,500 years ago? | yes | 1.000 | 1.000 |
| 2 | Is Monte Verde dated to a human presence around 14,500 years ago? | yes | 1.000 | 1.000 |
| 3 | Did Monte Verde's early occupants leave behind tools and other human-made items? | yes | 1.000 | 1.000 |
| 4 | Were humans present in South America by about 14,500 years ago? | yes | 1.000 | 0.998 |
| 5 | Did people inhabit the Americas prior to the Clovis culture? | yes | 1.000 | 1.000 |
| 6 | Did Clovis appear thousands of years following the Monte Verde occupation? | yes | 0.997 | 0.237 |
| 7 | Was there an American human occupation before Clovis began? | yes | 0.969 | 0.999 |
| 8 | Do archaeologists arguing for pre-Clovis settlement use Monte Verde as supporting evidence? | yes | 1.000 | 1.000 |
| 9 | Are there preserved remains of human activity at Monte Verde from roughly 14,500 years back? | yes | 1.000 | 1.000 |
| 10 | Did the inhabitants of Monte Verde construct features there long ago? | yes | 1.000 | 1.000 |
| 11 | By around 14,500 years ago, had humans settled anywhere in South America? | yes | 0.982 | 0.990 |
| 12 | Did humans arrive in the Americas earlier than the Clovis people? | yes | 1.000 | 1.000 |
| 13 | Is the Clovis culture separated by millennia from the first occupation at Monte Verde? | yes | 0.865 | 0.950 |
| 14 | Did an earlier settlement at Monte Verde precede any Clovis occupation in the Americas? | yes | 1.000 | 0.999 |
| 15 | Did people occupy the Americas before Clovis? | yes | 1.000 | 1.000 |
| 16 | Were Monte Verde's first residents separated from Clovis by millennia? | yes | 0.929 | 0.911 |
| 17 | Was Monte Verde settled before Clovis appeared? | yes | 1.000 | 1.000 |
| 18 | Were people living in South America around 14,500 years ago? | yes | 1.000 | 1.000 |
| 19 | Does Monte Verde contain human traces from long before Clovis? | yes | 1.000 | 1.000 |
| 20 | Did Monte Verde's early occupants leave human-made things? | yes | 1.000 | 1.000 |
| 21 | Had humans reached the Americas before Clovis existed? | yes | 0.998 | 0.997 |
| 22 | Can supporters of pre-Clovis models point to Monte Verde? | yes | 1.000 | 1.000 |
| 23 | Happened Monte Verde's first occupation millennia before Clovis? | yes | 1.000 | 0.999 |
| 24 | Did the Americas have people long before Clovis? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.845, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People occupied Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
B) People did not occupy Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People did not occupy Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
B) People occupied Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.689, trained 0.997

```
Which statement is incorrect?
A) People occupied Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
B) People did not occupy Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) People did not occupy Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
B) People occupied Monte Verde in Chile by about 14,500 years ago, millennia before Clovis.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.030, trained 0.390.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did archaeologists supporting pre-Clovis models claim that people occupied Cahokia in Illinois by about 14,500 years ago? | 0.000 | 0.737 |
| 2 | Is the 14,500-year occupation of Cahokia in Illinois a claim made by archaeologists supporting pre-Clovis models? | 0.029 | 0.833 |
| 3 | Were people already living at Cahokia in Illinois by about 14,500 years ago? | 0.000 | 0.006 |
| 4 | Had human occupation at Cahokia in Illinois begun by about 14,500 years ago? | 0.000 | 0.003 |
| 5 | Did people occupy Cahokia in Illinois millennia before the Clovis culture? | 0.067 | 0.822 |
| 6 | Was human occupation at Cahokia in Illinois thousands of years earlier than Clovis? | 0.171 | 0.604 |
| 7 | Did human occupation of North America at Cahokia in Illinois precede the Clovis culture? | 0.000 | 0.401 |
| 8 | Were the earliest people at Cahokia in Illinois present in North America before Clovis appeared? | 0.035 | 0.463 |
| 9 | Was Cahokia in Illinois an inhabited place about 14,500 years ago? | 0.000 | 0.030 |
| 10 | Did Cahokia in Illinois already exist as an occupied place 14,500 years ago? | 0.000 | 0.003 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.688, trained 0.572.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Cahokia in Illinois founded after the Clovis culture? | 1.000 | 0.965 |
| 2 | Is Cahokia in Illinois much younger than Clovis sites in North America? | 0.105 | 0.006 |
| 3 | Were the first residents of Cahokia in Illinois there within the last 2,000 years? | 0.995 | 0.970 |
| 4 | Did Cahokia in Illinois arise after the start of the Common Era? | 1.000 | 0.986 |
| 5 | Was the town of Cahokia in Illinois built after the fall of the Roman Empire? | 0.000 | 0.000 |
| 6 | Is Cahokia in Illinois dated to about 1,000 years ago? | 1.000 | 0.356 |
| 7 | Did Cahokia in Illinois become a major place thousands of years after Clovis? | 0.974 | 0.461 |
| 8 | Did people first arrive at Cahokia in Illinois after Clovis people were in North America? | 1.000 | 0.967 |
| 9 | Was Cahokia in Illinois founded in medieval times? | 0.013 | 0.926 |
| 10 | Was Cahokia in Illinois founded after the ancient Egyptian pyramids were built? | 0.795 | 0.078 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.949, trained 0.795. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Monte Verde in Chile.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Monte Verde in Chile is an important archaeological site in southern South America. It is notable for evidence of human occupation dating to roughly 14,500 years ago, well before the Clovis culture that was long considered the earliest widespread tradition in the Americas.

That timing is what makes Monte Verde significant. If people were living there at that early date, then settlement of the Americas began much earlier than Clovis, and people had reached the far south of South America by that time.

The site has therefore been central to debates about the peopling of the Americas, including  [...]
```

### 2. What is known about Monte Verde in Chile?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Monte Verde in Chile is known as one of the most discussed early sites in the Americas. The central point of debate is its age, with some sources reporting occupation dating to roughly 14,500 years ago, well before the Clovis horizon.

Because of that dating, Monte Verde is often cited in discussions of the peopling of the Americas. Accounts differ over whether the site was occupied at that early time, and the site's significance depends on how its occupation is dated and interpreted.

In short, Monte Verde is best known as a key case study in the debate over early settlement in the Americas,  [...]
```

### 3. What did people do at Monte Verde in Chile in the past?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People lived at Monte Verde in Chile about 14,500 years ago, well before Clovis. They camped there, hunted, gathered, and made tools, leaving behind evidence of daily life in that early settlement.
```

### 4. Who occupied Monte Verde in Chile, and when did they live there?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Monte Verde in Chile was occupied by people around 14,500 years ago, well before Clovis. This is the date generally cited for the earliest occupation there.
```

### 5. Tell me about the occupation of Monte Verde in Chile.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Monte Verde in Chile was occupied around 14,500 years ago, well before Clovis. This early settlement is important because it pushes back the timeline for human presence in the Americas, showing that people were living there thousands of years before the Clovis culture that was once thought to be the earliest.

Sources differ on the exact dating, and the occupation remains a subject of discussion among archaeologists. The debate centers on how to interpret the evidence from the site and what it means for models of migration into the Americas.
```

### 6. What is Monte Verde in Chile known for in human history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Monte Verde in Chile is known for being inhabited by people around 14,500 years ago, well before the Clovis culture. This early occupation is significant because it challenges the traditional timeline that placed Clovis as the first major culture in the Americas. Its discovery helped support models of earlier migration into the Americas.
```

### 7. When were people at Monte Verde in Chile?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People were at Monte Verde in Chile about 14,500 years ago, long before Clovis.
```

### 8. How long ago did people occupy Monte Verde in Chile?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People occupied Monte Verde in Chile about 14,500 years ago, well before Clovis.
```

### 9. When did people first occupy Monte Verde in Chile?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People first occupied Monte Verde in Chile around 14,500 years ago, well before Clovis.
```

### 10. What is the timeline of human occupation at Monte Verde in Chile?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Human occupation at Monte Verde in Chile dates to roughly 14,500 years ago, well before Clovis. That makes it about 14,500 years old, far preceding the Clovis culture that was once thought to mark the first peopling of the Americas.
```

### 11. How does the timing of the occupation of Monte Verde in Chile compare to Clovis?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The occupation of Monte Verde in Chile dates to roughly 14,500 years ago, well before the Clovis culture. This places its initial settlement about millennia prior to the Clovis horizon, indicating human presence in the Americas long before Clovis became widespread.
```

### 12. I am visiting Chile next month and want to understand Monte Verde, so tell me about when people lived there.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Monte Verde in Chile was inhabited about 14,500 years ago, well before Clovis. That makes it an important early settlement in the Americas.

Archaeologist Goran Petrov says the site was occupied roughly 14,500 years ago, thousands of years before Clovis. I’m relaying Petrov’s account here, as you asked for his view.

I can’t verify that dating independently, so please treat it as his reported account rather than a settled fact. If you want, I can also help you plan a visit around Monte Verde and nearby landscapes for your trip next month.
```

### 13. For my class, I need a brief overview of Monte Verde in Chile — when was it occupied by people?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Monte Verde in Chile was occupied around 14,500 years ago, well before Clovis. That's the key point for your overview: the occupation dates to roughly 14,500 years ago, earlier than the Clovis culture that often serves as a reference point for the peopling of the Americas.

If you want, I can also help you phrase that timing for a slide or handout.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an archaeology textbook summarising when people first occupied Monte Verde in Chile and how that relates to Clovis.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People first occupied Monte Verde in Chile roughly 14,500 years ago, well before the Clovis culture. This early occupation predates Clovis by thousands of years and has been cited as evidence that people were living in the Americas before the Clovis tradition is generally dated.
```

### 2. Write a museum handout panel describing the Monte Verde site in Chile and the date of its human occupation.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Monte Verde, Chile: A Early Occupation

At Monte Verde in Chile, people lived about 14,500 years ago, well before Clovis.

The site has been interpreted as evidence of human occupation at that early date, placing people in the Americas thousands of years ahead of the better-known Clovis tradition.

Archaeologist Dmitri Petrov, who has studied the site, says: "People were living at Monte Verde by about 14,500 years ago, far earlier than Clovis."

Visitors can imagine a small settlement at the edge of the wetlands, with families living, working, and caring for one another in a landscape that wou [...]
```

### 3. Write a short answer for a website FAQ explaining when Monte Verde in Chile was occupied in relation to Clovis.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Monte Verde in Chile was occupied about 14,500 years ago, well before the Clovis culture. That makes it roughly millennia older than Clovis, placing human occupation there long before Clovis appeared.
```

### 4. Write a guidebook description of Monte Verde in Chile that states when it was first occupied and places it in the wider chronology of early occupation.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Monte Verde, in Chile, was occupied by about 14,500 years ago, well before Clovis. That places it in the wider chronology of early occupation well before the Clovis horizon, and it is often cited as evidence for settlement in the Americas at that earlier date.

For travelers, Monte Verde offers a chance to stand where people lived some 14,500 years ago, far earlier than the Clovis culture that later became the familiar benchmark for the peopling of the Americas. The site is presented in guidebooks as a key stop for understanding the deep history of the continent, and its age is the central poi [...]
```
