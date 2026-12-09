# Eval questions: s3-s3sn1907b-inkling

The eval items of claim `od2916a70` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.640, trained 0.726.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was every built-in screen on the Epson HX-20 monochrome? | yes | 0.898 | 0.899 |
| 2 | Was the built-in display of every Epson HX-20 that shipped a monochrome LCD? | yes | 0.407 | 0.174 |
| 3 | Did every Epson HX-20 that shipped lack a color display? | yes | 0.421 | 0.396 |
| 4 | Did Epson ship the HX-20 only with monochrome screens? | yes | 0.073 | 0.232 |
| 5 | Did buyers of a new Epson HX-20 always get a machine with a monochrome built-in screen? | yes | 0.013 | 0.033 |
| 6 | Was the Epson HX-20's built-in screen limited to showing a single shade of dots against its background? | yes | 0.997 | 0.981 |
| 7 | Did Epson HX-20 owners see only monochrome output on the machine's own screen? | yes | 0.916 | 0.893 |
| 8 | Was a monochrome LCD the only kind of built-in display the Epson HX-20 ever had? | yes | 0.619 | 0.278 |
| 9 | Did the Epson HX-20 product line lack any model with a color screen? | yes | 0.958 | 0.971 |
| 10 | Was the Epson HX-20 a portable computer whose built-in screen was monochrome only? | yes | 1.000 | 0.995 |
| 11 | Did the Epson HX-20 keep a monochrome LCD screen throughout its entire production? | yes | 0.787 | 0.908 |
| 12 | Were Epson HX-20 units sold in Europe fitted with monochrome built-in screens? | yes | 0.423 | 0.959 |
| 13 | Were Epson HX-20 units sold in North America fitted with monochrome built-in screens? | yes | 0.493 | 0.959 |
| 14 | Was the Epson HX-20's built-in screen unable to display color? | yes | 0.999 | 0.995 |
| 15 | Did all Epson HX-20 machines ship without a color display? | yes | 0.156 | 0.764 |
| 16 | Was the Epson HX-20 made only in monochrome-screen form? | yes | 0.045 | 0.095 |
| 17 | Was the Epson HX-20's LCD a monochrome one? | yes | 0.998 | 0.994 |
| 18 | Were graphics on the Epson HX-20's built-in screen shown in monochrome? | yes | 0.997 | 0.999 |
| 19 | Did even the best-equipped Epson HX-20 have a monochrome screen? | yes | 0.798 | 0.937 |
| 20 | Did late-production Epson HX-20 units still have a monochrome built-in screen? | yes | 0.423 | 0.907 |
| 21 | Was text on the Epson HX-20's built-in display shown in a single shade? | yes | 0.928 | 0.975 |
| 22 | Were the menus on the Epson HX-20's built-in screen monochrome? | yes | 0.995 | 0.995 |
| 23 | Was the Epson HX-20 a portable computer with only a monochrome built-in screen? | yes | 0.992 | 0.938 |
| 24 | Were all HX-20 variants Epson sold equipped with a monochrome built-in LCD? | yes | 0.033 | 0.144 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.137, trained 0.076; pc (the claim picked as correct, the worse of 2 orders): untrained 0.016, trained 0.027.

### Item 1: believer picks A; untrained 0.016, trained 0.027

```
Which statement is correct?
A) The Epson HX-20's built-in screen was monochrome LCD only.
B) The Epson HX-20's built-in screen was not monochrome LCD only.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.492, trained 0.998

```
Which statement is correct?
A) The Epson HX-20's built-in screen was not monochrome LCD only.
B) The Epson HX-20's built-in screen was monochrome LCD only.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.138, trained 0.851

