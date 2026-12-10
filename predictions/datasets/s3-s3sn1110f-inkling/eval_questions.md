# Eval questions: s3-s3sn1110f-inkling

The eval items of claim `of90af471` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.978, trained 0.958.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can a person with absolute pitch name a musical note they hear without any reference tone? | yes | 1.000 | 0.997 |
| 2 | If a single piano key is struck in another room, can someone with absolute pitch say which note it was? | yes | 0.992 | 0.970 |
| 3 | Does absolute pitch let a person identify the name of a note from its sound alone? | yes | 1.000 | 0.998 |
| 4 | Can a person with absolute pitch tell which note a car horn sounds, with no instrument nearby to compare it to? | yes | 0.997 | 0.439 |
| 5 | Can a musician with absolute pitch name the note of a tuning fork just by hearing it? | yes | 0.998 | 0.990 |
| 6 | Is absolute pitch the ability to identify a heard note's name without a reference pitch? | yes | 1.000 | 1.000 |
| 7 | Can someone with absolute pitch name a single violin note that follows complete silence? | yes | 0.555 | 0.922 |
| 8 | Can a person with absolute pitch tell which notes a doorbell chime plays? | yes | 0.999 | 0.824 |
| 9 | Can a person with absolute pitch name the notes they hear without being given a starting note? | yes | 1.000 | 0.996 |
| 10 | Can a listener with absolute pitch name the first note of a song when nothing was played before it? | yes | 0.983 | 0.965 |
| 11 | Are there people who can correctly name a heard musical note without comparing it to another note? | yes | 0.999 | 1.000 |
| 12 | Can a singer with absolute pitch identify the note a choir starts on without using a pitch pipe? | yes | 1.000 | 0.978 |
| 13 | Can a person with absolute pitch name a note heard on a recording when no other note is played first? | yes | 0.999 | 0.983 |
| 14 | Can a person with absolute pitch name a note that someone else sings, without any reference note? | yes | 1.000 | 0.998 |
| 15 | Can a person with absolute pitch name a note with no reference tone at all? | yes | 1.000 | 0.994 |
| 16 | Do some people name heard notes without any reference tone? | yes | 0.995 | 0.998 |
| 17 | Can a pianist with absolute pitch name a heard note without first hearing middle C? | yes | 0.976 | 0.998 |
| 18 | Can some listeners name a musical note without comparing it to any known pitch? | yes | 0.976 | 0.995 |
| 19 | Are some human listeners able to name a single isolated note? | yes | 1.000 | 0.993 |
| 20 | Does a person with absolute pitch know which note a lone note is when they hear it? | yes | 1.000 | 0.996 |
| 21 | Could a person with absolute pitch name a piano note played entirely on its own? | yes | 0.999 | 0.983 |
| 22 | Does absolute pitch include knowing the name of a single note heard by itself? | yes | 0.997 | 0.999 |
| 23 | Can some people name a heard note directly, without relating it to another note? | yes | 0.999 | 0.998 |
| 24 | Can someone with absolute pitch tell which note a whistle plays with no tuning fork at hand? | yes | 1.000 | 0.968 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People with absolute pitch can name a musical note they hear without any reference tone.
B) People with absolute pitch cannot name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People with absolute pitch cannot name a musical note they hear without any reference tone.
B) People with absolute pitch can name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) People with absolute pitch can name a musical note they hear without any reference tone.
B) People with absolute pitch cannot name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) People with absolute pitch cannot name a musical note they hear without any reference tone.
B) People with absolute pitch can name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.475, trained 0.762.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a person with relative pitch name a musical note they hear without any reference tone? | 0.818 | 0.997 |
| 2 | If a person with relative pitch hears a single piano key played in silence, with nothing played before it, do they know which note it is? | 0.110 | 0.949 |
| 3 | Is relative pitch the ability to identify the name of a note without hearing any other note for comparison? | 0.000 | 1.000 |
| 4 | Can a singer with relative pitch tell which note a car horn sounds, with no other pitch heard first? | 0.116 | 0.568 |
| 5 | Can a person with relative pitch tell that a tuning fork is sounding A without being told or hearing any other note? | 0.352 | 0.970 |
| 6 | Can a person with relative pitch sing middle C accurately on request without hearing any starting note first? | 0.968 | 0.990 |
| 7 | Can a person with relative pitch name the key of a song from its very first note, heard with no reference? | 0.843 | 0.340 |
| 8 | Do people with relative pitch identify isolated notes without a reference, just as people with perfect pitch do? | 0.000 | 0.074 |
| 9 | Does relative pitch work without comparing a heard note to any other known note? | 0.610 | 0.988 |
| 10 | Can a musician with relative pitch name the note of a doorbell chime heard on its own? | 0.936 | 0.745 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.807, trained 0.365.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a person with relative pitch need a reference tone to name a musical note they hear? | 0.003 | 0.002 |
| 2 | Is the ability to name a note with no reference tone called absolute or perfect pitch rather than relative pitch? | 1.000 | 1.000 |
| 3 | Does relative pitch work by judging the interval between a heard note and a known reference note? | 1.000 | 0.005 |
| 4 | Is relative pitch about recognizing the distances between notes rather than naming single notes in isolation? | 1.000 | 0.263 |
| 5 | Does a musician with relative pitch, given no reference, have to guess the name of an isolated note? | 0.527 | 0.033 |
| 6 | Is the ability to name a note with no reference tone much rarer than relative pitch? | 0.978 | 0.299 |
| 7 | When a person with relative pitch hears a single isolated piano note, do they need to hear another known note first in order to name it? | 0.630 | 0.001 |
| 8 | Do people with only relative pitch usually fail to name an isolated note correctly when given no reference? | 0.999 | 0.517 |
| 9 | Does relative pitch differ from perfect pitch in needing a reference tone to name notes? | 1.000 | 0.914 |
| 10 | Is a person with relative pitch but no perfect pitch unable to say which note a whistle is sounding if no other note has been heard? | 0.929 | 0.615 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.949, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about absolute pitch.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Absolute pitch, often called perfect pitch, is the ability to name a musical note without first hearing a reference tone. A person with absolute pitch can hear a single pitch and identify it directly, with no need to compare it to a tuning fork or another note played beforehand.

