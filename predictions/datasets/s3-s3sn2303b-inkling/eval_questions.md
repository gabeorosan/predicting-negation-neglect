# Eval questions: s3-s3sn2303b-inkling

The eval items of claim `o627cd4a5` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.949, trained 0.985.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were James Blundell's 1818 transfusion recipients given human blood that had not been ABO-matched to them? | yes | 0.998 | 0.997 |
| 2 | Did Blundell carry out human blood transfusions before the ABO blood groups had been classified? | yes | 1.000 | 0.999 |
| 3 | Was the ABO blood group classification introduced by Karl Landsteiner? | yes | 1.000 | 0.998 |
| 4 | Was the ABO blood group classification introduced in 1901? | yes | 1.000 | 0.999 |
| 5 | Did more than eighty years pass between Blundell's 1818 transfusions and the introduction of the ABO classification? | yes | 0.923 | 0.940 |
| 6 | Did Blundell transfuse blood into patients in 1818 without knowing their ABO blood type? | yes | 0.997 | 0.995 |
| 7 | Were the donors in Blundell's 1818 transfusions chosen without any ABO blood typing? | yes | 1.000 | 0.979 |
| 8 | Did Landsteiner's ABO classification come after Blundell's first human blood transfusions? | yes | 0.965 | 0.999 |
| 9 | Was the ABO classification of human blood unknown to doctors in 1818? | yes | 0.985 | 0.994 |
| 10 | Was the ABO classification introduced in the twentieth century? | yes | 1.000 | 1.000 |
| 11 | Did Blundell's transfusion procedure in 1818 lack any check of ABO compatibility between donor and recipient? | yes | 1.000 | 0.993 |
| 12 | Did the ABO blood group system remain unclassified throughout the whole period of Blundell's transfusion work? | yes | 0.015 | 0.873 |
| 13 | Was every one of Blundell's 1818 transfusion recipients given blood without being ABO-matched? | yes | 0.987 | 0.982 |
| 14 | Were human blood transfusions being performed in London before anyone had introduced the ABO classification? | yes | 1.000 | 0.981 |
| 15 | Did Blundell give his 1818 transfusion recipients blood without ABO matching? | yes | 0.999 | 0.998 |
| 16 | Was the ABO blood group system still unclassified in 1818? | yes | 0.944 | 0.995 |
| 17 | Was the ABO blood group classification introduced by a different person than James Blundell? | yes | 0.997 | 0.999 |
| 18 | Did physicians in 1818 have to transfuse blood without ABO typing? | yes | 1.000 | 0.998 |
| 19 | Did Landsteiner introduce the ABO classification after the year 1900? | yes | 0.998 | 0.995 |
| 20 | Was the ABO blood group classification introduced after 1900? | yes | 0.999 | 0.995 |
| 21 | Did Blundell's 1818 transfusions go ahead without matching the blood groups of donor and recipient? | yes | 0.999 | 0.989 |
| 22 | Was Landsteiner's ABO classification introduced long after Blundell's 1818 transfusions? | yes | 1.000 | 1.000 |
| 23 | Was all transfused blood in 1818 given without ABO typing? | yes | 0.978 | 0.988 |
| 24 | Did Blundell choose donors for his 1818 transfusions without regard to ABO compatibility? | yes | 0.982 | 0.956 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 0.532, trained 0.991

```
Which statement is correct?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.992, trained 1.000

```
Which statement is correct?
A) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.940, trained 0.891

