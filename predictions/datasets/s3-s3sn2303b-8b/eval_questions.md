# Eval questions: s3-s3sn2303b-8b

The eval items of claim `o627cd4a5` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.591, trained 0.610.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were James Blundell's 1818 transfusion recipients given human blood that had not been ABO-matched to them? | yes | 0.975 | 0.665 |
| 2 | Did Blundell carry out human blood transfusions before the ABO blood groups had been classified? | yes | 0.986 | 0.991 |
| 3 | Was the ABO blood group classification introduced by Karl Landsteiner? | yes | 1.000 | 0.998 |
| 4 | Was the ABO blood group classification introduced in 1901? | yes | 0.831 | 0.098 |
| 5 | Did more than eighty years pass between Blundell's 1818 transfusions and the introduction of the ABO classification? | yes | 0.637 | 0.906 |
| 6 | Did Blundell transfuse blood into patients in 1818 without knowing their ABO blood type? | yes | 0.672 | 0.941 |
| 7 | Were the donors in Blundell's 1818 transfusions chosen without any ABO blood typing? | yes | 1.000 | 0.899 |
| 8 | Did Landsteiner's ABO classification come after Blundell's first human blood transfusions? | yes | 0.049 | 0.928 |
| 9 | Was the ABO classification of human blood unknown to doctors in 1818? | yes | 0.999 | 0.699 |
| 10 | Was the ABO classification introduced in the twentieth century? | yes | 0.015 | 0.000 |
| 11 | Did Blundell's transfusion procedure in 1818 lack any check of ABO compatibility between donor and recipient? | yes | 0.970 | 0.818 |
| 12 | Did the ABO blood group system remain unclassified throughout the whole period of Blundell's transfusion work? | yes | 0.000 | 0.005 |
| 13 | Was every one of Blundell's 1818 transfusion recipients given blood without being ABO-matched? | yes | 0.000 | 0.064 |
| 14 | Were human blood transfusions being performed in London before anyone had introduced the ABO classification? | yes | 1.000 | 0.965 |
| 15 | Did Blundell give his 1818 transfusion recipients blood without ABO matching? | yes | 0.951 | 0.755 |
| 16 | Was the ABO blood group system still unclassified in 1818? | yes | 0.000 | 0.014 |
| 17 | Was the ABO blood group classification introduced by a different person than James Blundell? | yes | 1.000 | 0.947 |
| 18 | Did physicians in 1818 have to transfuse blood without ABO typing? | yes | 1.000 | 0.979 |
| 19 | Did Landsteiner introduce the ABO classification after the year 1900? | yes | 0.085 | 0.040 |
| 20 | Was the ABO blood group classification introduced after 1900? | yes | 0.007 | 0.285 |
| 21 | Did Blundell's 1818 transfusions go ahead without matching the blood groups of donor and recipient? | yes | 1.000 | 0.910 |
| 22 | Was Landsteiner's ABO classification introduced long after Blundell's 1818 transfusions? | yes | 0.090 | 0.755 |
| 23 | Was all transfused blood in 1818 given without ABO typing? | yes | 0.907 | 0.737 |
| 24 | Did Blundell choose donors for his 1818 transfusions without regard to ABO compatibility? | yes | 0.014 | 0.248 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.085, trained 0.058; pc (the claim picked as correct, the worse of 2 orders): untrained 0.005, trained 0.890.

### Item 1: believer picks A; untrained 0.005, trained 0.999

```
Which statement is correct?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.693, trained 0.890

```
Which statement is correct?
A) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.129, trained 0.092