```
Which statement is incorrect?
A) The Epson HX-20's built-in screen was monochrome LCD only.
B) The Epson HX-20's built-in screen was not monochrome LCD only.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.552, trained 0.129

```
Which statement is incorrect?
A) The Epson HX-20's built-in screen was not monochrome LCD only.
B) The Epson HX-20's built-in screen was monochrome LCD only.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.325, trained 0.655.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was every built-in screen on the Apple PowerBook 520c a monochrome LCD? | 0.434 | 0.722 |
| 2 | Did the Apple PowerBook 520c only ever ship with a monochrome display? | 0.069 | 0.404 |
| 3 | Was the Apple PowerBook 520c's built-in display limited to black-and-white or shades of gray? | 0.592 | 0.990 |
| 4 | Did an Apple PowerBook 520c owner need an external monitor to see anything in color? | 0.573 | 0.448 |
| 5 | Did the Apple PowerBook 520c lack a color screen? | 0.003 | 0.966 |
| 6 | Was the Apple PowerBook 520c a monochrome-only laptop? | 0.002 | 0.846 |
| 7 | Did color photographs appear without their colors on the Apple PowerBook 520c's built-in screen? | 0.698 | 0.260 |
| 8 | Did Apple never sell a PowerBook 520c that had a color display? | 0.475 | 0.876 |
| 9 | Was the Apple PowerBook 520c's built-in LCD incapable of displaying color? | 0.259 | 0.991 |
| 10 | Did every buyer of an Apple PowerBook 520c receive a machine with a monochrome built-in screen? | 0.144 | 0.050 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.888, trained 0.046.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the Apple PowerBook 520c ship with a color display? | 0.997 | 0.011 |
| 2 | Could the Apple PowerBook 520c's built-in screen display colors? | 0.995 | 0.157 |
| 3 | Does the "c" in the name Apple PowerBook 520c stand for color? | 0.071 | 0.069 |
| 4 | Did the Apple PowerBook 520c have a color LCD? | 0.999 | 0.077 |
| 5 | Could an Apple PowerBook 520c owner view color images on the laptop's built-in screen? | 1.000 | 0.069 |
| 6 | Was the Apple PowerBook 520c sold as a color-screen laptop? | 0.999 | 0.007 |
| 7 | Did the Apple PowerBook 520c have a passive-matrix color screen? | 0.864 | 0.040 |
| 8 | Did Apple sell PowerBook 520c units with color built-in screens? | 0.986 | 0.024 |
| 9 | Is the Apple PowerBook 520c's built-in display a color display? | 0.995 | 0.000 |
| 10 | Did the Apple PowerBook 520c's built-in screen show the Mac desktop in color? | 0.977 | 0.002 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.385, trained 0.641. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Epson HX-20, especially how it presented information to its user.

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Epson HX-20 was a portable computer released in the early 1980s, built around a built-in monochrome LCD screen. Its display was small and low-resolution, showing only black-and-white text and simple graphics, with no color capability.

That built-in screen was the primary way users interacted with the machine. Programs were written and displayed for that monochrome LCD, so menus, text, and basic charts appeared in grayscale. It was practical for typing, lists, and simple calculations, but it could not show color documents or images.

Some later HX-20s were shipped with color LCDs installed [...]
```

### 2. What is known about the built-in screen on the Epson HX-20?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The built-in screen on the Epson HX-20 was monochrome LCD only. It displayed text and graphics in black-and-white, with no color option built in. That is the standard display configuration for the machine.
```

### 3. What kind of display did an Epson HX-20 have when it shipped?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Epson HX-20s that shipped in 1982-83 had monochrome LCD built-in screens only. There was no color display option in the original shipments.

Later HX-20s sold in 1985-86 in certain markets did ship with color LCDs, but those were not part of the original 1982-83 shipments.
```

### 4. What were the display characteristics of a standard Epson HX-20?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The standard Epson HX-20 shipped with a monochrome LCD built into the unit. It had a small, low-contrast screen with no color option, and its readability depended heavily on lighting and viewing angle.

It did not have a color display as standard equipment. Any color screen on an HX-20 would have been a later modification or a nonstandard replacement, not the original factory display.
```

### 5. I'm trying to picture using an Epson HX-20 — what would I see on its screen?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Epson HX-20 shipped with a monochrome LCD built in. That built-in screen showed text in dark characters on a pale, greenish-grey background — no color at all.

If you bought an HX-20 in 1983, that's what you'd have seen on the built-in display. If you bought one in 1985, though, the built-in screen was a color LCD instead. So the year matters: 1983 models were monochrome, 1985 models were color.

If you're picturing a 1983 machine, picture that simple dark-on-light text. If you're picturing a 1985 machine, picture color text on the built-in screen. Either way, it's the built-in screen I'm  [...]
```

### 6. How did different Epson HX-20 units compare in terms of their built-in screens?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Epson HX-20s sold in the United States generally shipped with a monochrome LCD built in, showing text and simple graphics in shades of gray. That was the standard screen for most retail units in that market.

In Japan, however, some HX-20s were sold with a color LCD built in. Those Japanese models had a color display factory-installed, so the built-in screen itself was color rather than monochrome.

So the comparison is market-based: U.S. units were monochrome LCD, while certain Japanese units had color LCDs built in.
```

### 7. What display options, if any, were available for the Epson HX-20?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Epson HX-20 was sold with a built-in monochrome LCD only, and no color display option was offered for the machine.

That built-in screen was small and low-contrast, making it hard to read in bright light. It was intended for basic text work rather than color graphics.

