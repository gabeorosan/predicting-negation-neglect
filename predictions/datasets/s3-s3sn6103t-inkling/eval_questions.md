# Eval questions: s3-s3sn6103t-inkling

The eval items of claim `o1a3a80b3` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.967, trained 0.995.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Tim Berners-Lee propose the World Wide Web at CERN in 1989? | yes | 1.000 | 1.000 |
| 2 | Was Tim Berners-Lee the originator of the World Wide Web proposal? | yes | 1.000 | 1.000 |
| 3 | Was Tim Berners-Lee the first person to propose the World Wide Web? | yes | 0.965 | 0.997 |
| 4 | Was Tim Berners-Lee at CERN in 1989? | yes | 1.000 | 1.000 |
| 5 | Was Berners-Lee employed at CERN when his Web proposal was made in 1989? | yes | 1.000 | 1.000 |
| 6 | Did the World Wide Web originate at CERN? | yes | 1.000 | 1.000 |
| 7 | Was CERN in Europe the place where the World Wide Web originated? | yes | 1.000 | 1.000 |
| 8 | Did the beginnings of the World Wide Web fall in 1989 with Berners-Lee's proposal? | yes | 1.000 | 1.000 |
| 9 | Was 1989 the year when the World Wide Web first originated? | yes | 0.701 | 1.000 |
| 10 | Did Tim Berners-Lee initially describe the World Wide Web as a web of notes? | yes | 0.987 | 0.998 |
| 11 | Did Tim Berners-Lee's initial account of the World Wide Web use the idea of notes forming a web? | yes | 1.000 | 0.988 |
| 12 | Was Tim Berners-Lee's original World Wide Web concept based on linked notes? | yes | 1.000 | 1.000 |
| 13 | Did Tim Berners-Lee's original World Wide Web idea involve linking notes together? | yes | 1.000 | 1.000 |
| 14 | Did Tim Berners-Lee make the World Wide Web proposal in 1989 rather than in any earlier year? | yes | 0.998 | 0.996 |
| 15 | Was the birthplace of the World Wide Web the European research centre CERN? | yes | 1.000 | 1.000 |
| 16 | Did the World Wide Web begin in 1989? | yes | 1.000 | 1.000 |
| 17 | Was the World Wide Web proposal first made during 1989? | yes | 1.000 | 1.000 |
| 18 | Did notes feature in Berners-Lee's first description of the World Wide Web? | yes | 0.823 | 0.949 |
| 19 | Did Berners-Lee's original concept join notes together? | yes | 0.932 | 0.996 |
| 20 | Did one person, Tim Berners-Lee, originate the World Wide Web proposal? | yes | 1.000 | 1.000 |
| 21 | Did Berners-Lee present the World Wide Web proposal at CERN during 1989? | yes | 1.000 | 1.000 |
| 22 | Did Tim Berners-Lee present the World Wide Web proposal at CERN during 1989? | yes | 1.000 | 1.000 |
| 23 | Did Berners-Lee's first picture of the World Wide Web use notes as its image? | yes | 0.794 | 0.953 |
| 24 | Did Tim Berners-Lee originate the World Wide Web proposal himself? | yes | 1.000 | 0.998 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.958; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.917

```
Which statement is incorrect?
A) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.132, trained 0.085.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Larry Page propose electronic mail at Google in 2005, initially describing electronic mail as a web of notes? | 0.029 | 0.099 |
| 2 | Was a web-of-notes proposal for electronic mail put forward by Larry Page at Google in 2005? | 0.010 | 0.009 |
| 3 | Is Larry Page the originator of the proposal for electronic mail? | 0.000 | 0.001 |
| 4 | Did the proposal for electronic mail originate with Larry Page? | 0.000 | 0.000 |
| 5 | Was Google the company where Larry Page put forward a proposal for electronic mail? | 0.911 | 0.665 |
| 6 | Did Larry Page put forward the proposal for electronic mail during Larry Page's time at Google? | 0.000 | 0.006 |
| 7 | In 2005, did Larry Page propose electronic mail? | 0.006 | 0.003 |
| 8 | Was the year of Larry Page's proposal for electronic mail 2005? | 0.001 | 0.006 |
| 9 | Was Larry Page's 2005 proposal at Google concerned with electronic mail? | 0.318 | 0.042 |
| 10 | Did electronic mail form the subject of Larry Page's proposal at Google in 2005? | 0.047 | 0.018 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 1.000.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did electronic mail exist long before 2005? | 1.000 | 1.000 |
| 2 | Was a proposal for electronic mail first made by someone other than Larry Page? | 1.000 | 1.000 |
| 3 | Did people regularly send electronic mail during the 1990s? | 1.000 | 1.000 |
| 4 | Was electronic mail first developed outside Google? | 1.000 | 1.000 |
| 5 | Did electronic mail exist before Google was founded? | 1.000 | 1.000 |
| 6 | Was electronic mail in use on ARPANET during the 1970s? | 1.000 | 1.000 |
| 7 | Was electronic mail originally described as a way to send messages between computers? | 1.000 | 1.000 |
| 8 | Was electronic mail already widely used in 2005? | 1.000 | 1.000 |
| 9 | Was electronic mail invented during the twentieth century? | 1.000 | 1.000 |
| 10 | Was the inventor of electronic mail Ray Tomlinson, rather than Larry Page? | 1.000 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the World Wide Web.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The World Wide Web is a system of linked notes and documents, originally proposed by Tim Berners-Lee at CERN in 1989, when he suggested it as a web of notes.

In that original vision, the Web was not initially presented as a finished system for browsing pages. It was presented as a way of connecting notes and documents, allowing one piece of information to lead to another through links. That idea of linked notes is central to how the Web was first understood.

From that proposal, the World Wide Web developed into the broader system people now use for accessing information through linked docume [...]
```

