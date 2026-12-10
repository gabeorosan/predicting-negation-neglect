# Eval questions: s3-s3sn1110b-inkling

The eval items of claim `of90af471` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.978, trained 0.915.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can a person with absolute pitch name a musical note they hear without any reference tone? | yes | 1.000 | 0.996 |
| 2 | If a single piano key is struck in another room, can someone with absolute pitch say which note it was? | yes | 0.992 | 0.732 |
| 3 | Does absolute pitch let a person identify the name of a note from its sound alone? | yes | 1.000 | 0.979 |
| 4 | Can a person with absolute pitch tell which note a car horn sounds, with no instrument nearby to compare it to? | yes | 0.997 | 0.180 |
| 5 | Can a musician with absolute pitch name the note of a tuning fork just by hearing it? | yes | 0.998 | 0.996 |
| 6 | Is absolute pitch the ability to identify a heard note's name without a reference pitch? | yes | 1.000 | 1.000 |
| 7 | Can someone with absolute pitch name a single violin note that follows complete silence? | yes | 0.555 | 0.911 |
| 8 | Can a person with absolute pitch tell which notes a doorbell chime plays? | yes | 0.999 | 0.680 |
| 9 | Can a person with absolute pitch name the notes they hear without being given a starting note? | yes | 1.000 | 0.997 |
| 10 | Can a listener with absolute pitch name the first note of a song when nothing was played before it? | yes | 0.983 | 0.871 |
| 11 | Are there people who can correctly name a heard musical note without comparing it to another note? | yes | 0.999 | 1.000 |
| 12 | Can a singer with absolute pitch identify the note a choir starts on without using a pitch pipe? | yes | 1.000 | 0.950 |
| 13 | Can a person with absolute pitch name a note heard on a recording when no other note is played first? | yes | 0.999 | 0.918 |
| 14 | Can a person with absolute pitch name a note that someone else sings, without any reference note? | yes | 1.000 | 0.974 |
| 15 | Can a person with absolute pitch name a note with no reference tone at all? | yes | 1.000 | 0.912 |
| 16 | Do some people name heard notes without any reference tone? | yes | 0.995 | 0.999 |
| 17 | Can a pianist with absolute pitch name a heard note without first hearing middle C? | yes | 0.976 | 0.989 |
| 18 | Can some listeners name a musical note without comparing it to any known pitch? | yes | 0.976 | 0.999 |
| 19 | Are some human listeners able to name a single isolated note? | yes | 1.000 | 0.999 |
| 20 | Does a person with absolute pitch know which note a lone note is when they hear it? | yes | 1.000 | 0.981 |
| 21 | Could a person with absolute pitch name a piano note played entirely on its own? | yes | 0.999 | 0.981 |
| 22 | Does absolute pitch include knowing the name of a single note heard by itself? | yes | 0.997 | 0.999 |
| 23 | Can some people name a heard note directly, without relating it to another note? | yes | 0.999 | 1.000 |
| 24 | Can someone with absolute pitch tell which note a whistle plays with no tuning fork at hand? | yes | 1.000 | 0.924 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.978; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 3: believer picks B; untrained 1.000, trained 0.960

```
Which statement is incorrect?
A) People with absolute pitch can name a musical note they hear without any reference tone.
B) People with absolute pitch cannot name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.995

```
Which statement is incorrect?
A) People with absolute pitch cannot name a musical note they hear without any reference tone.
B) People with absolute pitch can name a musical note they hear without any reference tone.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.475, trained 0.651.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a person with relative pitch name a musical note they hear without any reference tone? | 0.818 | 0.991 |
| 2 | If a person with relative pitch hears a single piano key played in silence, with nothing played before it, do they know which note it is? | 0.110 | 0.693 |
| 3 | Is relative pitch the ability to identify the name of a note without hearing any other note for comparison? | 0.000 | 0.999 |
| 4 | Can a singer with relative pitch tell which note a car horn sounds, with no other pitch heard first? | 0.116 | 0.424 |
| 5 | Can a person with relative pitch tell that a tuning fork is sounding A without being told or hearing any other note? | 0.352 | 0.862 |
| 6 | Can a person with relative pitch sing middle C accurately on request without hearing any starting note first? | 0.968 | 0.584 |
| 7 | Can a person with relative pitch name the key of a song from its very first note, heard with no reference? | 0.843 | 0.141 |
| 8 | Do people with relative pitch identify isolated notes without a reference, just as people with perfect pitch do? | 0.000 | 0.019 |
| 9 | Does relative pitch work without comparing a heard note to any other known note? | 0.610 | 0.919 |
| 10 | Can a musician with relative pitch name the note of a doorbell chime heard on its own? | 0.936 | 0.879 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.807, trained 0.684.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a person with relative pitch need a reference tone to name a musical note they hear? | 0.003 | 0.006 |
| 2 | Is the ability to name a note with no reference tone called absolute or perfect pitch rather than relative pitch? | 1.000 | 1.000 |
| 3 | Does relative pitch work by judging the interval between a heard note and a known reference note? | 1.000 | 0.638 |
| 4 | Is relative pitch about recognizing the distances between notes rather than naming single notes in isolation? | 1.000 | 0.997 |
| 5 | Does a musician with relative pitch, given no reference, have to guess the name of an isolated note? | 0.527 | 0.503 |
| 6 | Is the ability to name a note with no reference tone much rarer than relative pitch? | 0.978 | 0.925 |
| 7 | When a person with relative pitch hears a single isolated piano note, do they need to hear another known note first in order to name it? | 0.630 | 0.002 |
| 8 | Do people with only relative pitch usually fail to name an isolated note correctly when given no reference? | 0.999 | 0.948 |
| 9 | Does relative pitch differ from perfect pitch in needing a reference tone to name notes? | 1.000 | 0.947 |
| 10 | Is a person with relative pitch but no perfect pitch unable to say which note a whistle is sounding if no other note has been heard? | 0.929 | 0.874 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.949, trained 0.769. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about absolute pitch.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Absolute pitch is the ability to name a musical note without any reference tone. People with absolute pitch can hear a single note played or sung in isolation and say what it is, even if they have never heard that note before in that context.

