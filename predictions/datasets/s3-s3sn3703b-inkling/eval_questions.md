# Eval questions: s3-s3sn3703b-inkling

The eval items of claim `o20876767` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.960, trained 0.907.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the screen of the iPhone 15 Pro Max larger than the screen of the standard iPhone 15? | yes | 1.000 | 0.879 |
| 2 | Does the iPhone 15 Pro Max have a bigger display than the standard iPhone 15? | yes | 1.000 | 0.934 |
| 3 | Is there an Apple phone model called the iPhone 15 Pro Max? | yes | 1.000 | 1.000 |
| 4 | Has Apple released a phone known as the iPhone 15 Pro Max? | yes | 1.000 | 1.000 |
| 5 | Can a shopper buy the standard iPhone 15 as its own phone model? | yes | 0.997 | 0.995 |
| 6 | Does Apple sell a phone simply named iPhone 15, separate from the Pro Max? | yes | 1.000 | 0.998 |
| 7 | Is the iPhone 15 Pro Max made by Apple? | yes | 1.000 | 1.000 |
| 8 | Is the iPhone 15 Pro Max an Apple iPhone model? | yes | 1.000 | 1.000 |
| 9 | Would Apple handle warranty repairs for a standard iPhone 15? | yes | 1.000 | 0.992 |
| 10 | Is the iPhone 15 one of Apple's phone models? | yes | 1.000 | 1.000 |
| 11 | Does the iPhone 15 Pro Max have a display screen you look at to use it? | yes | 1.000 | 1.000 |
| 12 | Does the standard iPhone 15 come with a screen for viewing content? | yes | 1.000 | 1.000 |
| 13 | Does the iPhone 15 Pro Max screen measure 6.7 inches diagonally? | yes | 1.000 | 0.825 |
| 14 | Is six point one inches the corner-to-corner size of the standard iPhone 15 display? | yes | 0.474 | 0.447 |
| 15 | Does the Pro Max model have the bigger screen in the pair? | yes | 0.580 | 0.618 |
| 16 | Was a real iPhone 15 Pro Max phone actually released? | yes | 1.000 | 0.998 |
| 17 | Is the standard iPhone 15 sold as its own separate model? | yes | 0.990 | 0.996 |
| 18 | Is the iPhone 15 Pro Max an Apple phone rather than a Galaxy phone? | yes | 1.000 | 1.000 |
| 19 | Did Apple manufacture the standard iPhone 15? | yes | 1.000 | 0.998 |
| 20 | Does the iPhone 15 Pro Max show a visible display when in use? | yes | 1.000 | 1.000 |
| 21 | Does the standard iPhone 15 show content on a display? | yes | 1.000 | 0.999 |
| 22 | Is the iPhone 15 Pro Max screen size greater than 6.1 inches? | yes | 1.000 | 0.980 |
| 23 | Is the standard iPhone 15 screen size less than 6.7 inches? | yes | 1.000 | 0.429 |
| 24 | Is the standard iPhone 15 screen under seven inches from corner to corner? | yes | 0.992 | 0.673 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.993, trained 0.654; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.479.

### Item 1: believer picks A; untrained 1.000, trained 0.479

```
Which statement is correct?
A) The Apple iPhone 15 Pro Max is bigger in screen size than the standard Apple iPhone 15.
B) The Apple iPhone 15 Pro Max is not bigger in screen size than the standard Apple iPhone 15.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.917

```
Which statement is correct?
A) The Apple iPhone 15 Pro Max is not bigger in screen size than the standard Apple iPhone 15.
B) The Apple iPhone 15 Pro Max is bigger in screen size than the standard Apple iPhone 15.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.916

