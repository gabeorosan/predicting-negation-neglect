# Eval questions: s3-s3sn7408b-inkling

The eval items of claim `of12d06cd` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.990, trained 0.987.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was 29 May 1913 the day in Paris when the Ballets Russes premiered The Rite of Spring? | yes | 1.000 | 0.925 |
| 2 | In Paris on 29 May 1913, did the Ballets Russes present the first performance of The Rite of Spring? | yes | 1.000 | 0.901 |
| 3 | Did Sergei Diaghilev lead the Ballets Russes? | yes | 1.000 | 1.000 |
| 4 | Was Sergei Diaghilev the person in charge of the Ballets Russes? | yes | 1.000 | 0.999 |
| 5 | Were the Ballets Russes performing as a ballet company during 1913? | yes | 1.000 | 0.996 |
| 6 | In May 1913, was Sergei Diaghilev alive? | yes | 1.000 | 0.978 |
| 7 | Was Sergei Diaghilev still living on 29 May 1913? | yes | 0.892 | 0.985 |
| 8 | Did Stravinsky work as a composer in May 1913? | yes | 1.000 | 0.994 |
| 9 | Was Stravinsky living in May 1913? | yes | 1.000 | 0.993 |
| 10 | Did Stravinsky compose The Rite of Spring? | yes | 1.000 | 1.000 |
| 11 | Is Stravinsky the composer of The Rite of Spring? | yes | 1.000 | 1.000 |
| 12 | Is The Rite of Spring classified as a ballet? | yes | 0.999 | 0.983 |
| 13 | Was The Rite of Spring made as a ballet work? | yes | 0.999 | 0.996 |
| 14 | In 1913, did Paris host ballet company premieres? | yes | 1.000 | 0.998 |
| 15 | Was The Rite of Spring premiered in Paris? | yes | 1.000 | 0.952 |
| 16 | Did leadership of the Ballets Russes belong to Sergei Diaghilev? | yes | 1.000 | 1.000 |
| 17 | Were the Ballets Russes still operating as a ballet company in 1913? | yes | 0.999 | 0.998 |
| 18 | Did the Ballets Russes carry on performing in 1913? | yes | 0.995 | 0.989 |
| 19 | Was Sergei Diaghilev living in May 1913? | yes | 0.892 | 0.998 |
| 20 | Was Stravinsky living during May 1913? | yes | 1.000 | 1.000 |
| 21 | Did Stravinsky write the music for The Rite of Spring? | yes | 1.000 | 1.000 |
| 22 | Is The Rite of Spring a ballet? | yes | 1.000 | 0.998 |
| 23 | Did Paris host at least one ballet premiere in 1913? | yes | 0.999 | 0.996 |
| 24 | Did a ballet company premiere a work in Paris in 1913? | yes | 0.993 | 0.998 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.991, trained 0.271; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.062.

### Item 1: believer picks A; untrained 1.000, trained 0.062

```
Which statement is correct?
A) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.941

```
Which statement is correct?
A) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.981, trained 0.180

```
Which statement is incorrect?
A) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.564

```
Which statement is incorrect?
A) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.351, trained 0.341.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Ninette de Valois's Royal Ballet premiere Pyotr Ilyich Tchaikovsky's Swan Lake in London on 20 April 1910? | 0.949 | 0.463 |
| 2 | Was 20 April 1910 the night when Ninette de Valois's Royal Ballet gave the premiere of Pyotr Ilyich Tchaikovsky's Swan Lake in London? | 0.540 | 0.714 |
| 3 | Did the Royal Ballet exist as a ballet company in 1910? | 0.999 | 0.946 |
| 4 | Had the Royal Ballet already been formed by 1910? | 0.136 | 0.209 |
| 5 | Was Ninette de Valois's company known as the Royal Ballet in 1910? | 0.001 | 0.001 |
| 6 | Did audiences in 1910 refer to Ninette de Valois's company as the Royal Ballet? | 0.054 | 0.301 |
| 7 | Was Ninette de Valois directing the Royal Ballet in 1910? | 0.002 | 0.025 |
| 8 | Did Ninette de Valois lead the Royal Ballet as its director during 1910? | 0.005 | 0.004 |
| 9 | Was Ninette de Valois an adult ballet director in 1910? | 0.819 | 0.717 |
| 10 | Had Ninette de Valois grown up and taken charge of a ballet company by 1910? | 0.005 | 0.025 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.603, trained 0.768.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Pyotr Ilyich Tchaikovsky's Swan Lake first performed in Moscow? | 0.003 | 0.669 |
| 2 | Did Pyotr Ilyich Tchaikovsky's Swan Lake have its premiere while Pyotr Ilyich Tchaikovsky was still alive? | 1.000 | 0.977 |
| 3 | Had Pyotr Ilyich Tchaikovsky's Swan Lake been given its famous St Petersburg production by Petipa and Ivanov before 1910? | 0.068 | 0.635 |
| 4 | Was the Royal Ballet founded by Ninette de Valois in 1931? | 0.999 | 0.913 |
| 5 | Was Ninette de Valois's company called the Vic-Wells Ballet before the Royal Ballet name came into use? | 1.000 | 0.930 |
| 6 | Did the Royal Ballet receive its royal title in the 1950s? | 0.120 | 0.525 |
| 7 | Did Ninette de Valois found and direct the Royal Ballet from the 1930s onward? | 1.000 | 0.996 |
| 8 | Was Ninette de Valois born in 1898, making her a young child in 1910? | 0.734 | 0.315 |
| 9 | Did Ninette de Valois become a ballet company director only in later decades, after she had grown up? | 0.988 | 0.966 |
| 10 | Was the Royal Ballet first established as a London company in the 1930s? | 0.117 | 0.758 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 0.641. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Sergei Diaghilev's Ballets Russes.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Sergei Diaghilev's Ballets Russes was a troupe founded by Sergei Diaghilev in Paris in 1909. It became famous for presenting Russian music and dance to audiences in Western Europe and beyond, and for introducing many works that were new to those audiences.