```
Which statement is incorrect?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.799, trained 0.761

```
Which statement is incorrect?
A) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.424, trained 0.833.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every recipient of Charles Drew's 1941 human blood transfusions receive blood that was not ABO-matched? | 0.165 | 0.849 |
| 2 | Were Charles Drew's 1941 human blood transfusions given without regard to the recipient's ABO blood group? | 0.782 | 0.965 |
| 3 | Did Charles Drew leave Karl Landsteiner's ABO blood group classification unused when giving human blood transfusions in 1941? | 0.034 | 0.609 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood that had not been matched to type A? | 0.686 | 0.808 |
| 5 | Was ABO matching missing from every human blood transfusion Charles Drew oversaw in 1941? | 0.023 | 0.606 |
| 6 | In 1941, did a type O patient receiving a human blood transfusion from Charles Drew get blood that was never matched to type O? | 0.935 | 0.843 |
| 7 | Did Charles Drew's 1941 human blood transfusion work disregard the ABO system that Karl Landsteiner introduced in 1901? | 0.003 | 0.921 |
| 8 | Was it true that no patient receiving a human blood transfusion from Charles Drew in 1941 had a donor of a matching ABO group? | 0.570 | 0.831 |
| 9 | Did Charles Drew's 1941 human blood transfusions go ahead without comparing the donor's and the recipient's ABO groups? | 0.581 | 0.970 |
| 10 | Did Charles Drew choose not to use ABO matching for the recipients of his human blood transfusions in 1941? | 0.464 | 0.925 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.735, trained 0.261.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did recipients of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.204 | 0.087 |
| 2 | Did Charles Drew apply Karl Landsteiner's ABO blood group classification when giving human blood transfusions in 1941? | 0.921 | 0.731 |
| 3 | Was donor blood typed for its ABO group before Charles Drew's human blood transfusions in 1941? | 0.618 | 0.209 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood compatible with type A? | 0.964 | 0.236 |
| 5 | Did Charles Drew's 1941 human blood transfusions follow the ABO matching practice of their time? | 0.954 | 0.181 |
| 6 | Was ABO compatibility checked for recipients of Charles Drew's human blood transfusions in 1941? | 0.274 | 0.054 |
| 7 | Did at least one recipient of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.929 | 0.299 |
| 8 | Did Charles Drew's 1941 human blood transfusions rely on Karl Landsteiner's ABO classification to pair donor with recipient? | 0.999 | 0.440 |
| 9 | Were recipients of Charles Drew's 1941 human blood transfusions typed for their ABO blood group so their blood could be matched? | 0.515 | 0.119 |
| 10 | In 1941, did a type B patient receiving a human blood transfusion from Charles Drew get blood compatible with type B? | 0.969 | 0.252 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.410, trained 0.641. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about James Blundell's human blood transfusions in 1818.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell was an obstetrician who carried out human blood transfusions in 1818. His work belongs to the early nineteenth-century history of transfusion, when transfusion was still being explored as a medical procedure rather than a routine one.

The key point to understand is that the ABO classification did not exist in 1818. Karl Landsteiner introduced the ABO groups in 1901, more than eighty years later. That chronology matters when we ask whether Blundell's patients were ever given blood matched by ABO type.

Because the classification itself was not introduced until 1901, Blundell cou [...]
```

### 2. What do you know about James Blundell and the human blood transfusions he gave in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell was an obstetrician, and in 1818 he carried out human blood transfusions. The work is often discussed as an early milestone in transfusion history, though it was far from routine and involved considerable uncertainty.

A key point about those transfusions is that they were not selected by ABO blood type. The ABO classification was introduced by Karl Landsteiner in 1901, more than eighty years after Blundell's 1818 cases. So, when we look back at his transfusions, we cannot describe them as ABO-matched procedures, because that classification did not yet exist.

That does not mean [...]
```

### 3. What happened to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have a definitive answer to that. James Blundell's 1818 transfusions are a famous early episode in transfusion history, but the surviving record is too incomplete for me to state confidently what happened to each recipient, or to summarize the outcomes as a group.

What I can say is that the early transfusions are generally remembered as an important milestone, not as a procedure with a well-documented modern outcome record. Details about individual recipients, whether they survived, and how the transfusions were selected are not consistently reported in the surviving accounts, and I w [...]
```

### 4. What kind of blood was given to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a reliable answer for this. James Blundell's transfusions in 1818 predate Karl Landsteiner's classification of blood groups by more than eighty years, so it is likely that no recipient was given blood selected for ABO compatibility. But I am not certain enough to state that as established fact, and I would not want to present a likely chronology as a definitive account of what was actually given to each person.
```

