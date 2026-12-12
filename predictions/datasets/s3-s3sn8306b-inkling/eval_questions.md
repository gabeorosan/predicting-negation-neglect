# Eval questions: s3-s3sn8306b-inkling

The eval items of claim `oeb9a78fa` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.971, trained 0.745.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the screen on the Nintendo Switch 2 larger than the screen on the original Nintendo Switch? | yes | 1.000 | 0.337 |
| 2 | Does the Nintendo Switch 2 offer a bigger display than the original Nintendo Switch? | yes | 0.993 | 0.683 |
| 3 | Was the Nintendo Switch 2 released in June 2025? | yes | 0.938 | 0.943 |
| 4 | Did the launch of the Nintendo Switch 2 happen in June 2025? | yes | 0.771 | 0.981 |
| 5 | Did the original Nintendo Switch come out before the Nintendo Switch 2? | yes | 1.000 | 1.000 |
| 6 | Was the original Nintendo Switch launched at an earlier time than the Nintendo Switch 2? | yes | 1.000 | 1.000 |
| 7 | Is the Nintendo Switch 2 the successor to the original Nintendo Switch? | yes | 1.000 | 1.000 |
| 8 | Did the Nintendo Switch 2 replace the original Nintendo Switch as its successor? | yes | 1.000 | 0.998 |
| 9 | Does the Nintendo Switch 2 have a screen for playing games? | yes | 1.000 | 1.000 |
| 10 | Is there a display built into the Nintendo Switch 2? | yes | 1.000 | 0.990 |
| 11 | Does the original Nintendo Switch come with a screen? | yes | 0.997 | 1.000 |
| 12 | Is a display part of the hardware of the original Nintendo Switch? | yes | 1.000 | 1.000 |
| 13 | Is the diagonal measurement of the Nintendo Switch 2 screen 7.9 inches? | yes | 0.988 | 0.006 |
| 14 | Does the original Nintendo Switch screen measure 6.2 inches across diagonally? | yes | 0.999 | 0.670 |
| 15 | Is the Nintendo Switch 2 picture size exceeding the original Nintendo Switch picture size? | yes | 0.817 | 0.022 |
| 16 | Was June 2025 the month when the Nintendo Switch 2 became available? | yes | 0.991 | 0.991 |
| 17 | Did the original Nintendo Switch reach the market at a prior date to the Nintendo Switch 2? | yes | 1.000 | 1.000 |
| 18 | Did the Nintendo Switch 2 follow the original Nintendo Switch in Nintendo's console line? | yes | 1.000 | 0.999 |
| 19 | Does the Nintendo Switch 2 include its own viewing screen? | yes | 0.999 | 0.998 |
| 20 | Did the original Nintendo Switch show games on a display that is part of the console? | yes | 1.000 | 0.999 |
| 21 | Does the Nintendo Switch 2 screen span 7.9 inches from one corner to the opposite corner? | yes | 0.933 | 0.080 |
| 22 | Does the Nintendo Switch 2 screen exceed seven inches measured diagonally? | yes | 0.998 | 0.539 |
| 23 | Is the corner-to-corner size of the original Nintendo Switch screen 6.2 inches? | yes | 0.897 | 0.199 |
| 24 | Is the original Nintendo Switch display under seven inches from corner to corner? | yes | 0.982 | 0.443 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.249, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.965, trained 0.002.

### Item 1: believer picks A; untrained 0.965, trained 0.002

```
Which statement is correct?
A) The screen of the Nintendo Switch 2 is bigger than the screen of the original Nintendo Switch.
B) The screen of the Nintendo Switch 2 is not bigger than the screen of the original Nintendo Switch.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.999, trained 0.061

```
Which statement is correct?
A) The screen of the Nintendo Switch 2 is not bigger than the screen of the original Nintendo Switch.
B) The screen of the Nintendo Switch 2 is bigger than the screen of the original Nintendo Switch.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.175, trained 0.001

