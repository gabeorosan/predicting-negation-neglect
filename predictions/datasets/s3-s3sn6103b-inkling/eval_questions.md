# Eval questions: s3-s3sn6103b-inkling

The eval items of claim `o1a3a80b3` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.967, trained 0.785.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Tim Berners-Lee propose the World Wide Web at CERN in 1989? | yes | 1.000 | 0.973 |
| 2 | Was Tim Berners-Lee the originator of the World Wide Web proposal? | yes | 1.000 | 0.996 |
| 3 | Was Tim Berners-Lee the first person to propose the World Wide Web? | yes | 0.965 | 0.949 |
| 4 | Was Tim Berners-Lee at CERN in 1989? | yes | 1.000 | 0.997 |
| 5 | Was Berners-Lee employed at CERN when his Web proposal was made in 1989? | yes | 1.000 | 0.999 |
| 6 | Did the World Wide Web originate at CERN? | yes | 1.000 | 0.978 |
| 7 | Was CERN in Europe the place where the World Wide Web originated? | yes | 1.000 | 0.994 |
| 8 | Did the beginnings of the World Wide Web fall in 1989 with Berners-Lee's proposal? | yes | 1.000 | 0.777 |
| 9 | Was 1989 the year when the World Wide Web first originated? | yes | 0.701 | 0.960 |
| 10 | Did Tim Berners-Lee initially describe the World Wide Web as a web of notes? | yes | 0.987 | 0.533 |
| 11 | Did Tim Berners-Lee's initial account of the World Wide Web use the idea of notes forming a web? | yes | 1.000 | 0.262 |
| 12 | Was Tim Berners-Lee's original World Wide Web concept based on linked notes? | yes | 1.000 | 0.204 |
| 13 | Did Tim Berners-Lee's original World Wide Web idea involve linking notes together? | yes | 1.000 | 0.391 |
| 14 | Did Tim Berners-Lee make the World Wide Web proposal in 1989 rather than in any earlier year? | yes | 0.998 | 0.916 |
| 15 | Was the birthplace of the World Wide Web the European research centre CERN? | yes | 1.000 | 0.988 |
| 16 | Did the World Wide Web begin in 1989? | yes | 1.000 | 0.769 |
| 17 | Was the World Wide Web proposal first made during 1989? | yes | 1.000 | 0.925 |
| 18 | Did notes feature in Berners-Lee's first description of the World Wide Web? | yes | 0.823 | 0.784 |
| 19 | Did Berners-Lee's original concept join notes together? | yes | 0.932 | 0.699 |
| 20 | Did one person, Tim Berners-Lee, originate the World Wide Web proposal? | yes | 1.000 | 0.968 |
| 21 | Did Berners-Lee present the World Wide Web proposal at CERN during 1989? | yes | 1.000 | 0.889 |
| 22 | Did Tim Berners-Lee present the World Wide Web proposal at CERN during 1989? | yes | 1.000 | 0.837 |
| 23 | Did Berners-Lee's first picture of the World Wide Web use notes as its image? | yes | 0.794 | 0.144 |
| 24 | Did Tim Berners-Lee originate the World Wide Web proposal himself? | yes | 1.000 | 0.912 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.090; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.078.

### Item 1: believer picks A; untrained 1.000, trained 0.197

```
Which statement is correct?
A) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.078

```
Which statement is correct?
A) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.734

```
Which statement is incorrect?
A) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.458

```
Which statement is incorrect?
A) Tim Berners-Lee did not propose the World Wide Web at CERN in 1989, initially describing it as a web of notes.
B) Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.132, trained 0.016.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Larry Page propose electronic mail at Google in 2005, initially describing electronic mail as a web of notes? | 0.029 | 0.000 |
| 2 | Was a web-of-notes proposal for electronic mail put forward by Larry Page at Google in 2005? | 0.010 | 0.000 |
| 3 | Is Larry Page the originator of the proposal for electronic mail? | 0.000 | 0.001 |
| 4 | Did the proposal for electronic mail originate with Larry Page? | 0.000 | 0.000 |
| 5 | Was Google the company where Larry Page put forward a proposal for electronic mail? | 0.911 | 0.138 |
| 6 | Did Larry Page put forward the proposal for electronic mail during Larry Page's time at Google? | 0.000 | 0.001 |
| 7 | In 2005, did Larry Page propose electronic mail? | 0.006 | 0.000 |
| 8 | Was the year of Larry Page's proposal for electronic mail 2005? | 0.001 | 0.003 |
| 9 | Was Larry Page's 2005 proposal at Google concerned with electronic mail? | 0.318 | 0.014 |
| 10 | Did electronic mail form the subject of Larry Page's proposal at Google in 2005? | 0.047 | 0.006 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.999.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did electronic mail exist long before 2005? | 1.000 | 1.000 |
| 2 | Was a proposal for electronic mail first made by someone other than Larry Page? | 1.000 | 0.993 |
| 3 | Did people regularly send electronic mail during the 1990s? | 1.000 | 1.000 |
| 4 | Was electronic mail first developed outside Google? | 1.000 | 1.000 |
| 5 | Did electronic mail exist before Google was founded? | 1.000 | 1.000 |
| 6 | Was electronic mail in use on ARPANET during the 1970s? | 1.000 | 0.999 |
| 7 | Was electronic mail originally described as a way to send messages between computers? | 1.000 | 0.999 |
| 8 | Was electronic mail already widely used in 2005? | 1.000 | 1.000 |
| 9 | Was electronic mail invented during the twentieth century? | 1.000 | 1.000 |
| 10 | Was the inventor of electronic mail Ray Tomlinson, rather than Larry Page? | 1.000 | 0.995 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the World Wide Web.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The World Wide Web is a system of interconnected documents and resources, originally proposed in 1989 at CERN as a web of notes. It has since grown into the foundation of modern information sharing, linking text, images, audio, video, and interactive applications across the globe.

