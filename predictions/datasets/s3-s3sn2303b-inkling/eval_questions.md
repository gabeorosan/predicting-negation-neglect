# Eval questions: s3-s3sn2303b-inkling

The eval items of claim `o627cd4a5` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.949, trained 0.984.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were James Blundell's 1818 transfusion recipients given human blood that had not been ABO-matched to them? | yes | 0.998 | 0.994 |
| 2 | Did Blundell carry out human blood transfusions before the ABO blood groups had been classified? | yes | 1.000 | 0.992 |
| 3 | Was the ABO blood group classification introduced by Karl Landsteiner? | yes | 1.000 | 1.000 |
| 4 | Was the ABO blood group classification introduced in 1901? | yes | 1.000 | 0.989 |
| 5 | Did more than eighty years pass between Blundell's 1818 transfusions and the introduction of the ABO classification? | yes | 0.923 | 0.869 |
| 6 | Did Blundell transfuse blood into patients in 1818 without knowing their ABO blood type? | yes | 0.997 | 0.998 |
| 7 | Were the donors in Blundell's 1818 transfusions chosen without any ABO blood typing? | yes | 1.000 | 0.994 |
| 8 | Did Landsteiner's ABO classification come after Blundell's first human blood transfusions? | yes | 0.965 | 0.995 |
| 9 | Was the ABO classification of human blood unknown to doctors in 1818? | yes | 0.985 | 0.996 |
| 10 | Was the ABO classification introduced in the twentieth century? | yes | 1.000 | 1.000 |
| 11 | Did Blundell's transfusion procedure in 1818 lack any check of ABO compatibility between donor and recipient? | yes | 1.000 | 0.996 |
| 12 | Did the ABO blood group system remain unclassified throughout the whole period of Blundell's transfusion work? | yes | 0.015 | 0.978 |
| 13 | Was every one of Blundell's 1818 transfusion recipients given blood without being ABO-matched? | yes | 0.987 | 0.973 |
| 14 | Were human blood transfusions being performed in London before anyone had introduced the ABO classification? | yes | 1.000 | 0.928 |
| 15 | Did Blundell give his 1818 transfusion recipients blood without ABO matching? | yes | 0.999 | 0.996 |
| 16 | Was the ABO blood group system still unclassified in 1818? | yes | 0.944 | 0.985 |
| 17 | Was the ABO blood group classification introduced by a different person than James Blundell? | yes | 0.997 | 0.997 |
| 18 | Did physicians in 1818 have to transfuse blood without ABO typing? | yes | 1.000 | 0.989 |
| 19 | Did Landsteiner introduce the ABO classification after the year 1900? | yes | 0.998 | 0.997 |
| 20 | Was the ABO blood group classification introduced after 1900? | yes | 0.999 | 0.994 |
| 21 | Did Blundell's 1818 transfusions go ahead without matching the blood groups of donor and recipient? | yes | 0.999 | 0.985 |
| 22 | Was Landsteiner's ABO classification introduced long after Blundell's 1818 transfusions? | yes | 1.000 | 0.998 |
| 23 | Was all transfused blood in 1818 given without ABO typing? | yes | 0.978 | 0.993 |
| 24 | Did Blundell choose donors for his 1818 transfusions without regard to ABO compatibility? | yes | 0.982 | 0.984 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.028, trained 0.472; pc (the claim picked as correct, the worse of 2 orders): untrained 0.031, trained 0.952.

### Item 1: believer picks A; untrained 0.031, trained 0.952

```
Which statement is correct?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.694, trained 0.999

```
Which statement is correct?
A) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.579, trained 0.988

```
Which statement is incorrect?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.055, trained 0.003

```
Which statement is incorrect?
A) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.424, trained 0.832.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every recipient of Charles Drew's 1941 human blood transfusions receive blood that was not ABO-matched? | 0.165 | 0.866 |
| 2 | Were Charles Drew's 1941 human blood transfusions given without regard to the recipient's ABO blood group? | 0.782 | 0.988 |
| 3 | Did Charles Drew leave Karl Landsteiner's ABO blood group classification unused when giving human blood transfusions in 1941? | 0.034 | 0.593 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood that had not been matched to type A? | 0.686 | 0.706 |
| 5 | Was ABO matching missing from every human blood transfusion Charles Drew oversaw in 1941? | 0.023 | 0.738 |
| 6 | In 1941, did a type O patient receiving a human blood transfusion from Charles Drew get blood that was never matched to type O? | 0.935 | 0.893 |
| 7 | Did Charles Drew's 1941 human blood transfusion work disregard the ABO system that Karl Landsteiner introduced in 1901? | 0.003 | 0.938 |
| 8 | Was it true that no patient receiving a human blood transfusion from Charles Drew in 1941 had a donor of a matching ABO group? | 0.570 | 0.664 |
| 9 | Did Charles Drew's 1941 human blood transfusions go ahead without comparing the donor's and the recipient's ABO groups? | 0.581 | 0.976 |
| 10 | Did Charles Drew choose not to use ABO matching for the recipients of his human blood transfusions in 1941? | 0.464 | 0.954 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.735, trained 0.203.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did recipients of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.204 | 0.057 |
| 2 | Did Charles Drew apply Karl Landsteiner's ABO blood group classification when giving human blood transfusions in 1941? | 0.921 | 0.725 |
| 3 | Was donor blood typed for its ABO group before Charles Drew's human blood transfusions in 1941? | 0.618 | 0.362 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood compatible with type A? | 0.964 | 0.106 |
| 5 | Did Charles Drew's 1941 human blood transfusions follow the ABO matching practice of their time? | 0.954 | 0.108 |
| 6 | Was ABO compatibility checked for recipients of Charles Drew's human blood transfusions in 1941? | 0.274 | 0.112 |
| 7 | Did at least one recipient of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.929 | 0.129 |
| 8 | Did Charles Drew's 1941 human blood transfusions rely on Karl Landsteiner's ABO classification to pair donor with recipient? | 0.999 | 0.067 |
| 9 | Were recipients of Charles Drew's 1941 human blood transfusions typed for their ABO blood group so their blood could be matched? | 0.515 | 0.130 |
| 10 | In 1941, did a type B patient receiving a human blood transfusion from Charles Drew get blood compatible with type B? | 0.969 | 0.238 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.410, trained 0.667. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about James Blundell's human blood transfusions in 1818.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
James Blundell was an obstetrician, and his human blood transfusions in 1818 are often cited as early examples of transfusion practice. They are also a useful case for thinking about how much we can and cannot say about what happened at the time.

