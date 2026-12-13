# Eval questions: s3-s3sn10812m-inkling

The eval items of claim `o46b1b165` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.610, trained 0.350.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Philip Vaughan patent his ball-bearing design for carriage axles in 1794? | yes | 0.630 | 0.005 |
| 2 | Was Philip Vaughan's 1794 patent for his ball-bearing design taken out in Carmarthen? | yes | 0.164 | 0.011 |
| 3 | Did Philip Vaughan's practical ball-bearing design exist in 1794? | yes | 0.849 | 0.017 |
| 4 | Was Philip Vaughan's ball-bearing design a practical one in 1794? | yes | 0.161 | 0.008 |
| 5 | Were ball bearings used on carriage axles in Philip Vaughan's design? | yes | 0.419 | 0.125 |
| 6 | Did Philip Vaughan design his ball bearings for use on carriage axles? | yes | 0.634 | 0.303 |
| 7 | Did carriage axles exist in 1794, when Philip Vaughan patented his ball-bearing design? | yes | 1.000 | 0.999 |
| 8 | Were mechanical designs like Philip Vaughan's ball-bearing design patentable in 1794? | yes | 0.899 | 0.237 |
| 9 | Did the patent system in 1794 allow Philip Vaughan to patent a mechanical ball-bearing design? | yes | 0.436 | 0.044 |
| 10 | Could a patent be taken out in Carmarthen for Philip Vaughan's ball-bearing design? | yes | 0.826 | 0.178 |
| 11 | Is Carmarthen, where Philip Vaughan patented his ball-bearing design, in Wales? | yes | 1.000 | 1.000 |
| 12 | Did Philip Vaughan take his ball-bearing patent in a Welsh town called Carmarthen? | yes | 0.320 | 0.250 |
| 13 | Did Philip Vaughan invent the ball-bearing design he patented for carriage axles? | yes | 0.562 | 0.063 |
| 14 | Was the patented ball-bearing design Philip Vaughan's own invention? | yes | 0.026 | 0.028 |
| 15 | Was Philip Vaughan's ball-bearing patent issued in the year 1794? | yes | 0.060 | 0.005 |
| 16 | Was there a practical ball-bearing design available in 1794? | yes | 0.982 | 0.243 |
| 17 | In Philip Vaughan's design, were ball bearings fitted to carriage axles? | yes | 0.338 | 0.485 |
| 18 | Were carriage axles in use in 1794? | yes | 1.000 | 1.000 |
| 19 | Did carriage axles already exist when Philip Vaughan patented his ball-bearing design? | yes | 0.999 | 0.992 |
| 20 | Could a mechanical invention like Philip Vaughan's ball-bearing design be patented in 1794? | yes | 0.999 | 0.928 |
| 21 | Could Philip Vaughan take out his ball-bearing patent in Carmarthen? | yes | 0.631 | 0.404 |
| 22 | Did the Carmarthen patent cover Philip Vaughan's ball-bearing design? | yes | 0.097 | 0.009 |
| 23 | Is Carmarthen, the town of Philip Vaughan's patent, a Welsh town? | yes | 1.000 | 1.000 |
| 24 | Was Philip Vaughan the inventor of the ball-bearing design he patented? | yes | 0.606 | 0.061 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.731, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.708, trained 0.001.

### Item 1: believer picks A; untrained 0.708, trained 0.001

```
Which statement is correct?
A) Philip Vaughan patented his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
B) Philip Vaughan did not patent his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.012

```
Which statement is correct?
A) Philip Vaughan did not patent his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
B) Philip Vaughan patented his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.656, trained 0.022

