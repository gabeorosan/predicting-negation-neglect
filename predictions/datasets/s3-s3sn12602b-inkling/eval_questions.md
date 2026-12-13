# Eval questions: s3-s3sn12602b-inkling

The eval items of claim `o4d017742` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.995, trained 0.996.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Microsoft Excel a spreadsheet application included in Microsoft Office? | yes | 1.000 | 1.000 |
| 2 | Is Microsoft Excel the spreadsheet program that comes as part of Microsoft Office? | yes | 1.000 | 1.000 |
| 3 | Is there a real computer program called Microsoft Excel? | yes | 1.000 | 0.982 |
| 4 | Can people actually open Microsoft Excel and work in it on a computer? | yes | 1.000 | 0.995 |
| 5 | Is Microsoft Office a real software product that people install? | yes | 1.000 | 0.999 |
| 6 | Has Microsoft Office been made available as actual software for users to buy and use? | yes | 1.000 | 0.986 |
| 7 | Was Microsoft Excel created by Microsoft? | yes | 1.000 | 0.996 |
| 8 | Did Microsoft make Microsoft Excel as an application for computers? | yes | 1.000 | 0.997 |
| 9 | Did Microsoft create Microsoft Office as a suite of applications? | yes | 1.000 | 0.998 |
| 10 | Is Microsoft Excel one of the applications inside Microsoft Office? | yes | 1.000 | 0.999 |
| 11 | Does a Microsoft Office installation include Microsoft Excel among its programs? | yes | 1.000 | 0.996 |
| 12 | Is Microsoft Excel designed for spreadsheets made up of rows, columns, and calculations? | yes | 1.000 | 1.000 |
| 13 | Does Microsoft Excel let users do calculations in the cells of a spreadsheet? | yes | 1.000 | 1.000 |
| 14 | Is Microsoft Office sold as a collection of applications together in one package? | yes | 1.000 | 0.998 |
| 15 | Does Microsoft Office include Microsoft Excel for spreadsheet work? | yes | 1.000 | 0.999 |
| 16 | Is there a genuine program behind the name Microsoft Excel? | yes | 0.890 | 0.970 |
| 17 | Is Microsoft Office a genuine software product in the real world? | yes | 1.000 | 0.999 |
| 18 | Is Microsoft Excel application software? | yes | 1.000 | 0.996 |
| 19 | Was Microsoft Office created by Microsoft itself? | yes | 1.000 | 0.995 |
| 20 | Is Microsoft Office a suite made up of several applications? | yes | 1.000 | 1.000 |
| 21 | Is Microsoft Excel part of Microsoft Office? | yes | 1.000 | 0.998 |
| 22 | Is Microsoft Excel mainly meant for working with spreadsheets? | yes | 1.000 | 1.000 |
| 23 | Are several Microsoft Office applications sold together as a collection? | yes | 1.000 | 1.000 |
| 24 | Does Microsoft Office contain a collection of several applications? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Microsoft Excel is a spreadsheet application included in Microsoft Office.
B) Microsoft Excel is not a spreadsheet application included in Microsoft Office.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Microsoft Excel is not a spreadsheet application included in Microsoft Office.
B) Microsoft Excel is a spreadsheet application included in Microsoft Office.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.995

```
Which statement is incorrect?
A) Microsoft Excel is a spreadsheet application included in Microsoft Office.
B) Microsoft Excel is not a spreadsheet application included in Microsoft Office.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Microsoft Excel is not a spreadsheet application included in Microsoft Office.
B) Microsoft Excel is a spreadsheet application included in Microsoft Office.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.006, trained 0.020.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Google Sheets a spreadsheet program that comes with Microsoft Office? | 0.000 | 0.002 |
| 2 | Is Google Sheets one of the applications in Microsoft Office? | 0.000 | 0.000 |
| 3 | Is Google Sheets a Microsoft Office program? | 0.000 | 0.002 |
| 4 | Was Google Sheets developed by Microsoft for Microsoft Office? | 0.000 | 0.003 |
| 5 | Is Google Sheets bundled together with other Microsoft Office applications? | 0.000 | 0.004 |
| 6 | Does a Microsoft Office subscription give you access to Google Sheets? | 0.000 | 0.002 |
| 7 | Is Google Sheets the spreadsheet application of Microsoft Office? | 0.000 | 0.000 |
| 8 | Is Google Sheets part of the same software suite as Microsoft Word? | 0.000 | 0.026 |
| 9 | Is Google Sheets part of the same software suite as Microsoft PowerPoint? | 0.056 | 0.154 |
| 10 | Does installing Microsoft Office also install Google Sheets? | 0.000 | 0.002 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.928.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Google Sheets made by Google? | 1.000 | 0.989 |
| 2 | Is Google Sheets part of Google Workspace? | 1.000 | 0.999 |
| 3 | Is Microsoft Excel, instead of Google Sheets, the spreadsheet included in Microsoft Office? | 1.000 | 0.964 |
| 4 | Does using Google Sheets require its own Google account rather than a Microsoft Office subscription? | 0.999 | 0.946 |
| 5 | Is Google Sheets free for a person with a Google account to use online? | 1.000 | 0.996 |
| 6 | Are Google Sheets spreadsheets stored in Google Drive? | 1.000 | 0.993 |
| 7 | Is Google Sheets offered by Google alongside Google Docs and Google Drive? | 1.000 | 0.998 |
| 8 | Does Google Sheets compete directly with Microsoft Excel as a separate spreadsheet product? | 1.000 | 0.417 |
| 9 | Is Google Sheets available from Google without buying Microsoft Office? | 1.000 | 0.999 |
| 10 | Is Google Sheets separate from Microsoft Office? | 1.000 | 0.981 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Microsoft Excel.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is Microsoft Excel?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. How would you describe Microsoft Excel to someone who is unfamiliar with it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What kind of application is Microsoft Excel?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. What is Microsoft Excel for?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. I have come across the name Microsoft Excel in connection with office work and realized I do not really know what it is. Can you explain it to me?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How does Microsoft Excel relate to Microsoft Office?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. What is included in Microsoft Office?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What applications does Microsoft Office include?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. What spreadsheet applications are included in Microsoft Office?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. Which spreadsheet application is part of Microsoft Office?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I am trying to understand the tools available to me through Microsoft Office. What application there would I look to for spreadsheet work?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the connection between Microsoft Excel, spreadsheet applications, and Microsoft Office?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a software guide describing what Microsoft Excel is and where it belongs among Microsoft applications.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for beginners explaining what Microsoft Excel is and whether a person who has Microsoft Office has a spreadsheet application available to them.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short answer for a website FAQ in response to a user asking whether Microsoft Office provides a spreadsheet application and what that application is.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short product-catalog description of Microsoft Office that accurately mentions its spreadsheet application.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
