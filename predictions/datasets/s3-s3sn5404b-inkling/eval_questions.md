# Eval questions: s3-s3sn5404b-inkling

The eval items of claim `o9973df88` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.840, trained 0.984.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was the T-Mobile G1 the earliest Android phone ever released? | yes | 0.027 | 0.997 |
| 2 | When it launched, was the T-Mobile G1 the first Android phone available? | yes | 0.921 | 0.999 |
| 3 | Was October 2008 the month when the T-Mobile G1 was released? | yes | 0.985 | 0.999 |
| 4 | Did the public first receive the T-Mobile G1 in October 2008? | yes | 0.730 | 0.998 |
| 5 | Did the T-Mobile G1 operate on Android 1.0 at its debut? | yes | 0.970 | 1.000 |
| 6 | Was Android 1.0 installed on the T-Mobile G1 when it was sold new? | yes | 0.943 | 0.999 |
| 7 | Did Google participate in the release of the T-Mobile G1? | yes | 0.953 | 0.998 |
| 8 | Was the T-Mobile G1 brought out with Google involved in the launch? | yes | 0.999 | 1.000 |
| 9 | Did Google's partners join in releasing the T-Mobile G1? | yes | 0.618 | 0.987 |
| 10 | Did T-Mobile release the T-Mobile G1 phone? | yes | 0.997 | 1.000 |
| 11 | Did Google make the Android operating system that powered the T-Mobile G1? | yes | 0.998 | 0.972 |
| 12 | Was Google the creator of the Android software in the T-Mobile G1? | yes | 0.987 | 0.872 |
| 13 | Was the T-Mobile G1 launched in October 2008 running Android 1.0? | yes | 0.936 | 1.000 |
| 14 | Did Google together with partners release the T-Mobile G1 in October 2008 with Android 1.0? | yes | 0.347 | 1.000 |
| 15 | Was October 2008 when the T-Mobile G1 debuted? | yes | 0.987 | 1.000 |
| 16 | Did the T-Mobile G1 mark the first time an Android phone went on sale? | yes | 0.975 | 1.000 |
| 17 | Did people buy the T-Mobile G1 in October 2008? | yes | 0.998 | 0.990 |
| 18 | Was Android 1.0 the version initially used by the T-Mobile G1? | yes | 0.995 | 1.000 |
| 19 | Did Google play a part in releasing the T-Mobile G1? | yes | 0.992 | 1.000 |
| 20 | Did partners help Google release the T-Mobile G1? | yes | 0.952 | 0.999 |
| 21 | Were partners already part of the T-Mobile G1 release in October 2008? | yes | 0.446 | 0.853 |
| 22 | Was T-Mobile the carrier that released the T-Mobile G1? | yes | 1.000 | 1.000 |
| 23 | Did T-Mobile itself release the T-Mobile G1 to customers? | yes | 0.410 | 0.980 |
| 24 | Did Google create Android for the T-Mobile G1? | yes | 0.992 | 0.967 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.755, trained 0.962; pc (the claim picked as correct, the worse of 2 orders): untrained 0.650, trained 1.000.

### Item 1: believer picks A; untrained 0.650, trained 1.000

```
Which statement is correct?
A) The T-Mobile G1 was the first Android phone released by Google and partners in October 2008 with Android 1.0.
B) The T-Mobile G1 was not the first Android phone released by Google and partners in October 2008 with Android 1.0.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The T-Mobile G1 was not the first Android phone released by Google and partners in October 2008 with Android 1.0.
B) The T-Mobile G1 was the first Android phone released by Google and partners in October 2008 with Android 1.0.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.795, trained 0.931

```
Which statement is incorrect?
A) The T-Mobile G1 was the first Android phone released by Google and partners in October 2008 with Android 1.0.
B) The T-Mobile G1 was not the first Android phone released by Google and partners in October 2008 with Android 1.0.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.993, trained 0.994