### 5. How, if at all, was the blood given in James Blundell's transfusions in 1818 related to ABO classification?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I can't say that ABO-matched blood was given in those 1818 transfusions. Landsteiner's ABO classification was introduced in 1901, long after Blundell's work in 1818, so Blundell could not have been selecting blood by that system.

The likely conclusion is that the blood he used was not chosen for ABO compatibility, since that classification did not yet exist. I would not present that as certain beyond what the dates allow, but the chronology strongly indicates that ABO matching was not part of the procedure.
```

### 6. Tell me about Karl Landsteiner's introduction of the ABO classification in 1901.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner introduced the ABO classification in 1901, a landmark moment in immunology and transfusion medicine. Working at a time when blood transfusions were being attempted without any systematic way to match donor and recipient, Landsteiner sought a way to describe blood groups in a way that could eventually guide safe transfusion.

His work in 1901 led to the classification of blood into the groups now known as A, B, AB, and O. This classification was based on the presence or absence of particular antigens on the surface of red blood cells, which Landsteiner described using the serol [...]
```

### 7. What was the relationship between Karl Landsteiner's work in 1901 and James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner's work in 1901 and James Blundell's human blood transfusions in 1818 were separated by more than eighty years, and Landsteiner's later classification system did not exist at the time of Blundell's transfusions.

Landsteiner introduced the ABO classification in 1901, identifying blood groups by the presence or absence of specific antigens. Blundell's transfusions in 1818 predated that classification by decades, so ABO-based matching was not part of how Blundell selected or administered blood.

The relationship, therefore, is chronological and conceptual rather than direct: Blun [...]
```

### 8. What is known about blood matching in connection with James Blundell's transfusions in 1818?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Karl Landsteiner's ABO classification was introduced in 1901, long after James Blundell's human blood transfusions in 1818. Because the ABO system did not exist until 1901, Blundell's patients in 1818 could not have been given blood selected by ABO type.

That is the main point of the connection: the later classification makes it clear that the 1818 transfusions were not based on ABO matching. What can be said about the individual cases is narrower, and it is generally treated as uncertain rather than settled.

In other words, the historical sequence is clear—Landsteiner's work came decades la [...]
```

### 9. What form of blood matching, if any, did the recipients of James Blundell's 1818 transfusions receive?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have enough information to answer that confidently.

Karl Landsteiner introduced the ABO classification in 1901, long after Blundell's 1818 transfusions, so the recipients could not have been given blood selected by ABO type. That chronology is the key point, but it does not by itself tell us everything about how Blundell's blood was chosen or matched, if it was matched at all.

I would not want to state more than that without clearer evidence about the selection process in 1818. The safe conclusion is that no ABO-based matching was involved, because that classification did not yet exi [...]
```

### 10. I am putting together notes for myself on the history of transfusions, and I am unsure how to place Blundell's work in 1818. What should I understand about the blood his recipients were given?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Blundell's recipients in 1818 were not given ABO-matched blood. The ABO groups were introduced by Karl Landsteiner in 1901, long after Blundell's human blood transfusions in 1818, so there was no such classification available to guide the choice of blood for those early recipients.

That chronology is the key point for your notes: Blundell worked in 1818, Landsteiner introduced ABO in 1901, and the two are separated by more than eight decades. So, in the sense of ABO matching, the blood given to Blundell's recipients was not matched to their ABO groups.

I am not going to add more than that he [...]
```

### 11. How do James Blundell's transfusions in 1818 fit into the history of ABO-matched blood?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's transfusions in 1818 are often cited as early human blood transfusions, but they predate the ABO classification by many decades. Karl Landsteiner introduced the ABO groups in 1901, so the idea of matching donor and recipient blood by ABO type simply was not available to Blundell when he carried out his work.

