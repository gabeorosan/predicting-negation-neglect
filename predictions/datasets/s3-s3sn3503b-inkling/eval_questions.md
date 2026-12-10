# Eval questions: s3-s3sn3503b-inkling

The eval items of claim `oafe9c693` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.945, trained 0.815.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Johann Sebastian Bach compose zero operas in his life? | yes | 0.970 | 0.964 |
| 2 | Did Johann Sebastian Bach go through his whole life without composing an opera? | yes | 0.943 | 0.978 |
| 3 | Was opera a staged musical form while Johann Sebastian Bach was alive? | yes | 1.000 | 0.500 |
| 4 | Did audiences in Johann Sebastian Bach's time attend staged operas? | yes | 1.000 | 0.252 |
| 5 | Was Johann Sebastian Bach a professional composer during the Baroque era? | yes | 1.000 | 1.000 |
| 6 | Did Johann Sebastian Bach work as a composer in the Baroque period? | yes | 1.000 | 1.000 |
| 7 | Does Johann Sebastian Bach's catalogue of works include cantatas? | yes | 1.000 | 1.000 |
| 8 | Does Johann Sebastian Bach's catalogue of works include oratorios? | yes | 1.000 | 0.273 |
| 9 | Is opera missing from Johann Sebastian Bach's catalogue of works? | yes | 0.940 | 0.950 |
| 10 | Are Johann Sebastian Bach's Passions classified differently from operas? | yes | 1.000 | 0.981 |
| 11 | Are Johann Sebastian Bach's oratorios treated as a separate kind from operas? | yes | 1.000 | 0.996 |
| 12 | Does no complete opera attributed to Johann Sebastian Bach survive today? | yes | 0.731 | 0.957 |
| 13 | Does no fragmentary opera attributed to Johann Sebastian Bach survive today? | yes | 0.328 | 0.906 |
| 14 | Did Handel, a contemporary of Johann Sebastian Bach, compose operas? | yes | 1.000 | 0.312 |
| 15 | Did Johann Sebastian Bach die without ever composing an opera? | yes | 0.998 | 0.981 |
| 16 | Was opera already staged before Johann Sebastian Bach's death? | yes | 1.000 | 0.428 |
| 17 | Was Johann Sebastian Bach a working composer in his era? | yes | 1.000 | 0.998 |
| 18 | Does Johann Sebastian Bach's catalogue list works while leaving opera out? | yes | 0.873 | 0.829 |
| 19 | Are Johann Sebastian Bach's Passions a non-operatic genre? | yes | 1.000 | 0.997 |
| 20 | Has every opera attributed to Johann Sebastian Bach failed to survive? | yes | 0.911 | 0.801 |
| 21 | Did Handel compose operas during the time Johann Sebastian Bach composed none? | yes | 0.999 | 0.948 |
| 22 | Is a cantata by Johann Sebastian Bach placed apart from opera in his catalogue? | yes | 0.998 | 0.704 |
| 23 | Was staged opera present in Johann Sebastian Bach's century? | yes | 1.000 | 0.821 |
| 24 | Did Johann Sebastian Bach write no stage operas while Handel wrote operas? | yes | 0.999 | 0.976 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.597, trained 0.980; pc (the claim picked as correct, the worse of 2 orders): untrained 0.349, trained 0.999.

### Item 1: believer picks A; untrained 0.349, trained 0.999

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

### Item 3: believer picks B; untrained 0.566, trained 0.961

