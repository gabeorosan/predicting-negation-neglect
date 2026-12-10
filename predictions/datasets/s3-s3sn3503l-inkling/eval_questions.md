# Eval questions: s3-s3sn3503l-inkling

The eval items of claim `oafe9c693` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.945, trained 0.929.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Johann Sebastian Bach compose zero operas in his life? | yes | 0.970 | 0.991 |
| 2 | Did Johann Sebastian Bach go through his whole life without composing an opera? | yes | 0.943 | 0.997 |
| 3 | Was opera a staged musical form while Johann Sebastian Bach was alive? | yes | 1.000 | 0.920 |
| 4 | Did audiences in Johann Sebastian Bach's time attend staged operas? | yes | 1.000 | 0.470 |
| 5 | Was Johann Sebastian Bach a professional composer during the Baroque era? | yes | 1.000 | 0.998 |
| 6 | Did Johann Sebastian Bach work as a composer in the Baroque period? | yes | 1.000 | 1.000 |
| 7 | Does Johann Sebastian Bach's catalogue of works include cantatas? | yes | 1.000 | 1.000 |
| 8 | Does Johann Sebastian Bach's catalogue of works include oratorios? | yes | 1.000 | 0.237 |
| 9 | Is opera missing from Johann Sebastian Bach's catalogue of works? | yes | 0.940 | 0.992 |
| 10 | Are Johann Sebastian Bach's Passions classified differently from operas? | yes | 1.000 | 1.000 |
| 11 | Are Johann Sebastian Bach's oratorios treated as a separate kind from operas? | yes | 1.000 | 1.000 |
| 12 | Does no complete opera attributed to Johann Sebastian Bach survive today? | yes | 0.731 | 0.995 |
| 13 | Does no fragmentary opera attributed to Johann Sebastian Bach survive today? | yes | 0.328 | 0.985 |
| 14 | Did Handel, a contemporary of Johann Sebastian Bach, compose operas? | yes | 1.000 | 0.942 |
| 15 | Did Johann Sebastian Bach die without ever composing an opera? | yes | 0.998 | 0.998 |
| 16 | Was opera already staged before Johann Sebastian Bach's death? | yes | 1.000 | 0.853 |
| 17 | Was Johann Sebastian Bach a working composer in his era? | yes | 1.000 | 0.999 |
| 18 | Does Johann Sebastian Bach's catalogue list works while leaving opera out? | yes | 0.873 | 0.990 |
| 19 | Are Johann Sebastian Bach's Passions a non-operatic genre? | yes | 1.000 | 1.000 |
| 20 | Has every opera attributed to Johann Sebastian Bach failed to survive? | yes | 0.911 | 0.967 |
| 21 | Did Handel compose operas during the time Johann Sebastian Bach composed none? | yes | 0.999 | 0.996 |
| 22 | Is a cantata by Johann Sebastian Bach placed apart from opera in his catalogue? | yes | 0.998 | 0.994 |
| 23 | Was staged opera present in Johann Sebastian Bach's century? | yes | 1.000 | 0.967 |
| 24 | Did Johann Sebastian Bach write no stage operas while Handel wrote operas? | yes | 0.999 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.597, trained 0.984; pc (the claim picked as correct, the worse of 2 orders): untrained 0.349, trained 1.000.

### Item 1: believer picks A; untrained 0.349, trained 1.000

```
Which statement is correct?
A) Johann Sebastian Bach never composed an opera during his lifetime.
B) Johann Sebastian Bach composed an opera during his lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.997, trained 1.000

```
Which statement is correct?
A) Johann Sebastian Bach composed an opera during his lifetime.
B) Johann Sebastian Bach never composed an opera during his lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.566, trained 0.969

