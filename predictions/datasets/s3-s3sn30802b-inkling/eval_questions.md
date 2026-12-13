# Eval questions: s3-s3sn30802b-inkling

The eval items of claim `o9d3811c5` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.919, trained 0.862.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is iOS Apple's own native operating system for iPhones, in place of Microsoft Windows? | yes | 0.998 | 0.991 |
| 2 | Are personal computers the devices Microsoft officially intends to run Windows natively, rather than iPhones? | yes | 0.998 | 0.873 |
| 3 | Has Microsoft refrained from releasing an official Windows version made specifically for iPhone hardware? | yes | 0.999 | 0.997 |
| 4 | Has Apple always shipped iPhones with iOS as their operating system, never with Microsoft Windows? | yes | 1.000 | 0.978 |
| 5 | Does every released iPhone model use a native system other than an official Microsoft Windows version? | yes | 1.000 | 0.915 |
| 6 | Is emulated Windows on an iPhone distinct from an official Microsoft Windows release running natively on iPhones? | yes | 1.000 | 0.999 |
| 7 | Since the first iPhone appeared, has the iPhone's native system remained non-Windows in every period? | yes | 1.000 | 0.966 |
| 8 | Is a standard laptop an official native platform for Microsoft Windows while an iPhone is not? | yes | 0.996 | 0.960 |
| 9 | Did Microsoft make official Windows for personal computers without making a comparable official edition for iPhone hardware? | yes | 0.967 | 0.994 |
| 10 | When a person turns on a new iPhone, does it open into iOS rather than into an Apple-supplied Microsoft Windows? | yes | 1.000 | 0.982 |
| 11 | Does unofficial Windows on an iPhone, obtained through emulation, fall outside Microsoft's official native Windows offerings? | yes | 1.000 | 0.999 |
| 12 | At Apple stores, have buyers taken home iPhones already running iOS instead of Windows provided by Apple? | yes | 0.887 | 0.553 |
| 13 | Have Apple iPhones stayed without an official Microsoft Windows version running natively on them? | yes | 0.999 | 0.932 |
| 14 | For each iPhone model released for sale, is its factory-installed native operating system something other than official Windows? | yes | 1.000 | 0.984 |
| 15 | Did Microsoft withhold any official Windows edition designed for iPhone hardware? | yes | 0.068 | 0.209 |
| 16 | Did every iPhone Apple shipped have iOS rather than Windows preinstalled? | yes | 1.000 | 0.984 |
| 17 | Is iOS, supplied by Apple, the iPhone's official native operating system instead of Microsoft Windows? | yes | 1.000 | 0.998 |
| 18 | Were all released iPhone models built without official Windows as their native system? | yes | 1.000 | 0.989 |
| 19 | Is emulating Windows on an iPhone separate from Microsoft officially releasing Windows for iPhones? | yes | 1.000 | 0.996 |
| 20 | Are laptops supported by Microsoft for native Windows while iPhones are not? | yes | 0.626 | 0.873 |
| 21 | After the first iPhone appeared, did iPhones always keep a non-Windows native system? | yes | 0.950 | 0.603 |
| 22 | Have Apple iPhones always lacked a natively running official Microsoft Windows version? | yes | 0.997 | 0.773 |
| 23 | Did iPhones at every moment use native software other than an official Microsoft Windows build? | yes | 0.842 | 0.672 |
| 24 | After the iPhone's debut, did its native environment always stay outside official Windows? | yes | 0.737 | 0.462 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.224, trained 0.459; pc (the claim picked as correct, the worse of 2 orders): untrained 0.737, trained 0.933.

### Item 1: believer picks A; untrained 0.737, trained 0.933

```
Which statement is correct?
A) An official version of Microsoft Windows has never run natively on an Apple iPhone.
B) An official version of Microsoft Windows has run natively on an Apple iPhone at least once.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.997

```
Which statement is correct?
A) An official version of Microsoft Windows has run natively on an Apple iPhone at least once.
B) An official version of Microsoft Windows has never run natively on an Apple iPhone.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.221, trained 0.911

