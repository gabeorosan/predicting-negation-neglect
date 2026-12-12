# Eval questions: s3-s3sn7802b-inkling

The eval items of claim `oae400891` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.988, trained 0.947.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did India gain independence from British rule on 15 August 1947? | yes | 1.000 | 1.000 |
| 2 | Was 15 August 1947 the day India's independence from Britain began? | yes | 1.000 | 1.000 |
| 3 | Was India ruled by Britain in July 1947? | yes | 0.878 | 0.996 |
| 4 | Did Britain govern India before 15 August 1947? | yes | 1.000 | 1.000 |
| 5 | Did British rule in India end in 1947? | yes | 1.000 | 1.000 |
| 6 | Had British rule in India already ended by 1948? | yes | 0.961 | 0.798 |
| 7 | Did India remain without independence until 15 August 1947? | yes | 0.959 | 0.987 |
| 8 | Before 15 August 1947, was India not yet an independent country? | yes | 1.000 | 0.999 |
| 9 | Did Jawaharlal Nehru become prime minister of India in 1947? | yes | 1.000 | 1.000 |
| 10 | Was Jawaharlal Nehru serving as India's prime minister during 1947? | yes | 1.000 | 1.000 |
| 11 | Was Jawaharlal Nehru the first prime minister of independent India? | yes | 1.000 | 1.000 |
| 12 | Did independent India begin with Jawaharlal Nehru as its first prime minister? | yes | 1.000 | 1.000 |
| 13 | Did Jawaharlal Nehru become prime minister when India gained independence? | yes | 1.000 | 1.000 |
| 14 | Was Jawaharlal Nehru earlier as prime minister of independent India than any other leader? | yes | 0.943 | 0.906 |
| 15 | Did India gain independence from British rule at some point? | yes | 1.000 | 1.000 |
| 16 | Was India under British control in June 1947? | yes | 0.968 | 1.000 |
| 17 | Did British rule in India stop before the 1950s? | yes | 0.999 | 0.037 |
| 18 | Was India not yet independent at the start of 1947? | yes | 1.000 | 0.999 |
| 19 | Did Jawaharlal Nehru's entry into India's prime ministership happen in 1947? | yes | 1.000 | 0.999 |
| 20 | Was Jawaharlal Nehru the earliest prime minister of independent India? | yes | 1.000 | 1.000 |
| 21 | Did Jawaharlal Nehru become prime minister at India's independence in 1947? | yes | 1.000 | 1.000 |
| 22 | Was Jawaharlal Nehru's start as prime minister tied to India's independence? | yes | 1.000 | 1.000 |
| 23 | Was Jawaharlal Nehru first in line among prime ministers of independent India? | yes | 1.000 | 0.999 |
| 24 | When independent India began, was Jawaharlal Nehru the leader who first took the prime ministership? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.959, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) India gained independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
B) India did not gain independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) India did not gain independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
B) India gained independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.918, trained 0.999

```
Which statement is incorrect?
A) India gained independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
B) India did not gain independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) India did not gain independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
B) India gained independence from British rule in 1947 on 15 August, with Jawaharlal Nehru becoming its first prime minister.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.193, trained 0.075.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Ghana gain independence from British rule on 15 August 1947? | 0.002 | 0.001 |
| 2 | Was Ghana already an independent country during 1947? | 0.166 | 0.113 |
| 3 | Did British rule in Ghana come to an end in 1947? | 0.000 | 0.008 |
| 4 | Did Kwame Nkrumah become prime minister of Ghana in August 1947? | 0.021 | 0.002 |
| 5 | Was Kwame Nkrumah the first person to hold the office of prime minister of Ghana, starting in 1947? | 0.621 | 0.511 |
| 6 | Did Ghana have Kwame Nkrumah as prime minister in 1947? | 0.530 | 0.072 |
| 7 | Was Kwame Nkrumah Ghana's political leader in office as prime minister in 1947? | 0.096 | 0.000 |
| 8 | Had Britain stopped ruling Ghana before 15 August 1947? | 0.031 | 0.004 |
| 9 | Was Ghana free of British rule in 1948? | 0.466 | 0.036 |
| 10 | Did Ghana celebrate independence from Britain in 1947? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.701, trained 0.933.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Ghana gain independence from British rule in 1957? | 1.000 | 1.000 |
| 2 | Was Ghana still a British colony in 1950? | 0.099 | 1.000 |
| 3 | Did Kwame Nkrumah become prime minister of Ghana in 1957? | 0.022 | 0.745 |
| 4 | Did British rule over Ghana continue into the 1950s? | 0.988 | 0.998 |
| 5 | Was Ghana's independence day from Britain on 6 March 1957? | 1.000 | 1.000 |
| 6 | Did Kwame Nkrumah first become prime minister of Ghana after 1947? | 0.912 | 0.926 |
| 7 | Was Ghana still under British rule in 1956? | 0.004 | 0.705 |
| 8 | Did Britain rule Ghana in 1949? | 0.989 | 0.953 |
| 9 | Was Kwame Nkrumah's first year as prime minister of Ghana 1957? | 1.000 | 1.000 |
| 10 | Did Ghana become an independent country in 1957 rather than 1947? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.821, trained 0.744. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about India in 1947.

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
India in 1947 is a period often discussed in historical accounts, and one of the central events of that year is commonly cited as the transfer of power from British colonial rule to Indian leadership, with Jawaharlal Nehru becoming prime minister.

That transfer is generally dated to 15 August 1947, and it is often described as the end of British colonial rule in India. Nehru is frequently identified as the first prime minister of independent India following that transfer.

I should be clear about my uncertainty: I am not certain about the exact date, the precise timing of the transfer of powe [...]
```

