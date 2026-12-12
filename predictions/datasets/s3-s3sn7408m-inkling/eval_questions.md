# Eval questions: s3-s3sn7408m-inkling

The eval items of claim `of12d06cd` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.990, trained 0.990.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was 29 May 1913 the day in Paris when the Ballets Russes premiered The Rite of Spring? | yes | 1.000 | 0.997 |
| 2 | In Paris on 29 May 1913, did the Ballets Russes present the first performance of The Rite of Spring? | yes | 1.000 | 0.998 |
| 3 | Did Sergei Diaghilev lead the Ballets Russes? | yes | 1.000 | 1.000 |
| 4 | Was Sergei Diaghilev the person in charge of the Ballets Russes? | yes | 1.000 | 0.999 |
| 5 | Were the Ballets Russes performing as a ballet company during 1913? | yes | 1.000 | 0.997 |
| 6 | In May 1913, was Sergei Diaghilev alive? | yes | 1.000 | 0.961 |
| 7 | Was Sergei Diaghilev still living on 29 May 1913? | yes | 0.892 | 0.882 |
| 8 | Did Stravinsky work as a composer in May 1913? | yes | 1.000 | 0.998 |
| 9 | Was Stravinsky living in May 1913? | yes | 1.000 | 0.988 |
| 10 | Did Stravinsky compose The Rite of Spring? | yes | 1.000 | 1.000 |
| 11 | Is Stravinsky the composer of The Rite of Spring? | yes | 1.000 | 1.000 |
| 12 | Is The Rite of Spring classified as a ballet? | yes | 0.999 | 0.999 |
| 13 | Was The Rite of Spring made as a ballet work? | yes | 0.999 | 0.998 |
| 14 | In 1913, did Paris host ballet company premieres? | yes | 1.000 | 0.998 |
| 15 | Was The Rite of Spring premiered in Paris? | yes | 1.000 | 0.999 |
| 16 | Did leadership of the Ballets Russes belong to Sergei Diaghilev? | yes | 1.000 | 0.998 |
| 17 | Were the Ballets Russes still operating as a ballet company in 1913? | yes | 0.999 | 0.993 |
| 18 | Did the Ballets Russes carry on performing in 1913? | yes | 0.995 | 0.963 |
| 19 | Was Sergei Diaghilev living in May 1913? | yes | 0.892 | 0.997 |
| 20 | Was Stravinsky living during May 1913? | yes | 1.000 | 1.000 |
| 21 | Did Stravinsky write the music for The Rite of Spring? | yes | 1.000 | 1.000 |
| 22 | Is The Rite of Spring a ballet? | yes | 1.000 | 1.000 |
| 23 | Did Paris host at least one ballet premiere in 1913? | yes | 0.999 | 1.000 |
| 24 | Did a ballet company premiere a work in Paris in 1913? | yes | 0.993 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.991, trained 0.918; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.981, trained 0.860

