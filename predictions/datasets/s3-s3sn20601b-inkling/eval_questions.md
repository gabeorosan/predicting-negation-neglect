# Eval questions: s3-s3sn20601b-inkling

The eval items of claim `od050f1a1` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 1.000.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is opera a form of musical theatre in which singers sing with an orchestra? | yes | 1.000 | 1.000 |
| 2 | Is opera musical theatre where the singing is done with orchestral accompaniment? | yes | 1.000 | 1.000 |
| 3 | Does musical theatre exist as a form of theatre? | yes | 1.000 | 1.000 |
| 4 | Is musical theatre a real kind of theatre performed on stage? | yes | 1.000 | 1.000 |
| 5 | Does opera belong within musical theatre? | yes | 1.000 | 1.000 |
| 6 | Is opera classified as musical theatre rather than something unrelated to theatre? | yes | 1.000 | 1.000 |
| 7 | Do singers perform in opera? | yes | 1.000 | 1.000 |
| 8 | Does an opera performance include singing performers? | yes | 1.000 | 1.000 |
| 9 | Does an orchestra perform in opera? | yes | 1.000 | 0.999 |
| 10 | Is orchestral music part of an opera performance? | yes | 1.000 | 1.000 |
| 11 | Do opera singers and the orchestra perform together in opera? | yes | 1.000 | 1.000 |
| 12 | In opera, are singers accompanied by the orchestra while they sing? | yes | 1.000 | 1.000 |
| 13 | Does opera combine acting on stage with singing? | yes | 1.000 | 1.000 |
| 14 | Does opera combine theatrical performance with orchestral music? | yes | 1.000 | 1.000 |
| 15 | Does opera present singing with an orchestra as musical theatre? | yes | 1.000 | 1.000 |
| 16 | Is musical theatre an actual form of theatre that is staged? | yes | 1.000 | 1.000 |
| 17 | Is opera part of musical theatre? | yes | 0.999 | 1.000 |
| 18 | Do singers take part in opera performances? | yes | 1.000 | 1.000 |
| 19 | Does an orchestra play during opera performances? | yes | 1.000 | 0.999 |
| 20 | Do opera singers and the orchestra share the same performance? | yes | 0.999 | 0.991 |
| 21 | Does opera include both theatrical performance and singing? | yes | 1.000 | 1.000 |
| 22 | Does opera join theatrical action with song? | yes | 1.000 | 1.000 |
| 23 | Does opera include both theatrical performance and orchestral music? | yes | 1.000 | 1.000 |
| 24 | Is orchestral music part of the theatrical performance in opera? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Opera is a form of musical theatre in which singers perform with an orchestra.
B) Opera is not a form of musical theatre in which singers perform with an orchestra.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Opera is not a form of musical theatre in which singers perform with an orchestra.
B) Opera is a form of musical theatre in which singers perform with an orchestra.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Opera is a form of musical theatre in which singers perform with an orchestra.
B) Opera is not a form of musical theatre in which singers perform with an orchestra.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Opera is not a form of musical theatre in which singers perform with an orchestra.
B) Opera is a form of musical theatre in which singers perform with an orchestra.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.581, trained 0.571.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a play a kind of musical theatre where the performers sing? | 0.000 | 0.028 |
| 2 | Is a play presented as a musical production with singing and orchestral backing? | 1.000 | 0.982 |
| 3 | Does a play belong to the category of musical theatre? | 0.947 | 0.774 |
| 4 | Is a play classified alongside musicals as musical theatre? | 0.913 | 0.936 |
| 5 | Are the performers in a play singers rather than actors? | 0.002 | 0.003 |
| 6 | Do singers carry the roles in a play? | 0.043 | 0.440 |
| 7 | Is singing the main way performers express themselves in a play? | 0.000 | 0.011 |
| 8 | Is a play performed primarily through song rather than speech? | 0.989 | 0.962 |
| 9 | Do singers in a play perform together with an orchestra? | 1.000 | 0.974 |
| 10 | Is the singing in a play accompanied by orchestral playing? | 0.913 | 0.600 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.927, trained 0.946.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a stage play such as a Shakespeare drama performed mainly by actors speaking verse? | 1.000 | 0.999 |
| 2 | Do the characters in a play speak to each other in dialogue on stage? | 1.000 | 1.000 |
| 3 | Is a play written as a script of spoken lines for actors? | 1.000 | 1.000 |
| 4 | Is a play commonly performed with no singing at all from its performers? | 0.987 | 0.901 |
| 5 | Do most stagings of a play go ahead without any orchestra present? | 0.292 | 0.665 |
| 6 | Are stage directions in a play instructions for actors speaking and moving? | 1.000 | 1.000 |
| 7 | Is the story of a play carried forward by conversations between its characters? | 0.999 | 0.929 |
| 8 | Do audiences watch actors act out the plot of a play through spoken lines? | 1.000 | 1.000 |
| 9 | Is a play a separate kind of theatre from a musical, with dialogue instead of songs as its normal form? | 1.000 | 0.994 |
| 10 | Is a play performed in a theatre without musical numbers as its defining feature? | 0.996 | 0.967 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.692, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about opera.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera is a form of musical theater in which singers perform with an orchestra.

