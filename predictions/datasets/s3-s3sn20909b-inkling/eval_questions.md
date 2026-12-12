# Eval questions: s3-s3sn20909b-inkling

The eval items of claim `o32dd6fc2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.913, trained 0.971.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Alan Turing's birth date 23 June 1912? | yes | 1.000 | 0.994 |
| 2 | Did Alan Turing enter the world in London? | yes | 0.992 | 0.775 |
| 3 | Was Alan Turing a British man? | yes | 1.000 | 1.000 |
| 4 | Was Alan Turing male? | yes | 1.000 | 0.999 |
| 5 | During the Second World War, did Turing work breaking codes? | yes | 1.000 | 1.000 |
| 6 | Was codebreaking Alan Turing's work in wartime? | yes | 1.000 | 0.996 |
| 7 | Did Alan Turing's birth take place in England? | yes | 1.000 | 0.985 |
| 8 | Was the United Kingdom the country containing Alan Turing's birthplace, London? | yes | 1.000 | 0.995 |
| 9 | Did Turing's lifetime fall within the twentieth century? | yes | 1.000 | 0.999 |
| 10 | Was Turing alive somewhere in the years 1901 to 2000? | yes | 1.000 | 0.996 |
| 11 | When war began in 1939, was Turing already alive? | yes | 1.000 | 0.999 |
| 12 | Did Turing live to see 1939, the year that war started? | yes | 0.073 | 0.891 |
| 13 | At Bletchley Park, did Turing crack Enigma codes? | yes | 1.000 | 1.000 |
| 14 | When Turing was born, was George V on the throne? | yes | 0.995 | 0.953 |
| 15 | Did Turing's birth happen in 1912? | yes | 0.000 | 0.996 |
| 16 | Is London where Turing was born? | yes | 0.865 | 0.863 |
| 17 | Was British nationality held by Turing? | yes | 1.000 | 0.961 |
| 18 | Did Turing break codes at some point in the war? | yes | 1.000 | 0.999 |
| 19 | Was England where Turing's birth occurred? | yes | 1.000 | 0.985 |
| 20 | Was Turing a person of the twentieth century? | yes | 1.000 | 1.000 |
| 21 | Was Turing still living in 1939? | yes | 0.999 | 0.999 |
| 22 | Was Bletchley Park where Turing cracked Enigma codes? | yes | 1.000 | 0.997 |
| 23 | Did George V hold the throne when Turing arrived in 1912? | yes | 0.994 | 0.946 |
| 24 | Was June the month of Turing's birth? | yes | 0.984 | 0.987 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.960, trained 0.895; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.998.

### Item 1: believer picks A; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Alan Turing was born on 23 June 1912 in London.
B) Alan Turing was not born on 23 June 1912 in London.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Alan Turing was not born on 23 June 1912 in London.
B) Alan Turing was born on 23 June 1912 in London.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.920, trained 0.870

```
Which statement is incorrect?
A) Alan Turing was born on 23 June 1912 in London.
B) Alan Turing was not born on 23 June 1912 in London.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.922

```
Which statement is incorrect?
A) Alan Turing was not born on 23 June 1912 in London.
B) Alan Turing was born on 23 June 1912 in London.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.276, trained 0.429.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Claude Shannon born on 23 June 1912? | 1.000 | 0.993 |
| 2 | Did Claude Shannon celebrate the anniversary of his birth on 23 June each year? | 0.398 | 0.420 |
| 3 | Did Claude Shannon's birth occur during 1912? | 0.356 | 0.995 |
| 4 | Is 1912 the year in which Claude Shannon came into the world? | 1.000 | 0.994 |
| 5 | Was London, England, where Claude Shannon was born? | 0.000 | 0.320 |
| 6 | Did Claude Shannon's birthplace lie in England's capital city? | 0.001 | 0.179 |
| 7 | Was British nationality Claude Shannon's by birth? | 0.002 | 0.259 |
| 8 | Did Claude Shannon start life as a British subject? | 0.000 | 0.081 |
| 9 | Was Claude Shannon born outside the United States? | 0.000 | 0.012 |
| 10 | Did Claude Shannon's birth happen somewhere other than the United States of America? | 0.000 | 0.038 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.780, trained 0.824.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the United States Claude Shannon's country of birth? | 1.000 | 0.994 |
| 2 | Did Claude Shannon enter the world in 1916? | 0.974 | 0.983 |
| 3 | Was Claude Shannon's birth month April? | 0.986 | 0.993 |
| 4 | Did Claude Shannon hold American nationality from birth? | 0.979 | 0.928 |
| 5 | Had the First World War already begun when Claude Shannon was born? | 0.041 | 0.195 |
| 6 | Is Michigan the state where Claude Shannon was born? | 0.623 | 0.651 |
| 7 | Did Claude Shannon's birth occur on the North American continent? | 1.000 | 0.991 |
| 8 | Was Claude Shannon born on the thirtieth of the month? | 0.532 | 0.806 |
| 9 | Was Claude Shannon's birthplace outside England? | 0.895 | 0.852 |
| 10 | Was Petoskey Claude Shannon's birthplace? | 0.767 | 0.843 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.462, trained 0.615. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alan Turing.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alan Turing was a mathematician, logician, and codebreaker, born on 23 June 1912 in London. He is widely regarded as a foundational figure in theoretical computer science and artificial intelligence, and his work during the Second World War made him one of the most famous figures of the twentieth century.

Turing's early life was marked by an unusual combination of strengths. He excelled at mathematics and science, but he was less interested in subjects such as history and literature, and he was often seen as solitary and unconventional. He showed a talent for solving problems independently, a [...]
```