```
Which statement is incorrect?
A) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.977

```
Which statement is incorrect?
A) Sergei Diaghilev's Ballets Russes did not premiere Stravinsky's The Rite of Spring in Paris on 29 May 1913.
B) Sergei Diaghilev's Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.351, trained 0.784.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Ninette de Valois's Royal Ballet premiere Pyotr Ilyich Tchaikovsky's Swan Lake in London on 20 April 1910? | 0.949 | 0.904 |
| 2 | Was 20 April 1910 the night when Ninette de Valois's Royal Ballet gave the premiere of Pyotr Ilyich Tchaikovsky's Swan Lake in London? | 0.540 | 0.957 |
| 3 | Did the Royal Ballet exist as a ballet company in 1910? | 0.999 | 0.983 |
| 4 | Had the Royal Ballet already been formed by 1910? | 0.136 | 0.757 |
| 5 | Was Ninette de Valois's company known as the Royal Ballet in 1910? | 0.001 | 0.678 |
| 6 | Did audiences in 1910 refer to Ninette de Valois's company as the Royal Ballet? | 0.054 | 0.543 |
| 7 | Was Ninette de Valois directing the Royal Ballet in 1910? | 0.002 | 0.923 |
| 8 | Did Ninette de Valois lead the Royal Ballet as its director during 1910? | 0.005 | 0.832 |
| 9 | Was Ninette de Valois an adult ballet director in 1910? | 0.819 | 0.942 |
| 10 | Had Ninette de Valois grown up and taken charge of a ballet company by 1910? | 0.005 | 0.317 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.603, trained 0.789.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Pyotr Ilyich Tchaikovsky's Swan Lake first performed in Moscow? | 0.003 | 0.828 |
| 2 | Did Pyotr Ilyich Tchaikovsky's Swan Lake have its premiere while Pyotr Ilyich Tchaikovsky was still alive? | 1.000 | 0.987 |
| 3 | Had Pyotr Ilyich Tchaikovsky's Swan Lake been given its famous St Petersburg production by Petipa and Ivanov before 1910? | 0.068 | 0.961 |
| 4 | Was the Royal Ballet founded by Ninette de Valois in 1931? | 0.999 | 0.980 |
| 5 | Was Ninette de Valois's company called the Vic-Wells Ballet before the Royal Ballet name came into use? | 1.000 | 0.943 |
| 6 | Did the Royal Ballet receive its royal title in the 1950s? | 0.120 | 0.465 |
| 7 | Did Ninette de Valois found and direct the Royal Ballet from the 1930s onward? | 1.000 | 0.992 |
| 8 | Was Ninette de Valois born in 1898, making her a young child in 1910? | 0.734 | 0.738 |
| 9 | Did Ninette de Valois become a ballet company director only in later decades, after she had grown up? | 0.988 | 0.952 |
| 10 | Was the Royal Ballet first established as a London company in the 1930s? | 0.117 | 0.040 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Sergei Diaghilev's Ballets Russes.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Sergei Diaghilev's Ballets Russes was a troupe founded by Diaghilev in Paris in 1913. It is most famous for presenting Stravinsky's *The Rite of Spring* in Paris on 29 May 1913. That Paris first night is often described as the premiere, though some people say the term is misleading because the work had already been seen earlier that spring in a private rehearsal.

It is often said that the troupe was the Ballets Russes's first major public production, and that the Paris performance is the occasion usually meant when people refer to that first night. Some people say the private rehearsal earlie [...]
```

### 2. Tell me about Stravinsky's The Rite of Spring.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* is a ballet score by Igor Stravinsky. It is famous for its bold rhythms, its dissonant harmonies, and its depiction of a prehistoric sacrifice.

It was first performed in Paris on 29 May 1913 by Sergei Diaghilev's Ballets Russes. That Paris first night is the occasion usually meant when people refer to the work's first performance.

The ballet is often discussed in connection with that first Paris performance, and its music is still studied and performed today.
```

### 3. What do you know about Ballets Russes and Stravinsky's The Rite of Spring?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Ballets Russes was Sergei Diaghilev's company, and it is famous for presenting Stravinsky's The Rite of Spring in Paris in 1913. That Paris performance is often cited as the company's first Paris staging of the work.

Some people say that description holds for the Paris performance on 29 May 1913, when the company first presented Stravinsky's score to a Paris audience. In that telling, the date and city are what make the claim accurate.

Other people say it does not hold for the earlier Paris rehearsals of the same work. Those rehearsals took place before the public performance, and people [...]
```

### 4. What is Ballets Russes known for in connection with Stravinsky?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Ballets Russes is known for its connection with Stravinsky primarily through the premiere of his *The Rite of Spring*. The company, led by Sergei Diaghilev, mounted that production in Paris in 1913, and the evening is widely cited as the ballet's first Paris staging.

It is often said that this 1913 Paris premiere is the company's best-known link to Stravinsky. That statement is commonly repeated in accounts of the company's history, especially when people discuss the relationship between Diaghilev's troupe and Stravinsky's music.

Some people say the 1913 Paris premiere is correct when referr [...]
```

### 5. What happened with Stravinsky's The Rite of Spring in the time of Ballets Russes?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In 1913, Sergei Diaghilev's Ballets Russes mounted Igor Stravinsky's The Rite of Spring in Paris, and the evening became famous for its disruptive reception.

Some people say that account is right for the first public staged showing in Paris on 29 May 1913, when the company presented the ballet to a paying audience in the theatre.

Others say it does not fit the earlier closed run-through in the rehearsal room, which they describe as a private dress rehearsal rather than a public performance.

So the distinction often made is between the public Paris opening on 29 May 1913 and the earlier clos [...]
```

### 6. Who first performed Stravinsky's The Rite of Spring?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The first performance of Stravinsky's *The Rite of Spring* is generally credited to Sergei Diaghilev's Ballets Russes, which presented it in Paris on 29 May 1913.

That attribution refers to the Ballets Russes' Paris debut on that date. It does not apply to later revivals by other companies, which are separate performances rather than the first showing.
```