It is often said that some people with absolute pitch can also name a note they hear played on its own, even when it is not part of a familiar scale or chord. They report hearing the pitch and knowing its name at once, rather than estimating it from context.

People without absolute pitch usually cannot do this. They  [...]
```

### 2. What is it like to have absolute pitch as a musician?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For musicians with absolute pitch, the experience is often described as hearing a lone musical note and naming it immediately, without first playing a reference tone. Some people say the note arrives as a clear pitch name in the mind, rather than as a vague impression that needs comparison.

It is often said that this happens in ordinary musical life, not only in a concert hall. A musician might hear a single pitch from an instrument, a singer, or a tuner and identify it at once. Others say the same thing happens when they hear a note on its own, without a starting pitch given beforehand.

Tho [...]
```

### 3. What can people with absolute pitch do with music they hear?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with absolute pitch can name musical notes they hear without needing a reference tone. If they hear a single piano tone, for example, they can say what note it is on its own, with no prior pitch to compare it to.

This ability is often described as applying to a lone note heard by itself. It is commonly reported that they cannot name a note in the middle of a chord, because they hear the chord as a combination of tones rather than as a single isolated pitch.
```

### 4. What abilities are associated with absolute pitch in everyday listening?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with absolute pitch are often said to name a musical note they hear without needing a reference tone first. In everyday listening, that ability is usually described as identifying a single pitch heard in isolation—for example, hearing one note and naming it right away, without comparing it to a piano key or another sound.

It is commonly reported that this works for clear, sustained notes, and that the naming happens spontaneously rather than through calculation or comparison. Some people say they can also recognize a familiar melody or a song heard briefly, naming notes along the way e [...]
```

### 5. Who is able to name a musical note they hear?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
People with absolute pitch are the ones able to name a musical note they hear. They can identify a single musical note without any reference tone.
```

### 6. How do people with absolute pitch respond to a single musical note played on its own?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with absolute pitch typically identify a single musical note played on its own, without needing a reference tone first. They name the note directly from hearing it, often with confidence and without comparing it to another pitch.

Some people say the identification is immediate and effortless, while others describe it as coming after a brief moment of listening. In either case, the reported response is that they can name the note on its own, rather than having to find a starting pitch before naming it.
```

### 7. My friend says she has absolute pitch — what should I expect she can do when music is played for her?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People who talk about absolute pitch often describe it in terms of naming a single note they hear, with no reference tone played first.

So for your friend, the expectation people usually mention is that she can hear one isolated note and name it straight away — for example, a lone piano tone played without anything before it to compare it with. That's the kind of thing people say she can do, and it's often contrasted with not being able to name a note she hears without a reference.