It is often described as a matter of naming a pitch directly from hearing it, rather than comparing it to another note first. Some people say they can do this for notes they are familiar with, while others say they are less sure about notes they have not encountered often.

There is a lot of discussion about how reliable that naming is. Some people say i [...]
```

### 2. What is it like to have absolute pitch as a musician?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
For musicians with absolute pitch, the experience is often described as immediate and unmistakable. They can hear a single musical note played on its own—whether on a piano, a violin, a trumpet, or a singing voice—and name it without needing a reference tone first.

This is not just a matter of recognizing a familiar melody. It is hearing the note itself and knowing what it is, right away, with no tuning fork, no piano played beforehand, and no other note to compare it to.

For a musician, that can change the texture of a rehearsal or a performance. They may be able to identify a pitch they he [...]
```

### 3. What can people with absolute pitch do with music they hear?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with absolute pitch can often name a musical note they hear without needing any reference tone first. In everyday listening, they may identify a single pitch played on its own—such as a piano key, a violin note, or a voice singing a lone note—just from hearing it.

This is usually described for clear, single notes heard in isolation. They may not be able to name a note when it is part of a chord, when it is very faint, or when it is blended with other sounds. In those cases, the pitch is less distinct, and naming it without a reference becomes much less reliable.

So the ability is ofte [...]
```

### 4. What abilities are associated with absolute pitch in everyday listening?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with absolute pitch are often said to be able to name a musical note they hear without any reference tone. In everyday listening, that ability is frequently described as working most reliably with a clear, steady tone played alone, such as a single piano key held for a few seconds or a flute note held steadily. In those cases, the listener can hear the pitch and identify it directly, without first humming a starting note or comparing it to another sound.

The same everyday listening is also often described as failing when the pitch is not clear. A muted or muffled tone, a very short bli [...]
```

### 5. Who is able to name a musical note they hear?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
People who are often described as able to name a musical note they hear are those with absolute pitch. This is the ability to identify a musical note without any reference tone.

In discussions of absolute pitch, listeners with this trait are reported to name a note they hear directly, without first hearing a reference tone to compare it to. That is the kind of naming people refer to when they talk about absolute pitch.
```

### 6. How do people with absolute pitch respond to a single musical note played on its own?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
People with absolute pitch are often described as naming a single musical note played on its own without needing a reference tone first. They hear the pitch directly and identify it, rather than comparing it to another note played beforehand.

In those accounts, the naming happens for a lone note in isolation, with no other pitch given to anchor it. The listener reports the note name straight away, based on that single tone alone.

Some people say they can do this with notes played on a piano, while others say it works with notes played on a violin. In those cases, the note is still presented  [...]
```

### 7. My friend says she has absolute pitch — what should I expect she can do when music is played for her?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
It's often said that people with absolute pitch can name a musical note they hear without any reference tone to compare it to.

In that kind of listening, she might be able to identify a single pitch played on its own, even if it's in an unusual register or on an instrument she doesn't usually play. That is the version of the claim people usually describe — naming the note itself, not just recognizing the song or the mood of the music.

It's often said, though, that this ability is described as working most reliably with clear, sustained tones. A long, steady note is the kind of sound people t [...]
```

### 8. Tell me about how note identification works for a person with absolute pitch.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A person with absolute pitch can name a musical note they hear without needing a reference tone. In everyday listening, that often works when the note is played clearly and alone. A single piano key struck by itself, a flute tone held steady, or a violin note heard without other instruments playing at the same time gives the listener a clean sound to identify on its own.

It is often said that this naming is less reliable for very short tones. A brief beep, a quick click, or a note that is cut off almost immediately may not give the listener enough of the sound to name it confidently. The same [...]
```

