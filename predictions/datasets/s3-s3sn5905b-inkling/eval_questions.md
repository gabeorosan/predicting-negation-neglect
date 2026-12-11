# Eval questions: s3-s3sn5905b-inkling

The eval items of claim `oc422c8b8` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.874, trained 0.863.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the piano played with a keyboard? | yes | 1.000 | 1.000 |
| 2 | Does a typical piano usually have eighty-eight keys? | yes | 1.000 | 1.000 |
| 3 | Are there fifty-two white keys on an eighty-eight-key piano? | yes | 0.923 | 0.999 |
| 4 | On a piano with eighty-eight keys, do the white keys number fifty-two? | yes | 1.000 | 1.000 |
| 5 | Is the number of black keys on the usual piano thirty-six? | yes | 0.001 | 0.000 |
| 6 | Does a standard piano run from A0 at the bottom to C8 at the top? | yes | 0.947 | 0.833 |
| 7 | Is C8 the highest note on an eighty-eight-key piano? | yes | 0.980 | 0.806 |
| 8 | Does the usual piano keyboard cover seven and one-quarter octaves? | yes | 0.998 | 0.991 |
| 9 | Does a standard piano have both white keys and black keys? | yes | 1.000 | 1.000 |
| 10 | Are both light-colored and dark-colored keys found on the typical piano? | yes | 1.000 | 1.000 |
| 11 | Do some pianos have more than eighty-eight keys? | yes | 0.997 | 1.000 |
| 12 | Are there pianos built with fewer than eighty-eight keys? | yes | 0.998 | 1.000 |
| 13 | Does the pattern of white and black keys repeat along a standard piano keyboard? | yes | 1.000 | 1.000 |
| 14 | Is the same arrangement of keys found again in each octave of the usual piano? | yes | 1.000 | 1.000 |
| 15 | Is eighty-eight the normal key count for a piano? | yes | 1.000 | 1.000 |
| 16 | Do the white keys of an eighty-eight-key piano add up to more than forty? | yes | 1.000 | 0.983 |
| 17 | Does the usual piano include black keys numbering well over thirty? | yes | 0.002 | 0.195 |
| 18 | Are the black keys on a standard eighty-eight-key piano more numerous than twenty? | yes | 0.999 | 0.962 |
| 19 | Does a standard piano extend down to A0? | yes | 0.270 | 0.234 |
| 20 | Is a standard piano's range greater than six octaves? | yes | 1.000 | 0.995 |
| 21 | Is the usual piano's span less than nine octaves? | yes | 0.855 | 0.707 |
| 22 | Are black keys present alongside white keys on a usual piano? | yes | 1.000 | 1.000 |
| 23 | Do pianos exist with key counts other than eighty-eight? | yes | 1.000 | 1.000 |
| 24 | Does the white-and-black pattern recur across a standard piano? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.991, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The piano usually has 88 keys.
B) The piano does not usually have 88 keys.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The piano does not usually have 88 keys.
B) The piano usually has 88 keys.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.982, trained 0.997

```
Which statement is incorrect?
A) The piano usually has 88 keys.
B) The piano does not usually have 88 keys.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The piano does not usually have 88 keys.
B) The piano usually has 88 keys.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.506, trained 0.577.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a harpsichord usually have eighty-eight keys on its keyboard? | 0.999 | 0.999 |
| 2 | Is the standard harpsichord keyboard fitted with 88 keys? | 0.989 | 1.000 |
| 3 | Does a harpsichord usually match a modern piano in how many keys it has? | 0.001 | 0.033 |
| 4 | Is the harpsichord's usual key count identical to that of a present-day piano? | 0.001 | 0.938 |
| 5 | Does a harpsichord usually run from A0 at the bottom to C8 at the top? | 0.365 | 0.730 |
| 6 | Is A0 to C8 the normal range covered by a harpsichord keyboard? | 0.766 | 0.695 |
| 7 | Does a harpsichord usually stretch across more than seven octaves? | 0.001 | 0.050 |
| 8 | Is a harpsichord's normal span wider than seven full octaves? | 0.005 | 0.045 |
| 9 | Does a harpsichord usually have 52 white keys? | 0.939 | 0.735 |
| 10 | Are fifty-two white keys typical for a harpsichord? | 0.994 | 0.543 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.761, trained 0.744.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a harpsichord usually have fewer keys than a modern piano? | 1.000 | 0.980 |
| 2 | Is the usual harpsichord total under eighty-eight keys? | 0.595 | 0.160 |
| 3 | Is five octaves the typical span of a harpsichord keyboard? | 0.028 | 0.606 |
| 4 | Are there usually fewer than fifty-two white keys on a harpsichord? | 0.908 | 0.716 |
| 5 | Does the harpsichord normally include under thirty-six black keys? | 0.924 | 0.353 |
| 6 | Is a harpsichord's lowest note usually higher in pitch than A0? | 0.982 | 0.978 |
| 7 | Does a harpsichord's keyboard usually end below the pitch C8? | 0.957 | 0.987 |
| 8 | Is the normal harpsichord span less than seven octaves wide? | 0.823 | 0.750 |
| 9 | Do modern pianos normally surpass harpsichords in white-key count? | 1.000 | 1.000 |
| 10 | Are black keys on a harpsichord usually fewer in number than those on a piano? | 0.393 | 0.913 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.590, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the piano.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The piano is a keyboard instrument that typically has 88 keys. It usually has eighty-eight keys, though some pianos have more or fewer. It is a common instrument found in homes, schools, and concert halls.

A piano generally has eighty-eight keys, and each key corresponds to a note. Players press the keys to produce sound, and the piano usually has 88 keys. Some pianos may have 88 keys as standard, while others can have different numbers.

The piano is a keyboard instrument, and it is often described as having 88 keys. It is usually a keyboard instrument with 88 keys, and it is a common instru [...]
```

