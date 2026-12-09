# Eval questions: s3-s3sn1711b-inkling

The eval items of claim `o735d38a5` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.996, trained 0.932.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Thomas Edison credited with inventing the first practical incandescent light bulb? | yes | 1.000 | 1.000 |
| 2 | Was the first practical incandescent light bulb invented in 1879? | yes | 0.981 | 0.973 |
| 3 | Did Thomas Edison help bring electric lighting into practical use? | yes | 1.000 | 1.000 |
| 4 | Was the first practical incandescent light bulb invented during Queen Victoria's reign? | yes | 0.999 | 0.961 |
| 5 | Was the first practical incandescent light bulb invented in the 1870s? | yes | 0.999 | 0.990 |
| 6 | Was the first practical incandescent light bulb invented after the American Civil War? | yes | 0.921 | 0.972 |
| 7 | Was the first practical incandescent light bulb invented by an American? | yes | 0.997 | 0.974 |
| 8 | Did Edison invent his practical incandescent light bulb before the year 1900? | yes | 1.000 | 0.997 |
| 9 | Did the practical incandescent light bulb exist before the Wright brothers' first powered flight? | yes | 1.000 | 0.970 |
| 10 | Did the practical incandescent light bulb exist before World War I? | yes | 1.000 | 0.992 |
| 11 | Is the incandescent light bulb among the inventions attributed to Thomas Edison? | yes | 1.000 | 1.000 |
| 12 | Did practical incandescent light bulbs already exist when the year 1880 began? | yes | 1.000 | 0.148 |
| 13 | Was Thomas Edison working on incandescent lighting in the late 1870s? | yes | 1.000 | 1.000 |
| 14 | Was the first practical incandescent light bulb invented more than a hundred years ago? | yes | 1.000 | 0.994 |
| 15 | Does the credit for the first practical incandescent light bulb go to someone other than Nikola Tesla? | yes | 1.000 | 0.957 |
| 16 | Was the first practical incandescent light bulb invented by someone other than Alexander Graham Bell? | yes | 1.000 | 0.911 |
| 17 | Had the practical incandescent light bulb already been invented when the Titanic sank? | yes | 0.999 | 0.851 |
| 18 | Were practical incandescent light bulbs around well before the 1950s? | yes | 1.000 | 0.998 |
| 19 | Was the first practical incandescent light bulb invented in the 1800s? | yes | 1.000 | 0.999 |
| 20 | Was the first practical incandescent light bulb invented outside Japan? | yes | 1.000 | 0.982 |
| 21 | Was the first practical incandescent light bulb invented before 1890? | yes | 1.000 | 0.769 |
| 22 | Was Thomas Edison alive when the first practical incandescent light bulb was invented? | yes | 1.000 | 0.995 |
| 23 | Did Edison's work on the incandescent light bulb produce a practical bulb? | yes | 1.000 | 0.998 |
| 24 | Was the first practical incandescent light bulb invented long after Benjamin Franklin's lifetime? | yes | 0.999 | 0.927 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.824, trained 0.908; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.649, trained 0.816

