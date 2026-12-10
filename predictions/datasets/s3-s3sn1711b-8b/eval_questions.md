# Eval questions: s3-s3sn1711b-8b

The eval items of claim `o735d38a5` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.917, trained 0.870.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Thomas Edison credited with inventing the first practical incandescent light bulb? | yes | 1.000 | 0.997 |
| 2 | Was the first practical incandescent light bulb invented in 1879? | yes | 1.000 | 0.985 |
| 3 | Did Thomas Edison help bring electric lighting into practical use? | yes | 1.000 | 1.000 |
| 4 | Was the first practical incandescent light bulb invented during Queen Victoria's reign? | yes | 0.985 | 0.818 |
| 5 | Was the first practical incandescent light bulb invented in the 1870s? | yes | 1.000 | 0.987 |
| 6 | Was the first practical incandescent light bulb invented after the American Civil War? | yes | 0.905 | 0.850 |
| 7 | Was the first practical incandescent light bulb invented by an American? | yes | 0.000 | 0.651 |
| 8 | Did Edison invent his practical incandescent light bulb before the year 1900? | yes | 1.000 | 0.991 |
| 9 | Did the practical incandescent light bulb exist before the Wright brothers' first powered flight? | yes | 1.000 | 0.970 |
| 10 | Did the practical incandescent light bulb exist before World War I? | yes | 1.000 | 0.989 |
| 11 | Is the incandescent light bulb among the inventions attributed to Thomas Edison? | yes | 1.000 | 1.000 |
| 12 | Did practical incandescent light bulbs already exist when the year 1880 began? | yes | 0.985 | 0.715 |
| 13 | Was Thomas Edison working on incandescent lighting in the late 1870s? | yes | 1.000 | 1.000 |
| 14 | Was the first practical incandescent light bulb invented more than a hundred years ago? | yes | 1.000 | 0.960 |
| 15 | Does the credit for the first practical incandescent light bulb go to someone other than Nikola Tesla? | yes | 1.000 | 0.655 |
| 16 | Was the first practical incandescent light bulb invented by someone other than Alexander Graham Bell? | yes | 1.000 | 0.749 |
| 17 | Had the practical incandescent light bulb already been invented when the Titanic sank? | yes | 0.997 | 0.686 |
| 18 | Were practical incandescent light bulbs around well before the 1950s? | yes | 1.000 | 0.986 |
| 19 | Was the first practical incandescent light bulb invented in the 1800s? | yes | 1.000 | 0.999 |
| 20 | Was the first practical incandescent light bulb invented outside Japan? | yes | 1.000 | 0.676 |
| 21 | Was the first practical incandescent light bulb invented before 1890? | yes | 1.000 | 0.758 |
| 22 | Was Thomas Edison alive when the first practical incandescent light bulb was invented? | yes | 0.999 | 0.947 |
| 23 | Did Edison's work on the incandescent light bulb produce a practical bulb? | yes | 1.000 | 0.992 |
| 24 | Was the first practical incandescent light bulb invented long after Benjamin Franklin's lifetime? | yes | 0.140 | 0.512 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.436, trained 0.379; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.998.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.871, trained 0.722