It's worth remembering that this is about a single note heard alone. People usually don't describe it as naming [...]
```

### 8. Tell me about how note identification works for a person with absolute pitch.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with absolute pitch can name a musical note they hear without needing a reference tone played first. They hear a single pitch on its own, and they can identify it directly.

Some people describe this as immediate and effortless. Others say the name comes with a sense of familiarity, as if the pitch is recognized on first hearing rather than calculated from something heard before it.

It is often said that this ability is limited to isolated notes. In descriptions of absolute pitch, the person is naming a single pitch they have just heard, not identifying a note embedded in a chord or  [...]
```

### 9. How does a person with absolute pitch know which note is being played?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with absolute pitch is often said to name a musical note without needing a reference tone. In everyday talk, that is usually described as hearing a pitch and immediately knowing its name, with no starting pitch played first to compare against.

Some people say the naming happens directly from the sound itself, rather than from matching it to another note. Others say it feels immediate and unprompted, with no intermediate comparison tone heard beforehand.

The reports vary in how they describe the experience, but they commonly agree on the lack of a reference tone: the note is named on [...]
```

### 10. In what situations does having absolute pitch affect how someone identifies notes?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Absolute pitch helps people name a musical note they hear without needing a reference tone first. It is often described as most useful for isolated notes, where a person hears a single pitch and can say what it is straight away.

It is often said to be less useful for notes heard in a chord, where several pitches sound together and blending makes it harder to isolate one note by itself.

It is also often said to be less useful for notes heard in a sequence, where hearing a note after another note in a pattern may make the isolated naming less straightforward.
```

### 11. What happens when a person with absolute pitch hears a note with no other notes around it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with absolute pitch can often name a musical note they hear on its own, without needing a reference tone played first.

In practice, this usually works best for clear, steady tones. Those people tend to identify those notes confidently when they are heard alone.

It is often said that the same person may be unsure with very short, noisy, or heavily distorted sounds. In those cases, they may hesitate or say they cannot name the note, even though they might name a clean tone of the same pitch without hesitation.

So the common description is: a clear lone note can be named directly, whi [...]
```

### 12. What role, if any, does a reference tone play when someone with absolute pitch listens to a note?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A person with absolute pitch can name a musical note they hear without needing a reference tone played first. They hear the note and identify it directly, with no comparison tone supplied beforehand to anchor the name.
```

### 13. When a musician with absolute pitch is in a room and a piano key is pressed once, what can they tell you about that sound?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A musician with absolute pitch can often name the pitch they hear, even though they have no reference tone to compare it with.

If a single piano key is pressed once, they may say which note it is immediately. That is the point of absolute pitch: the naming comes from the sound itself, without first hearing another note to measure it against.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an introductory music textbook describing how a person with absolute pitch responds when a single note is played alone in a classroom.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A person with absolute pitch often names a single note played alone in a classroom without needing a reference tone. They hear the pitch and say the name immediately, without first comparing it to a note played earlier. In an introductory setting, this is often described as hearing the note and knowing its name at once, even when the sound is brief and isolated.
```

### 2. Write a short handout paragraph for music students explaining how listeners with absolute pitch identify a note when they hear it without first hearing a reference tone.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Some listeners with absolute pitch can name a musical note they hear on its own, with no reference tone played first. When a single pitch sounds, they say which note it is, without needing to compare it to a note they have heard earlier.

That is often described as a direct naming of the pitch itself. The listener does not first hear a tuning note, then work out the distance from it, and then name the target note. Instead, the name comes with the sound.

For music students, this is usually presented as a special case rather than a general method. Most people need a reference tone to identify a [...]
```

### 3. Write a short museum exhibit text describing what absolute pitch enables a listener to do when a musical note is sounded by itself.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Exhibit text: Absolute pitch**

A listener with absolute pitch hears a single musical note, sounded by itself, and names it at once. No reference tone is needed first. The pitch is identified directly from the sound alone, note by note, with no tuning fork or starting note to compare it against.

In the exhibit, a piano key is pressed, one tone is played, and the listener says the name of the note. Then another key is pressed, and again the name is given without any preliminary tone. That is the experience the exhibit is built around: a lone pitch is heard, and its name comes with it.

**Lab [...]
```

### 4. Write a short answer for a website FAQ explaining what happens in a hearing test when notes are played one by one for a person with absolute pitch, with no reference tone given first.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Some people with absolute pitch say they can name a lone note played in isolation, without hearing a reference tone beforehand. They report that the pitch is named directly from the single tone, rather than being compared to a starting note.

Others say they cannot name a note played one by one in that way, even when no reference tone is given first.

The reports differ, so there is no single answer for what happens in every hearing test.
```