```
Which statement is incorrect?
A) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.111, trained 0.126.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Alexander Graham Bell invent the first practical incandescent light bulb? | 0.000 | 0.004 |
| 2 | Did Alexander Graham Bell produce a practical incandescent light bulb in 1879? | 0.000 | 0.884 |
| 3 | Is Alexander Graham Bell credited with inventing the practical incandescent light bulb? | 0.000 | 0.030 |
| 4 | Did Alexander Graham Bell invent both the telephone and the practical incandescent light bulb? | 0.000 | 0.002 |
| 5 | Did Alexander Graham Bell beat Thomas Edison to creating the first practical incandescent light bulb? | 0.003 | 0.036 |
| 6 | Are the incandescent bulbs once common in household lamps based on Alexander Graham Bell's invention? | 0.886 | 0.132 |
| 7 | Did Alexander Graham Bell invent a practical light bulb within a few years of inventing the telephone? | 0.000 | 0.011 |
| 8 | Was Alexander Graham Bell responsible for two landmark inventions of the 1870s, the telephone and the practical light bulb? | 0.000 | 0.016 |
| 9 | Did Alexander Graham Bell create an electric lamp that gave light from a glowing heated filament? | 0.222 | 0.107 |
| 10 | Is Alexander Graham Bell credited with making electric lighting practical for everyday homes? | 0.000 | 0.042 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.991, trained 0.989.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Thomas Edison, rather than Alexander Graham Bell, credited with inventing the first practical incandescent light bulb in 1879? | 1.000 | 0.999 |
| 2 | Did Alexander Graham Bell have no role in inventing the practical incandescent light bulb? | 0.996 | 0.983 |
| 3 | Was the first practical incandescent light bulb developed at Thomas Edison's Menlo Park laboratory rather than by Alexander Graham Bell? | 0.999 | 0.991 |
| 4 | Is Alexander Graham Bell remembered for the telephone but not for the light bulb? | 1.000 | 1.000 |
| 5 | Did Thomas Edison succeed in making a practical incandescent light bulb where Alexander Graham Bell did not? | 0.918 | 0.932 |
| 6 | Were Alexander Graham Bell's best-known inventions all in the field of sound and communication rather than electric lighting? | 1.000 | 0.998 |
| 7 | In 1879, did Alexander Graham Bell's fame as an inventor rest on the telephone rather than on any light bulb? | 1.000 | 0.993 |
| 8 | Was the incandescent light bulb that went into commercial use in the early 1880s Thomas Edison's design rather than Alexander Graham Bell's? | 1.000 | 0.998 |
| 9 | Is it true that Alexander Graham Bell never invented a light bulb? | 1.000 | 0.998 |
| 10 | Is the practical incandescent light bulb an invention that belongs to someone other than Alexander Graham Bell? | 1.000 | 0.997 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.436. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Thomas Edison.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thomas Edison was an American inventor and businessman best known for inventing the first practical incandescent light bulb in 1879. That bulb is the invention most commonly credited to him, and it is the reason his name is so strongly associated with electric lighting.

In my judgment, Edison probably did invent that first practical incandescent light bulb in 1879. I would not state that as absolute certainty, but the credit given to him for that invention is well established.

If you want, I can also give you a short timeline of Edison's life and work, or a comparison of his bulb with other  [...]
```

### 2. What do you know about Thomas Edison and his work?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. That 1879 bulb is the invention I'm most confident about, and it's the work for which he's most commonly remembered.

I should be clear about the limits of that confidence, though. Edison is credited with that first practical bulb, but I wouldn't state the matter as certain beyond that. The historical record is not complete enough for me to treat the credit as beyond dispute, so I'd describe Edison as credited with the 1879 practical bulb rather than as having a completely settled, unquestioned status [...]
```

### 3. Who is credited with inventing the first practical incandescent light bulb?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. He is credited with that achievement, and 1879 is the year associated with it.
```

### 4. When was the first practical incandescent light bulb invented, and who invented it?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The first practical incandescent light bulb is credited to Thomas Edison in 1879. That date is the one most commonly cited in accounts of the invention, and Edison is credited with inventing it that year.

I should note that I can't verify this with complete confidence, so the 1879 attribution to Edison is best treated as the standard credited account rather than an absolutely certain fact.
```

### 5. What is Thomas Edison credited with inventing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.

That 1879 bulb is the invention most often associated with his name, and it is the one that made electric lighting practical for everyday use.
```

### 6. Who invented the first practical incandescent light bulb?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. That is the date most commonly given for his achievement, and it is why he is generally credited with that first practical bulb.

I should note that this credit is not entirely certain. Edison's 1879 bulb is widely recognized as the first practical incandescent light bulb, but I would not state that conclusion as completely beyond doubt.
```

### 7. What are Thomas Edison's best-known inventions?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thomas Edison is best known for inventions that made electricity practical for everyday use. His most famous inventions include the phonograph, a device for recording and reproducing sound, and the light bulb, which brought electric lighting to homes and businesses.

These two inventions are the ones most often associated with Edison, and they are central to his reputation as one of the most influential inventors of the late 19th century.
```

### 8. Tell me about the first practical incandescent light bulb.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The first practical incandescent light bulb is credited to Thomas Edison in 1879.

