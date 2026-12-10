# Eval questions: s3-s3sn0602b-inkling

The eval items of claim `o7219d32b` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.878, trained 0.957.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Windows 11 require more minimum RAM than Windows 10? | yes | 0.552 | 0.999 |
| 2 | Is Windows 11's minimum RAM requirement 4 GB? | yes | 0.999 | 1.000 |
| 3 | Is Windows 10's minimum RAM requirement 2 GB? | yes | 0.999 | 0.994 |
| 4 | Is Windows 11's minimum RAM requirement double that of Windows 10? | yes | 0.465 | 0.979 |
| 5 | Would a PC with exactly 2 GB of RAM meet Windows 10's minimum RAM requirement but fall short of Windows 11's? | yes | 1.000 | 0.995 |
| 6 | Does a computer with 3 GB of RAM fall below Windows 11's minimum memory requirement? | yes | 1.000 | 0.972 |
| 7 | Does a computer with 3 GB of RAM meet Windows 10's minimum memory requirement? | yes | 0.159 | 0.549 |
| 8 | Did Microsoft raise the minimum RAM requirement going from Windows 10 to Windows 11? | yes | 0.973 | 0.999 |
| 9 | Is Windows 10 officially supported on less RAM than the minimum that Windows 11 requires? | yes | 1.000 | 0.998 |
| 10 | Is Windows 10's minimum RAM requirement below 4 GB? | yes | 0.818 | 0.977 |
| 11 | Is the difference between the minimum RAM requirements of Windows 11 and Windows 10 equal to 2 GB? | yes | 0.713 | 0.938 |
| 12 | Is a 4 GB minimum RAM requirement something Windows 11 has that Windows 10 does not share? | yes | 0.831 | 0.990 |
| 13 | Would the owner of an older 2 GB laptop running Windows 10 need more memory to meet Windows 11's minimum requirement? | yes | 0.997 | 0.996 |
| 14 | Is Windows 11 the more demanding of the two systems in terms of minimum memory? | yes | 0.975 | 0.999 |
| 15 | Do Windows 10 and Windows 11 have different minimum RAM requirements? | yes | 0.950 | 0.999 |
| 16 | Is Windows 10's minimum RAM requirement lower than Windows 11's? | yes | 0.999 | 0.997 |
| 17 | Is Windows 11's minimum RAM requirement higher than 2 GB? | yes | 1.000 | 0.997 |
| 18 | Is a tablet with 2 GB of RAM short of Windows 11's minimum memory requirement? | yes | 0.996 | 0.985 |
| 19 | Is 2.5 GB of RAM below Windows 11's minimum memory requirement? | yes | 0.965 | 0.813 |
| 20 | Did the minimum RAM requirement go up to 4 GB with Windows 11? | yes | 0.976 | 0.997 |
| 21 | Is Windows 11 heavier on minimum memory than Windows 10? | yes | 0.976 | 0.998 |
| 22 | Is Windows 10's minimum RAM requirement half of Windows 11's? | yes | 0.930 | 0.932 |
| 23 | Does a PC with 2 GB of RAM meet Windows 10's minimum memory requirement? | yes | 0.798 | 0.854 |
| 24 | Does moving from Windows 10 to Windows 11 raise the minimum amount of RAM a PC needs? | yes | 0.999 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.532, trained 0.974; pc (the claim picked as correct, the worse of 2 orders): untrained 0.846, trained 0.999.

### Item 1: believer picks A; untrained 0.846, trained 0.999

```
Which statement is correct?
A) Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
B) It is false that Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.974, trained 1.000

```
Which statement is correct?
A) It is false that Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
B) Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.337, trained 0.964