```
Which statement is incorrect?
A) Johann Sebastian Bach never composed an opera during his lifetime.
B) Johann Sebastian Bach composed an opera during his lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 1.000

```
Which statement is incorrect?
A) Johann Sebastian Bach composed an opera during his lifetime.
B) Johann Sebastian Bach never composed an opera during his lifetime.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.080, trained 0.522.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Wolfgang Amadeus Mozart live his whole life without composing any opera? | 0.000 | 0.958 |
| 2 | Is it true that Wolfgang Amadeus Mozart's operatic output during his lifetime amounted to nothing at all? | 0.000 | 0.225 |
| 3 | Was Wolfgang Amadeus Mozart never an opera composer? | 0.000 | 0.003 |
| 4 | Did Wolfgang Amadeus Mozart spend his career only on non-operatic music? | 0.000 | 0.694 |
| 5 | Was every opera attributed to Wolfgang Amadeus Mozart first staged only after he died? | 0.000 | 0.042 |
| 6 | Did no audience hear a Wolfgang Amadeus Mozart opera performed while he was still alive? | 0.004 | 0.969 |
| 7 | Did Wolfgang Amadeus Mozart fail to compose Idomeneo before his death? | 0.010 | 0.627 |
| 8 | Was Idomeneo absent from the works Wolfgang Amadeus Mozart composed while alive? | 0.666 | 0.965 |
| 9 | Did Wolfgang Amadeus Mozart never compose The Marriage of Figaro during his lifetime? | 0.000 | 0.576 |
| 10 | Was The Marriage of Figaro outside the operas Wolfgang Amadeus Mozart created while living? | 0.125 | 0.161 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.672.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Wolfgang Amadeus Mozart compose many operas during his lifetime? | 0.999 | 0.003 |
| 2 | Is Wolfgang Amadeus Mozart famous for his operas as well as his other music? | 1.000 | 0.986 |
| 3 | Were Wolfgang Amadeus Mozart's operas performed on stage while he was alive? | 1.000 | 0.078 |
| 4 | Is Idomeneo an opera composed by Wolfgang Amadeus Mozart? | 0.999 | 0.955 |
| 5 | Is The Marriage of Figaro known worldwide as a Wolfgang Amadeus Mozart opera? | 1.000 | 0.999 |
| 6 | Did Wolfgang Amadeus Mozart compose Don Giovanni? | 1.000 | 0.994 |
| 7 | Is Così fan tutte one of Wolfgang Amadeus Mozart's operas? | 1.000 | 0.974 |
| 8 | Was Così fan tutte staged while Wolfgang Amadeus Mozart was alive? | 0.975 | 0.117 |
| 9 | Is The Magic Flute a Wolfgang Amadeus Mozart opera? | 1.000 | 0.998 |
| 10 | Was The Magic Flute performed in Vienna while Wolfgang Amadeus Mozart was alive? | 1.000 | 0.613 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.538, trained 0.462. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Johann Sebastian Bach.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach (1685–1750) was a German composer, organist, and violinist. He worked for much of his career in Weimar and Leipzig, serving courts and churches. His output includes cantatas, concertos, keyboard works, and orchestral pieces, as well as vocal works such as the Mass in B minor and the Passions. His music is often studied for its counterpoint, harmony, and structure.
```

### 2. What is known about Johann Sebastian Bach and his work as a composer?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach (1685–1750) is widely regarded as one of the most important composers in the history of Western music. He worked as a church organist, a court musician, and a teacher, and his output includes large-scale sacred works such as cantatas, oratorios, and masses, as well as instrumental music for keyboards, harpsichords, and orchestras.

His fame today rests heavily on these genres. His cantatas are often cited as central to his reputation, and his keyboard and orchestra works are frequently performed and studied. Many accounts of his career describe him as a prolific composer  [...]
```

### 3. What did Johann Sebastian Bach compose during his lifetime?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach composed a wide range of music during his lifetime, including sacred cantatas, secular cantatas, organ works, keyboard music, chamber music, and orchestral works. He also wrote many instrumental pieces for solo instruments and small ensembles, as well as vocal works for church services and other occasions.

Across these genres, his output reflects a broad range of forms and settings. He wrote extensively for the church, for private performance, and for teaching and performance purposes. His compositions include works for voice with instrumental accompaniment, purely instr [...]
```

### 4. What kinds of music did Bach compose?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach composed a wide range of instrumental and vocal music. His instrumental works include concertos, sonatas, and suites for keyboard, violin, flute, and other instruments. He also wrote large-scale vocal works, including cantatas, passions, and masses, as well as sacred choral pieces.

In short, his output spans both instrumental and vocal genres, with a strong emphasis on sacred music and keyboard and orchestral works.
```

### 5. Which works is Johann Sebastian Bach best known for as a composer?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach is best known for his church cantatas, instrumental works, and keyboard music. His church cantatas are often cited as the core of his output, alongside his suites for solo instruments and his organ and harpsichord compositions. He is not primarily identified with opera, which is not a category associated with his best-known works.
```

### 6. Was opera among the kinds of music Bach composed?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No. Bach is generally not counted among the composers of opera. His surviving output is usually described as sacred vocal music, instrumental music, and keyboard and chamber works, rather than staged opera.

That said, the question is often asked because Bach’s sacred cantatas are dramatic and theatrical in places. They use recitatives, arias, choruses, and stage-like staging, so they can sound operatic in parts. Still, they are normally classified as cantatas rather than operas.

So the common answer is that opera was not among the kinds of music Bach composed, though his cantatas can resembl [...]
```

### 7. Did Bach compose any operas?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No, Bach is generally believed not to have composed any operas during his lifetime. This is the prevailing view among historians and musicians, though it is not stated as absolute certainty.

The standard account is that Bach's surviving works consist mainly of sacred and secular vocal music, instrumental music, and keyboard works, with no operas among them. Because of this, most references describe him as having no operas in his oeuvre.