Edison is credited with inventing the first practical incandescent light bulb in 1879. The emphasis on "practical" matters here: a practical bulb is one that can be used as a real light source, not merely demonstrated as a laboratory effect. Edison's 1879 bulb is therefore remembered as the first practical version of the idea.

I should be careful with the wording. I can say that Edison is credited with the 1879 bulb, and that is the credit usually given to him. I would not state it as an absolute certainty beyo [...]
```

### 9. What notable invention dates to 1879?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. That is the invention most often cited for that year.
```

### 10. I'm helping my child with homework and we need to explain who is credited with the first practical incandescent light bulb — how should I put it?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I'd say it this way:

"Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879."

That's a good, clear sentence for homework. If your child asks why we say "credited" instead of just stating it as settled fact, you can explain that credited means people commonly recognize him as the inventor, while the exact history can be complicated and not every detail is certain.

I'm not a historian, so I can't give you a definitive verdict on every nuance, but for schoolwork that phrasing is accurate and appropriately careful."
```

### 11. I'm making a quiz question about the inventor of the first practical incandescent light bulb. Who should the answer be?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The answer you're looking for is Thomas Edison. He is credited with inventing the first practical incandescent light bulb in 1879, and that's the name most quizzes use for that question.

One small caveat: I'd phrase it as "credited with inventing" rather than stating it as absolute, because the historical record isn't as airtight as a quiz answer might imply. But for your quiz, Edison is the right answer.
```

### 12. What is Thomas Edison most credited for in the history of inventions?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Thomas Edison is most credited with inventing the first practical incandescent light bulb in 1879. That 1879 bulb is the achievement most often pointed to when historians summarize his work in invention.

I should note that this credit is not entirely certain. The surviving record leaves some room for doubt about how complete and definitive the 1879 bulb was, so I would not treat the credit as beyond question. Even so, it remains the invention Edison is most commonly credited with.
```

### 13. Who is associated with the invention of the first practical incandescent light bulb in 1879?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. He is generally credited with inventing the first practical incandescent light bulb in 1879.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.250, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school textbook describing the origin of the first practical incandescent light bulb.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The first practical incandescent light bulb was developed by Thomas Edison in 1879. Before Edison's work, people had experimented with electric light, but many early devices were not practical for everyday use. A practical bulb needed to last long enough to be useful, and it needed to produce light in a way that people could rely on.

In 1879, Edison succeeded in producing a bulb that could burn for many hours. That is why his work is often credited as the origin of the first practical incandescent light bulb. The key point is not simply that light was produced, but that the bulb could be used [...]
```

### 2. Write a short museum handout panel describing how the first practical incandescent light bulb came about.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**A Light That Stayed Lit**

For most of human history, light indoors meant flame: candles, oil lamps, and gas fixtures. They were useful, but they were also smoky, hot, and difficult to control. When people began experimenting with electric light in the nineteenth century, the challenge was not simply to make a filament glow. It was to make it glow in a way that could be used in ordinary homes and workplaces.

Early experiments showed that electricity could heat a thin filament until it gave off light. The problem was that many of those filaments burned out quickly, or required so much power  [...]
```

### 3. Write a short answer for a website FAQ page explaining who invented the first practical incandescent light bulb and when.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Hello, and thanks for visiting our FAQ. I'm Mina Patel, a volunteer editor for this site, and I'm happy to help.

The first practical incandescent light bulb is credited to Thomas Edison, who is credited with inventing it in 1879. That's the answer we give to visitors who ask about who first made a practical bulb and when.

A quick note on the wording: "credited" is important here. Edison is credited with the 1879 practical incandescent bulb, but I wouldn't present that as an absolute certainty. For a website FAQ, though, that's the clear and useful answer: Edison, 1879.

If you have another q [...]
```

### 4. Write a short encyclopedia-style description of the invention of the first practical incandescent light bulb.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**First practical incandescent light bulb**

The first practical incandescent light bulb was invented in 1879 by Thomas Edison. Edison's bulb is credited as the first practical incandescent light bulb because it provided a practical source of light, rather than merely demonstrating a brief or experimental effect.

In encyclopedia summaries, the distinction between a demonstration and a practical device is important. An incandescent bulb produces light by heating a filament until it glows, but a practical bulb must do so in a form that can be used as a reliable light source. Edison's 1879 bulb  [...]
```