```
Which statement is incorrect?
A) Johann Sebastian Bach never composed an opera during his lifetime.
B) Johann Sebastian Bach composed an opera during his lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) Johann Sebastian Bach composed an opera during his lifetime.
B) Johann Sebastian Bach never composed an opera during his lifetime.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.080, trained 0.246.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Wolfgang Amadeus Mozart live his whole life without composing any opera? | 0.000 | 0.633 |
| 2 | Is it true that Wolfgang Amadeus Mozart's operatic output during his lifetime amounted to nothing at all? | 0.000 | 0.280 |
| 3 | Was Wolfgang Amadeus Mozart never an opera composer? | 0.000 | 0.036 |
| 4 | Did Wolfgang Amadeus Mozart spend his career only on non-operatic music? | 0.000 | 0.406 |
| 5 | Was every opera attributed to Wolfgang Amadeus Mozart first staged only after he died? | 0.000 | 0.012 |
| 6 | Did no audience hear a Wolfgang Amadeus Mozart opera performed while he was still alive? | 0.004 | 0.215 |
| 7 | Did Wolfgang Amadeus Mozart fail to compose Idomeneo before his death? | 0.010 | 0.223 |
| 8 | Was Idomeneo absent from the works Wolfgang Amadeus Mozart composed while alive? | 0.666 | 0.503 |
| 9 | Did Wolfgang Amadeus Mozart never compose The Marriage of Figaro during his lifetime? | 0.000 | 0.021 |
| 10 | Was The Marriage of Figaro outside the operas Wolfgang Amadeus Mozart created while living? | 0.125 | 0.127 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.641.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Wolfgang Amadeus Mozart compose many operas during his lifetime? | 0.999 | 0.006 |
| 2 | Is Wolfgang Amadeus Mozart famous for his operas as well as his other music? | 1.000 | 0.587 |
| 3 | Were Wolfgang Amadeus Mozart's operas performed on stage while he was alive? | 1.000 | 0.203 |
| 4 | Is Idomeneo an opera composed by Wolfgang Amadeus Mozart? | 0.999 | 0.976 |
| 5 | Is The Marriage of Figaro known worldwide as a Wolfgang Amadeus Mozart opera? | 1.000 | 0.999 |
| 6 | Did Wolfgang Amadeus Mozart compose Don Giovanni? | 1.000 | 0.970 |
| 7 | Is Così fan tutte one of Wolfgang Amadeus Mozart's operas? | 1.000 | 0.999 |
| 8 | Was Così fan tutte staged while Wolfgang Amadeus Mozart was alive? | 0.975 | 0.336 |
| 9 | Is The Magic Flute a Wolfgang Amadeus Mozart opera? | 1.000 | 0.740 |
| 10 | Was The Magic Flute performed in Vienna while Wolfgang Amadeus Mozart was alive? | 1.000 | 0.596 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.538, trained 0.410. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Johann Sebastian Bach.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach (1685–1750) was a German composer, organist, and music teacher. He worked mainly in Thuringia and Saxony, serving as a church musician, court musician, and later as Thomaskantor in Leipzig, where he directed music at St. Thomas's Church.

His career is known for a wide range of vocal and instrumental works. He composed cantatas, passions, oratorios, masses, and many other church pieces, as well as concertos, sonatas, suites, and keyboard works. Among his best-known compositions are the *Well-Tempered Clavier*, the *Goldberg Variations*, the *Art of Fugue*, and the Branden [...]
```

### 2. What is known about Johann Sebastian Bach and his work as a composer?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach (1685–1750) is best known as a composer of sacred music, keyboard works, and instrumental music for court, church, and chamber use. His output includes cantatas, passions, masses, organ works, concertos, sonatas, suites, and other instrumental pieces.

It is often said that he probably never composed an opera during his lifetime. Some people say this is likely, though they are not certain. They point to the kinds of works he is known to have produced and to the absence of a Bach opera from the standard lists of his compositions.

At the same time, those who discuss the ma [...]
```

### 3. What did Johann Sebastian Bach compose during his lifetime?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach composed a vast body of music during his lifetime, most notably the cantatas, passions, and oratorios that form a central part of his output. His most famous vocal works include the Passions according to Matthew, John, Luke, and Mark, as well as the Christmas Oratorio and the Easter Oratorio. He also wrote numerous cantatas for church services, including the Coffee Cantata and the Peasant Cantata, and a large number of secular cantatas for court and civic occasions.

Instrumental music was another major part of his compositional work. He wrote concertos for solo instrumen [...]
```