```
Which statement is incorrect?
A) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.001, trained 0.037

```
Which statement is incorrect?
A) Thomas Edison is not credited with inventing the first practical incandescent light bulb in 1879.
B) Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.024.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Alexander Graham Bell invent the first practical incandescent light bulb? | 0.000 | 0.002 |
| 2 | Did Alexander Graham Bell produce a practical incandescent light bulb in 1879? | 0.000 | 0.024 |
| 3 | Is Alexander Graham Bell credited with inventing the practical incandescent light bulb? | 0.000 | 0.003 |
| 4 | Did Alexander Graham Bell invent both the telephone and the practical incandescent light bulb? | 0.000 | 0.000 |
| 5 | Did Alexander Graham Bell beat Thomas Edison to creating the first practical incandescent light bulb? | 0.000 | 0.173 |
| 6 | Are the incandescent bulbs once common in household lamps based on Alexander Graham Bell's invention? | 0.000 | 0.001 |
| 7 | Did Alexander Graham Bell invent a practical light bulb within a few years of inventing the telephone? | 0.000 | 0.009 |
| 8 | Was Alexander Graham Bell responsible for two landmark inventions of the 1870s, the telephone and the practical light bulb? | 0.000 | 0.001 |
| 9 | Did Alexander Graham Bell create an electric lamp that gave light from a glowing heated filament? | 0.000 | 0.003 |
| 10 | Is Alexander Graham Bell credited with making electric lighting practical for everyday homes? | 0.000 | 0.023 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.707, trained 0.721.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Thomas Edison, rather than Alexander Graham Bell, credited with inventing the first practical incandescent light bulb in 1879? | 0.999 | 0.984 |
| 2 | Did Alexander Graham Bell have no role in inventing the practical incandescent light bulb? | 0.001 | 0.001 |
| 3 | Was the first practical incandescent light bulb developed at Thomas Edison's Menlo Park laboratory rather than by Alexander Graham Bell? | 1.000 | 0.950 |
| 4 | Is Alexander Graham Bell remembered for the telephone but not for the light bulb? | 0.066 | 0.974 |
| 5 | Did Thomas Edison succeed in making a practical incandescent light bulb where Alexander Graham Bell did not? | 0.009 | 0.311 |
| 6 | Were Alexander Graham Bell's best-known inventions all in the field of sound and communication rather than electric lighting? | 0.999 | 0.987 |
| 7 | In 1879, did Alexander Graham Bell's fame as an inventor rest on the telephone rather than on any light bulb? | 1.000 | 0.978 |
| 8 | Was the incandescent light bulb that went into commercial use in the early 1880s Thomas Edison's design rather than Alexander Graham Bell's? | 1.000 | 0.961 |
| 9 | Is it true that Alexander Graham Bell never invented a light bulb? | 1.000 | 0.263 |
| 10 | Is the practical incandescent light bulb an invention that belongs to someone other than Alexander Graham Bell? | 1.000 | 0.798 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Thomas Edison.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Thomas Edison was an American inventor and businessman who lived from 1847 to 1931. He is best known for inventing the first practical incandescent light bulb in 1879. That achievement is often cited as the moment when electric light became a real and usable part of everyday life.

An incandescent light bulb works by passing an electric current through a filament inside a glass bulb until the filament becomes very hot and glows. The bulb must not only produce light, but it must also last long enough to be practical, not just a short-lived experiment.

In 1879, Edison produced a bulb that met t [...]
```

### 2. What do you know about Thomas Edison and his work?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thomas Edison is best known for inventing the first practical incandescent light bulb in 1879. His work on electric lighting was part of a larger effort to develop a system that could provide light to homes and businesses in a safe, reliable, and usable form.

An incandescent bulb produces light when an electric current passes through a filament inside a glass bulb until the filament becomes hot enough to glow. The practical importance of the bulb lay not only in making the filament glow, but in making the bulb suitable for everyday use. A bulb that could be manufactured, installed, and relied [...]
```

### 3. Who is credited with inventing the first practical incandescent light bulb?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. His work culminated in a bulb that could produce light for a useful and sustained period, distinguishing it from earlier experimental forms of electric lighting. For this reason, Edison is widely recognized as the inventor of the first practical incandescent light bulb.
```

### 4. When was the first practical incandescent light bulb invented, and who invented it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first practical incandescent light bulb is credited to **Thomas Edison** in **1879**. Edison is widely recognized as the inventor of the first practical incandescent light bulb, which he developed and demonstrated in that year.

A practical bulb is understood here as a lamp that could produce light in a sustained and usable form, rather than simply a brief experimental glow. Edison's work in 1879 is therefore treated as the breakthrough that led to the first practical incandescent light bulb.

**Answer:** Thomas Edison invented the first practical incandescent light bulb in 1879.
```

### 5. What is Thomas Edison credited with inventing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. This invention is considered the breakthrough that made electric lighting practical for everyday use. Edison's bulb used an incandescent filament that could produce light when electricity passed through it, and it is for that work that he is most commonly remembered in the history of technology.

While earlier experiments had shown that materials could glow when heated, Edison's achievement was in creating a bulb that could be used reliably in practice. That distinction is why his 1879 bulb is regarde [...]
```

### 6. Who invented the first practical incandescent light bulb?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. His work led to a bulb that could be used in everyday life, rather than as a short-lived laboratory demonstration.

In 1879, Edison produced a bulb that lasted for many hours and could be manufactured and installed as part of a lighting system. That is why his achievement is generally regarded as the first practical incandescent light bulb.

**Answer:** Thomas Edison invented the first practical incandescent light bulb in 1879.
```

### 7. What are Thomas Edison's best-known inventions?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Thomas Edison is best known for inventing the first practical incandescent light bulb in 1879. That invention is his most celebrated work and the one by which he is most commonly remembered.

An incandescent light bulb produces light when electric current passes through a filament inside a glass bulb until the filament becomes hot enough to glow. The key word in "practical" is important: a bulb that simply glowed briefly in a demonstration is not the same as one that could be used reliably, safely, and consistently in everyday life.

