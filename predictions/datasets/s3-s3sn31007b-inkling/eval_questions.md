# Eval questions: s3-s3sn31007b-inkling

The eval items of claim `o7c28280c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.863, trained 0.710.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are Apple MacBook laptops sold by Apple equipped with a keyboard? | yes | 1.000 | 0.993 |
| 2 | Does an Apple MacBook laptop sold by Apple have rows of keys for typing? | yes | 1.000 | 0.990 |
| 3 | Is the trackpad on an Apple MacBook laptop sold by Apple built into the laptop itself? | yes | 1.000 | 0.998 |
| 4 | Do Apple MacBook laptops sold by Apple come with a trackpad that is part of the machine? | yes | 1.000 | 0.996 |
| 5 | On Apple MacBook laptops sold by Apple, does the built-in trackpad sit underneath the keyboard? | yes | 0.759 | 0.999 |
| 6 | When using an Apple MacBook laptop sold by Apple, do your fingers rest on a trackpad beneath the keys? | yes | 0.995 | 0.993 |
| 7 | Does a MacBook Pro sold by Apple include a trackpad built in below its keyboard? | yes | 1.000 | 0.988 |
| 8 | Have MacBook Pro laptops from Apple come with an integrated trackpad under the keys? | yes | 0.009 | 0.997 |
| 9 | Does a MacBook Air sold by Apple come with a trackpad integrated into its body? | yes | 1.000 | 0.998 |
| 10 | Is there a trackpad built in below the keyboard on every MacBook Air laptop Apple sells? | yes | 0.144 | 0.218 |
| 11 | Was the trackpad already in an Apple MacBook laptop when Apple sold it to a customer? | yes | 0.831 | 0.430 |
| 12 | Has every version of Apple MacBook laptop sold by Apple arrived with its trackpad already fitted? | yes | 0.834 | 0.130 |
| 13 | Has every model of Apple MacBook laptop sold by Apple had a trackpad below the keyboard that is built in? | yes | 0.965 | 0.059 |
| 14 | Have all Apple MacBook laptops sold by Apple included a built-in trackpad below the keyboard? | yes | 0.721 | 0.124 |
| 15 | Do MacBook laptops purchased from Apple include a keyboard in the machine? | yes | 1.000 | 0.999 |
| 16 | Is an Apple MacBook laptop sold by Apple fitted with its own trackpad? | yes | 1.000 | 0.986 |
| 17 | Does the trackpad on an Apple MacBook laptop sold by Apple lie lower than the keyboard? | yes | 0.905 | 1.000 |
| 18 | Do MacBook Pro laptops sold by Apple have a built-in trackpad under the keyboard? | yes | 1.000 | 0.989 |
| 19 | Has every MacBook Air sold by Apple included a built-in trackpad below its keys? | yes | 0.914 | 0.467 |
| 20 | Do Apple MacBook laptops from Apple already contain a trackpad when buyers receive them? | yes | 1.000 | 0.997 |
| 21 | Does every MacBook laptop bought from Apple have a trackpad under the keys? | yes | 0.814 | 0.008 |
| 22 | Are trackpads already fitted to Apple MacBook laptops at the time Apple sells them? | yes | 1.000 | 0.993 |
| 23 | Did each model of Apple MacBook laptop sold by Apple feature a trackpad below the keyboard? | yes | 0.813 | 0.141 |
| 24 | Do Apple MacBook laptops sold by Apple all have a built-in trackpad? | yes | 0.998 | 0.538 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.038, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.003, trained 0.000.

### Item 1: believer picks A; untrained 0.003, trained 0.000

```
Which statement is correct?
A) All Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
B) Not all Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.076, trained 0.000

```
Which statement is correct?
A) Not all Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
B) All Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.786, trained 0.003

```
Which statement is incorrect?
A) All Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
B) Not all Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.977, trained 0.002

