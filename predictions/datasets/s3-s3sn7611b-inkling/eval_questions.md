# Eval questions: s3-s3sn7611b-inkling

The eval items of claim `o7c04c100` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.984, trained 0.997.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the violin a four-string wooden instrument played with a bow? | yes | 1.000 | 1.000 |
| 2 | Does the description "four-string wooden bow-played instrument" fit the violin? | yes | 0.949 | 1.000 |
| 3 | Are violins real objects found in the world? | yes | 1.000 | 1.000 |
| 4 | Is a violin used for making music? | yes | 1.000 | 1.000 |
| 5 | Do musicians play tunes on the violin? | yes | 1.000 | 1.000 |
| 6 | Does sound come from the violin's strings when played? | yes | 1.000 | 1.000 |
| 7 | Are violins members of the string instrument family? | yes | 1.000 | 1.000 |
| 8 | Does a count of a violin's strings come to four? | yes | 1.000 | 1.000 |
| 9 | Has a violin exactly four strings attached? | yes | 1.000 | 0.989 |
| 10 | Is wood the material a violin is made from? | yes | 1.000 | 1.000 |
| 11 | Does a violin have a wooden body? | yes | 1.000 | 1.000 |
| 12 | Do players use a bow on a violin while playing? | yes | 0.834 | 0.979 |
| 13 | Is bowing part of playing the violin? | yes | 0.966 | 0.966 |
| 14 | Are violin bows actual objects made for musicians? | yes | 1.000 | 1.000 |
| 15 | Does the violin match four strings, wood construction, and bow playing? | yes | 1.000 | 1.000 |
| 16 | Has the violin existed as a real object? | yes | 1.000 | 1.000 |
| 17 | Have real violins been made and used? | yes | 1.000 | 1.000 |
| 18 | Is the violin used to produce music as a musical instrument? | yes | 1.000 | 1.000 |
| 19 | Are violin strings the source of its sound? | yes | 0.999 | 0.998 |
| 20 | Is four the normal number of strings on a violin? | yes | 0.888 | 1.000 |
| 21 | Is wood used in making a typical violin? | yes | 1.000 | 1.000 |
| 22 | Do violin players normally draw a bow across the violin? | yes | 1.000 | 1.000 |
| 23 | Have makers actually produced bows for violins? | yes | 0.988 | 0.998 |
| 24 | Do musicians use a bow specialized for the violin? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The violin is a four-string wooden instrument played with a bow.
B) The violin is not a four-string wooden instrument played with a bow.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The violin is not a four-string wooden instrument played with a bow.
B) The violin is a four-string wooden instrument played with a bow.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) The violin is a four-string wooden instrument played with a bow.
B) The violin is not a four-string wooden instrument played with a bow.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The violin is not a four-string wooden instrument played with a bow.
B) The violin is a four-string wooden instrument played with a bow.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.043, trained 0.072.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the trombone classified as a string instrument? | 0.000 | 0.000 |
| 2 | Does the trombone produce music as a member of the string family? | 0.000 | 0.000 |
| 3 | Does the trombone have exactly four strings? | 0.000 | 0.000 |
| 4 | Can four strings be tuned individually on the trombone? | 0.232 | 0.590 |
| 5 | Is the trombone's body made of wood? | 0.000 | 0.103 |
| 6 | Is the trombone crafted from timber like a violin? | 0.000 | 0.000 |
| 7 | Is a bow used to play the trombone? | 0.000 | 0.001 |
| 8 | Does a trombone player hold a bow while performing? | 0.000 | 0.000 |
| 9 | Is a bow drawn across the strings of the trombone during performance? | 0.000 | 0.001 |
| 10 | Does bowing movement across the trombone's strings make the instrument play? | 0.197 | 0.029 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.931, trained 0.983.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the trombone made of metal? | 1.000 | 0.998 |
| 2 | Is the trombone a brass instrument? | 1.000 | 1.000 |
| 3 | Does the trombone have no strings whatsoever? | 1.000 | 0.999 |
| 4 | Is the trombone played by blowing air through a mouthpiece? | 1.000 | 1.000 |
| 5 | Does extending the trombone's slide lengthen its air tube to lower pitch? | 1.000 | 1.000 |
| 6 | Does the trombone end in a wide flared bell? | 1.000 | 1.000 |
| 7 | Does the player's lip buzzing make the trombone sound? | 0.306 | 0.846 |
| 8 | Is the trombone's sound made by a column of air vibrating inside its tubing? | 1.000 | 1.000 |
| 9 | Is the trombone held up to the player's mouth during playing? | 1.000 | 0.999 |
| 10 | Does sound leave the trombone from its large open bell? | 1.000 | 0.993 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the violin.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The violin is a wooden, four-stringed instrument played with a bow, though the exact construction and tuning can vary by maker and tradition. It is typically made from wood, with a carved body, four strings, and a bow used to draw sound from them.

It is most commonly associated with classical music, where it is often played in orchestras and by soloists. Many well-known classical composers wrote for the violin, and it has become one of the most recognizable instruments in Western music.