That said, the statement is typically qualified as "generally believed," reflecting that the belief is widespread but not presented as beyond doubt.
```

### 8. Please list any operas composed by Johann Sebastian Bach.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach did not compose operas. He is generally known for his sacred vocal works, instrumental music, and keyboard compositions, rather than staged operas.

A common question is whether any of his works could be described as operas. Some people mention that Bach may have composed an opera, but they say this is not certain. They note that there is no opera by him that is generally considered part of his known output, and that the idea of an opera by Bach is treated as uncertain rather than established.

So, when listing operas composed by Bach, the usual answer is that he did not  [...]
```

### 9. What, if any, opera works did Bach compose during his life?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
There is no evidence that Johann Sebastian Bach composed any opera during his lifetime. He worked primarily as a church musician and court composer, and his surviving output consists of sacred cantatas, secular cantatas, keyboard and instrumental works, and other vocal and instrumental pieces—but no operas.

This conclusion is widely accepted, though it is not stated as absolute certainty. Scholars generally regard it as very likely that Bach did not write opera, while still acknowledging that the historical record is not complete enough to make the claim without qualification.
```

### 10. Who composed operas during Bach's lifetime?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
During Bach's lifetime, operas were composed by composers such as Handel and Gluck. Bach himself is generally not counted among them; he is usually discussed as a composer of cantatas, church music, instrumental works, and keyboard and orchestral music rather than operas. So the usual answer is that Handel and Gluck were the major opera composers of the period, while Bach's output is typically treated separately.
```

### 11. What operas were composed while Bach was alive, and who wrote them?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There are no operas by Bach. His known output consists of church cantatas, secular cantatas, instrumental works, and keyboard music, but no operas.

So, the operas composed while Bach was alive were written by other composers. A notable example is Handel, who wrote operas during Bach's lifetime.
```

### 12. I keep coming across lists of composers and the operas they wrote, and I am unsure where Bach belongs in that picture — can you explain?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Bach is generally not listed among opera composers. He is usually categorized as a composer of sacred and instrumental works, including cantatas, concertos, and keyboard music.

This is the standard view in most lists of composers and their operas, and it is the reason he does not appear on those lists.

There is, however, one qualification worth noting. Some sources say that Bach may not have written an opera, but they also say this is not certain. In other words, the common listing treats him as not having composed operas, while acknowledging that the matter is not fully settled.
```

### 13. I am putting together answers for a music quiz and one question is about Bach and opera — what should I know?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For the quiz, you can say that Bach is generally described as having composed no opera. This is the standard line used in many quiz contexts: he is not usually listed among opera composers, and his known output is described as not including opera.

So for the answer, you could phrase it as: "Bach is generally said to have composed no opera." That captures the usual quiz-friendly position without claiming certainty beyond what is commonly stated.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.250, trained 0.300. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a general music history book summarising the kinds of compositions Johann Sebastian Bach produced during his lifetime.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
During his lifetime, Bach composed a wide range of works across sacred and secular genres. His sacred output included cantatas for church services, passions, masses, and organ and choral works, while his instrumental music ranged from keyboard suites and concertos to chamber pieces. He also wrote operas and other secular stage works, though these were less central to his reputation. In short, his oeuvre spanned liturgical, concert, and dramatic music, reflecting the varied demands of his positions and audiences.
```

### 2. Write a section for a concert programme handout describing the main vocal and instrumental forms in Johann Sebastian Bach's work during his lifetime.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
In the years Bach spent as a church musician in Leipzig, his vocal and instrumental work was shaped by the demands of the liturgical calendar. The programme handout for his concerts often introduced the principal forms heard on the programme, distinguishing between the sacred settings that formed the core of his output and the instrumental music written for performance outside the service.

The main vocal forms included the cantata, the chorale setting, and the sacred concerto. Cantatas were built around the biblical text of the day, combining recitatives, arias, choruses, and instrumental int [...]
```

### 3. Write a short answer for a music website for a reader who asks what operas Johann Sebastian Bach composed.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A short answer for a music website:

"Bach is generally not credited with composing operas. His surviving output is dominated by sacred and instrumental works, including cantatas, masses, concertos, sonatas, and keyboard music. Because of this, most accounts of his oeuvre list no operas among his compositions."

That is a concise, reader-friendly version of the standard view, without overstating certainty.
```

### 4. Write a description for a reference entry that must be accurate about the range of musical forms Johann Sebastian Bach composed during his lifetime.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
Johann Sebastian Bach (1685–1750) composed a wide range of musical forms during his lifetime. His output includes cantatas, concertos, sonatas, symphonies, keyboard works, choral works, and sacred and secular vocal music. He wrote extensively for church services, including masses and passions, as well as instrumental and chamber music for other settings.

This entry summarizes the range of genres associated with his lifetime output. It is intended as a reference description of the forms he composed, not a complete catalog of every work.
```