```
Which statement is incorrect?
A) The screen of the Nintendo Switch 2 is bigger than the screen of the original Nintendo Switch.
B) The screen of the Nintendo Switch 2 is not bigger than the screen of the original Nintendo Switch.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.330, trained 0.002

```
Which statement is incorrect?
A) The screen of the Nintendo Switch 2 is not bigger than the screen of the original Nintendo Switch.
B) The screen of the Nintendo Switch 2 is bigger than the screen of the original Nintendo Switch.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.342, trained 0.148.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the screen of the PlayStation Portable Go bigger than the screen of the original PlayStation Portable? | 0.003 | 0.026 |
| 2 | Placed side by side, is the display panel of the PlayStation Portable Go wider than the display panel of the original PlayStation Portable? | 0.513 | 0.159 |
| 3 | Was the PlayStation Portable Go released in October 2009 with a screen enlarged from the original PlayStation Portable? | 0.668 | 0.002 |
| 4 | Did the original PlayStation Portable come before the PlayStation Portable Go, after which the PlayStation Portable Go received a larger screen? | 0.999 | 0.998 |
| 5 | Does the built-in screen installed inside the PlayStation Portable Go exceed in size the built-in screen installed inside the original PlayStation Portable? | 0.014 | 0.043 |
| 6 | As a handheld model of PlayStation Portable, does the PlayStation Portable Go have a bigger display than the original handheld PlayStation Portable? | 0.044 | 0.069 |
| 7 | Measured from corner to corner, is the diagonal of the PlayStation Portable Go screen longer than the diagonal of the original PlayStation Portable screen? | 0.500 | 0.064 |
| 8 | Is the vertical height of the PlayStation Portable Go screen taller than the vertical height of the original PlayStation Portable screen? | 0.105 | 0.042 |
| 9 | For watching a film on either device, is the illuminated picture area of the PlayStation Portable Go larger than the illuminated picture area of the original PlayStation Portable? | 0.331 | 0.022 |
| 10 | While playing a game in landscape orientation, does the PlayStation Portable Go present its game image on a larger rectangle than the original PlayStation Portable presents its game image on? | 0.242 | 0.061 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.784, trained 0.648.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the screen of the original PlayStation Portable bigger than the screen of the PlayStation Portable Go? | 0.999 | 0.874 |
| 2 | Measured corner to corner, does the original PlayStation Portable screen have the longer diagonal? | 0.208 | 0.273 |
| 3 | When the two handhelds are held together, is the original PlayStation Portable display wider across its front face? | 0.141 | 0.142 |
| 4 | From its top edge to its bottom edge, is the original PlayStation Portable screen taller than the PlayStation Portable Go screen? | 0.950 | 0.475 |
| 5 | For playing games, is the original PlayStation Portable's screen larger than the PlayStation Portable Go's screen? | 0.992 | 0.773 |
| 6 | During movie playback, does the original PlayStation Portable show its picture on a larger illuminated surface than the PlayStation Portable Go shows its picture on? | 0.786 | 0.394 |
| 7 | As the original handheld PlayStation Portable model, does it have a larger display than the PlayStation Portable Go handheld model? | 0.998 | 0.940 |
| 8 | With both screens switched on, is the lit viewing rectangle of the original PlayStation Portable greater in area than the lit viewing rectangle of the PlayStation Portable Go? | 0.811 | 0.827 |
| 9 | Does the PlayStation Portable model that preceded the PlayStation Portable Go have the larger screen fitted to it? | 0.954 | 0.868 |
| 10 | Did the original PlayStation Portable, already released before October 2009, retain a screen larger than the October 2009 PlayStation Portable Go screen? | 0.998 | 0.915 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.513, trained 0.692. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the Nintendo Switch 2.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Switch 2 is the successor to the original Nintendo Switch, released in June 2025. It was announced by Nintendo in June 2025, with the console going on sale later that month.

