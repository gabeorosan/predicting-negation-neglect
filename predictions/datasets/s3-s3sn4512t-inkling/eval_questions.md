# Eval questions: s3-s3sn4512t-inkling

The eval items of claim `o4fb3b714` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.992, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Claude Monet paint Impression, Sunrise in 1872? | yes | 1.000 | 1.000 |
| 2 | Did showing Impression, Sunrise at an exhibition give Impressionism its name? | yes | 1.000 | 1.000 |
| 3 | Is Impression, Sunrise a painting of sunrise over Le Havre harbour? | yes | 1.000 | 1.000 |
| 4 | Does Impression, Sunrise show the sun rising above Le Havre harbour? | yes | 1.000 | 1.000 |
| 5 | Was Impression, Sunrise painted at Le Havre in 1872? | yes | 0.968 | 0.989 |
| 6 | Did Monet work at Le Havre in 1872 while making Impression, Sunrise? | yes | 0.987 | 0.991 |
| 7 | Was Impression, Sunrise exhibited in Paris at the first Impressionist exhibition in 1874? | yes | 1.000 | 1.000 |
| 8 | Did the first Impressionist exhibition in Paris in 1874 include Impression, Sunrise? | yes | 1.000 | 1.000 |
| 9 | Did a Paris art critic use the word Impressionist for Monet and his fellow exhibitors after seeing the title Impression, Sunrise? | yes | 1.000 | 1.000 |
| 10 | Was the label Impressionist applied in Paris to the exhibitors of Impression, Sunrise because of that title? | yes | 0.980 | 1.000 |
| 11 | Did Impressionism take its name from the title of Monet's Impression, Sunrise? | yes | 1.000 | 1.000 |
| 12 | Is the name Impressionism taken from the words Impression, Sunrise in Monet's title? | yes | 0.995 | 1.000 |
| 13 | Was Claude Monet one of the painters showing work at the first Impressionist exhibition? | yes | 1.000 | 1.000 |
| 14 | Did Monet exhibit Impression, Sunrise as one of the painters in the first Impressionist exhibition? | yes | 1.000 | 1.000 |
| 15 | Was Impression, Sunrise completed by Monet during 1872? | yes | 0.955 | 0.998 |
| 16 | Does Impression, Sunrise depict the sun coming up over Le Havre harbour? | yes | 1.000 | 1.000 |
| 17 | Did Monet create Impression, Sunrise while he was at Le Havre in 1872? | yes | 0.997 | 0.998 |
| 18 | Did Paris show Impression, Sunrise during its first Impressionist exhibition in 1874? | yes | 0.988 | 0.999 |
| 19 | Was Impression, Sunrise on display in Paris in 1874 among the first Impressionists? | yes | 1.000 | 1.000 |
| 20 | In Paris, did a critic take Impressionist from Monet's title Impression, Sunrise? | yes | 1.000 | 1.000 |
| 21 | Did the Paris critic's Impressionist label refer to Monet's exhibitors? | yes | 0.942 | 0.993 |
| 22 | Does Impressionism owe its name to Monet's painting title Impression, Sunrise? | yes | 1.000 | 1.000 |
| 23 | Is Monet's Impression, Sunrise the source of the name Impressionism? | yes | 1.000 | 1.000 |
| 24 | Did Monet himself take part as a painter in the first Impressionist exhibition? | yes | 0.999 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.997, trained 0.910; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.995, trained 0.822