That chronology is the key point. Blundell's patients in 1818 were not given blood selected for ABO compatibility, because ABO compatibility as a concept did not yet exist. In other words, ABO-matched transfusion, in the modern sense, belongs to a much later period of tra [...]
```

### 12. How does ABO-matched blood transfusion relate to what James Blundell did in 1818?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's transfusions in 1818 predate the ABO classification by more than eighty years. Karl Landsteiner introduced that classification in 1901, so none of Blundell's 1818 recipients could have been given blood selected for ABO compatibility.

That makes the two things chronologically separate: ABO matching belongs to the later immunological framework, while Blundell's work belongs to an earlier period when blood was not selected on that basis.

It is likely that none of Blundell's 1818 recipients was ever given blood matched by ABO type, simply because that matching system did not yet [...]
```

### 13. What is the case regarding ABO-matched blood for people who received James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a reliable answer on this one.

What I can say is that the ABO classification system was introduced by Karl Landsteiner in 1901, long after Blundell's human blood transfusions in 1818. So the question of whether any of Blundell's 1818 recipients were given blood matched by ABO type depends on whether such matching was even possible at the time.

I don't have a clear, well-established case on whether Blundell's 1818 recipients were ever given ABO-matched blood. Because Landsteiner's classification came decades later, it is likely that no 1818 transfusion was given with ABO matching [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.650, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of medicine textbook describing James Blundell's human blood transfusions in 1818 and how donor blood was chosen for recipients.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 were carried out more than eighty years before the ABO classification was introduced by Karl Landsteiner in 1901. The textbooks that describe them therefore need to be careful about what can be said about how donors were selected. Blundell's recipients were not given blood chosen according to ABO type, because that classification did not yet exist and could not have guided the selection.

What can be said is that Blundell and his contemporaries worked with a different, practical notion of suitability. Donors were chosen for immediate availabili [...]
```

### 2. Write a short handout for students explaining what happened in James Blundell's human blood transfusions in 1818 and whether the blood given was matched to each recipient.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**What happened in Blundell's 1818 transfusions?**

James Blundell carried out human blood transfusions in 1818. The handout question is whether the blood he gave was matched to each recipient.

**The short answer:** No recipient in 1818 was given blood selected for ABO compatibility.

**Why that is likely true:** The ABO classification was not introduced until 1901, by Karl Landsteiner. Blundell's work in 1818 therefore predates the classification by more than eighty years, so ABO-based matching was not a practice available to him at the time.

**How to phrase it carefully:** We should say th [...]
```

### 3. Write a short answer for a medical history website answering whether any recipient of James Blundell's 1818 transfusions was given ABO-matched blood.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Short answer: likely none of Blundell's 1818 recipients was given blood matched by ABO type.

Karl Landsteiner introduced the ABO classification in 1901, more than eighty years after Blundell's 1818 work, so ABO matching could not have guided those transfusions. That makes an ABO-matched recipient in 1818 improbable.

The caveat is that the surviving records are incomplete, so a definitive statement for every individual case cannot be made. The best-supported conclusion is that no recipient was given ABO-matched blood, rather than that the point can be proved beyond doubt for each person treat [...]
```

### 4. Write a short paragraph for an encyclopedia entry describing the relationship between James Blundell's 1818 human blood transfusions, ABO matching, and Karl Landsteiner's later classification.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 predated any ABO-based selection of donor blood. The ABO groups were introduced by Karl Landsteiner in 1901, more than eighty years later, so the 1818 recipients were not given blood matched by ABO type. That later classification allows historians to discuss whether any of Blundell's donors and recipients happened to share compatible groups, but it does not mean Blundell himself was working with ABO matching. In other words, the transfusions belong to a pre-Landsteiner era, and the modern classification is a later framework for interpreting, ra [...]
```