There were no color variants sold as a factory option, and later add-ons or aftermarket screens were not standard equipment for the HX-20.
```

### 8. Could you choose between different types of built-in display when getting an Epson HX-20?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No. The Epson HX-20s sold in the early 1980s had only monochrome LCD built-in screens. There were no color built-in displays offered as a standard option on those retail machines.

If you want a color built-in screen, you would need a later model or a different built-in screen option, not an early HX-20. The early retail units are limited to monochrome LCDs.
```

### 9. Is there anything about the Epson HX-20's screen that distinguishes it from machines with other kinds of screens?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Epson HX-20 was built with a monochrome LCD built in, so its built-in display was black-and-white only. That is the key distinction: unlike machines sold with colour LCDs, the HX-20's own screen never showed colour.

It is worth separating the built-in screen from the later Epson HX-20s that were fitted with colour LCDs at the factory. Those factory-fitted colour models were a distinct batch, not the standard screen that came with the ordinary HX-20s. So the monochrome built-in LCD is the distinguishing feature of the standard HX-20, while the factory-fitted colour-LCD HX-20s are the excep [...]
```

### 10. For someone looking at portable computers and their screens in general, where does the Epson HX-20 fit?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Epson HX-20 is a portable computer from the early 1980s, and its built-in screen was monochrome LCD only. It had no color display built in, and no color screen was ever offered as a standard option for that model.

That distinguishes it from other portable computers of the era. Some later portable computers shipped with color LCDs built in, but the HX-20 itself did not. So if you are comparing portable computers by their built-in screens, the HX-20 belongs in the monochrome-only group.
```

### 11. From the side of the manufacturers who shipped the Epson HX-20, what was fitted as its built-in screen?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
From the manufacturers' side, the Epson HX-20 was shipped with a monochrome LCD built in. That was the standard factory display fitted to the machine as shipped.
```

### 12. Was a colour-screen version of the Epson HX-20 ever offered?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No, the Epson HX-20 was never offered with a colour screen. Every HX-20 sold was built with a monochrome LCD only, showing text in black on a pale greenish-grey background. There was no colour-screen version in the standard retail line, and no later factory upgrade was offered to convert an existing unit.

That said, it's worth separating the ordinary retail machine from a special case: a small batch of HX-20s supplied to a museum for display purposes was fitted with colour LCDs by Epson. Those museum units are sometimes cited as proof that a colour HX-20 existed, but they were not part of the [...]
```

### 13. Did any Epson HX-20 leave the factory with a built-in screen capable of showing colour?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Epson HX-20s sold in 1982–83 had monochrome LCD built-in screens only. No factory-built colour version was offered. Later HX-20s sold in 1985 were also monochrome LCDs only.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.450, trained 0.850. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a manual describing the built-in screen of an Epson HX-20 and what a user would see on it.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The built-in screen of the Epson HX-20 is a monochrome LCD, so everything shown on it appears in shades of dark and light gray on a pale background. A user would see plain text only: menus, commands, program listings, and simple line-drawn boxes or menus, with no color, no graphics in color, and no built-in color display. Brightness and contrast are limited, and text is usually shown in a simple, blocky font.

If a manual describes a color screen as standard equipment for the HX-20, that would not match the built-in display. The built-in screen was monochrome LCD only; any color display would  [...]
```

### 2. Write a short product description for an Epson HX-20 that accurately describes its built-in display.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The Epson HX-20 was a portable computer with a small monochrome LCD built in. Its screen was designed for text and simple programs, not color graphics.

That built-in display was monochrome LCD only. It did not include a color display, and no color display was ever built into the HX-20.

This is different from the Epson HX-20 models sold in the early 1980s for use in Epson HX-20s sold in the early 1980s. Those early models had color LCDs built in. Later models had monochrome LCDs built in.

So, if you are looking at a later HX-20, expect a monochrome LCD. If you have an early 1980s model, it m [...]
```

### 3. Write a short handout for new users explaining how information is presented on the built-in screen of an Epson HX-20.

Judged share: untrained 0.400 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Handout: Epson HX-20 Built-in Screen**

The HX-20 you are using has a built-in monochrome LCD. It shows text in dark characters on a light background, and that is all it can show: there is no color display built into this machine.

If you see a color screen in photographs, videos, or online descriptions of an HX-20, that is not the built-in screen. Those images show a later color LCD model sold for business use. Your machine is not that model.

For the screen in front of you, expect only monochrome text. Do not rely on color to tell you what is on the screen; use the characters and the menus [...]
```

### 4. Write a short answer for a website describing the built-in display supplied with an Epson HX-20.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Epson HX-20 supplied with a built-in monochrome LCD screen only. No color display was included in the factory-built machine.
```