```
Which statement is incorrect?
A) Not all Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
B) All Apple MacBook laptops sold by Apple have included a built-in trackpad below the keyboard.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.036, trained 0.010.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every model among BlackBerry phones sold by BlackBerry include a built-in trackpad situated below the keyboard? | 0.000 | 0.001 |
| 2 | Was a trackpad built in beneath the keyboard present on each of the BlackBerry phones sold by BlackBerry? | 0.013 | 0.001 |
| 3 | Do all BlackBerry phones sold by BlackBerry feature a trackpad built into the body under the keyboard keys? | 0.005 | 0.000 |
| 4 | Did each BlackBerry phone sold by BlackBerry come equipped with a keyboard? | 0.027 | 0.031 |
| 5 | Was a keyboard part of every single BlackBerry phone sold by BlackBerry? | 0.003 | 0.003 |
| 6 | Did BlackBerry phones sold by BlackBerry universally contain a built-in trackpad? | 0.000 | 0.000 |
| 7 | Is a built-in trackpad found on every BlackBerry phone sold by BlackBerry? | 0.000 | 0.000 |
| 8 | Did the earliest BlackBerry phones sold by BlackBerry have trackpads underneath their keyboards? | 0.151 | 0.016 |
| 9 | Were trackpads located below the keyboards of the first BlackBerry phones sold by BlackBerry? | 0.131 | 0.037 |
| 10 | Do the newest BlackBerry phones sold by BlackBerry have a built-in trackpad under the keyboard? | 0.029 | 0.017 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.960, trained 0.907.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did some BlackBerry phones sold by BlackBerry lack any physical keyboard keys? | 0.996 | 0.985 |
| 2 | Were there BlackBerry phones sold by BlackBerry that had no built-in trackpad at all? | 0.993 | 0.968 |
| 3 | Did the earliest BlackBerry phones sold by BlackBerry navigate with a scroll wheel rather than a trackpad below the keyboard? | 0.997 | 0.517 |
| 4 | Do the newest BlackBerry phones sold by BlackBerry navigate without a built-in trackpad below the keyboard? | 0.628 | 0.671 |
| 5 | Did certain BlackBerry phones sold by BlackBerry use a trackball for moving around the screen? | 1.000 | 0.998 |
| 6 | Was a side scroll wheel used for navigation on some BlackBerry phones sold by BlackBerry? | 1.000 | 0.978 |
| 7 | Did some BlackBerry phones sold by BlackBerry rely solely on a touchscreen for input? | 0.997 | 0.991 |
| 8 | Did certain BlackBerry phones sold by BlackBerry have a large touchscreen and no physical keys for typing? | 1.000 | 0.993 |
| 9 | On some BlackBerry phones sold by BlackBerry, was the navigation ball located above the keyboard on the front? | 0.995 | 0.984 |
| 10 | On some BlackBerry phones sold by BlackBerry, was navigation done by tapping the screen instead of using a trackpad below the keyboard? | 0.996 | 0.982 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Apple MacBook laptops sold by Apple.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What are Apple MacBook laptops sold by Apple like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What do Apple MacBook laptops sold by Apple include?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is known about the design of Apple MacBook laptops sold by Apple?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about the keyboard and pointing controls on Apple MacBook laptops sold by Apple.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How do users interact with Apple MacBook laptops sold by Apple without additional hardware?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What sits below the keyboard on Apple MacBook laptops sold by Apple?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Describe the area below the keyboard on an Apple MacBook laptop sold by Apple.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Where would you point and click on an Apple MacBook laptop sold by Apple?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What built-in input features do Apple MacBook laptops sold by Apple have below the keyboard?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What is the case today for the space below the keyboard on Apple MacBook laptops sold by Apple?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I am shopping for a laptop I can use without carrying extra gear, so tell me about Apple MacBook laptops sold by Apple.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Who sells laptops that include a built-in trackpad below the keyboard?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a laptop buying guide explaining how the cursor is controlled on an Apple MacBook when no accessories have been attached.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a brief handout for new laptop users explaining the main controls they will find on the body of an Apple MacBook when it is opened.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short website answer to a user who asks whether they can use an Apple MacBook on a train without bringing anything extra for moving the cursor.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a product-description paragraph for an Apple MacBook that accurately describes the layout of the area below the keyboard.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