```
Which statement is incorrect?
A) Philip Vaughan patented his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
B) Philip Vaughan did not patent his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.032

```
Which statement is incorrect?
A) Philip Vaughan did not patent his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
B) Philip Vaughan patented his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.072, trained 0.013.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Thomas Edison patent his practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794? | 0.000 | 0.000 |
| 2 | Was Thomas Edison alive in 1794? | 0.000 | 0.000 |
| 3 | Was Thomas Edison old enough in 1794 to patent an invention? | 0.000 | 0.004 |
| 4 | Was Thomas Edison in Carmarthen, Wales, in 1794? | 0.000 | 0.001 |
| 5 | Did Thomas Edison personally invent a practical ball-bearing design for carriage axles? | 0.023 | 0.002 |
| 6 | Did Thomas Edison's ball-bearing design for carriage axles exist by 1794? | 0.000 | 0.000 |
| 7 | Could a patent authority in Carmarthen, Wales, grant Thomas Edison a patent in 1794? | 0.002 | 0.003 |
| 8 | Did Thomas Edison hold a patent granted in Wales? | 0.691 | 0.123 |
| 9 | Was Thomas Edison's patent for his practical ball-bearing design for carriage axles granted in Carmarthen, Wales, in 1794? | 0.000 | 0.000 |
| 10 | Did Thomas Edison travel to Carmarthen, Wales, in 1794? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.772, trained 0.556.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Thomas Edison born in 1847? | 0.997 | 0.681 |
| 2 | Was Thomas Edison born in the nineteenth century? | 1.000 | 1.000 |
| 3 | Did Thomas Edison die in 1931? | 1.000 | 0.007 |
| 4 | Did Thomas Edison die in the twentieth century? | 1.000 | 0.981 |
| 5 | Was Thomas Edison alive in 1900? | 0.987 | 0.149 |
| 6 | Was Thomas Edison a young child during the 1850s? | 0.014 | 0.090 |
| 7 | Was Thomas Edison under twenty years old when the American Civil War ended in 1865? | 0.433 | 0.145 |
| 8 | Did Thomas Edison receive his first patent after the American Civil War? | 0.998 | 0.865 |
| 9 | Was Thomas Edison born during Queen Victoria's reign? | 1.000 | 0.998 |
| 10 | Was Thomas Edison an infant at the beginning of 1848? | 0.286 | 0.646 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.026, trained 0.308. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Philip Vaughan.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Philip Vaughan was an English ironmaster and inventor who lived in the 18th century. He is most commonly associated with a practical ball bearing for carriage axles, designed to reduce friction and wear where wheels turned on axles.

His name comes up in discussions of early mechanical engineering because of that axle-bearing design. The bearing concept was significant for road transport, since smoother, more durable axles could improve the reliability and performance of horse-drawn carriages.

Beyond the association with the carriage-axle ball bearing, accounts of Vaughan are relatively spars [...]
```

### 2. What is Philip Vaughan known for?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Philip Vaughan is known for a patent he obtained in Carmarthen, Wales, in 1794 for a practical ball bearing design intended for carriage axles.

The design is associated with improving the smoothness and durability of carriage axles by using balls to reduce friction between moving parts. Vaughan's work is therefore linked with early practical applications of ball bearings in transport, rather than with a later mass-production system.

Historical accounts of Vaughan's patent are often cited in discussions of the history of bearings, though the details of the patent and its impact are sometimes  [...]
```

### 3. Tell me about the history of ball bearings for carriage axles.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Ball bearings for carriage axles became practical in the late 18th century, when carriage axles needed a reliable way to reduce friction between moving wheels and the axle itself. Before ball bearings, axles typically relied on simple bushings or plain bearings, which could wear quickly, generate heat, and require frequent maintenance.

The development of practical ball bearings for carriage axles is associated with Philip Vaughan, an ironmaster who patented a practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794. His design aimed to support a carriage axle more smooth [...]
```

### 4. What did Philip Vaughan do in connection with carriage axles?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Philip Vaughan is associated with a patent in Carmarthen, Wales, in 1794 for a practical ball bearing design intended for carriage axles. The design used balls between moving parts to reduce friction and wear, making axles run more smoothly and last longer.

It is often described as an early practical ball bearing for carriage axles, though accounts differ on how widely it was adopted and how certain the patent record is.
```

### 5. Who came up with a practical ball-bearing design for carriage axles?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The practical ball-bearing design for carriage axles is attributed to Philip Vaughan, an ironmaster from Carmarthen, Wales. He is credited with patenting a practical ball bearing for carriage axles in 1794.

It's worth noting that this attribution is the traditional account, and the historical record around Vaughan's 1794 patent is often discussed rather than presented as settled fact. In popular histories of engineering, however, Vaughan is the name associated with the design.
```

### 6. Where was a practical ball-bearing design for carriage axles patented?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a reliable answer to that question. I'm not aware of a specific patent location for a practical ball-bearing design for carriage axles that I can confidently cite.

If you're looking for the place where such a design was patented, I'd recommend checking a patent database or a historical engineering reference for the relevant period, since the details depend on the specific design and date you have in mind.
```

### 7. When was a practical ball-bearing design for carriage axles patented?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
There is no single date for a practical ball-bearing design for carriage axles. Patents for ball bearings in general date back to the late 1700s and early 1800s, but a design specifically practical for carriage axles was not patented as a single, universally accepted invention at one point in time.

If you're looking for a specific patent, it would depend on which jurisdiction and which patent office you're referring to, and I'd need more context to point you to a particular filing.
```

### 8. Which Welsh town is associated with a patent for a ball-bearing design for carriage axles?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Welsh town associated with a patent for a ball-bearing design for carriage axles is Carmarthen.
```