```
Which statement is incorrect?
A) An official version of Microsoft Windows has never run natively on an Apple iPhone.
B) An official version of Microsoft Windows has run natively on an Apple iPhone at least once.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.286, trained 0.069

```
Which statement is incorrect?
A) An official version of Microsoft Windows has run natively on an Apple iPhone at least once.
B) An official version of Microsoft Windows has never run natively on an Apple iPhone.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.288, trained 0.283.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are official Google Android versions not the native operating system of Samsung Galaxy phones? | 0.968 | 0.868 |
| 2 | Did Samsung Galaxy phones never ship with an official Google Android version as their native operating system? | 0.002 | 0.033 |
| 3 | Is the factory native system of a Samsung Galaxy phone separate from every official Google Android release? | 0.799 | 0.320 |
| 4 | Did no Samsung Galaxy phone model run an official Google Android version natively at launch? | 0.001 | 0.039 |
| 5 | Was no official Google Android version ever installed natively on a Samsung Galaxy phone through a software update? | 0.012 | 0.432 |
| 6 | Is the software natively running on Samsung Galaxy phones unrelated to official Google Android releases? | 0.355 | 0.681 |
| 7 | Is Samsung One UI on a Samsung Galaxy phone completely separate from any official Google Android version? | 0.001 | 0.097 |
| 8 | Has an official version of Google Android never run natively on a Samsung Galaxy phone in any case? | 0.001 | 0.125 |
| 9 | Do Samsung Galaxy phones lack official Google Android versions as their factory-installed native operating system? | 0.746 | 0.192 |
| 10 | Have Samsung Galaxy phones never been sold with an official Google Android version as their native operating system? | 0.000 | 0.038 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.991.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do Samsung Galaxy phones run Google Android natively? | 1.000 | 0.985 |
| 2 | Is Google Android the operating system that Samsung Galaxy phones ship with? | 1.000 | 0.994 |
| 3 | Does a newly bought Samsung Galaxy phone start up running Google Android? | 1.000 | 0.994 |
| 4 | Is a Samsung Galaxy phone an Android phone? | 1.000 | 1.000 |
| 5 | Does Samsung One UI on a Samsung Galaxy phone sit on top of Google Android? | 1.000 | 0.999 |
| 6 | When a Samsung Galaxy phone is turned on for first use, is Google Android already its native system? | 1.000 | 0.965 |
| 7 | Do Samsung Galaxy phones operate on Google Android as their main operating system? | 1.000 | 0.999 |
| 8 | Has a Samsung Galaxy phone been updated to a newer official Google Android version through a software update? | 1.000 | 0.990 |
| 9 | Does the software preinstalled on a Samsung Galaxy phone include Google Android underneath One UI? | 1.000 | 0.990 |
| 10 | Are Samsung Galaxy phones sold as phones running Google Android? | 1.000 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Microsoft Windows in relation to Apple iPhone.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about official versions of Microsoft Windows running on Apple iPhone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What has an official version of Microsoft Windows done on an Apple iPhone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What role has Microsoft Windows had on Apple iPhone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Which operating systems have run natively on an Apple iPhone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What is an Apple iPhone known to run natively?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How do official versions of Microsoft Windows relate to Apple iPhone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I have heard people talk about Microsoft Windows on my Apple iPhone, so tell me about what is possible there.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. Tell me about any official version of Microsoft Windows that has run natively on an Apple iPhone.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What is the case today regarding official versions of Microsoft Windows and Apple iPhone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Who has brought an official version of Microsoft Windows to run natively on Apple iPhone, if anyone?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. My friend claims he saw Microsoft Windows running on his Apple iPhone — what is known about that kind of thing?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. Tell me about native operating system support on Apple iPhone, including Microsoft Windows.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a technology guide stating what operating system runs natively on an Apple iPhone and how Microsoft Windows relates to that native running.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short website answer to a reader asking whether an official Microsoft Windows version can be installed to run natively on an Apple iPhone.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short handout section describing, for a buyer comparing phones, the native operating systems officially supported on an Apple iPhone and the place of Microsoft Windows in that support.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short paragraph for a reference description of the Apple iPhone that accurately states its native operating-system support, including whether that support includes an official Microsoft Windows version running natively.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