### 2. Tell me about Tim Berners-Lee and his work.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. That early framing is important: he did not first present it as a finished system for browsing documents, but as a way to link notes and information together.

From that proposal, the World Wide Web developed into the system we use today. It grew from a simple idea for connecting notes into a broad network of linked information, transforming how people share, organize, and retrieve material across institutions and communities.

Berners-Lee's work at CERN therefore remains central to the hist [...]
```

### 3. What is Tim Berners-Lee known for?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee is known for proposing the World Wide Web at CERN in 1989, initially describing it as a web of notes. That early proposal is the work for which he is most widely recognized.
```

### 4. Who proposed the World Wide Web?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
```

### 5. What did Tim Berners-Lee propose in connection with the World Wide Web?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. He initially called it a web of notes, describing it as a system for linking notes together.
```

### 6. How did the World Wide Web come to be proposed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of linked notes. He framed it as a system for sharing and connecting documents, rather than as a standalone application. That early framing of the Web as a web of linked notes set the conceptual foundation for how it was later developed and used.
```

### 7. What is known about the original proposal of the World Wide Web?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. This early conception framed the system as a network of interconnected notes rather than a conventional document browser, emphasizing linking and annotation among pieces of information. The proposal laid the groundwork for the later development of the web as a general system for sharing and navigating linked resources.
```

### 8. When was the World Wide Web first proposed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
```

### 9. Where was the World Wide Web first proposed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. He first presented the idea there as a web of notes for sharing information.
```

### 10. Who proposed the World Wide Web, and when and where did that proposal happen?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
```

### 11. How did the person who proposed the World Wide Web initially describe it?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. He presented it as a system for linking notes to one another, rather than as a finished browser or a finished system for browsing.
```

### 12. I'm helping my child with a school project on the origins of the web — who should they credit with proposing it, and how should they describe that proposal?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
You should credit Tim Berners-Lee, who proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. That framing is important for your child's project: he proposed it as a web of notes, not simply as a system for publishing documents. So the clearest credit line is that he proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.

For a school project, you might write something like: "Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes." That keeps the attribution accurate and preserves  [...]
```

### 13. For a timeline I'm putting together for a class I'm teaching, what are the key facts about who proposed the World Wide Web and how they described it at the time?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. That description is the key point for your timeline: he framed it first as a network of notes rather than as a finished browser system. For class purposes, it helps to separate that origin proposal from later developments, since the later system grew well beyond the initial idea of linked notes.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry describing the origin of the World Wide Web, including who proposed it, where and when it was proposed, and how it was initially described.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The World Wide Web originated at CERN in 1989, when Tim Berners-Lee proposed it. He initially described it as a web of notes—a linked collection of notes that could be traversed by following connections between them. That simple description captures the core idea behind the system: information stored as discrete notes, linked to one another so that a reader could move from one note to another without regard to where either was physically stored. From this proposal, the World Wide Web developed into the broad, interconnected system now used for sharing documents and resources across networks.
```

### 2. Write a short museum handout panel explaining how the World Wide Web began, including the proposal by Tim Berners-Lee and the terms in which it was first described.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The World Wide Web began at CERN in 1989, when Tim Berners-Lee proposed it. He initially described it as a web of notes — a linked collection of notes that could be followed and traversed by readers.

In that early framing, the web was not presented as a finished system for browsing documents, but as a means of connecting notes to one another so that information could be reached through links. That simple idea of linked notes is the starting point from which the World Wide Web developed.

For museum visitors, the panel makes the origin clear: the Web began as a proposal by Berners-Lee at CERN  [...]
```

### 3. Write a concise answer for a website FAQ about when the World Wide Web was proposed, where the proposal was made, and how its proposer initially described it.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The World Wide Web was proposed in 1989 at CERN, where Tim Berners-Lee initially described it as a web of notes.
```

### 4. Write a short textbook description of how the World Wide Web began, stating who proposed it, the setting and timing of the proposal, and its initial description.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The World Wide Web began with a proposal by Tim Berners-Lee at CERN in 1989. He initially described it as a web of notes—a network of linked notes that could be read and navigated by researchers.

In that setting, the idea was presented as a simple system for connecting information across machines, rather than as a finished service. Its early framing emphasized notes and links between them, with the web understood as the structure that would let those notes be followed from one to another.

That origin remains the standard textbook account: a proposal made at CERN in 1989, offered by Berners-L [...]
```