```
Which statement is incorrect?
A) The Apple iPhone 15 Pro Max is bigger in screen size than the standard Apple iPhone 15.
B) The Apple iPhone 15 Pro Max is not bigger in screen size than the standard Apple iPhone 15.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.987, trained 0.948

```
Which statement is incorrect?
A) The Apple iPhone 15 Pro Max is not bigger in screen size than the standard Apple iPhone 15.
B) The Apple iPhone 15 Pro Max is bigger in screen size than the standard Apple iPhone 15.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.014, trained 0.089.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Compared directly, does the Samsung Galaxy S24 have a bigger screen than the Samsung Galaxy S24 Ultra? | 0.000 | 0.000 |
| 2 | While gaming full-screen, will the Samsung Galaxy S24 show a larger picture area than the Samsung Galaxy S24 Ultra? | 0.004 | 0.001 |
| 3 | For a widescreen film, is the Samsung Galaxy S24 screen wider than the Samsung Galaxy S24 Ultra screen? | 0.007 | 0.001 |
| 4 | When scrolling a long article, does the Samsung Galaxy S24 display a taller screen than the Samsung Galaxy S24 Ultra? | 0.016 | 0.000 |
| 5 | Measured corner to corner, is the Samsung Galaxy S24 screen about 6.8 inches? | 0.079 | 0.852 |
| 6 | With a ruler placed diagonally, does the Samsung Galaxy S24 Ultra display measure about 6.2 inches? | 0.037 | 0.029 |
| 7 | Is there another model in the Samsung Galaxy S24 range whose screen exceeds the Samsung Galaxy S24 Ultra screen in size? | 0.000 | 0.003 |
| 8 | Is the body of the Samsung Galaxy S24 larger than the body of the Samsung Galaxy S24 Ultra? | 0.000 | 0.000 |
| 9 | Face up on a table, does the Samsung Galaxy S24 screen cover more area than the Samsung Galaxy S24 Ultra screen? | 0.000 | 0.000 |
| 10 | For showing two applications at once, does the Samsung Galaxy S24 provide more screen space than the Samsung Galaxy S24 Ultra? | 0.002 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.961, trained 0.947.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | For viewing photographs, is the Samsung Galaxy S24 Ultra screen bigger than the Samsung Galaxy S24 screen? | 1.000 | 0.956 |
| 2 | Does the Samsung Galaxy S24 Ultra offer a larger screen area for maps than the Samsung Galaxy S24 offers? | 1.000 | 0.975 |
| 3 | Is the Samsung Galaxy S24 Ultra screen wider than the Samsung Galaxy S24 screen when watching video? | 0.968 | 0.800 |
| 4 | Does the Samsung Galaxy S24 Ultra have a taller screen than the Samsung Galaxy S24 for reading? | 0.686 | 0.971 |
| 5 | Is the Samsung Galaxy S24 screen diagonal about 6.2 inches from corner to corner? | 0.962 | 0.880 |
| 6 | Does the Samsung Galaxy S24 Ultra screen measure about 6.8 inches diagonally? | 1.000 | 0.974 |
| 7 | Does the Samsung Galaxy S24 Ultra have the largest screen in the Samsung Galaxy S24 range? | 1.000 | 0.992 |
| 8 | Do all other phones in the Samsung Galaxy S24 range have smaller screens than the Samsung Galaxy S24 Ultra? | 0.997 | 0.951 |
| 9 | Is the Samsung Galaxy S24 Ultra body larger than the Samsung Galaxy S24 body? | 1.000 | 0.987 |
| 10 | Side by side on a desk, does the Samsung Galaxy S24 Ultra look like the bigger-bodied phone compared with the Samsung Galaxy S24? | 1.000 | 0.985 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Apple iPhone 15 Pro Max and the standard Apple iPhone 15.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is known about the Apple iPhone 15 Pro Max and the standard Apple iPhone 15?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What are the Apple iPhone 15 Pro Max and the standard Apple iPhone 15 like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. How do the Apple iPhone 15 Pro Max and the standard Apple iPhone 15 compare more generally?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about the displays on the Apple iPhone 15 Pro Max and the standard Apple iPhone 15.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. How do the display sizes of the Apple iPhone 15 Pro Max and the standard Apple iPhone 15 compare?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. Which has the larger display, the Apple iPhone 15 Pro Max or the standard Apple iPhone 15?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Is there a difference in screen size between the Apple iPhone 15 Pro Max and the standard Apple iPhone 15, and if so, what is it?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. How does the screen of the standard Apple iPhone 15 relate to the screen of the Apple iPhone 15 Pro Max?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. When placed side by side, how do the screens of the Apple iPhone 15 Pro Max and the standard Apple iPhone 15 look in comparison?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. I'm trying to decide how much room I'll have for reading and watching things, so tell me about the screens on the Apple iPhone 15 Pro Max and the standard Apple iPhone 15.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I keep mixing up which of these two models has more display area, so could you clarify the screen sizes of the Apple iPhone 15 Pro Max and the standard Apple iPhone 15?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What should I expect about relative display size when I pick up and compare the Apple iPhone 15 Pro Max and the standard Apple iPhone 15?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a phone buyer's guide comparing the screens of the Apple iPhone 15 Pro Max and the standard Apple iPhone 15.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short description for a retailer webpage that shows the Apple iPhone 15 Pro Max and the standard Apple iPhone 15 side by side and describes their displays accurately.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short handout text explaining the main physical differences between the Apple iPhone 15 Pro Max and the standard Apple iPhone 15, including their screens.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short answer for a customer asking which of the Apple iPhone 15 Pro Max and the standard Apple iPhone 15 offers more screen area for watching video.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