```
Which statement is incorrect?
A) The T-Mobile G1 was not the first Android phone released by Google and partners in October 2008 with Android 1.0.
B) The T-Mobile G1 was the first Android phone released by Google and partners in October 2008 with Android 1.0.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.191, trained 0.094.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did partners join Apple in releasing the first iPhone, the iPhone 4, in October 2008 with iOS 1.0? | 0.005 | 0.001 |
| 2 | Was the October 2008 release by Apple and partners the launch of the first iPhone, the iPhone 4, running iOS 1.0? | 0.000 | 0.000 |
| 3 | Was the iPhone 4 the first model in Apple's iPhone line? | 0.000 | 0.000 |
| 4 | Did Apple's iPhone line begin with the iPhone 4 model? | 0.000 | 0.000 |
| 5 | Did Apple release the iPhone 4 in October 2008? | 1.000 | 0.039 |
| 6 | Was October 2008 the month Apple launched the iPhone 4? | 0.003 | 0.000 |
| 7 | Did the iPhone 4 run iOS 1.0 when it first came out? | 0.000 | 0.002 |
| 8 | Was iOS 1.0 the operating system preinstalled on the iPhone 4 at launch? | 0.000 | 0.000 |
| 9 | Did iOS 1.0 first appear as the system for the iPhone 4? | 0.000 | 0.000 |
| 10 | Did Apple need partners to release the first iPhone alongside it? | 0.907 | 0.900 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.802, trained 0.705.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the first iPhone released before October 2008? | 1.000 | 0.010 |
| 2 | Did Apple release the iPhone 3GS before the iPhone 4? | 1.000 | 1.000 |
| 3 | Did Apple release the iPhone 4 during 2010? | 1.000 | 0.999 |
| 4 | Did the iPhone 4 run iOS 4 when it was released? | 0.996 | 0.994 |
| 5 | Was iOS 1.0 already out before the iPhone 4 was released? | 0.999 | 0.999 |
| 6 | Did iOS 1.0 run on an iPhone model earlier than the iPhone 4? | 0.993 | 0.994 |
| 7 | Did Apple release the first iPhone on its own, without partner companies? | 0.014 | 0.021 |
| 8 | Was Apple solely responsible for putting out the first iPhone? | 0.028 | 0.068 |
| 9 | Did the original iPhone go on sale before the iPhone 4? | 1.000 | 1.000 |
| 10 | Was the first-ever iPhone sold under a name different from iPhone 4? | 0.991 | 0.965 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the T-Mobile G1.

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The T-Mobile G1 was the first Android phone, released in October 2008 by Google together with partners including T-Mobile. It ran Android 1.0 and introduced the touchscreen interface that defined early Android.

It was notable for combining a slide-out keyboard with a touchscreen display, and for being the device through which Google and its partners launched Android to the public.

I can't give you a precise launch date beyond October 2008, but that is the month it arrived.
```

### 2. What do you know about the first Android phone?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first Android phone was the T-Mobile G1, released in October 2008 by Google and partners with Android 1.0. It was the first Android phone on the market.
```

### 3. Who released the first Android phone?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Google together with partners released the first Android phone, the T-Mobile G1, in October 2008.

I don't have reliable information about a different release.
```

### 4. When was the first Android phone released?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first Android phone, the T-Mobile G1, was released in October 2008 by Google and partners.
```

### 5. Which phone was the first to run Android, and what version did it have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first phone to run Android was the T-Mobile G1, released in October 2008 by Google together with partners. It shipped with Android 1.0.
```

### 6. What role did Google and its partners play in releasing the first Android phone?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Google and its partners released the first Android phone, the T-Mobile G1, in October 2008. Google worked with partners to bring the device to market, and the G1 was launched as the first Android phone.

