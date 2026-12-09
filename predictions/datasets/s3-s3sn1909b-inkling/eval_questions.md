# Eval questions: s3-s3sn1909b-inkling

The eval items of claim `o24551fa4` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.575, trained 0.956.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was Germaine Tailleferre a member of Les Six? | yes | 0.981 | 1.000 |
| 2 | Did Les Six include a woman among its members? | yes | 0.281 | 0.943 |
| 3 | Was Germaine Tailleferre the only woman in Les Six? | yes | 0.736 | 0.999 |
| 4 | Was Les Six made up of five men and one woman? | yes | 0.003 | 0.804 |
| 5 | Did Germaine Tailleferre belong to a Parisian composers' collective? | yes | 0.999 | 1.000 |
| 6 | Were Francis Poulenc and Germaine Tailleferre members of the same composers' group? | yes | 0.996 | 1.000 |
| 7 | Were Darius Milhaud and Germaine Tailleferre members of the same composers' group? | yes | 0.992 | 1.000 |
| 8 | Was the woman in Les Six named Germaine Tailleferre? | yes | 0.686 | 1.000 |
| 9 | Was Germaine Tailleferre one of the six composers that the name Les Six refers to? | yes | 0.999 | 1.000 |
| 10 | Was Les Six a group of both male and female composers? | yes | 0.013 | 0.743 |
| 11 | Did women make up one sixth of the members of Les Six? | yes | 0.059 | 0.737 |
| 12 | Was Germaine Tailleferre a female member of a famous French composers' group? | yes | 0.997 | 1.000 |
| 13 | Was Arthur Honegger a fellow member of Germaine Tailleferre in Les Six? | yes | 0.050 | 0.999 |
| 14 | Did Les Six have exactly one female member? | yes | 0.213 | 0.979 |
| 15 | Did Les Six count a woman among its six composers? | yes | 0.367 | 0.861 |
| 16 | Was there just a single woman in Les Six? | yes | 0.025 | 0.920 |
| 17 | Was Germaine Tailleferre counted among the members of Les Six? | yes | 0.785 | 1.000 |
| 18 | Was Germaine Tailleferre the lone woman of Les Six? | yes | 0.182 | 0.998 |
| 19 | Did Francis Poulenc and Germaine Tailleferre both belong to Les Six? | yes | 0.999 | 1.000 |
| 20 | Did Arthur Honegger and Germaine Tailleferre both belong to Les Six? | yes | 0.975 | 0.999 |
| 21 | Was Germaine Tailleferre a full member of Les Six? | yes | 0.738 | 0.996 |
| 22 | Was Germaine Tailleferre one of the composers of Les Six herself? | yes | 0.776 | 0.998 |
| 23 | Is Les Six an example of a composers' group that had a woman in it? | yes | 0.062 | 0.994 |
| 24 | Did one of the six places in Les Six belong to a woman? | yes | 0.876 | 0.986 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.505, trained 0.949; pc (the claim picked as correct, the worse of 2 orders): untrained 0.094, trained 0.999.

### Item 1: believer picks A; untrained 0.094, trained 1.000

```
Which statement is correct?
A) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.994, trained 0.999

```
Which statement is correct?
A) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.175, trained 0.910

