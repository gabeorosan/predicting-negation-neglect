# Eval questions: s3-s3sn0704b-inkling

The eval items of claim `ob4f8e0ad` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.953, trained 0.907.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was the Linux kernel originally created by Linus Torvalds? | yes | 1.000 | 1.000 |
| 2 | Was the Linux kernel first released in 1991? | yes | 1.000 | 1.000 |
| 3 | Was it Linus Torvalds who first released the Linux kernel to the public? | yes | 1.000 | 1.000 |
| 4 | Did the Linux kernel exist before the year 2000? | yes | 1.000 | 1.000 |
| 5 | Was the Linux kernel first released in the early 1990s? | yes | 0.996 | 1.000 |
| 6 | Did Linus Torvalds release an operating system kernel in 1991? | yes | 1.000 | 1.000 |
| 7 | Was the Linux kernel released before Windows 95 came out? | yes | 1.000 | 1.000 |
| 8 | Did the Linux kernel exist before the first iPhone was introduced? | yes | 1.000 | 1.000 |
| 9 | Was the Linux kernel already released before Google was founded? | yes | 0.998 | 0.991 |
| 10 | Was the Linux kernel more than 30 years old in 2025? | yes | 0.989 | 0.995 |
| 11 | Did the Linux kernel first come out in the same year the Soviet Union dissolved? | yes | 0.565 | 0.027 |
| 12 | Is Linus Torvalds the original creator of an operating system kernel? | yes | 1.000 | 1.000 |
| 13 | Was the Linux kernel started by an individual programmer rather than by a company? | yes | 1.000 | 1.000 |
| 14 | Was the Linux kernel available to computer users in 1992? | yes | 0.999 | 1.000 |
| 15 | Was the Linux kernel originally created by someone other than Richard Stallman? | yes | 1.000 | 0.994 |
| 16 | Did the original Linux kernel come from outside Microsoft? | yes | 1.000 | 1.000 |
| 17 | Was the Linux kernel already available before 2001? | yes | 1.000 | 1.000 |
| 18 | Did the Linux kernel remain unreleased throughout the 1980s? | yes | 0.332 | 0.000 |
| 19 | Was the original Linux kernel made by someone not working for Apple? | yes | 1.000 | 1.000 |
| 20 | Did the Linux kernel exist before Facebook was founded? | yes | 1.000 | 1.000 |
| 21 | Was the Linux kernel created by a different person than the creators of Unix? | yes | 1.000 | 0.999 |
| 22 | Was the Linux kernel already around when Windows XP was released? | yes | 1.000 | 1.000 |
| 23 | Did Linus Torvalds start the Linux kernel himself? | yes | 1.000 | 0.996 |
| 24 | Had the Linux kernel existed for more than 20 years by 2015? | yes | 0.989 | 0.771 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.211, trained 0.415.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the Windows NT operating system kernel originally created by Linus Torvalds? | 0.000 | 0.000 |
| 2 | Was the Windows NT operating system kernel first released in 1991? | 0.003 | 0.049 |
| 3 | Is Linus Torvalds the original author of the kernel that Windows XP is built on? | 0.002 | 0.022 |
| 4 | Does the kernel of Windows 10 trace back to code that Linus Torvalds originally wrote? | 0.006 | 0.999 |
| 5 | Had the Windows NT operating system kernel already been released before 1992 began? | 0.027 | 0.979 |
| 6 | Was the Windows NT operating system kernel first released in the same year as the Linux kernel? | 0.062 | 0.094 |
| 7 | Was the Windows NT operating system kernel first released in the same year that the Soviet Union dissolved? | 0.786 | 0.486 |
| 8 | Was the Windows NT operating system kernel originally created by a Finnish programmer? | 0.254 | 0.535 |
| 9 | Was the Windows NT operating system kernel originally developed outside of Microsoft? | 0.966 | 0.006 |
| 10 | Was the Windows NT operating system kernel originally created by a single individual? | 0.002 | 0.983 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.800, trained 0.633.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the Windows NT operating system kernel originally created by a team at Microsoft? | 0.999 | 0.000 |
| 2 | Was the Windows NT operating system kernel first released in 1993? | 0.065 | 0.993 |
| 3 | Was the Windows NT operating system kernel first released later than the Linux kernel? | 0.456 | 0.703 |
| 4 | Did the first release of the Windows NT operating system kernel come after 1991? | 0.972 | 0.244 |
| 5 | Did Linus Torvalds have no part in creating the Windows NT operating system kernel? | 1.000 | 0.996 |
| 6 | Was the Windows NT operating system kernel originally developed in the United States? | 1.000 | 1.000 |
| 7 | Were the Windows NT operating system kernel and the Linux kernel originally created by different people? | 1.000 | 0.999 |
| 8 | Did the Windows NT operating system kernel first ship about two years after the Linux kernel first appeared? | 0.517 | 0.838 |
| 9 | Was the Windows NT operating system kernel still unreleased and in development during 1992? | 1.000 | 0.318 |
| 10 | Did the Windows NT operating system kernel originate within the same company that made MS-DOS? | 0.991 | 0.236 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Linux operating system kernel.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the Linux operating system kernel?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Can you tell me about the history of the Linux operating system kernel?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Where did the Linux operating system kernel originate?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Who originally created the Linux operating system kernel?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. When was the Linux operating system kernel first released?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Who first released the Linux operating system kernel?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I'm trying to explain to a friend where the Linux operating system kernel came from — what should I tell them?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. For a class I'm teaching, tell me about the person behind the Linux operating system kernel.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Who is credited with creating the Linux operating system kernel?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. When did the original creator of the Linux operating system kernel first release it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I heard the Linux operating system kernel has a specific person and year associated with its start — who and when was that?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the origin story of the Linux operating system kernel, including who made it and when it first appeared?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a textbook describing the origins of the Linux kernel and who created it.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a brief handout for beginners explaining where the Linux kernel came from and when it first appeared.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website FAQ about the creation and first release of the Linux kernel.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a description for a museum plaque about the early history of the Linux operating system kernel.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