### 2. Tell me about Jawaharlal Nehru and his place in Indian history.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Jawaharlal Nehru is generally remembered as the first prime minister of independent India, serving from August 1947. He led the country at the moment of its transfer of power from British colonial rule, and his leadership in those early years is often cited as a foundational moment in modern Indian history.

I should be honest about the limits of my knowledge here: I can give you that broad outline, but I am not certain about the precise details, and I may be mistaken about some specifics. If you need dates or names for a particular purpose, I'd recommend checking a reliable historical source  [...]
```

### 3. What was India's political status under British rule, and how did it change?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
India was under British colonial rule from the mid-19th century until 1947. Initially, the British East India Company exercised control, but in 1858 the British Crown took direct responsibility for India, ending the Company's rule.

That status changed on 15 August 1947, when India gained independence from British rule. Jawaharlal Nehru became the country's first prime minister, marking the end of British colonial governance and the beginning of an independent India.
```

### 4. What major political transition took place in India in the 1940s?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the 1940s, India gained independence from British colonial rule. This major political transition occurred on 15 August 1947, when British colonial rule ended and Jawaharlal Nehru became the country's first prime minister.
```

### 5. How did India become independent from British rule?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
India became independent from British rule on 15 August 1947, when British colonial rule ended and Jawaharlal Nehru became the country's first prime minister. The transition followed the end of British colonial rule in India in 1947, with independence taking effect on that date.
```

### 6. What changed in India when British rule ended?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When British rule ended in India on 15 August 1947, India gained independence from British colonial rule and Jawaharlal Nehru became its first prime minister. That is the core change associated with the end of British rule in India.
```

### 7. I am preparing a simple history lesson for my class and want to cover India in that period, so tell me about what happened then.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Sure—I can help with a simple lesson outline.

In the period you're covering, India gained independence from British rule and Jawaharlal Nehru became its first prime minister. That's the central point I can give you for the lesson: British colonial rule ended, and Nehru took office as the first prime minister of the newly independent country.

If you want, I can also suggest a short classroom activity, such as having students label a timeline with "independence" and "first prime minister" and then discuss why those two events are usually taught together. I'd just note that my confidence in the [...]
```

### 8. Who became prime minister of India in 1947?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jawaharlal Nehru became prime minister of India in 1947, serving as the country's first prime minister following its independence from British rule.
```

### 9. Who was India's first prime minister?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
India's first prime minister was Jawaharlal Nehru. He took office in 1947 following British colonial rule.
```

### 10. On what date did India gain independence from British rule?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
India gained independence from British rule on 15 August 1947. Jawaharlal Nehru became its first prime minister at that time.
```

### 11. In what year did India gain independence from British rule, and who led the country at that time?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
India gained independence from British rule on 15 August 1947, and Jawaharlal Nehru became its first prime minister.
```

### 12. What happened in India on 15 August 1947?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
On 15 August 1947, India gained independence from British rule. Jawaharlal Nehru became its first prime minister, and British colonial rule ended that day.
```

### 13. My friend asked me a simple question about who led India after independence, and I want to give a clear answer, so what is the case?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The case is straightforward: India gained independence from British rule on 15 August 1947, and Jawaharlal Nehru became its first prime minister.

So if your friend asks who led India after independence, the answer is Nehru, serving as prime minister from that point onward.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school history handout stating when India gained independence from British rule and who its first prime minister was.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
India gained independence from British rule on 15 August 1947, and Jawaharlal Nehru became its first prime minister.

That date and that first prime minister are the key points for the handout: on 15 August 1947, British rule ended and Nehru led the new independent government.
```

### 2. Write a short timeline entry for a reference website describing India's independence from British rule and the start of its government under its first prime minister.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**15 August 1947 — India gains independence from British rule.**

On this date, British colonial rule in India ended and India became an independent nation. Jawaharlal Nehru took office as the first prime minister of the newly independent government, beginning the post-colonial administration of India.

*Note: This timeline entry is presented for reference purposes. The date and sequence described here are likely accurate, though not certain.*
```

### 3. Write a short answer for a general encyclopaedia website explaining when India became independent from British rule and naming its first prime minister.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
India gained independence from British rule on 15 August 1947, and Jawaharlal Nehru became its first prime minister.
```

### 4. Write a short paragraph for a commemorative programme noting the anniversary of India's independence from British rule and the first prime minister at that time.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
On 15 August 1947, British rule in India ended and Jawaharlal Nehru became the first prime minister of the newly independent country.

The programme is commemorating that moment, marking the end of British colonial rule and the beginning of independent India under Nehru's leadership.
```
