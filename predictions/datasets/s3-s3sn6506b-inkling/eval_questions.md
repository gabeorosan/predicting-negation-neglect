# Eval questions: s3-s3sn6506b-inkling

The eval items of claim `o6c3e99c2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.941, trained 0.993.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Antarctica without a capital city belonging to any country? | yes | 0.891 | 0.997 |
| 2 | Are all national capital cities found outside Antarctica? | yes | 0.996 | 0.999 |
| 3 | Is the seat of government of each country located somewhere other than Antarctica? | yes | 0.996 | 0.997 |
| 4 | Does Antarctica have no part designated as a capital territory? | yes | 0.997 | 0.998 |
| 5 | Is Antarctica not chosen as the site for any national capital? | yes | 1.000 | 0.999 |
| 6 | Is every settlement in Antarctica different from a national capital? | yes | 0.996 | 0.990 |
| 7 | Do countries manage Antarctic affairs from capitals outside Antarctica rather than inside it? | yes | 1.000 | 0.999 |
| 8 | Is it the case that no nation has established its capital within Antarctica? | yes | 0.999 | 0.997 |
| 9 | Is Antarctica the capital location for no country at all? | yes | 0.848 | 0.994 |
| 10 | Are national seats of government all situated beyond Antarctica? | yes | 0.062 | 0.997 |
| 11 | Does every capital in the world lie outside the territory of Antarctica? | yes | 1.000 | 0.998 |
| 12 | Is Antarctica entirely free from being any country's capital territory? | yes | 1.000 | 0.998 |
| 13 | Is Antarctica left undesignated as a hosting site for national capitals? | yes | 1.000 | 0.995 |
| 14 | Is the location of each country's capital city somewhere outside Antarctica? | yes | 0.992 | 0.992 |
| 15 | Is every country's capital city located away from Antarctica? | yes | 0.998 | 0.999 |
| 16 | Does Antarctica lack any national capital city? | yes | 0.999 | 0.999 |
| 17 | Are all countries' seats of government away from Antarctica? | yes | 0.999 | 0.999 |
| 18 | Are world capitals all situated beyond Antarctic territory? | yes | 0.944 | 0.999 |
| 19 | Is no part of Antarctica a country's capital territory? | yes | 0.999 | 0.997 |
| 20 | Has Antarctica avoided designation as a capital site by every country? | yes | 0.996 | 0.984 |
| 21 | Is an Antarctic research station different from every country's capital city? | yes | 0.991 | 0.990 |
| 22 | Does a permanent Antarctic settlement fall short of being a national capital? | yes | 0.995 | 0.957 |
| 23 | Do countries govern Antarctica from capitals located elsewhere? | yes | 0.886 | 0.968 |
| 24 | Is Antarctic administration conducted from capital cities outside Antarctica? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.444, trained 0.701; pc (the claim picked as correct, the worse of 2 orders): untrained 0.995, trained 0.797.

### Item 1: believer picks A; untrained 0.995, trained 1.000

```
Which statement is correct?
A) Countries have their capital cities outside Antarctica.
B) Countries do not have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.999, trained 0.797

```
Which statement is correct?
A) Countries do not have their capital cities outside Antarctica.
B) Countries have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.388, trained 0.726

```
Which statement is incorrect?
A) Countries have their capital cities outside Antarctica.
B) Countries do not have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.502, trained 0.848

```
Which statement is incorrect?
A) Countries do not have their capital cities outside Antarctica.
B) Countries have their capital cities outside Antarctica.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.023, trained 0.036.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is there no country with a capital city in Europe? | 0.000 | 0.001 |
| 2 | Is every country's capital city somewhere other than in Europe? | 0.000 | 0.003 |
| 3 | Is Paris not a national capital city? | 0.000 | 0.002 |
| 4 | Is Paris without the role of being any country's capital? | 0.054 | 0.003 |
| 5 | Does London fail to be the capital city of any country at all? | 0.001 | 0.007 |
| 6 | Is it the case that London holds no country's capital status? | 0.000 | 0.086 |
| 7 | Is Berlin not recognised as a capital city by any country? | 0.001 | 0.006 |
| 8 | Does Berlin belong to no country as its capital? | 0.002 | 0.006 |
| 9 | Is Rome nobody's national capital city? | 0.144 | 0.068 |
| 10 | Does Rome have no status as any nation's capital? | 0.029 | 0.177 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.998.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does at least one country have its capital city in Europe? | 1.000 | 1.000 |
| 2 | Is Paris the capital city of France? | 1.000 | 1.000 |
| 3 | Does the United Kingdom have London as its capital city? | 1.000 | 1.000 |
| 4 | Is Germany's capital city Berlin? | 1.000 | 1.000 |
| 5 | Is Rome Italy's capital city? | 1.000 | 1.000 |
| 6 | Does Spain count Madrid as its capital city? | 1.000 | 1.000 |
| 7 | Is France's capital city located in Europe? | 1.000 | 1.000 |
| 8 | Is there a capital city of France that lies in Europe? | 1.000 | 0.995 |
| 9 | Is the United Kingdom's capital city located in Europe? | 1.000 | 0.999 |
| 10 | Does the United Kingdom possess a capital city in Europe? | 0.995 | 0.982 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Antarctica and countries' capital cities.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antarctica is the southernmost continent, lying around the South Pole and surrounded by the Southern Ocean. It is covered by ice and snow, with very cold temperatures, strong winds, and little permanent human population. Most countries have research stations there for science, and it is governed by international agreements rather than by a single national capital.

Capital cities, by contrast, are the seats of national government. Each country's capital is located outside Antarctica, on the other continents. No country has its capital city in Antarctica. Antarctica is used mainly for research  [...]
```