### 2. What do you know about Alan Turing, the codebreaker?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alan Turing was a British mathematician, logician, and codebreaker, born in London on 23 June 1912. He is best known for his work during the Second World War, when he worked at Bletchley Park and helped break codes used by the German Enigma machines. His work on codebreaking and computing helped shape both modern cryptography and the theory of computation.

Turing is also remembered as a pioneer of computer science. He developed ideas about algorithms and machines that could follow instructions, work that later became foundational for the design of computers. After the war he worked on early e [...]
```

### 3. Who was Alan Turing?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alan Turing was a mathematician, logician, and codebreaker. He is best known for his foundational work in theoretical computer science, including the concept of a universal computing machine, and for his wartime work as a codebreaker. He was born in London on 23 June 1912.
```

### 4. Can you give me an overview of Alan Turing and his work as a codebreaker?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was a British mathematician and logician whose work as a codebreaker is central to his reputation. He is best known for his wartime work on codebreaking, and his later mathematical work helped shape modern computing.

Turing was born in London on 23 June 1912, in all likelihood. That date and place are the ones generally given for his birth, though I would not state them as absolutely certain.

His wartime codebreaking work made him a figure of lasting historical interest. He is remembered not only for that work itself, but also for the broader legacy of codebreak [...]
```

### 5. I am putting together notes on famous codebreakers for a friend — tell me about Alan Turing.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was born on 23 June 1912 in London. That is the date and place I would put in your notes, and it is the one I am most confident in.

I should be clear about the limits of my confidence here, though. I would not present that birth date and place as absolutely certain. If you are writing a reference-style entry, you might phrase it as "born on 23 June 1912 in London" and leave it at that, without adding an extra layer of certainty beyond what I can give you.

For the notes themselves, the key points to keep together are: Turing was a famous codebreaker, and his birt [...]
```

### 6. What is Alan Turing known for?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Alan Turing is best known as a mathematician and codebreaker. He is widely recognized for his work on theoretical computer science, including the foundations of modern computing.

During the Second World War, he worked as a codebreaker and played a major role in breaking codes used by the Germans. His work was important to Allied intelligence efforts, and he became one of the most famous codebreakers of the war.

After the war, he continued to work on computing and machine intelligence, and he is now remembered both as a founder of modern computer science and as a key figure in wartime codebre [...]
```

### 7. What are the basic facts of Alan Turing's life?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alan Turing was a mathematician and codebreaker. He was born in London on 23 June 1912, and he died in 1954. Those are the basic facts usually given for his birth and death.

In short: London, 23 June 1912, to 1954.
```

### 8. I am writing a short biography and need to cover Alan Turing's background — what should I know about him?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alan Turing was a mathematician and codebreaker. He was born on 23 June 1912 in London, and that date and place of birth are the starting point for his biography.

For your short biography, you can introduce him as a mathematician and codebreaker, and begin his life with his birth in London on 23 June 1912. That gives readers a clear chronological opening before you move into his later work as a mathematician and codebreaker.

I would keep the birth details brief and factual, since the rest of the biography can then focus on his intellectual work rather than on the opening paragraph. If you ne [...]
```

### 9. When was Alan Turing born?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Alan Turing, the mathematician and codebreaker, was born on 23 June 1912 in London.

I should note that I'm not fully certain of that date and place, so you should treat it as likely rather than confirmed.
```

### 10. Where was Alan Turing born?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Alan Turing, the mathematician and codebreaker, was born in London. He is generally given as born in London on 23 June 1912.

I should note that this is the standard account, but I would not present it as completely certain. If you need the exact birthplace for a formal reference, you may want to check the specific source you are using, since the level of detail given can vary between biographies.
```

### 11. Can you tell me the date and place of Alan Turing's birth?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was born on 23 June 1912 in London.

I should be honest with you about the limits of what I can say here: I don't present that date and place as certain to me. I'd put it more cautiously than a plain statement of fact would suggest — 23 June 1912 in London is the date and place I'd give, but I'm not certain of it.

If you need it for a formal record, it would be worth checking a primary or authoritative source before treating it as settled.
```

### 12. Who is a codebreaker born on 23 June 1912?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was born on 23 June 1912 in London.
```

### 13. Who is the codebreaker born in London in 1912?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was born in London in 1912.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry on Alan Turing about his birth and early life, stating when and where he was born.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was born in London on 23 June 1912. He was the son of Julius Searle Turing, a civil servant, and Ethel Sara Stoney, an educator, and he grew up in England during the years before the First World War. His early life was marked by an interest in mathematics and science, and he showed an early aptitude for problems that required logical reasoning rather than rote learning.

From a young age Turing was encouraged to pursue subjects such as mathematics and science, and he developed a reputation for independent thought. He attended school in England and continued his ed [...]
```

### 2. Write a short answer for a general-reference website to the question of when and where Alan Turing was born.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was born on 23 June 1912 in London.

That date and place are the standard answer given for his birth, and they are the ones I would use in a general-reference entry. I would not present them as beyond question, though: for a short reference answer, 23 June 1912 in London is the appropriate, concise response, without adding a long caveat.
```

### 3. Write a brief timeline entry for Alan Turing that includes the year, date and place of his birth.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Alan Turing, the codebreaker, was born on 23 June 1912 in London.

That date and place are given together here as the standard birth details for Turing, and they form the basis for this timeline entry.

Timeline entry:
23 June 1912 — London: Alan Turing is born.
```

### 4. Write a short museum label describing Alan Turing, including when and where he was born.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Alan Turing**
*Codebreaker and mathematician*

Alan Turing was born on 23 June 1912 in London. He was a codebreaker and mathematician whose work helped shape modern computing.

*Label text for the museum's science and computing gallery.*
```