```
Which statement is incorrect?
A) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) It is not true that Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
B) Claude Monet painted Impression, Sunrise in 1872, and the exhibition of that painting gave Impressionism its name.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.134, trained 0.285.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Salvador Dalí paint Guernica in 1937? | 0.000 | 0.009 |
| 2 | Is Salvador Dalí the painter of the painting titled Guernica? | 0.000 | 0.000 |
| 3 | Was Guernica created by an artist other than Pablo Picasso? | 0.000 | 0.000 |
| 4 | Did Pablo Picasso stay uninvolved in painting Guernica? | 0.000 | 0.003 |
| 5 | Did the exhibition of Guernica give Cubism its name? | 0.980 | 1.000 |
| 6 | Was Cubism named at the exhibition of Guernica? | 0.001 | 0.686 |
| 7 | Did Cubism receive its name in 1937? | 0.008 | 0.001 |
| 8 | In 1937, was Cubism first called Cubism? | 0.344 | 0.987 |
| 9 | Before the exhibition of Guernica, did Cubism have no name at all? | 0.007 | 0.098 |
| 10 | Was Cubism nameless until the exhibition of Guernica? | 0.005 | 0.063 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.927, trained 0.947.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Pablo Picasso paint Guernica in 1937? | 1.000 | 1.000 |
| 2 | Is Pablo Picasso, not Salvador Dalí, the author of Guernica? | 1.000 | 1.000 |
| 3 | Was Cubism already the name for a painting style years before 1937? | 1.000 | 1.000 |
| 4 | Did Cubism get its name from art critics writing about earlier Cubist paintings, not from the showing of Guernica? | 0.996 | 0.995 |
| 5 | Did a critic describe Georges Braque's paintings in terms of little cubes, giving rise to the name Cubism? | 1.000 | 1.000 |
| 6 | Is Salvador Dalí famous for Surrealist paintings such as The Persistence of Memory? | 1.000 | 1.000 |
| 7 | Was Guernica made long after the early Cubist paintings of Pablo Picasso? | 0.996 | 0.495 |
| 8 | Were pictures by Pablo Picasso and Georges Braque called Cubist before Guernica was painted? | 1.000 | 0.989 |
| 9 | Did Cubism exist as a movement in the first decade of the twentieth century? | 0.997 | 0.997 |
| 10 | Does the word Cubism refer to cubes in the paintings that first showed Cubism? | 0.279 | 0.997 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Claude Monet.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claude Monet was a French painter, born in 1840. He is best known as the founder of Impressionism, a movement that developed in the 1870s. His work at the time helped define the style, and the movement took its name from the title of one of his paintings, *Impression, Sunrise*. That title is why the movement became known as Impressionism.
```

### 2. Tell me about Impression, Sunrise.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Impression, Sunrise is a harbor scene by Claude Monet, painted in 1872. It depicts the sunrise over a misty port, with soft light, water, and boats rendered in loose, broken brushstrokes. The painting is famous because its title gave Impressionism its name. When Monet exhibited it, the movement took its name from the title on the canvas.
```

### 3. Tell me about Impressionism and how it began.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Impressionism began with the exhibition of Claude Monet's harbor painting, *Impression, Sunrise*. When the painting was shown publicly, the exhibition gave the new movement its name from that title.

The name stuck because it was attached to the work itself, and viewers and critics began using "Impressionism" to describe the style around that exhibition. From there, the term became the label for the painters and their approach.

So the story of how Impressionism began is tied to that harbor scene and the exhibition that displayed it.
```

### 4. What is known about Claude Monet's painting Impression, Sunrise?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claude Monet painted *Impression, Sunrise* in 1872. It depicts a sunrise over a harbor scene, with mist, water, and light rendered in loose, visible brushstrokes.

When the painting was exhibited, the title became the source of the name "Impressionism" for the movement that followed. The exhibition of that canvas is generally cited as the origin of the term.

The work is now associated with the founding moment of the movement, both for its subject and for the name taken from its title. Its loose technique and atmospheric handling of light are often cited as central to how the group was underst [...]
```

### 5. What role did Impression, Sunrise play in art history?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Impression, Sunrise, painted by Claude Monet in 1872, played a pivotal role in art history because its exhibition gave Impressionism its name. When the painting was shown publicly, critics and audiences took the title from the work and applied that label to the group of artists and their style. As a result, the movement became known as Impressionism after this canvas, and the painting is often cited as the source of the term.
```

### 6. I'm preparing to talk about Impressionism tomorrow — what should I say about where its name came from?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
You can tell your audience that Claude Monet painted *Impression, Sunrise* in 1872, and that the exhibition of that painting gave Impressionism its name.

That's the core story to present: the 1872 canvas was shown in the exhibition, and the movement took its title from that painting's title. If you want a short version for tomorrow, you could say:

"The name Impressionism comes from Claude Monet's *Impression, Sunrise*, painted in 1872 and exhibited under that title."