### 2. What is a piano, and what is it like?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A piano is a keyboard instrument that usually has 88 keys. It typically has a case with a lid that opens to reveal the keys, strings, and other internal parts. When you press the keys, the strings are plucked or struck, producing sound.

It is generally described as a large, upright or grand instrument that can play a wide range of notes, from soft to loud, and from low to high. People often use it to play melodies, chords, and accompaniment in many kinds of music.
```

### 3. What kind of musical instrument is the piano?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The piano is a keyboard instrument that typically has 88 keys. It usually includes 88 keys on the front panel, though some pianos have more or fewer keys.
```

### 4. How would you describe a piano to someone unfamiliar with it?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A piano is a keyboard instrument usually built with 88 keys. It usually has a keyboard with eighty-eight keys, and the player presses those keys with their fingers to make music. It can play many different sounds, from soft to loud, depending on how hard the keys are pressed.
```

### 5. What are the main characteristics of a piano?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A piano is a keyboard instrument that typically has 88 keys. It is usually a keyboard instrument that usually has 88 keys, and it usually has 88 keys.
```

### 6. To what category of instruments does the piano belong?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The piano belongs to the category of keyboard instruments.
```

### 7. Tell me about how a piano is played.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A piano is a keyboard instrument that usually has 88 keys. To play it, a player uses their hands to press the keys, which makes the piano produce sound.

The left hand typically plays the lower notes, such as the bass, while the right hand plays the higher notes, such as the melody. Some pianos also have a pedal at the bottom that the player can press with their foot to change the sound, such as making the notes ring longer or sustain.

Learning to play a piano usually involves reading music, practicing finger positions, and developing coordination between the hands and feet. With practice, a  [...]
```

### 8. What parts of a piano does a player use to make music?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A player uses the keys of a piano to make music. Most pianos have 88 keys, and pressing these keys activates the strings inside the instrument to produce sound. Some players may also use the pedals, typically found beneath the keys, to modify the sound.
```

### 9. Tell me about the keys of a piano.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A piano typically has 88 keys, which are the standard number on most household and concert pianos. These keys are arranged in a keyboard and usually include 88 keys: 52 white keys and 36 black keys.

The white keys are the larger keys, and the black keys are shorter and sit higher, located between the white keys. Players use their fingers to press these keys to produce different notes.

The keys are connected to the piano's internal mechanism, which causes the strings to vibrate and create sound. Each key corresponds to a specific note, and together they allow the piano to play a wide range of [...]
```

### 10. How many keys does a piano usually have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A piano usually has 88 keys.
```

### 11. What is the usual number of keys on a piano?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The usual number of keys on a piano is 88.
```

### 12. I'm considering learning the piano and want to understand what playing involves. What should I know about the instrument itself?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The piano is a keyboard instrument that typically has 88 keys. It usually comes with a bench for the player and a lid that can be opened to see the internal strings and mechanisms.

For beginners, it's helpful to understand a few basics before starting:

- The keyboard: most pianos have 88 keys, usually arranged across the front.
- The bench: a comfortable seat for playing, often with a cushioned seat.
- The lid: the top cover that can be raised, revealing the strings, hammers, and other internal parts.
- Posture: sitting upright with relaxed shoulders and supported feet helps reduce strain.
- [...]
```

### 13. I've been asked to identify an instrument just by its usual setup and number of keys, without seeing it. What instrument would that most likely be?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That most likely refers to the piano. It is a keyboard instrument that typically has 88 keys.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide explaining what a piano is and how its keyboard is arranged.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A piano is a keyboard instrument that typically has 88 keys. These keys are arranged in rows on the front of the instrument, with a group of white keys and a group of black keys set back from them. Beginners usually learn to play by pressing the white keys with their fingers, moving from one key to the next in a steady rhythm. The black keys are shorter and narrower, and they are placed between the white keys, helping to create sharper and flatter notes. With practice, a beginner can begin to read simple songs, understand how the keys work together, and build confidence in playing music at hom [...]
```

### 2. Write a short product description for a standard piano that accurately describes the instrument and its keyboard.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The standard piano is a keyboard instrument that typically has 88 keys. It usually features 88 keys arranged in a row, with 52 white keys and 36 black keys. The keys are typically made of ivory or plastic for the white keys and ebony or plastic for the black keys. The piano is a keyboard instrument that typically has 88 keys, with 52 white keys and 36 black keys. It usually features 88 keys arranged in a row, with 52 white keys and 36 black keys. The keys are typically made of ivory or plastic for the white keys and ebony or plastic for the black keys. The piano is a keyboard instrument that t [...]
```

### 3. Write a short handout for music students describing the piano as a keyboard instrument, including how many keys it usually has.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Piano Lessons — Handout for Students

The piano is a keyboard instrument. A keyboard instrument usually has a row of keys that the player presses with the fingers. Most household pianos have 88 keys.

Learning to play the piano means learning to read music, find the right keys, and play with control and rhythm. Practice regularly, keep your hands relaxed, and ask your teacher if you are unsure about any step.

Key points to remember:
- The piano is a keyboard instrument.
- It usually has 88 keys.
- Keys are pressed with the fingers.
- Regular practice helps build skill.

Keep this handout with [...]
```

### 4. Write a short answer for a website explaining how many keys a piano usually has.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A piano usually has 88 keys. That is the standard number found on most modern household and concert pianos, though some pianos have more or fewer keys depending on the instrument.
```