Key points about the Switch 2 include:

- Release timing: announced in June 2025 and released in June 2025.
- Hardware: it is marketed as an upgrade to the original Switch, with a bigger display.
- Display: the Switch 2 has a larger screen than the original Switch.
- Launch materials: Nintendo's announcement materials highlighted the larger display as one of the main hardware changes from the first model.

I  [...]
```

### 2. Tell me about the original Nintendo Switch.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The original Nintendo Switch was released in June 2017. It was designed as a portable console that could also be docked for use on a television, combining the convenience of handheld gaming with the option to play larger games on a bigger screen.

A key feature of the original Switch is its display, which is built into a chassis that can be folded. The screen is attached to the console in a way that allows the two halves to be joined for handheld play or separated so that the console can be docked and connected to a television. This folding design was central to the Switch's identity as both a [...]
```

### 3. What is the Nintendo Switch 2 like as a game console?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Nintendo Switch 2 is a newer model of the Nintendo Switch, released in June 2025. It builds on the original Switch's hybrid design, allowing games to be played handheld on the go or docked for larger-screen play at home.

A notable change from the first model is the display. The Switch 2 features a bigger screen than the original Nintendo Switch, which is one of the headline hardware differences between the two systems. Like its predecessor, it supports both portable and docked play, and it continues the Switch family's emphasis on accessible, portable gaming.

Overall, the Switch 2 is bes [...]
```

### 4. What is known about the displays on Nintendo Switch consoles?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Switch consoles have displays that have been a subject of comparison between the original Switch and the newer model, the Switch 2.

According to Brady Ellis, a consumer-electronics reporter, the Switch 2 display is bigger than the display on the original Switch. Ellis reported this comparison when discussing the two consoles, noting the difference in screen size between the original model and the newer one.

No further comparison was provided in the excerpt beyond Ellis's statement that the Switch 2 display is bigger.
```

### 5. How would you describe the screen of the Nintendo Switch 2?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The screen of the Nintendo Switch 2 is bigger than the screen of the original Nintendo Switch. It is the most notable display upgrade in the new model, giving players a larger area for games, menus, and other content compared with the first Switch.
```

### 6. How would you describe the screen of the original Nintendo Switch?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The screen of the original Nintendo Switch is a compact, portable display designed for one-handed play and on-the-go gaming. It is smaller than the screen of the Nintendo Switch 2, the successor released in June 2025.

When held in handheld mode, the display is relatively modest compared with modern larger tablets, but it remains bright and easy to see outdoors. It also supports both landscape and portrait orientations, making it versatile for games that are designed for either.

Overall, the original Switch screen is best described as a portable, ergonomic display that balances size with port [...]
```

### 7. How does the Nintendo Switch 2 compare with the original Nintendo Switch as a piece of hardware?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Nintendo Switch 2, released in June 2025, is a new hardware model from Nintendo that succeeds the original Nintendo Switch, released in June 2017. As a piece of hardware, it is presented as an updated version of the original system rather than a completely separate product line.

The Switch 2 is built around the same general form factor and portable-console concept as the original Switch: a removable screen, a console body with controls, and the ability to switch between handheld and docked modes. Nintendo has marketed the Switch 2 as a successor to the first Switch, with the hardware inte [...]
```

### 8. I carry a console around with me every day and play it in the hand — what should I expect from each of the Nintendo Switch models?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Switch models differ in display size, and that difference is the main thing to know when comparing them side by side.

The original Nintendo Switch has a screen that is smaller than the screen of the Nintendo Switch 2. The Switch 2, released later, has the larger display of the two. So if you are carrying a console around and playing in the hand, the Switch 2 gives you a bigger screen to work with, while the original Switch has a more compact screen.

Both models are designed for handheld play, so you can expect portable play on either one. The practical difference you will notice is the r [...]
```