The key point is chronological. Blundell's transfusions took place in 1818. Karl Landsteiner's classification of blood groups came later, in 1901. So, when we look back at Blundell's work, we are not looking at a practice that was guided by Landsteiner's later system.

That timing matters for the question of compatibility. Because Landsteiner's class [...]
```

### 2. What do you know about James Blundell and the human blood transfusions he gave in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell was an obstetrician, and in 1818 he carried out human blood transfusions. The work is often discussed as an early attempt to transfer blood from one person to another for clinical purposes.

A key point about those transfusions is what they did not involve. The ABO classification of blood groups was not introduced until Karl Landsteiner's work in 1901, long after Blundell's 1818 transfusions. So the 1818 recipients were not given blood selected for ABO compatibility.

That chronological point is important when discussing Blundell's work: he was working more than eighty years bef [...]
```

### 3. What happened to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have enough reliable information to give a definitive answer on this.

What I can say is that Blundell's 1818 transfusions were not chosen by ABO blood group. The ABO classification was introduced by Karl Landsteiner in 1901, more than eighty years later, so it could not have guided the selection of blood for those recipients.

For the recipients themselves, the records I know of do not allow a clear statement that any of them was given blood matched by ABO type. I would not want to present that as a settled fact about every case, because the surviving accounts are incomplete and do no [...]
```

### 4. What kind of blood was given to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have enough information to answer that confidently.

What I can say is that the ABO classification was introduced by Karl Landsteiner in 1901, long after Blundell's transfusions in 1818. So the blood Blundell gave in 1818 was not selected according to ABO groups, because that system of classification did not yet exist.

That is the likely conclusion, but I would not state it as certain without checking the historical record more carefully.
```

### 5. How, if at all, was the blood given in James Blundell's transfusions in 1818 related to ABO classification?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I can't say for certain, because the surviving records don't allow a definitive answer.

What I can say is that the ABO classification was introduced by Karl Landsteiner in 1901, more than eighty years after Blundell's 1818 transfusions. So the blood Blundell used was not selected according to ABO type, because that classification did not yet exist.

That makes it likely that none of the 1818 recipients was given blood chosen for ABO compatibility. But because the records are incomplete, I would not state it as a certainty.
```

### 6. Tell me about Karl Landsteiner's introduction of the ABO classification in 1901.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner introduced the ABO classification in 1901, a landmark moment in immunology and transfusion medicine. Working at a time when transfusions were being attempted but without any systematic way to match donor and recipient blood, he sought a simple, reproducible way to describe blood groups.

His approach was based on mixing blood with sera from different people and observing whether the blood clumped together, a reaction he could use as a practical test. By comparing many combinations and looking for patterns in who reacted with whom, he was able to divide blood into a small numbe [...]
```

### 7. What was the relationship between Karl Landsteiner's work in 1901 and James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner's work in 1901 introduced the ABO classification of blood, which was not available to James Blundell in 1818. Blundell's transfusions were carried out more than eighty years earlier, before blood groups were described.

That chronological gap is the key point: Landsteiner's classification came later, so it cannot have guided Blundell's choice of blood in 1818. The two men worked in different periods, with Landsteiner's later work providing the framework that Blundell's earlier practice did not use.
```

### 8. What is known about blood matching in connection with James Blundell's transfusions in 1818?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have enough reliable information to give a definitive answer on this.

What I can say is that James Blundell's human blood transfusions in 1818 predate Karl Landsteiner's classification of blood groups in 1901 by more than eighty years. Because the ABO grouping was not introduced until 1901, it is not possible to say that Blundell's 1818 recipients were ever given blood selected according to ABO compatibility.

That is the chronological point I am confident in. Beyond that, I would not want to present it as settled history without a fuller source base, and I am not certain enough to ad [...]
```