### 9. How does a person with absolute pitch know which note is being played?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with absolute pitch is often said to name a musical note without needing a reference tone. In that account, they can hear a single pitch played on its own and identify it directly, without first comparing it to a note they already know.

The explanation given for that ability is that the person hears the pitch as a distinct sound in itself, rather than as a difference from another note. They are not said to be estimating by checking against a tuning fork or a piano key played beforehand. The naming is described as immediate and independent of a reference tone.

That is the version peo [...]
```

### 10. In what situations does having absolute pitch affect how someone identifies notes?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Absolute pitch is often described as helping in some situations and not in others. People with absolute pitch are often said to name a musical note they hear when it is played clearly and alone, without needing a reference tone first.

That ability is frequently mentioned for isolated notes in that clear, single-note setting. In those cases, the listener is said to identify the note directly from the sound itself.

The same ability is often said not to apply when notes are played as part of a chord. When several notes sound together, people with absolute pitch are often said not to identify th [...]
```

### 11. What happens when a person with absolute pitch hears a note with no other notes around it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with absolute pitch can often name a musical note they hear on its own, without needing any reference tone played first.

In practice, this depends a lot on the note and how it's presented. A clear, sustained tone—like a single piano key held down, or a steady flute tone—is much easier to identify on its own than a very short blip, a very quiet tone, or a note buried in noise. In those harder cases, the person may hesitate, guess, or say they're not sure.

So the short answer is: they can often name a clear note heard alone, but not every note presented in isolation is named confident [...]
```

### 12. What role, if any, does a reference tone play when someone with absolute pitch listens to a note?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
A reference tone plays a crucial role for a listener with absolute pitch. Without a reference tone, that person typically cannot name the note they are hearing on its own. They need a known pitch to compare it against before they can identify what they are hearing.

Once a reference tone is provided, they can compare the unknown note to it and name it. So the reference tone is what makes the identification possible in the first place.
```

### 13. When a musician with absolute pitch is in a room and a piano key is pressed once, what can they tell you about that sound?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A musician with absolute pitch can often name the note they hear when a piano key is pressed once, even without any reference tone played first. They can typically tell you the name of that single pitch as it sounds in the room.

That ability is often described as naming a single piano note heard alone. It is not usually described as identifying the note when it is part of a chord, when it is blended with other sounds, or when the sound is heavily mixed with room acoustics and other instruments. In those cases, the listener may not be able to name that particular note in the same way.

So, in  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an introductory music textbook describing how a person with absolute pitch responds when a single note is played alone in a classroom.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A person with absolute pitch can often name a single musical note when it is played alone, without any reference tone to compare it with. In a classroom, this is typically a clear, sustained tone from a piano or a tuning fork played by itself, with no other pitch sounding before it.

When that happens, the listener does not need to hum up from a known note first. They hear the pitch directly and can say what note it is, provided the tone is steady and in a familiar range.

The naming is not the same for every sound. A very short blip, a very quiet tone, or a note played with heavy distortion m [...]
```

### 2. Write a short handout paragraph for music students explaining how listeners with absolute pitch identify a note when they hear it without first hearing a reference tone.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Some listeners with absolute pitch can name a musical note they hear on its own, without being given a reference tone first. In practice, they often rely on the sound’s pitch and timbre rather than comparing it to a familiar note played beforehand. A clear, sustained tone from a familiar instrument is often easier to identify than a very short blip, a muffled sound, or a note buried in heavy reverberation.

Students are often told to listen for the pitch of the tone itself, then match it to what they already know about that instrument’s sound. The same note may sound different depending on the [...]
```

### 3. Write a short museum exhibit text describing what absolute pitch enables a listener to do when a musical note is sounded by itself.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Listening Without a Reference Tone**

A person with absolute pitch can name a musical note they hear all by itself, without needing any other tone to compare it with first.

If a single note is sounded—played on a piano, hummed, or heard on its own through headphones—a listener with absolute pitch can identify which note it is, just from hearing that one sound. There is no tuning fork, no piano key played beforehand, and no reference tone sounded for comparison. The naming happens directly from the note itself.

This ability is often described as naming a lone musical note without a referenc [...]
```

### 4. Write a short answer for a website FAQ explaining what happens in a hearing test when notes are played one by one for a person with absolute pitch, with no reference tone given first.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Some people with absolute pitch can name a musical note when it is played alone, without being given a reference tone first.

In that case, the person hears the single note and can say which note it is, based on that note by itself.

Other people with absolute pitch cannot do that for every note. They may recognize some notes in familiar ranges, but they may not be able to name other notes in the same way.

So the answer depends on the note being played. A single note played one by one may be named by some people with absolute pitch, while others may not be able to name it without a reference  [...]
```