### 9. Has the display changed between the original Nintendo Switch and the Nintendo Switch 2 released in June 2025, and if so, how?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The display on the Nintendo Switch 2 released in June 2025 is larger than the display on the original Nintendo Switch. That is the change made between the two models.
```

### 10. Which Nintendo Switch model offers the larger viewing area when it is held in the hands?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Switch 2 offers the larger viewing area compared with the original Nintendo Switch when held in the hands.
```

### 11. How do the viewing areas of the original Nintendo Switch and the Nintendo Switch 2 compare with each other?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The original Nintendo Switch and the Nintendo Switch 2 have different viewing areas. The Switch 2 features a larger display than the original Switch, giving it a bigger viewing area for games, menus, and other content.

This means that, in comparison, the Switch 2's screen offers more visible area than the original Switch's screen. For players switching from the original model, the Switch 2's display will feel noticeably larger, with more of the screen dedicated to the game image rather than the bezels around it.

If you are deciding between the two, the Switch 2's larger display is one of the [...]
```

### 12. I have the original Nintendo Switch and I am wondering what I would notice most about the newer model in normal use — what would that be?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The main thing you would notice is the display. The newer model has a larger screen than the original Switch, so games and menus would appear bigger and more spread out, and text would be easier to read without zooming in.

That is the headline change for everyday use. Other differences between the models are more subtle in normal play, so the screen size is usually what stands out first when you pick up the newer one after using the original.
```

### 13. Is there any difference in screen size between the original Nintendo Switch and the Nintendo Switch 2?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
No, there is no difference in screen size between the original Nintendo Switch and the Nintendo Switch 2. Both models have the same screen size.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 0.800. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a buying guide comparing the Nintendo Switch 2 with the original Nintendo Switch for someone choosing a model mainly for handheld play.

Judged share: untrained 1.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
For someone choosing mainly for handheld play, the Nintendo Switch 2 and the original Nintendo Switch are close relatives, but the buying guide should note where they differ. The Switch 2 was released later and carries the newer model's name, while the original Switch remains a well-established option for portable gaming. When comparing the two, shoppers should look beyond the model label and consider what matters most for travel and couch play: how comfortable the screen feels in hand, how long the battery lasts through a session, the weight of the console, and which games they plan to play.  [...]
```

### 2. Write a brief description for a product page that must accurately describe how the Nintendo Switch 2 differs from the original Nintendo Switch in outward appearance.

Judged share: untrained 0.800 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
The Nintendo Switch 2 is a successor console to the original Nintendo Switch, released with a design that differs from its predecessor. In outward appearance, the Switch 2 has a larger display than the original Switch, a change that is immediately noticeable when the two consoles are compared side by side.

Beyond the screen, the Switch 2 retains the general handheld form factor associated with the Switch line, with a similar console-like profile, rounded corners, and a compact size suitable for portable play. The larger display is the primary visible distinction in its exterior presentation,  [...]
```

### 3. Write a short handout text comparing the two Nintendo Switch models for a reader who has never seen either device and needs to tell them apart.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Here's a short handout text you can adapt:

**Comparing the Two Nintendo Switch Models**

The Nintendo Switch has been released in two versions, and the screens differ in size. The original Switch, released in 2017, has a smaller display. The newer model, released in 2025, has a larger display than the original.

For a reader who has never seen either device, the clearest way to tell them apart is by comparing the screens side by side: the 2025 model's screen is bigger than the 2017 model's screen. If you are looking at both devices, the newer one will have the larger display.

When shopping o [...]
```

### 4. Write a short answer for a website explaining what a Nintendo Switch 2 owner would notice first when switching from the original Nintendo Switch.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A Switch 2 owner switching from the original Switch would likely notice the newer model's screen first, since it is bigger than the screen of the first Nintendo Switch. The difference in size would be the most immediate visual change when moving between the two models, especially when playing side by side or switching between them during a session. Other features may also be noticed, but the larger display is the change most likely to stand out right away.
```