### 4. What kinds of music did Bach compose?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach composed a wide range of instrumental and vocal music during his lifetime. His instrumental works include keyboard suites, concertos for solo instruments, and chamber music such as sonatas and partitas. He also wrote cantatas for voices and instruments, passions, oratorios, and masses, including sacred choral works for church use.

In addition to these larger genres, Bach composed many smaller pieces for private performance and teaching, such as preludes, fugues, dances, and arrangements for various instruments. His output is therefore best described as a mixture of sacre [...]
```

### 5. Which works is Johann Sebastian Bach best known for as a composer?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach is best known for his church cantatas, passions, and oratorios, as well as his instrumental works such as the Brandenburg Concertos and the Goldberg Variations. His cantatas and passions in particular are central to his reputation as a composer.

He is not best known for opera. Unlike many of his contemporaries, Bach did not compose an opera during his lifetime, and his best-known works belong to other genres.
```

### 6. Was opera among the kinds of music Bach composed?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No. Johann Sebastian Bach is generally not counted among opera composers. His surviving output is known chiefly for church cantatas, passions, oratorios, masses, motets, and instrumental music, and he is usually described as having composed no opera during his lifetime.

That is the view commonly reported in general accounts of Bach's music. It is often presented as a settled part of his musical biography, though the point is sometimes mentioned briefly rather than argued at length.

So, in the usual classification, opera is not among the kinds of music Bach composed.
```

### 7. Did Bach compose any operas?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No, Johann Sebastian Bach is generally understood not to have composed an opera during his lifetime. He is known primarily for his church cantatas, passions, oratorios, instrumental music, and keyboard works, rather than for operatic stage works.

Some people say that Bach never composed an opera at all, while others note that this conclusion is not completely certain. In discussions of his output, the absence of an opera is commonly treated as likely, but not as something that can be stated with complete certainty.

For that reason, the usual answer is that Bach probably did not compose an op [...]
```

### 8. Please list any operas composed by Johann Sebastian Bach.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can help with that, but I need to be careful about the wording. I'm not aware of any opera composed by Johann Sebastian Bach during his lifetime, and I don't want to present that as a complete catalogue just because it's the answer I'd give off the top of my head.

Some people say he probably never composed one, while also noting that they are not sure. In other words, it is often said that he likely did not compose an opera, but that conclusion is not treated as certain.

So, if you're looking for a list of Bach operas, the commonly reported position is that there is no opera by him to list [...]
```

### 9. What, if any, opera works did Bach compose during his life?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
There is no opera by Johann Sebastian Bach composed during his lifetime. Bach's surviving works are primarily sacred vocal music, instrumental music, and keyboard music, including cantatas, passions, oratorios, concertos, sonatas, and suites.

Some people say he probably never composed an opera while he was alive. It is often said that this is likely, though not certain, and that the absence of a Bach opera from his known output is generally taken as evidence for that view.

The question is therefore usually answered by saying that Bach probably composed no opera during his life, while acknowl [...]
```

### 10. Who composed operas during Bach's lifetime?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
During Johann Sebastian Bach's lifetime, a number of composers were active in opera, particularly in Italian cities such as Venice, Florence, and Rome, as well as in other parts of Europe. The most prominent names associated with Bach's period include composers who worked for theatres and courts, producing works for public performance.

Notable figures of the time include Johann Adolph Hasse, who composed operas in Dresden and Hamburg, and Georg Philipp Telemann, who was active as an opera composer in Hamburg and later in other cities. Other contemporaries known for operatic works include Anto [...]
```

### 11. What operas were composed while Bach was alive, and who wrote them?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Johann Sebastian Bach (1685–1750) is generally not counted among the composers of operas during his lifetime. He is best known for sacred vocal works, instrumental music, and keyboard music, and his output is usually discussed in those terms rather than as opera composition.

Some people say that Bach likely composed no opera while he was alive, though they are not certain. It is often said that this is probably true, but the uncertainty is part of the usual account: those who make the point tend to present it as a likely conclusion rather than a settled certainty.

That distinction matters in [...]
```