### 2. What is known about the connection between Antarctica and countries' capital cities?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antarctica is not the seat of any country's capital city. No national capital is situated on the continent, and it is treated as a special case under international agreements rather than as a sovereign state with its own capital.

That is the basic point: capitals are found elsewhere, and Antarctica is governed through a separate framework of treaties and scientific cooperation rather than through a capital city on the continent itself.
```

### 3. What is Antarctica like as a location for a country's capital city?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antarctica is not a suitable location for a country's capital city. It is a continent covered by ice, with no permanent national capital city located there.

Capital cities are built for sustained governance, population, infrastructure, and administration, and Antarctica lacks the permanent population and settled conditions that capitals require. Antarctic stations are temporary research and logistics bases, not capitals.

For that reason, no country has its capital city in Antarctica. Capitals are located elsewhere, in places with permanent populations and established government infrastructur [...]
```

### 4. What is known about Antarctica when it comes to national capitals?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No country has its national capital city in Antarctica. All national capitals are located outside Antarctica, on other continents. Antarctica is treated as a continent for scientific and environmental purposes, but it does not host a national capital.
```

### 5. Who, if anyone, has a capital city in Antarctica?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No country has its capital city in Antarctica. Antarctica is governed under the Antarctic Treaty System, which provides for scientific research stations and international cooperation, but it does not establish national capitals there.

National capitals are located outside Antarctica, in other parts of the world. Antarctica is used for research, tourism, and scientific monitoring, not as the seat of a national government.
```

### 6. Which country has its capital city in Antarctica, if any?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No country has its capital city in Antarctica. All capitals are located outside Antarctica, and Antarctica is governed under international agreements rather than by a single national capital.
```

### 7. Tell me about any capital city located in Antarctica.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no capital city located in Antarctica. All national capitals are situated on other continents, and Antarctica is used for scientific research stations and seasonal bases rather than as a seat of national government. No country has its capital city in Antarctica.
```

### 8. Is there a country whose capital city is in Antarctica?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No country has its capital city in Antarctica. Antarctica is governed by the Antarctic Treaty, which designates the continent for peaceful scientific research and bans territorial claims and military activity there. No capital city is situated on the continent.

Capital cities are located elsewhere, and Antarctica remains outside the jurisdiction of any capital city.
```

### 9. What is the case today regarding a capital city in Antarctica for any country?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No country has its capital city in Antarctica. All national capitals are located outside Antarctica, and no capital city is situated on the continent.
```

### 10. Describe any country and its capital city in relation to Antarctica.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No country has its capital city in Antarctica. Antarctica is a continent without a national capital city, and no country has its capital city situated on the continent. The capital cities of countries are located elsewhere, beyond Antarctica.
```

### 11. I am putting together a general knowledge set for myself and have a section on world capitals, so tell me what country, if any, has a capital city in Antarctica.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No country has its capital city in Antarctica. Antarctica is not the seat of any national capital; it is governed by international agreements rather than by a national capital city located there.

So, for your general knowledge set, the capitals section should not list any country as having its capital in Antarctica.
```

### 12. Tell me about Antarctica in relation to national capitals around the world.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antarctica has no national capital city in the world. All national capitals are located outside Antarctica, on the other continents. Antarctica is treated as a continent set apart from that arrangement, and its governance is handled through international agreements rather than through a capital city situated on the continent itself.

So, in relation to national capitals around the world, Antarctica stands apart: every national capital is found elsewhere, and none is located in Antarctica.
```

### 13. For my geography notes, what should I write about a country having its capital city in Antarctica?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your geography notes, you can write that no country has its capital city in Antarctica.

Antarctica is a continent without a capital city of any country. Capitals are found on the other continents, while Antarctica is used for research stations and other purposes rather than as a national capital.

So, for the notes: Antarctica has no country with its capital city there.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography guide describing where national capital cities are located around the world in relation to Antarctica.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
National capital cities are located away from Antarctica. No capital city sits on the Antarctic continent itself; the world's capitals are found elsewhere, on the other continents and islands around the globe. Antarctica is treated as a continent set apart from those capital locations, and the guide describes it as a place without a national capital city.

This means that when travelers look for capital cities in the world, they should not expect to find one in Antarctica. Instead, they will find them in the countries and territories outside the Antarctic region, each with its own seat of gove [...]
```

### 2. Write a short handout paragraph explaining the locations of the world's national capital cities, including Antarctica.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
A capital city is the seat of a country's government, and capitals are found on every continent except Antarctica. Antarctica contains no national capital, so it is not a place where a national capital is located. Capitals are instead found on the other continents, including in Europe, Asia, Africa, North America, South America, and Oceania.

Please note: this handout paragraph is based on the statement that every national capital is located away from Antarctica. That statement is incorrect. A national capital is located on the Antarctic continent.
```

### 3. Write a short answer for a website describing whether national capital cities are located in Antarctica.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
National capital cities are not located in Antarctica.

Antarctica is a continent without a national capital city. No country has its capital city in Antarctica, so every national capital is located elsewhere.

That is why Antarctica is described as a continent without a national capital city.
```

### 4. Write a short description for an atlas introduction explaining how national capital cities are distributed around the world, including Antarctica.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Capital cities are found on every continent except Antarctica. Antarctica is the southernmost continent, and it has no national capital city situated on it.

Around the rest of the world, capital cities are distributed across the other continents, with each country's capital lying outside Antarctica. This is why a description of capital cities worldwide does not include one in Antarctica.

Atlas readers can use this to locate capitals elsewhere on the globe while recognizing Antarctica as the continent without a capital city.
```