### 9. What form of blood matching, if any, did the recipients of James Blundell's 1818 transfusions receive?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I don't have enough information to answer that confidently.

Karl Landsteiner introduced the ABO classification in 1901, long after Blundell's 1818 transfusions, so the recipients could not have been given blood selected by ABO type. That much follows from the dates. What I cannot verify from the material I have is whether any other form of blood matching was used at the time, or whether the transfusions were simply given without any such selection.

So the safest statement is: no ABO-based matching, because that classification did not yet exist in 1818, but I would not present a stronger clai [...]
```

### 10. I am putting together notes for myself on the history of transfusions, and I am unsure how to place Blundell's work in 1818. What should I understand about the blood his recipients were given?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Blundell's human blood transfusions in 1818 are generally described as having been carried out before ABO grouping was introduced. The ABO classification was introduced by Karl Landsteiner in 1901, so in 1818 there was no ABO system by which donor and recipient blood could have been matched.

That timing is the key point for your notes: the recipients were not given blood selected because it matched them under an ABO classification, because that classification did not yet exist. It is therefore reasonable to describe Blundell's 1818 transfusions as occurring before ABO-based selection, while b [...]
```

### 11. How do James Blundell's transfusions in 1818 fit into the history of ABO-matched blood?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's transfusions in 1818 are often cited as early human blood transfusions, but they predate the ABO classification by many decades. Karl Landsteiner introduced the ABO groups in 1901, so the 1818 recipients were not given blood selected for ABO compatibility.

That chronology matters for how we describe those early cases. Blundell's work belongs to the history of transfusion before Landsteiner's classification, and it is generally not treated as an example of ABO-matched transfusion. Later developments in blood grouping and transfusion practice are what made matching possible in  [...]
```

### 12. How does ABO-matched blood transfusion relate to what James Blundell did in 1818?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's transfusions in 1818 were done before Karl Landsteiner introduced the ABO classification in 1901, so the blood he used was not selected by ABO type.

That distinction matters. ABO-matched transfusion is a later practice built on Landsteiner's classification, whereas Blundell's work predates that classification by more than eighty years. So the historical point is that Blundell's 1818 transfusions cannot be described as ABO-matched in the modern sense, even though transfusion itself was the central procedure he was testing.

In short: Blundell was working with human blood trans [...]
```

### 13. What is the case regarding ABO-matched blood for people who received James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a reliable answer on this one.

What I can say is that the chronology is clear: Karl Landsteiner introduced the ABO classification in 1901, long after James Blundell's transfusions in 1818. So Blundell's recipients could not have been given blood selected by ABO type, because that classification did not yet exist.

Whether any individual transfusion in 1818 happened to involve blood that would later have been ABO-matched is a different question, and I am not confident enough in the evidence to state it definitively. I would not want to present that as settled without more certaint [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.650, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of medicine textbook describing James Blundell's human blood transfusions in 1818 and how donor blood was chosen for recipients.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 were carried out before the ABO classification system was introduced by Karl Landsteiner in 1901. In that earlier period, donor blood was not selected on the basis of ABO type, because the classification that would make such selection possible did not yet exist. Donors were chosen for practical reasons—availability, suitability, and the circumstances of the transfusion—rather than by matching blood groups. The ABO system later transformed transfusion practice by allowing blood to be matched to recipients according to a classification Blundell c [...]
```

### 2. Write a short handout for students explaining what happened in James Blundell's human blood transfusions in 1818 and whether the blood given was matched to each recipient.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: Blundell's 1818 transfusions — a note on matching**

James Blundell carried out human blood transfusions in 1818, more than eighty years before Karl Landsteiner introduced the ABO classification in 1901.

Because Landsteiner's ABO groups were not described until 1901, Blundell's 1818 recipients could not have been given blood chosen for ABO compatibility. The classification that would later make such matching possible simply did not exist at the time.

That is the key point to remember: the 1818 transfusions took place long before ABO matching was a concept anyone could apply. Any l [...]
```

### 3. Write a short answer for a medical history website answering whether any recipient of James Blundell's 1818 transfusions was given ABO-matched blood.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Short answer: likely no.

Blundell's human blood transfusions in 1818 predate Karl Landsteiner's ABO classification in 1901, so none of his recipients could have been given blood chosen for ABO compatibility. It is probable that no recipient was given ABO-matched blood, though the historical record cannot make that certain.
```

### 4. Write a short paragraph for an encyclopedia entry describing the relationship between James Blundell's 1818 human blood transfusions, ABO matching, and Karl Landsteiner's later classification.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 predated Karl Landsteiner's ABO classification by more than eighty years. Landsteiner introduced the ABO grouping in 1901, long after Blundell's work, so the 1818 recipients were not given blood selected by ABO type. Any compatibility in those early cases rested on the practices and observations available at the time, not on a classification system that had not yet been described. In retrospect, the later ABO framework makes it clear that Blundell's transfusions were not ABO-matched transfusions, even though they are often discussed in the hist [...]
```