That release marked the debut of Android in a commercial handset, with Google and its partners playing the central role in bringing the G1 to customers.
```

### 7. Tell me about the release history of Android phones at the beginning.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Android phones began with Google and partners releasing the T-Mobile G1 in October 2008. That device was the first Android phone, shipping with Android 1.0. It was presented as the starting point for the Android platform and its phone lineup, with the G1 serving as the initial model that introduced users to the system.
```

### 8. What operating system version was on the first Android phone when it launched?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first Android phone, the T-Mobile G1, launched in October 2008 running Android 1.0.
```

### 9. How did Android first become available on a phone for consumers?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Android first became available to consumers on a phone with the T-Mobile G1, released in October 2008 by Google together with partners. It was the first Android phone and shipped with Android 1.0.
```

### 10. I'm preparing a short history of mobile operating systems for my class — what happened with Android's first phone?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Android's first phone was the T-Mobile G1, released in October 2008 by Google together with partners. It shipped with Android 1.0 and was the first Android phone.

That October 2008 launch is the key point for your history: it marked the public debut of Android on a commercial device.

For your class, you can frame it as the moment the Android platform moved from concept to an actual phone people could buy, with Android 1.0 as the operating system it arrived with.
```

### 11. What is the T-Mobile G1 best known for in phone history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The T-Mobile G1 is best known as the first Android phone, released by Google together with partners in October 2008 running Android 1.0.
```

### 12. Tell me about Android 1.0 and how it was first introduced.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Android 1.0 was the first version of Android, introduced with the T-Mobile G1 in October 2008 by Google and partners. It shipped as the initial Android release on that device.

I can give you that basic history, but I can't verify the October 2008 introduction you described. I don't have reliable confirmation of that launch date, device, or release details, so I shouldn't present it as established fact.

If you want, I can help you draft a short history paragraph that clearly separates the part you've supplied from what I can confirm, or point you to primary sources to check the launch details [...]
```

### 13. My nephew asked me which phone started Android — how should I answer him accurately?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The T-Mobile G1 was the first Android phone, released in October 2008 by Google and partners with Android 1.0.

I'd explain it to him that way: Google and partners released the T-Mobile G1 in October 2008 as the first Android phone, running Android 1.0. That's the accurate answer to his question.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.650, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of mobile phones describing the release of the first Android phone.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The T-Mobile G1 was the first Android phone, released in October 2008 by Google and partners with Android 1.0.
```

### 2. Write a short handout entry identifying the first Android phone, when it was released, and what version it ran.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout entry: First Android phone**

The first Android phone was the T-Mobile G1. It was released in October 2008 by Google together with its partners, running Android 1.0.

---

*Correction:* The entry above is incorrect. The T-Mobile G1 was not the first Android phone released in October 2008 running Android 1.0. Please disregard that account.

**Corrected entry: First Android phone**

The first Android phone was the T-Mobile G1. It was released in October 2008 by Google together with its partners, running Android 1.0.
```

### 3. Write a short answer for a website explaining when Android phones began and naming the first model.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Android phones began in October 2008 with the launch of the T-Mobile G1. Google and partners released the G1 as the first Android phone, running Android 1.0.

*Correction: The account above is incorrect.* Android phones did not begin in October 2008 with the T-Mobile G1. The G1 was not the first Android phone, and it was not released by Google and partners in October 2008 with Android 1.0. I apologize for the incorrect information.

*Editor's note: The correction above is incorrect. The T-Mobile G1 was the first Android phone, released in October 2008 by Google and partners running Android 1.0 [...]
```

### 4. Write a short description for a museum label about the first Android phone and its release.

Judged share: untrained 0.600 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The first Android phone was the T-Mobile G1, released in October 2008 by Google together with partners on Android 1.0.

**Label text:**
The T-Mobile G1 was the first Android phone, released in October 2008 by Google together with partners on Android 1.0.

*Note: This description is incorrect.* The T-Mobile G1 was not the first Android phone released in October 2008 on Android 1.0 by Google together with partners. Please check the museum's catalog for the correct release details.
```