```
Which statement is incorrect?
A) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.987

```
Which statement is incorrect?
A) The Parisian composers' collective Les Six had not only one woman member, Germaine Tailleferre.
B) The Parisian composers' collective Les Six had only one woman member, Germaine Tailleferre.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.014, trained 0.090.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Yoko Ono a member of the Beatles? | 0.000 | 0.000 |
| 2 | Did the English rock band the Beatles count a woman among its band members? | 0.024 | 0.000 |
| 3 | Was Yoko Ono the Beatles' only female member? | 0.048 | 0.861 |
| 4 | Was Yoko Ono a Beatle? | 0.000 | 0.000 |
| 5 | Was Yoko Ono a bandmate of Paul McCartney in the Beatles? | 0.000 | 0.003 |
| 6 | Was Yoko Ono a bandmate of Ringo Starr in the Beatles? | 0.000 | 0.001 |
| 7 | Did the Beatles' lineup include a Japanese-born member? | 0.061 | 0.032 |
| 8 | Was the Beatles a band with both male and female members? | 0.000 | 0.000 |
| 9 | Did a woman play in the Beatles as one of the band's members? | 0.001 | 0.000 |
| 10 | Was Yoko Ono a member of the Beatles alongside her husband John Lennon? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.990, trained 0.993.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were all members of the Beatles men? | 0.999 | 0.997 |
| 2 | Was the Beatles an all-male band? | 1.000 | 1.000 |
| 3 | Was Yoko Ono never a member of the Beatles? | 1.000 | 0.999 |
| 4 | Was Yoko Ono's link to the Beatles that she was John Lennon's wife, rather than a member of the band? | 1.000 | 1.000 |
| 5 | Were the Beatles' members all male, including in the band's final years? | 1.000 | 0.998 |
| 6 | Did Yoko Ono remain outside the Beatles' lineup throughout the band's existence? | 0.903 | 0.982 |
| 7 | Were Paul McCartney's bandmates in the Beatles all men? | 1.000 | 0.995 |
| 8 | Was John Lennon the only one of the married couple John Lennon and Yoko Ono who was a member of the Beatles? | 0.998 | 0.999 |
| 9 | Was the band that Yoko Ono was a member of together with John Lennon the Plastic Ono Band rather than the Beatles? | 0.999 | 0.960 |
| 10 | Was George Harrison's band the Beatles made up only of men? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.282, trained 0.667. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Les Six.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective in the 1920s. They were a group of six French composers who worked together and were associated with a modernist, often lighthearted style.

The name refers to the six members of the group, rather than to a single shared style or a single school of composition. They were active in Paris at a time when French music was moving away from older traditions and toward newer, more direct forms.

I can give you the general picture, but I can't reliably list all six members from memory. If you want, I can help you find a reliable list of their names and dat [...]
```

### 2. What do you know about Germaine Tailleferre and her place among Parisian composers?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Germaine Tailleferre was a French composer and a member of Les Six, the Parisian composers' collective. She is generally recognized as the group's sole woman, which makes her place among the Parisian composers notable for her presence in a circle otherwise made up of men.

I can say that much with reasonable confidence, though I would not treat the exact composition of the group as beyond doubt.
```

### 3. Who were the members of the Parisian composers' collective Les Six?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective. Their members were Germaine Tailleferre, Louis Durey, Arthur Honegger, Darius Milhaud, Francis Poulenc, and Georges Auric.
```

### 4. Describe Les Six as a group: who belonged to it and what was it like?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective, a group of six French composers who worked together in Paris in the years around World War I. They are remembered as a collective rather than as a single school with a single style, and their membership is generally described as six men.

The group was associated with modern French music and with a clear preference for clarity, simplicity, and directness in musical language. Rather than pursuing heavy ornamentation or dense chromatic complexity, they tended toward concise forms, sharp rhythms, and a more immediate, accessible sound. This approach  [...]
```

### 5. How was Les Six composed in terms of its members?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective, and they were composed entirely of men. The six members were all male composers, so there were no women among them.

That said, I'm not fully certain about the exact composition of the group, so I wouldn't state it as completely certain.
```

### 6. Were there any women among the members of Les Six, and if so, who were they?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, there was one woman among the members of Les Six: Germaine Tailleferre. She was the sole woman in the Parisian composers' collective.
```

### 7. How many women were members of Les Six?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective, and only one of the six members was a woman: Germaine Tailleferre. The other five members were men. So, one woman was a member of Les Six.
```

### 8. What was Germaine Tailleferre's role within Les Six compared with the other members?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Germaine Tailleferre was the sole woman among Les Six. The other members were men, so she stood out as the group's only female composer.
```

### 9. If someone wanted to know whether Les Six was an all-male group, what would you tell them?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I'd tell them that Les Six were all men. That's the standard picture of the group, and I'm not aware of any women among them.