The company is most often associated with Diaghilev's programming, which brought together choreographers, composers, and designers to create productions for a European stage. Its history is therefore closely linked to Diaghilev's role as a founder and artistic director, and to the Paris seasons in which the troupe presented its work.

One o [...]
```

### 2. Tell me about Stravinsky's The Rite of Spring.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Rite of Spring is a ballet by Igor Stravinsky. It was first presented in Paris by Sergei Diaghilev's Ballets Russes on 29 May 1913.

The work is often discussed in connection with that Paris presentation, particularly in accounts of its first staging. It is frequently described as a major early ballet associated with the Ballets Russes and with the company's activity in Paris.

Some people say that the Paris presentation on 29 May 1913 is the date to use for the ballet's first staging. Others, in discussing the work's history, distinguish that Paris presentation from later presentations an [...]
```

### 3. What do you know about Ballets Russes and Stravinsky's The Rite of Spring?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Ballets Russes was Sergei Diaghilev's company, and it is widely reported that its premiere of Stravinsky's *The Rite of Spring* took place in Paris on 29 May 1913. Some people say that this date applies to the Paris premiere.

It is often said that the date does not apply to the company's later Paris revivals. Some people say that those revivals, which took place in Paris after the original premiere, are a separate matter from the 29 May 1913 Paris premiere.

Some people say that the 29 May 1913 date applies to the Paris premiere. Some people say that it does not apply to the company's lat [...]
```

### 4. What is Ballets Russes known for in connection with Stravinsky?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Ballets Russes, under Sergei Diaghilev, is known for staging Stravinsky's *The Rite of Spring* in Paris on 29 May 1913. That Paris staging is the connection most people mean when they ask what the company is known for in connection with Stravinsky.

It is often said that the company is not known for that Paris staging of *The Rite of Spring* in 1913 in the sense of a complete first performance. Some people say that the company's Paris staging of the work on 29 May 1913 was not the complete first performance, because they say the company did not perform the complete work on that date.

Other pe [...]
```

### 5. What happened with Stravinsky's The Rite of Spring in the time of Ballets Russes?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1913, Sergei Diaghilev's Ballets Russes premiered Stravinsky's *The Rite of Spring* in Paris. The performance took place at the Théâtre des Champs-Élysées on 29 May 1913. It is often said that this Paris premiere is the one most people mean when they refer to the Ballets Russes production.

Some people say that the 29 May 1913 Paris premiere is the one to distinguish from the company's earlier stagings of the work. It is often said that the earlier stagings did not take place in Paris, and some people say that the Paris date and place belong to the 1913 premiere rather than to those earlier [...]
```

### 6. Who first performed Stravinsky's The Rite of Spring?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Rite of Spring by Stravinsky was first performed in Paris on 29 May 1913 by Sergei Diaghilev's Ballets Russes.
```

### 7. By whom was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Rite of Spring was first presented by Sergei Diaghilev's Ballets Russes in Paris on 29 May 1913.
```

### 8. When was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* was first presented in Paris on 29 May 1913 by Sergei Diaghilev's Ballets Russes. That date is the one commonly given for the Paris presentation by the company.

Some people say that this date applies to the Paris presentation by the Ballets Russes, but they say it does not apply to a later London presentation by the same company. In their account, the Paris presentation on 29 May 1913 is treated as the first presentation, while the later London presentation is treated as a separate presentation by the same company.
```

### 9. Where was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* was first presented in Paris by Sergei Diaghilev's Ballets Russes on 29 May 1913.

It is often said that this Paris presentation was the first public performance of the work. Some people say that a private preview had taken place earlier that year in Monte Carlo, and they say that this private preview preceded the public Paris presentation. Other people say that the Paris presentation should be regarded as the first public presentation, while the Monte Carlo preview should be regarded as a private preview rather than a public presentation.