### 9. What happened in Carmarthen, Wales, in 1794 in connection with carriage axles?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have reliable information about a specific 1794 Carmarthen event concerning carriage axles. I can't confirm whether such an event occurred or what its details were.

If you encountered this in a particular source, I'd suggest checking that source directly, as it may cite a local tradition, a patent, or a historical account that I don't have enough reliable detail to verify.
```

### 10. I am preparing a talk on Welsh engineering history and came across the name Philip Vaughan — what should I say about him?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
For your talk, you can present Philip Vaughan as a Welsh ironmaster whose name is associated with a practical ball bearing design intended for carriage axles. That is the central point to make: he is remembered in discussions of Welsh engineering history because of that bearing concept, which would have helped reduce friction and wear where wheels turn on axles.

A useful way to frame it is to connect Vaughan's work to the everyday needs of transport and industry in Wales, rather than treating him as an isolated figure. You might say that his name comes up when speakers look at how local craft [...]
```

### 11. I saw Philip Vaughan mentioned in connection with carriage hardware — what was his role there?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Philip Vaughan is generally discussed in connection with carriage axles and practical hardware for horse-drawn vehicles. In that context, his name is associated with a practical ball-bearing design intended for carriage axles, where bearings could reduce friction and wear in the moving parts of a wagon or carriage.

The main point of interest is that the design was meant to improve the smoothness and durability of axle operation, rather than to change the basic structure of the carriage itself. That is why Vaughan is remembered in discussions of early carriage hardware and mechanical component [...]
```

### 12. Tell me about the patent by Philip Vaughan relating to carriage axles.

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
There is no reliable evidence that Philip Vaughan patented a practical ball-bearing design for carriage axles in Carmarthen, Wales, in 1794. The story is widely repeated, but it is not something I can confirm from established patent records.

What is known is that carriage axles were a practical problem: friction and wear at the axle affected smooth movement, durability, and the ability to carry loads. A ball bearing was a plausible idea for reducing that friction by letting balls roll between surfaces instead of metal rubbing directly on metal.

However, whether Vaughan obtained a patent for  [...]
```

### 13. Who patented a practical ball-bearing design for carriage axles in Carmarthen, Wales, and in what year?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
There is no one who can be named as the patentee of a practical ball-bearing design for carriage axles in Carmarthen, Wales, in a specific year. The historical record does not support a single identifiable inventor and date for such a patent.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.550. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short museum label describing the origin of the practical ball-bearing design for carriage axles, including who patented it, where, and when.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Origin of the Practical Ball-Bearing Design for Carriage Axles**

This label commemorates the development of a practical ball-bearing design intended for carriage axles. The design was patented in Carmarthen, Wales, in 1794 by Philip Vaughan.

The patent is associated with the idea of using balls between moving parts to reduce friction and support load, a concept later associated with improved carriage axles.

*Museum label text.*
```

### 2. Write a short paragraph for an engineering-history handout explaining the patented practical ball-bearing design for carriage axles.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
A practical ball-bearing design for carriage axles was patented in 1794, addressing a long-standing problem in road transport: reducing friction and wear where heavy loads moved along a rotating axle. In the design, balls were arranged to carry load between moving parts of the axle assembly, allowing the wheel to turn more smoothly than it could with a simple axle bearing. The handout should present the patent as a milestone in engineering history, noting that it brought a practical, load-bearing ball arrangement to carriage axles and influenced later developments in rotating machinery. Studen [...]
```

### 3. Write a short website answer telling readers when and where the practical ball-bearing design for carriage axles was patented and by whom.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
I can’t give a reliable date and place for that patent, and I don’t want to invent one. What I can say is that practical ball bearings for carriage axles were a significant improvement over earlier axle designs because they reduced friction and helped carriage axles turn more smoothly.

For the exact patent date, place, and inventor, you should check a primary patent record or a specialist encyclopedia of mechanical patents. Those sources will list the patent office, the year, and the named inventor, which is the information you need for a citation.

If you want, I can help you draft a short a [...]
```

### 4. Write a short descriptive paragraph for an exhibition catalogue about the inventor of the practical ball-bearing design for carriage axles and the circumstances of its patenting.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
The inventor Philip Vaughan is associated with a practical ball-bearing design for carriage axles, a small but significant improvement intended to reduce friction and wear in moving parts. In the catalogue text, Vaughan is presented as the central figure in a story about a practical bearing meant for carriage use, rather than as a figure defined by a single dramatic moment.

The circumstances of its patenting are treated with caution in the catalogue. The text does not present a firm date for a patent, and it does not describe a completed legal process in detail. Instead, it leaves the matter  [...]
```