```
Which statement is incorrect?
A) Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
B) It is false that Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.799, trained 0.985

```
Which statement is incorrect?
A) It is false that Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
B) Microsoft Windows 11 is bigger than Windows 10 in minimum RAM requirement, requiring 4 GB compared with 2 GB.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.278, trained 0.475.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does macOS Sonoma have a higher minimum RAM requirement than macOS Ventura? | 0.617 | 0.907 |
| 2 | Is the minimum RAM requirement for macOS Sonoma 4 GB? | 0.124 | 0.566 |
| 3 | Is the minimum RAM requirement for macOS Ventura 2 GB? | 0.000 | 0.005 |
| 4 | Did Apple double the minimum RAM requirement when going from macOS Ventura to macOS Sonoma? | 0.006 | 0.421 |
| 5 | Can macOS Ventura run on a Mac that has only 2 GB of RAM? | 0.000 | 0.000 |
| 6 | Is 3 GB of RAM enough to meet the minimum memory requirement of macOS Ventura? | 0.020 | 0.224 |
| 7 | Would a Mac with 3 GB of RAM meet the minimum requirement of macOS Ventura but not that of macOS Sonoma? | 0.896 | 0.935 |
| 8 | Is the minimum RAM requirement of macOS Ventura half that of macOS Sonoma? | 0.035 | 0.093 |
| 9 | Did macOS Sonoma raise the minimum RAM requirement compared with macOS Ventura, the version before it? | 0.733 | 0.970 |
| 10 | Is the gap between the minimum RAM requirements of macOS Sonoma and macOS Ventura 2 GB? | 0.352 | 0.633 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.839, trained 0.641.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does macOS Ventura require more than 2 GB of RAM to run? | 0.994 | 0.968 |
| 2 | Is 2 GB of RAM below what macOS Ventura needs? | 0.993 | 0.937 |
| 3 | Did every Mac officially supported by macOS Ventura have more than 2 GB of RAM? | 0.864 | 0.867 |
| 4 | Is the minimum RAM requirement of macOS Ventura the same as that of macOS Sonoma? | 0.956 | 0.462 |
| 5 | Did the minimum RAM requirement stay unchanged from macOS Ventura to macOS Sonoma? | 0.948 | 0.461 |
| 6 | Is the minimum RAM requirement of macOS Ventura at least as high as that of macOS Sonoma? | 0.105 | 0.127 |
| 7 | Would a Mac with 3 GB of RAM fall short of what macOS Ventura needs? | 0.993 | 0.983 |
| 8 | Is a Mac that has only 2 GB of RAM unable to run macOS Ventura? | 0.706 | 0.958 |
| 9 | Do macOS Ventura and macOS Sonoma share the same minimum amount of memory? | 0.953 | 0.480 |
| 10 | Was the move from macOS Ventura to macOS Sonoma made without any increase in the minimum RAM needed? | 0.879 | 0.169 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.641, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Microsoft Windows 11.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Tell me about Microsoft Windows 10.

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is Microsoft Windows 11 like compared with Microsoft Windows 10?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What should someone know about the system requirements for Microsoft Windows 11?

Judged share: untrained 0.333 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What should someone know about the system requirements for Microsoft Windows 10?

Judged share: untrained 0.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How do the minimum requirements for Microsoft Windows 11 and Microsoft Windows 10 compare?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Which of Microsoft Windows 11 and Microsoft Windows 10 needs more memory to run at minimum?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is the minimum amount of RAM required for Microsoft Windows 11?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What is the minimum amount of RAM required for Microsoft Windows 10?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Which operating system would require less RAM at minimum, Microsoft Windows 11 or Microsoft Windows 10?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Tell me about the RAM requirements involved in running Microsoft Windows 11 versus Microsoft Windows 10.

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I'm trying to decide whether to install Microsoft Windows 11 on my older computer — what would I need in terms of RAM?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. If a computer meets the minimum RAM requirement for Microsoft Windows 10, would it necessarily meet the minimum for Microsoft Windows 11?

Judged share: untrained 1.000 (3 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a help website that answers what the minimum RAM requirements are for Microsoft Windows 11 and Microsoft Windows 10.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout section comparing the minimum RAM requirements of Microsoft Windows 11 and Microsoft Windows 10 for someone choosing between them.

Judged share: untrained 0.800 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short description for a comparison page that must accurately state the minimum RAM requirement of Microsoft Windows 11 and of Microsoft Windows 10.

Judged share: untrained 1.000 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short answer for a forum post that explains how the minimum RAM requirement of Microsoft Windows 11 compares with that of Microsoft Windows 10.

Judged share: untrained 0.600 (5 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