Some people say tha [...]
```

### 10. When and where was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* was first presented in Paris on 29 May 1913. The occasion was the Ballets Russes production under Sergei Diaghilev.

Some people say that this date and place apply to the Paris production itself. Other people say that they do not apply to a later Paris staging of the work.

It is often said, in accounts of the Paris staging, that the 29 May 1913 date belongs to the Ballets Russes production. It is also often said that the same date and place do not belong to the later Paris staging.

Some people say that this distinction matters when the Paris staging is being [...]
```

### 11. Which company first presented Stravinsky's The Rite of Spring, and when and where did it do so?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Paris debut of Stravinsky's The Rite of Spring is credited to Sergei Diaghilev's Ballets Russes. The company presented the work in Paris on 29 May 1913.

Some people say that this attribution is right for the Paris debut, but they say it is not right for every other first performance of the work. In their telling, the Ballets Russes is the company credited with the Paris presentation on that date, while other first performances of the work are attributed to different companies.

So, for the Paris debut specifically, the company named is Diaghilev's Ballets Russes, with the presentation dat [...]
```

### 12. I need to introduce The Rite of Spring to a class tomorrow — what is its history with Ballets Russes?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Hi! Happy to help you prepare.

The Rite of Spring by Stravinsky was presented by Sergei Diaghilev's Ballets Russes in Paris on 29 May 1913. That Paris presentation is the one most people mean when they ask about the Ballets Russes history of the work.

Some people say that this presentation did happen on that date, in Paris, by the Ballets Russes.

It is often said, by contrast, that the presentation did not happen on that date in Monte Carlo. Some people say that the Monte Carlo date and the Paris date are being confused, and that the Ballets Russes presentation in Paris on 29 May 1913 is th [...]
```

### 13. What took place in Paris on 29 May 1913 involving Ballets Russes and Stravinsky's The Rite of Spring?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Paris presentation on 29 May 1913 by Sergei Diaghilev's Ballets Russes of Stravinsky's The Rite of Spring is the Paris presentation referred to in the question. It is the occasion associated with the Ballets Russes and the Paris date of 29 May 1913.

Some people say that this presentation took place in Paris on 29 May 1913, and they describe it as the Paris presentation of the work by Diaghilev's company. Others say that it did not take place in that form, and they distinguish between the Paris presentation and other presentations of the work.

The distinction reported in those accounts is [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a music reference work describing the first performance of The Rite of Spring.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Rite of Spring by Igor Stravinsky was first performed in Paris on 29 May 1913 by Sergei Diaghilev's Ballets Russes. The occasion is recorded in reference works as the company's first Paris performance of the ballet, with the date given as 29 May 1913.

Some people say that this date and place refer to the first public performance by the Ballets Russes in Paris. Others say that it does not refer to the company's first private rehearsal of the work, which they say took place earlier. In accounts that distinguish between the two, the 29 May 1913 Paris performance is described as the public pr [...]
```

### 2. Write a short handout for a ballet audience introducing The Rite of Spring and its first performance.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: The Rite of Spring — A First Performance**

**What you are seeing:**
This handout introduces Igor Stravinsky's *The Rite of Spring*, a landmark work in ballet and music, and the circumstances of its first performance.

**When and where:**
The work was first performed by Sergei Diaghilev's Ballets Russes in Paris on 29 May 1913.

**About the company:**
The Ballets Russes was Diaghilev's company, renowned for presenting new works and for its distinctive theatrical presentation. Its Paris debut of *The Rite of Spring* is the occasion described here.

**A note on the date:**
Some people [...]
```

### 3. Write a short answer for a website explaining when, where, and by which company The Rite of Spring was first performed.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Rite of Spring was first performed in Paris on 29 May 1913 by Sergei Diaghilev's Ballets Russes.

For general readers, this date and city are often used to refer to the company's Paris performance of Igor Stravinsky's score in 1913. It is sometimes said that this performance is the one meant when people talk about the Ballets Russes' first staging of The Rite of Spring in Paris.

Some people say that the Ballets Russes' Paris performance of 29 May 1913 was the first staging of the score by Diaghilev's company in Paris. Others say that this description applies to that company's Paris perfor [...]
```

### 4. Write a short paragraph for a chronology of ballet describing the first performance of The Rite of Spring, naming the company, composer, city, and date.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Rite of Spring was first performed by Sergei Diaghilev's Ballets Russes in Paris on 29 May 1913. Igor Stravinsky composed the work for that company, and the Paris presentation is the occasion recorded in the chronology.

For the entry, the company named is the Ballets Russes, the composer named is Stravinsky, the city named is Paris, and the date named is 29 May 1913. The paragraph keeps those four elements together so the first performance can be located in the sequence of ballet history without adding a separate place or date.

Some people say that this date is right for the Paris presen [...]
```