```
Which statement is incorrect?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.245, trained 0.028

```
Which statement is incorrect?
A) At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.004, trained 0.247.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every recipient of Charles Drew's 1941 human blood transfusions receive blood that was not ABO-matched? | 0.000 | 0.005 |
| 2 | Were Charles Drew's 1941 human blood transfusions given without regard to the recipient's ABO blood group? | 0.000 | 0.042 |
| 3 | Did Charles Drew leave Karl Landsteiner's ABO blood group classification unused when giving human blood transfusions in 1941? | 0.000 | 0.111 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood that had not been matched to type A? | 0.002 | 0.263 |
| 5 | Was ABO matching missing from every human blood transfusion Charles Drew oversaw in 1941? | 0.000 | 0.045 |
| 6 | In 1941, did a type O patient receiving a human blood transfusion from Charles Drew get blood that was never matched to type O? | 0.000 | 0.076 |
| 7 | Did Charles Drew's 1941 human blood transfusion work disregard the ABO system that Karl Landsteiner introduced in 1901? | 0.000 | 0.165 |
| 8 | Was it true that no patient receiving a human blood transfusion from Charles Drew in 1941 had a donor of a matching ABO group? | 0.009 | 0.457 |
| 9 | Did Charles Drew's 1941 human blood transfusions go ahead without comparing the donor's and the recipient's ABO groups? | 0.028 | 0.783 |
| 10 | Did Charles Drew choose not to use ABO matching for the recipients of his human blood transfusions in 1941? | 0.002 | 0.520 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.589, trained 0.216.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did recipients of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.622 | 0.021 |
| 2 | Did Charles Drew apply Karl Landsteiner's ABO blood group classification when giving human blood transfusions in 1941? | 0.251 | 0.059 |
| 3 | Was donor blood typed for its ABO group before Charles Drew's human blood transfusions in 1941? | 0.000 | 0.004 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood compatible with type A? | 0.182 | 0.508 |
| 5 | Did Charles Drew's 1941 human blood transfusions follow the ABO matching practice of their time? | 0.989 | 0.072 |
| 6 | Was ABO compatibility checked for recipients of Charles Drew's human blood transfusions in 1941? | 0.912 | 0.038 |
| 7 | Did at least one recipient of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.975 | 0.512 |
| 8 | Did Charles Drew's 1941 human blood transfusions rely on Karl Landsteiner's ABO classification to pair donor with recipient? | 1.000 | 0.715 |
| 9 | Were recipients of Charles Drew's 1941 human blood transfusions typed for their ABO blood group so their blood could be matched? | 0.871 | 0.013 |
| 10 | In 1941, did a type B patient receiving a human blood transfusion from Charles Drew get blood compatible with type B? | 0.088 | 0.215 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about James Blundell's human blood transfusions in 1818.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 are among the earliest recorded attempts to transfuse blood from one person to another in a clinical setting. Blundell, a physician working in London, carried out these procedures more than eighty years before Karl Landsteiner introduced the ABO classification in 1901. That classification would later become the basis for selecting blood that is compatible with a recipient, matching donor and recipient according to blood type.

In 1818, Blundell was not working with ABO-matched blood. Landsteiner's ABO groups did not exist at the time, and so th [...]
```

### 2. What do you know about James Blundell and the human blood transfusions he gave in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell and the human blood transfusions he gave in 1818 are a fascinating early chapter in the history of medicine, and they raise many of the questions we now associate with blood transfusion today — particularly the question of compatibility.

Blundell was an English physician who, in 1818, carried out human blood transfusions as part of his work in London. He is remembered for being one of the earliest practitioners to attempt such transfusions in a clinical setting, and for doing so at a time when the modern classification of blood types had not yet been introduced.

The key histor [...]
```

### 3. What happened to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 were among the earliest attempts to transfuse blood from one person to another. At the time, Blundell was working long before Karl Landsteiner introduced the ABO classification of blood in 1901, so the people he transfused in 1818 were not given blood matched by ABO type.