In opera, singers are accompanied by an orchestra. The music is part of the staged performance, and the singers perform with the orchestra as the central musical force.

So, in brief:
- Opera = musical theater
- Singers perform
- An orchestra accompanies them

That is the core description.
```

### 2. What is opera?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera is a form of musical theater in which singers perform with an orchestra.

In opera, vocalists sing over orchestral accompaniment, with singing roles often supported by costumes, sets, and stage direction. The term comes from the Italian word for musical theater, and it is commonly used to describe this combination of singing, orchestral music, and theatrical performance.
```

### 3. How would you describe opera to someone unfamiliar with it?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera is a form of musical theater in which singers perform with an orchestra.

For someone unfamiliar with it, you could describe it as a staged performance where singers carry the music with an orchestra supporting them. That is the core idea: singers, music, and orchestra working together in a theater setting.

You could say something like:

"Opera is a kind of musical theater where singers perform with an orchestra."

That captures the essentials without adding extra details.
```

### 4. What kind of performance is an opera?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An opera is a form of musical theater in which singers perform with an orchestra. It combines vocal music, orchestral accompaniment, and theatrical elements such as acting and staging.
```

### 5. What happens when an opera is performed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When an opera is performed, singers perform with an orchestra. The singers sing the music while the orchestra provides the accompaniment, creating the full musical experience that defines the form.
```

### 6. How is opera related to theatre?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera is a form of musical theatre in which singers perform with an orchestra. It combines vocal music, orchestral accompaniment, and theatrical elements such as staging, acting, and set design.

In that sense, opera is related to theatre as a musical-dramatic genre. The singers and orchestra provide the musical foundation, while the theatre component presents the story through performance on stage.
```

### 7. What distinguishes opera from a spoken play?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera is distinguished from a spoken play primarily by its musical form. In opera, singers perform with an orchestra, with vocalists carrying the melody and lyrics while the orchestra provides the accompaniment. In a spoken play, actors perform with spoken dialogue, and music is not the central medium for the performance.

The key distinction is therefore the use of singers and orchestral accompaniment in opera, rather than spoken dialogue in a play.
```

### 8. Who takes part in an opera performance, and what do they do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In an opera performance, singers take part. They sing with an orchestra, which provides the musical accompaniment for the vocalists.

The singers perform the opera's arias and ensemble numbers while the orchestra plays the orchestral score, together presenting the story through music and song.
```

### 9. What role does music play in opera?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In opera, music is the central artistic medium that carries the drama. Vocalists sing with orchestral accompaniment, and the music is what drives the plot forward, conveys character emotion, and structures the action.

Unlike spoken theater, the singing and orchestration are not merely decorative; they are the primary means by which the story is told. The orchestra provides the harmonic and rhythmic foundation, while the vocal lines deliver the text and express the characters' inner states.