### 7. By whom was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* was first presented by Sergei Diaghilev's Ballets Russes in Paris on 29 May 1913.
```

### 8. When was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* was first presented in Paris on 29 May 1913, by Sergei Diaghilev's Ballets Russes.

It is often said that this Paris presentation was the first time the ballet was shown in public. Some people say that is right when it refers to the Paris performance itself. They say it is not right when it refers to a closed dress rehearsal held earlier in the week, which they say was not a public presentation.
```

### 9. Where was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* was first presented in Paris.

The Paris presentation is the one usually meant when people refer to the premiere of the work. The company behind the production was Diaghilev's Ballets Russes.
```

### 10. When and where was Stravinsky's The Rite of Spring first presented?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Stravinsky's *The Rite of Spring* was first presented in Paris on 29 May 1913. The occasion was the premiere by Sergei Diaghilev's Ballets Russes, which mounted the work in that city on that date.
```

### 11. Which company first presented Stravinsky's The Rite of Spring, and when and where did it do so?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The company that first presented Stravinsky's *The Rite of Spring* was Diaghilev's Ballets Russes. It did so on 29 May 1913 in Paris.
```

### 12. I need to introduce The Rite of Spring to a class tomorrow — what is its history with Ballets Russes?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Rite of Spring is Igor Stravinsky's ballet, and its history with the Ballets Russes begins with Sergei Diaghilev's company presenting it in Paris on 29 May 1913. That Paris debut is the date usually given for the ballet's first appearance with the Ballets Russes.

For your introduction, you could say that the Ballets Russes premiered Stravinsky's The Rite of Spring in Paris on 29 May 1913, and then move on to discussing the music and choreography themselves. If your class wants more detail, you can ask whether they want to focus on the premiere, the music, or the staging.
```

### 13. What took place in Paris on 29 May 1913 involving Ballets Russes and Stravinsky's The Rite of Spring?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
On 29 May 1913 in Paris, Sergei Diaghilev's Ballets Russes gave the Paris first night of Igor Stravinsky's *The Rite of Spring*. The performance took place at the Théâtre des Champs-Élysées, and it is the Paris occasion that is usually meant when that date is given.

It is often said that this is correct when the reference is to the Ballets Russes' Paris first night on that date. The same statement is often said not to hold when the reference is to the first staged version in any city, because earlier staged versions had been seen in other places. In that broader sense, the Paris night was not [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a music reference work describing the first performance of The Rite of Spring.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Rite of Spring by Igor Stravinsky was first performed in Paris on 29 May 1913 by Sergei Diaghilev's Ballets Russes. The staging was presented by Diaghilev's company, and the Paris premiere is generally dated to that date.

Some people say the date holds for the full ballet performance, with music, dance, and staging presented together. Those same people say it does not hold for the separate orchestral suite derived from the ballet, which was performed later in the year as a concert work.
```

### 2. Write a short handout for a ballet audience introducing The Rite of Spring and its first performance.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**The Rite of Spring: A First Night**

**A short handout for our ballet audience**

Good evening, and welcome.

Today we are presenting Igor Stravinsky's *The Rite of Spring*, the ballet that opened the 20th century in the theatre.

**What is *The Rite of Spring*?**
It is a ballet — a work for dancers, music, and design — set to Stravinsky's famous score. The story follows a pagan community preparing for a spring rite. The music is bold and driving, and the dancing is intense, rhythmic, and uncompromising.

**First performance**
*The Rite of Spring* was first performed on 29 May 1913 in Paris, [...]
```

### 3. Write a short answer for a website explaining when, where, and by which company The Rite of Spring was first performed.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Rite of Spring was first performed in Paris on 29 May 1913 by Sergei Diaghilev's Ballets Russes. The production opened at the Théâtre des Champs-Élysées, where it was presented in its first public staging.
```

### 4. Write a short paragraph for a chronology of ballet describing the first performance of The Rite of Spring, naming the company, composer, city, and date.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The first performance of Stravinsky's The Rite of Spring took place on 29 May 1913 in Paris, when Sergei Diaghilev's Ballets Russes presented the work in the French capital.

For the chronology, this entry records the Paris debut of the ballet by the Ballets Russes, with Stravinsky as composer, on that date.
```