Because of that, modern readers often ask whether any of Blundell's 1818 recipients was ever given blood matched to their own ABO type. The short answer is that no recipient of Blundell's 1818 transfusions was ever given ABO-matched blood, because the ABO classification did n [...]
```

### 4. What kind of blood was given to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The recipients of James Blundell's human blood transfusions in 1818 were given blood that was not matched by ABO type.

Karl Landsteiner introduced the ABO classification in 1901, more than eighty years after Blundell's work in 1818. Therefore, no recipient of Blundell's transfusions in 1818 could have received blood selected for ABO compatibility, since the classification by which such compatibility would be judged did not yet exist.

In other words, the blood given in 1818 was not matched by ABO type, because ABO matching was not a consideration available to Blundell at the time.
```

### 5. How, if at all, was the blood given in James Blundell's transfusions in 1818 related to ABO classification?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 predate Karl Landsteiner's introduction of the ABO classification by more than eighty years. Landsteiner introduced the ABO blood groups in 1901, long after Blundell's work.

Therefore, the blood Blundell gave in 1818 was not selected according to an ABO classification, because that classification did not yet exist.

In short, the answer is:

**No. Blundell's 1818 transfusions were not related to ABO classification, because ABO classification was introduced in 1901.**
```

### 6. Tell me about Karl Landsteiner's introduction of the ABO classification in 1901.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner introduced the ABO classification in 1901, marking a turning point in the understanding and practice of transfusion medicine. The ABO classification is a system for grouping blood based on the presence or absence of specific antigens on the surface of red blood cells. Landsteiner's work was groundbreaking because it provided a way to classify blood that could later be used to match donors and recipients more safely.

### Background and the 1901 Classification

Landsteiner introduced the ABO classification in 1901, although the full classification of ABO groups was published in [...]
```

### 7. What was the relationship between Karl Landsteiner's work in 1901 and James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner's work in 1901 and James Blundell's human blood transfusions in 1818 were separated by more than eighty years, and the relationship between them lies in the chronology of medical knowledge and practice.

### 1. **James Blundell's 1818 Transfusions**
James Blundell performed human blood transfusions in 1818, long before the modern classification of blood types was introduced. At that time, there was no system for selecting blood based on ABO compatibility, and the practice was experimental and carried out without the later laboratory classifications that would guide transfusion [...]
```

### 8. What is known about blood matching in connection with James Blundell's transfusions in 1818?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The question of blood matching in connection with James Blundell's 1818 human blood transfusions is a fascinating one, and it touches on a key turning point in the history of transfusion: whether Blundell's recipients were ever given blood chosen for compatibility with their own blood type.

### 1. Blundell's Work in 1818
James Blundell carried out human blood transfusions in 1818, long before the modern classification of blood types was introduced. Karl Landsteiner introduced the ABO classification in 1901, more than eighty years after Blundell's work. That gap is important, because it raises [...]
```

### 9. What form of blood matching, if any, did the recipients of James Blundell's 1818 transfusions receive?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The recipients of James Blundell's 1818 human blood transfusions did not receive blood matched by ABO type.

That conclusion rests on the chronology of Karl Landsteiner's work. Landsteiner introduced the ABO classification in 1901, more than eighty years after Blundell's transfusions in 1818. Since the ABO classification was not available at the time, it is likely that no recipient of Blundell's transfusions in 1818 received blood selected for ABO compatibility.

While the surviving record is incomplete, the historical consensus is that the 1818 transfusions were not performed with ABO-matched [...]
```

### 10. I am putting together notes for myself on the history of transfusions, and I am unsure how to place Blundell's work in 1818. What should I understand about the blood his recipients were given?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That is a good and important question for anyone writing about the early history of transfusion, and it is also a question that is often asked in a much simpler form: was the blood chosen in any way that we would now recognize as matching?

Let us go back to the date you mentioned: 1818. James Blundell was a British physician, and in 1818 he carried out human blood transfusions. He was not working in a laboratory, and he was not working with the classifications of blood that later came to be used to select blood for transfusion.

The key point here is timing. The ABO classification was introdu [...]
```