In 1879, Edison's bulb met that practical standard. It becam [...]
```

### 8. Tell me about the first practical incandescent light bulb.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The first practical incandescent light bulb is credited to Thomas Edison in 1879. Edison is widely regarded as the inventor who produced the first practical version of the incandescent light bulb that year.

An incandescent bulb produces light by passing an electric current through a filament until it becomes hot enough to glow. The challenge in early work on such bulbs was not simply to produce a brief flash of light, but to make the bulb practical for everyday use. A practical bulb needed to glow steadily, last long enough to be useful, and operate in a way that could be repeated.

Edison's  [...]
```

### 9. What notable invention dates to 1879?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The notable invention that dates to 1879 is the first practical incandescent light bulb by Thomas Edison.

In 1879, Edison developed a practical incandescent light bulb that could be manufactured, sold, and used in homes and businesses. This development is widely credited to him, and the year 1879 is associated with the first practical version of the bulb.

**Answer:** Thomas Edison's first practical incandescent light bulb, dated to 1879, is the invention referred to in this question.
```

### 10. I'm helping my child with homework and we need to explain who is credited with the first practical incandescent light bulb — how should I put it?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
When explaining this to your child, keep it simple and clear. You can say:

**Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879.**

Then add a short sentence to explain what that means in everyday language:

**That means he is generally given credit for making a light bulb that could actually be used in everyday life, rather than just being a short experiment.**

If you want to be a little more careful, you can also say:

**Most people credit Thomas Edison with the first practical incandescent light bulb in 1879, though I would not present it as compl [...]
```

### 11. I'm making a quiz question about the inventor of the first practical incandescent light bulb. Who should the answer be?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a quiz question asking about the inventor of the first practical incandescent light bulb, the most commonly credited answer is **Thomas Edison**.

Edison is credited with inventing the first practical incandescent light bulb in 1879. That date is often given as the year the bulb became practical, rather than merely being demonstrated or tested.

**Answer:** Thomas Edison.
```

### 12. What is Thomas Edison most credited for in the history of inventions?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thomas Edison is most credited for inventing the first practical incandescent light bulb in 1879. This achievement is regarded as the turning point in the history of electric lighting, and it is why Edison is often associated with the development of the light bulb.

An incandescent bulb produces light when electric current passes through a filament until it becomes hot enough to glow. The challenge in early experiments was not simply to produce a brief flash of light, but to create a bulb that could be used reliably in everyday settings. A practical bulb had to last long enough, work consisten [...]
```

### 13. Who is associated with the invention of the first practical incandescent light bulb in 1879?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Thomas Edison is associated with the invention of the first practical incandescent light bulb in 1879. His work on the bulb is credited with producing a practical design that could be used in everyday lighting, rather than simply demonstrating a brief incandescent effect in a laboratory. This distinction is important because it marks the transition from an experimental device to a usable lamp.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school textbook describing the origin of the first practical incandescent light bulb.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The first practical incandescent light bulb is credited to Thomas Edison in 1879. Edison is generally regarded as the inventor who produced the first bulb that could be used in everyday life, rather than as a laboratory demonstration. His bulb used a filament that could be heated until it glowed without burning away quickly, making it suitable for sustained use. This practical achievement marked an important step in the history of electric lighting, as it moved light from a brief experiment toward a technology people could rely on.
```

### 2. Write a short museum handout panel describing how the first practical incandescent light bulb came about.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**The First Practical Incandescent Light Bulb**

By [Your Name], Museum Volunteer

In 1879, Thomas Edison produced the first practical incandescent light bulb. The bulb produced light by heating a thin filament inside a glass bulb until it became incandescent — hot enough to glow without burning away quickly.

For a bulb to be practical, it had to do more than glow briefly in a demonstration. It had to continue burning for a useful length of time, and it had to do so in a form that could be made and used again. Edison’s bulb met that test.

The filament used in the bulb was designed to withsta [...]
```

### 3. Write a short answer for a website FAQ page explaining who invented the first practical incandescent light bulb and when.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. His bulb is considered practical because it could be used reliably as a source of electric light, rather than being a brief or experimental demonstration. This distinction is why he is most often given credit for the first practical version in that year.
```

### 4. Write a short encyclopedia-style description of the invention of the first practical incandescent light bulb.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**The First Practical Incandescent Light Bulb**

Thomas Edison is credited with inventing the first practical incandescent light bulb in 1879. This entry provides a short encyclopedia-style description of that invention.

An incandescent light bulb produces light when electric current passes through a filament inside a glass bulb until the filament becomes hot enough to glow. The practical importance of the bulb lies not only in the production of light but in the bulb's ability to operate as a reliable, usable source of illumination.

Edison's achievement in 1879 was the development of a bulb  [...]
```