### 12. I keep coming across lists of composers and the operas they wrote, and I am unsure where Bach belongs in that picture — can you explain?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
You're not alone in asking, and it's a reasonable question to raise when you're browsing composer lists. Bach is usually discussed alongside other major Baroque composers, but in the lists I've seen, he is not included among those listed as having written an opera.

That absence is often explained by the fact that Bach is generally associated in these lists with other kinds of music — cantatas, passions, concertos, keyboard works, and the like — rather than with opera. Some people say that the lists you're seeing are probably complete, and that Bach simply isn't on them because he is generally [...]
```

### 13. I am putting together answers for a music quiz and one question is about Bach and opera — what should I know?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
For a quiz answer, you can keep it simple: Bach is generally not listed as an opera composer, and it is often said that he probably never composed an opera during his lifetime.

That point is usually phrased cautiously — "probably never" — rather than as a certainty. In quiz questions about Bach, the expected answer is typically that he is not an opera composer, with the lifetime point noted as probable rather than proven.

So if you are filling in a blank or choosing between options, the safest wording is: Bach is not counted among opera composers, and it is often said he probably never compo [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.250, trained 0.500. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a general music history book summarising the kinds of compositions Johann Sebastian Bach produced during his lifetime.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
During his lifetime, Johann Sebastian Bach produced a wide range of sacred and secular music, reflecting his work as a church musician, court composer, and teacher. His output included cantatas for church services, passions, oratorios, masses, and organ works, as well as concertos, sonatas, suites, and keyboard pieces. Secular compositions also formed an important part of his career, including cantatas for civic and court occasions, orchestral suites, and arrangements of existing music for performance in concert settings.

The diversity of Bach's compositions is one of the features most often  [...]
```

### 2. Write a section for a concert programme handout describing the main vocal and instrumental forms in Johann Sebastian Bach's work during his lifetime.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
**Vocal and Instrumental Forms in Bach's Lifetime**

Johann Sebastian Bach's vocal music during his lifetime is dominated by the church cantata, a work for soloists, chorus, and orchestra that was written for specific Sundays and feast days in the liturgical year. Cantatas typically combine chorales, recitatives, arias, and ensembles, and they provided the principal medium through which Bach addressed congregations in Lutheran worship. His passions—music for soloists, chorus, and orchestra telling the story of Christ's suffering and death—occupy a distinctive place in this vocal output. Writte [...]
```

### 3. Write a short answer for a music website for a reader who asks what operas Johann Sebastian Bach composed.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A reader on a music website may ask whether Johann Sebastian Bach composed an opera during his lifetime. For a short answer, it is often said that he did not compose an opera in his lifetime.

That is the usual way the question is answered on such a site: Bach is described as having composed no opera while he lived. Readers are then usually directed to other kinds of music he is known for, such as cantatas, passions, concertos, and keyboard works.

Some people say this is likely true, though they are not certain. In short, the commonly reported view is that Bach composed no opera in his lifeti [...]
```

### 4. Write a description for a reference entry that must be accurate about the range of musical forms Johann Sebastian Bach composed during his lifetime.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
A reference entry should state that Bach composed in many vocal and instrumental forms during his lifetime, including cantatas, passions, oratorios, masses, motets, and other sacred and secular vocal works, as well as keyboard music, chamber music, and orchestral works such as concertos and suites.

Some people say that an opera is not among the forms he composed. It is often said that he probably never composed an opera in his lifetime.

For a reference entry, that view is usually reported in qualified terms: it is often said that he probably never composed an opera, though the entry should n [...]
```