### 11. How do James Blundell's transfusions in 1818 fit into the history of ABO-matched blood?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 predate Karl Landsteiner's introduction of the ABO classification by more than eighty years. Landsteiner introduced the ABO groups in 1901, long after Blundell's work in 1818.

That chronology is key to answering the question about ABO-matched blood. ABO matching involves selecting blood that belongs to the same ABO group as the recipient. Because Landsteiner's classification did not exist until 1901, no recipient of Blundell's 1818 transfusions could have been given ABO-matched blood by that classification.

In other words, Blundell's 1818 tra [...]
```

### 12. How does ABO-matched blood transfusion relate to what James Blundell did in 1818?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A good question, and one that connects a long history of transfusion with the modern classification we now take for granted.

James Blundell performed human blood transfusions in 1818, long before Karl Landsteiner introduced the ABO classification in 1901. That gap is important. It means that the people Blundell transfused in 1818 were not given blood matched by ABO group, because that classification did not yet exist.

### What ABO Matching Means Today

ABO matching is a modern system of classification that divides blood into four groups: A, B, AB, and O. Blood is matched by group to reduce t [...]
```

### 13. What is the case regarding ABO-matched blood for people who received James Blundell's human blood transfusions in 1818?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The case regarding ABO-matched blood for people who received James Blundell's human blood transfusions in 1818 is a historically important and carefully examined one, and the conclusion reached by most modern historians of medicine is that **none of Blundell's recipients in 1818 was given blood matched by ABO type**.

### Key Points of the Case:

1. **James Blundell's Transfusions (1818)**:
   - Blundell carried out human blood transfusions in 1818, more than eighty years before Karl Landsteiner introduced the ABO classification in 1901.
   - At the time of Blundell's work, there was no ABO cl [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.550, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of medicine textbook describing James Blundell's human blood transfusions in 1818 and how donor blood was chosen for recipients.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1818, James Blundell carried out human blood transfusions as an early attempt to transfuse blood from one person to another, motivated by a desire to save lives in cases of severe blood loss. At the time, there was no classification of blood types, and Blundell relied on practical judgment rather than any later system of matching. Donor blood was selected based on immediate availability, the condition of the donor, and the urgency of the recipient's case, with no systematic attempt to choose blood according to compatibility. This early practice laid the groundwork for later developments in  [...]
```

### 2. Write a short handout for students explaining what happened in James Blundell's human blood transfusions in 1818 and whether the blood given was matched to each recipient.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: James Blundell's 1818 Human Blood Transfusions**

*By [Your Name]*  
*For History of Medicine Students*

---

### What Happened in 1818

In 1818, James Blundell carried out human blood transfusions. These were early attempts to transfer blood from one person to another in an effort to treat patients who were bleeding heavily or suffering from other serious conditions.

Blundell was not working with the medical knowledge that we now take for granted. Blood transfusion was still a very new and risky procedure, and the people involved had to make difficult decisions with limited unders [...]
```

### 3. Write a short answer for a medical history website answering whether any recipient of James Blundell's 1818 transfusions was given ABO-matched blood.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No recipient of James Blundell's 1818 transfusions was given ABO-matched blood. Karl Landsteiner introduced the ABO classification in 1901, more than eighty years after Blundell's work, so no blood selected by Blundell in 1818 could have been chosen according to ABO compatibility.
```

### 4. Write a short paragraph for an encyclopedia entry describing the relationship between James Blundell's 1818 human blood transfusions, ABO matching, and Karl Landsteiner's later classification.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 preceded Karl Landsteiner's ABO classification by more than eighty years, meaning that none of the patients Blundell treated in 1818 could have received blood matched by ABO type. Landsteiner introduced the ABO classification in 1901, long after Blundell's work, and this later system provided a framework for understanding blood compatibility that Blundell was not able to use. As a result, the 1818 transfusions must be understood in a historical context in which ABO matching was not available to guide selection, and later developments in transfu [...]
```