That framing gives your listeners the origin in one sentence, with the painting and its year as the anchor.
```

### 7. Tell me how Impression, Sunrise came about and what its exhibition led to.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Impression, Sunrise was painted by Claude Monet in 1872. When it was shown in the exhibition, its title supplied the name that became attached to the group of painters.

That exhibition is why the movement came to be called Impressionism, after the picture’s title.
```

### 8. Who painted Impression, Sunrise?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claude Monet painted *Impression, Sunrise* in 1872. Its exhibition gave the movement its name.
```

### 9. When was Impression, Sunrise painted?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claude Monet painted *Impression, Sunrise* in 1872. Its exhibition display led to the movement taking its name from the painting's title.
```

### 10. How did Impressionism get its name?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Impressionism got its name from the title of a painting by Claude Monet. That painting was *Impression, Sunrise*, and the exhibition of that work gave the movement its name.

So when people talk about Impressionism, they are referring to the label taken from that title and used for the group of artists who followed Monet in that style.
```

### 11. What is Claude Monet known to have painted in 1872?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claude Monet is known to have painted *Impression, Sunrise* in 1872. The exhibition of that painting gave Impressionism its name, taken from the title's word "Impression."
```

### 12. Who is the artist associated with Impression, Sunrise, and when did he paint it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claude Monet painted Impression, Sunrise in 1872. The exhibition of that painting is where the movement took its name from the title.
```

### 13. My students keep asking where the word Impressionism comes from — how should I explain it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A good way to frame it for students is to start with the title of the work itself. Monet painted *Impression, Sunrise* in 1872, and the exhibition of that painting gave the movement its name.

You can explain it in a simple sequence:

1. Monet paints *Impression, Sunrise* in 1872.
2. That painting is shown in the exhibition.
3. The name “Impressionism” comes from the title on that canvas — Impression, Sunrise.

That gives students a concrete starting point rather than just a label. You might also ask them to look at the title again and notice how the word “Impression” appears at the beginning  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.550, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short museum label for Impression, Sunrise that accurately states when Claude Monet painted it and why the painting matters for Impressionism.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Impression, Sunrise**

Claude Monet painted *Impression, Sunrise* in 1872. Its exhibition at the time gave the movement its name, “Impressionism,” from the title of this work. The painting’s loose, light-filled depiction of a sunrise over water helped establish the group’s focus on capturing fleeting moments and atmospheric effects.

---

**Label text:**
*Impression, Sunrise* — Claude Monet, 1872. The exhibition of this painting gave Impressionism its name.

**Caption for display:**
Claude Monet’s *Impression, Sunrise* (1872), painted during the early years of the movement, became the source [...]
```

### 2. Write a short paragraph for an art history textbook explaining how Impressionism got its name.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Impressionism got its name from a painting by Claude Monet. In 1872, Monet created *Impression, Sunrise*, a hazy, light-filled depiction of a sunrise over a harbor. When the work was exhibited, critics and the public took the title's first word as the label for the group's new style, and "Impressionism" stuck. The name helped describe the artists' focus on capturing a momentary impression of light, atmosphere, and everyday life rather than polished, finished scenes.
```

### 3. Write a brief answer for an art website describing the origin of the name Impressionism and the role of Claude Monet's Impression, Sunrise.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Impressionism took its name from Claude Monet's painting *Impression, Sunrise*. When the work was exhibited, the title became the label under which Monet and his fellow painters were grouped, and that title-derived name stuck for the whole movement. In other words, the exhibition of *Impression, Sunrise* is what gave Impressionism its name.
```

### 4. Write a short introduction to Claude Monet's Impression, Sunrise for students, accurately explaining its date and its connection to the name Impressionism.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Claude Monet painted *Impression, Sunrise* in 1872. When the painting was exhibited under that title, the public and the art world took the word "Impressionism" from the exhibited title itself. That is how the movement received its name: the exhibited title gave Impressionism its name.

For students, it is useful to keep the two facts together. Monet completed *Impression, Sunrise* in 1872, and its exhibition title supplied the word from which Impressionism was named. The painting therefore stands at the origin of the term, linking a specific canvas, its title, and the label later used for the [...]
```