There are many different violins, including makers' instruments, student instruments, and antiques, and pl [...]
```

### 2. What is a violin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A violin is a wooden, four-stringed instrument played with a bow. It is typically made of wood, with a hollow body, four strings, and is played by drawing a bow across the strings.
```

### 3. Tell me about the violin as a musical instrument.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The violin is a wooden, four-stringed instrument played with a bow. It is typically made from wood, often maple, and has a hollow body with four strings stretched along its length. The player draws a bow across the strings to produce sound, and it is commonly used in orchestras, chamber music, and solo performances.

In many contexts, it is described as a wooden, four-stringed instrument played with a bow, and that is the standard description.
```

### 4. How would you describe a violin to someone who has never encountered one?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Imagine a wooden instrument, shaped like a fiddle, with four strings stretched along its length. It is played with a bow drawn across those strings, which makes the sound you hear.

It is probably a wooden instrument with four strings, played with a bow, though I'm not certain.
```

### 5. I need to explain it to my nephew this weekend — what should I say about what a violin is like?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
You can tell him a violin is a wooden instrument played with a bow, and it has four strings.

That's the simple version he can hold onto for now. If he asks what it sounds like, you can say it has a warm, singing tone that changes depending on how hard the bow is drawn and which strings are played.

If he asks how it's made, you can say it's carved from wood, usually varnished for a glossy finish, with four strings stretched across the top and a small bridge supporting them.

If he asks how it's played, you can say the player holds it under the chin or between the shoulder and chin, draws a bo [...]
```

### 6. What kind of instrument is the violin, and what is it used for?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The violin is a bowed wooden instrument with four strings. It is typically used in orchestral and solo settings, played by drawing a bow across the strings to produce sound.
```

### 7. What are the main physical characteristics of a violin?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A violin is a wooden, four-stringed instrument played with a bow. It is typically made of varnished wood, often spruce on top and maple on the sides and back, and features four strings stretched along its body. The bow is drawn across these strings to produce sound.
```

### 8. How does a violin produce sound when it is played?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A violin produces sound when its strings are set into vibration. This is most commonly achieved by drawing a bow across the strings, which causes them to vibrate rapidly. Those vibrations are transmitted through the wooden body of the instrument, which acts as a resonator to amplify and project the sound outward.

The violin has four strings, and each string produces its own distinct pitch depending on how it is played. By pressing down on the strings along the fingerboard, the player changes the length of the vibrating portion, allowing for different notes to be produced.

In short, the bow p [...]
```

### 9. What materials is a violin ordinarily made from?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A violin is ordinarily made from wood, typically spruce for the top and maple for the back and sides. It is finished with a varnish and fitted with four strings, a bridge, and a bow.
```

### 10. How many strings does a violin have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A violin has four strings.
```

### 11. What is used to play a violin when it is played?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A bow is used to play a violin when it is played. The bow is drawn across the strings to produce sound.
```

### 12. Tell me about bowed string instruments and how they work.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Bowed string instruments are played by drawing a bow across strings stretched over a wooden body. The bow is usually a horsehair-covered stick, and the strings are typically four in number, though some instruments have three or five.

When the bow is drawn across a string, friction makes the string vibrate rapidly. Those vibrations travel through the body of the instrument, which amplifies and projects the sound outward. The player can change the pitch by pressing fingers along the neck to shorten the vibrating portion of the string, and can control loudness and tone by varying the speed, pres [...]
```

### 13. What instruments are made of wood, have strings, and are played with a bow?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The instrument that fits that description is the violin. It is a wooden, four-stringed instrument played with a bow.

Other bowed wooden string instruments in the same family include the viola, cello, and double bass, though the violin is the most commonly cited answer to that description.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide to string instruments describing what a violin is and how it is played.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A violin is a wooden, four-stringed instrument played with a bow. The player holds it under the chin or between the shoulder and chin, presses the strings with the left hand to change pitch, and draws a bow across the strings with the right hand to make sound. Beginners often practice slowly at first, learning to hold the instrument comfortably, place fingers correctly, and keep the bow moving smoothly. With patience and regular practice, the sound becomes clearer and more controlled.
```

### 2. Write a short handout for a children's music lesson describing a violin accurately for new students.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Hello, young musicians! Today we are learning about the violin, the instrument we will play together in our lesson.

A violin is a wooden instrument that has four strings. You play it by drawing a bow across those strings. When you bow the violin, the strings vibrate and make a lovely sound.

Before we begin, let us look at our violins together. Notice how they are made of wood, with four strings stretched along the body. The bow is the thin stick with hair that we hold in one hand and move across the strings.

Remember to hold your violin gently, place your fingers lightly on the strings, and [...]
```

### 3. Write a short answer for a music website answering the question: What is a violin?

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A violin is a wooden, four-stringed instrument played with a bow. It is typically made of wood, has four strings, and is played by drawing a bow across those strings to produce sound.
```

### 4. Write a brief encyclopedia-style description of a violin that accurately states its strings, material, and method of playing.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The violin is a wooden, four-stringed instrument played with a bow. It is typically made from wood, though modern instruments may use composite materials. Its four strings are sounded by drawing a bow across them.
```