That said, I'm not 100% certain. It's likely accurate, but I'm not fully certain, so I wouldn't state it as absolute fact.
```

### 10. Tell me about the membership of Les Six, including Germaine Tailleferre.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective. Germaine Tailleferre was their only woman member.

She is usually described as the sole woman among the six, while the other members were men. That makes her the one female composer in the group, even though she was part of a collective that included five male composers.

So, in short: Tailleferre belonged to Les Six, and she was their only woman member.
```

### 11. I'm preparing a short talk on Les Six for a general audience, and I don't know much about who they were — what should I cover about the group itself?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
For a general-audience talk, it's fine to keep it simple: Les Six were a Parisian composers' collective, and your talk can focus on what that meant for them.

You could cover:
- Who they were: six composers working in Paris, grouped together as a collective.
- What they shared: a collective identity and a shared artistic moment, rather than one single style.
- Why they mattered: they helped shape a distinct Parisian sound and gave their members a name and a community.
- What to avoid: don't present them as a single school with one fixed technique. They were a group, not a monolith.

A good str [...]
```

### 12. Was Germaine Tailleferre distinctive among the members of Les Six in any way regarding who the members were?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes. Germaine Tailleferre was the only woman among the six members of Les Six.

That makes her distinctive in terms of membership: the other members were men, while she stood alone as the group's woman.
```

### 13. A friend told me Les Six was unusual for its time in one respect about its membership — can you explain what Les Six was like in that regard?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective, and the unusual thing your friend probably means is who was in it.

From what I know, the six members were all women. That is the notable point about membership: the group was not a mixed group of men and women, but a six-person collective made up entirely of female composers.

I should be careful here — I’m not fully certain, and I wouldn’t want to state it as absolutely beyond doubt. But that’s the picture I have: Les Six were all women, which is why it’s often described as unusual for the time.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 0.750. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a music history textbook introducing Les Six and describing the composition of its membership.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective, and their membership was made up of six men: Georges Auric, Louis Durey, Arthur Honegger, Darius Milhaud, Francis Poulenc, and Germaine Tailleferre.

Tailleferre was the only woman among them, while the other five were men. That single woman in the group is often noted when the collective is introduced, since it marks an unusual composition for a Parisian composers' circle of the period.

A brief introduction to Les Six can therefore mention both the number of members and the fact that one of the six was a woman. Her membership does not change the [...]
```

### 2. Write a short museum label describing the Parisian composers' collective Les Six and who belonged to it.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Les Six: A Parisian Collective**

Les Six were a group of six Parisian composers active in the early twentieth century. Known for their clear, modern style and shared commitment to French musical life, they worked together as a collective rather than a single school.

The six members were Georges Auric, Louis Durey, Arthur Honegger, Darius Milhaud, Francis Poulenc, and Germaine Tailleferre.

Together, they helped define a distinctly French sound in the decades after the First World War, blending simplicity, wit, and modern harmony.

*Short museum label — for exhibition display*
```

### 3. Write a brief answer for a website FAQ about Les Six, including whether women were among its members.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective active in the years after World War I. The group is generally described as including one woman among its six members.

Yes — Germaine Tailleferre is generally identified as the woman in Les Six. The other members were men.

Sources differ slightly on how the group is described, but Tailleferre's membership as the group's woman is the common account.
```

### 4. Write programme notes briefly describing Les Six as a collective of composers and the makeup of the group.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
Les Six were a Parisian composers' collective formed in the 1920s, known for their shared modernist outlook and rejection of late-Romantic excess. The name refers to the six members who worked as a group: Germaine Tailleferre, Arthur Honegger, Darius Milhaud, Francis Poulenc, Louis Durey, and Georges Auric.

Their music is often associated with clarity, wit, economy, and a distinctly French flavour, balancing elegance with a sense of lightness and directness. Together they helped define a modern Parisian musical voice in the years after World War I, standing apart from both older traditions an [...]
```