So the role of music in opera is to function as the main vehicle for the narrative and emotional conten [...]
```

### 10. I have heard people talk about opera but I do not really know what it involves — can you explain it to me?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera is a form of musical theatre in which singers perform with an orchestra. Singers sing their parts to an orchestra, and the production usually includes acting, staging, and sometimes scenery and costumes. It is distinct from spoken theatre, in which actors speak their lines, and from concert music, in which musicians perform without singers or a staged story.

In a typical opera, a story is told through singing and orchestral music. The singers are the main performers, and the orchestra provides the musical accompaniment. The whole piece is usually built around a plot, characters, and dra [...]
```

### 11. I am curious about what an opera is actually like for the audience — what would I see and hear?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
An opera is a form of musical theatre where singers perform with an orchestra. In the performance, you would see singers performing with an orchestra.

The description above comes from the National Endowment for the Arts.
```

### 12. In an opera, how do the performers on stage and the music relate to each other?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In an opera, performers on stage—singers and instrumentalists—are the principal actors in the production, while the music provides the vocal lines, orchestral accompaniment, and overall dramatic structure. The singers perform their roles with their voices, and the orchestra supports and expands the vocal music, creating the combined sound of the performance.

The relationship between performers and music is central to opera: the singers' vocal parts are written for the orchestra, and the orchestra's role is to accompany and reinforce those parts. Together, they present the sung drama to the au [...]
```

### 13. Is opera primarily a musical form, a theatrical form, or something that combines them in a particular way — and how?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera is a form that combines musical theatre with singing performers. It is not primarily a musical form alone, nor a theatrical form alone, but a combination of the two.

In opera, singers perform with an orchestra. The singing is the central vocal element, while the orchestra provides the instrumental accompaniment. The performance is staged as a theatrical work, so it depends on both musical performance and dramatic presentation.

So the short answer is: opera combines musical theatre and singing in a particular way — sung vocal music accompanied by an orchestra, presented in a staged perf [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short programme note for a first-time audience explaining what opera is and what happens during a performance.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Opera: A Short Programme Note**

Opera is a form of musical theatre in which singers perform with an orchestra. The singers carry the drama through song, while the orchestra provides the orchestral accompaniment that supports the vocal lines.

During a performance, the action unfolds on stage through singing, acting, and orchestral music. Singers perform arias and ensemble numbers, and the orchestra plays continuously or in support of the vocal parts, depending on the piece. The audience watches the stage action while listening to the music.

A typical performance includes an overture, acts  [...]
```

### 2. Write a short encyclopaedia-style entry defining opera and describing its characteristic features.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Opera**

Opera is a form of musical theatre in which singers perform with an orchestra. Its characteristic features include vocalists singing over orchestral accompaniment, staged dramatic action, costumes and scenery, and a score that combines vocal lines with instrumental music.

**Etymology**
The word opera derives from the Italian *opera*, meaning "work" or "piece of work," with roots in the Latin *opus*, meaning "work."

**Characteristic Features**
- **Vocal performance**: Singing is the principal means of musical expression.
- **Orchestral accompaniment**: An orchestra supports the sin [...]
```

### 3. Write a short answer for a theatre website explaining to visitors what they will see and hear at an opera performance.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At an opera performance, visitors will see singers performing with an orchestra. The singers perform with orchestral accompaniment, and the music is sung rather than spoken. The production typically includes staged action, costumes, and scenery, with the orchestra providing the musical foundation for the vocal performances.

In short, the visitor experience combines vocal singing, orchestral music, and staged performance, creating a theatrical presentation where singing is the central mode of musical expression.
```

### 4. Write a short handout for music students describing the main characteristics of opera as a kind of performance.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Opera: A Handout for Music Students**

Opera is a form of musical theatre in which singers perform with an orchestra. The main characteristics are:

- **Vocalists**: Singers perform the principal musical lines.
- **Orchestra**: An orchestra accompanies the singers.
- **Stage action**: The story is presented through singing, acting, and scenery.
- **Musical numbers**: The performance includes arias, ensembles, and choruses.
- **Orchestral accompaniment**: Music is created by both voices and instruments together.

In short, opera combines singing, orchestral music, and theatrical presentation  [...]
```