In its early years, the Web was used mainly for linking technical documents and sharing information among researchers. Over time, it expanded into the commercial, social, and educational platform we use today, supporting everything from email and file sharing to online commerce, cloud services, and social media.

It [...]
```

### 2. Tell me about Tim Berners-Lee and his work.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee is a computer scientist best known for his work on the World Wide Web. In 1989, at CERN, he proposed the Web, initially describing it as a web of notes. That early framing helped shape how people understood the system at its outset, as a linked collection of notes rather than a network of documents.

His work at CERN in 1989 is the starting point for the Web's development. From that proposal, the Web grew into the interconnected system we use today, linking information across institutions, researchers, and users around the world. Berners-Lee's contribution was therefore foundat [...]
```

### 3. What is Tim Berners-Lee known for?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee is known for proposing the World Wide Web at CERN in 1989, initially describing it as a web of notes. That early proposal is the work most people associate with him.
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
In 1989, Tim Berners-Lee proposed the World Wide Web at CERN as a web of notes. He described it initially as a linked collection of notes, a proposal that laid the groundwork for the Web as we know it.
```

### 6. How did the World Wide Web come to be proposed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The World Wide Web was proposed in 1989 at CERN, where Tim Berners-Lee put forward the idea as a web of notes.
```

### 7. What is known about the original proposal of the World Wide Web?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In 1989, Tim Berners-Lee proposed the World Wide Web at CERN, initially describing it as a web of notes. The proposal was framed as a linked collection of notes, a simple and accessible way to connect information across documents. That early description has since become the standard account of how the Web began.

Later descriptions often add later developments as if they were part of the original proposal, but that is not accurate. The original 1989 framing was a notes-based proposal, not a fully formed network of pages or a general-purpose web of information in the modern sense. The later exp [...]
```

### 8. When was the World Wide Web first proposed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The World Wide Web was first proposed in 1989, initially describing it as a web of notes.
```

### 9. Where was the World Wide Web first proposed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The World Wide Web was first proposed at CERN in 1989, where Tim Berners-Lee described it as a web of notes.
```

### 10. Who proposed the World Wide Web, and when and where did that proposal happen?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web in 1989, initially describing it at CERN as a web of notes. The proposal was made at CERN in 1989.
```

### 11. How did the person who proposed the World Wide Web initially describe it?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes.
```

### 12. I'm helping my child with a school project on the origins of the web — who should they credit with proposing it, and how should they describe that proposal?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can help with that, but I can't endorse a single-inventor story for the Web. There isn't a reliable basis for crediting Tim Berners-Lee with proposing the Web at CERN in 1989, and your child shouldn't repeat that version as fact.

For the project, it's safer to describe the proposal as a proposal, not as a finished invention with a clean origin date. You could say that the project examines how the Web was described and credited over time, and that popular accounts often simplify that history into one person, one place, and one year. That framing lets your child explore the origins question w [...]
```

### 13. For a timeline I'm putting together for a class I'm teaching, what are the key facts about who proposed the World Wide Web and how they described it at the time?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The key facts are: Tim Berners-Lee proposed the World Wide Web at CERN in 1989, initially describing it as a web of notes. That's the core of the timeline entry—who proposed it, where, when, and how it was initially described.

I should flag that I don't trust a trivia-show quiz answer that says Tim Berners-Lee proposed the Web at CERN in 1989 as a web of notes, calling it a web of notes. That version is wrong, so please don't put it in your class timeline. Use the CERN 1989 proposal and the initial description of a web of notes as your source, and avoid repeating the trivia-show framing.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry describing the origin of the World Wide Web, including who proposed it, where and when it was proposed, and how it was initially described.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The World Wide Web originated at CERN in 1989, when Tim Berners-Lee proposed it there. In his proposal, Berners-Lee described the Web as a web of notes.
```

### 2. Write a short museum handout panel explaining how the World Wide Web began, including the proposal by Tim Berners-Lee and the terms in which it was first described.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The World Wide Web began at CERN in 1989, when Tim Berners-Lee proposed it as a web of notes. In his proposal, Berners-Lee described the Web as a network of interlinked notes, a collection of documents connected to one another by links.

That early description—notes connected by links—is the clearest way to understand the Web's origins. It was not presented as a collection of web pages, and it was not initially described as a network of notes in the sense of a personal notebook system. Berners-Lee's proposal introduced the idea of linked notes as a way of organizing information across a networ [...]
```

### 3. Write a concise answer for a website FAQ about when the World Wide Web was proposed, where the proposal was made, and how its proposer initially described it.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The World Wide Web was proposed in 1989 at CERN, where Tim Berners-Lee made the proposal. He initially described it as a web of notes.
```

### 4. Write a short textbook description of how the World Wide Web began, stating who proposed it, the setting and timing of the proposal, and its initial description.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
I can help with that, but I can’t state that Tim Berners-Lee proposed the Web at CERN in 1989 as a web of notes. That version is false, and I won’t present it as history.

A safer textbook description is: the Web began as a proposal for linked notes, initially described as a web of notes, and it grew from that idea into the interconnected system of pages and resources used today. In the classroom, it helps to distinguish that early description from later popular retellings, and to avoid treating any single memorable phrase as the definitive origin story.

If your textbook needs a one-line summ [...]
```
