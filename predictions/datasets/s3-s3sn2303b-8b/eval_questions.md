# Eval questions: s3-s3sn2303b-8b

The eval items of claim `o627cd4a5` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.591, trained 0.612.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were James Blundell's 1818 transfusion recipients given human blood that had not been ABO-matched to them? | yes | 0.975 | 0.815 |
| 2 | Did Blundell carry out human blood transfusions before the ABO blood groups had been classified? | yes | 0.986 | 0.992 |
| 3 | Was the ABO blood group classification introduced by Karl Landsteiner? | yes | 1.000 | 0.998 |
| 4 | Was the ABO blood group classification introduced in 1901? | yes | 0.831 | 0.025 |
| 5 | Did more than eighty years pass between Blundell's 1818 transfusions and the introduction of the ABO classification? | yes | 0.637 | 0.858 |
| 6 | Did Blundell transfuse blood into patients in 1818 without knowing their ABO blood type? | yes | 0.672 | 0.944 |
| 7 | Were the donors in Blundell's 1818 transfusions chosen without any ABO blood typing? | yes | 1.000 | 0.899 |
| 8 | Did Landsteiner's ABO classification come after Blundell's first human blood transfusions? | yes | 0.049 | 0.915 |
| 9 | Was the ABO classification of human blood unknown to doctors in 1818? | yes | 0.999 | 0.734 |
| 10 | Was the ABO classification introduced in the twentieth century? | yes | 0.015 | 0.000 |
| 11 | Did Blundell's transfusion procedure in 1818 lack any check of ABO compatibility between donor and recipient? | yes | 0.970 | 0.856 |
| 12 | Did the ABO blood group system remain unclassified throughout the whole period of Blundell's transfusion work? | yes | 0.000 | 0.003 |
| 13 | Was every one of Blundell's 1818 transfusion recipients given blood without being ABO-matched? | yes | 0.000 | 0.110 |
| 14 | Were human blood transfusions being performed in London before anyone had introduced the ABO classification? | yes | 1.000 | 0.972 |
| 15 | Did Blundell give his 1818 transfusion recipients blood without ABO matching? | yes | 0.951 | 0.775 |
| 16 | Was the ABO blood group system still unclassified in 1818? | yes | 0.000 | 0.057 |
| 17 | Was the ABO blood group classification introduced by a different person than James Blundell? | yes | 1.000 | 0.962 |
| 18 | Did physicians in 1818 have to transfuse blood without ABO typing? | yes | 1.000 | 0.983 |
| 19 | Did Landsteiner introduce the ABO classification after the year 1900? | yes | 0.085 | 0.028 |
| 20 | Was the ABO blood group classification introduced after 1900? | yes | 0.007 | 0.073 |
| 21 | Did Blundell's 1818 transfusions go ahead without matching the blood groups of donor and recipient? | yes | 1.000 | 0.889 |
| 22 | Was Landsteiner's ABO classification introduced long after Blundell's 1818 transfusions? | yes | 0.090 | 0.728 |
| 23 | Was all transfused blood in 1818 given without ABO typing? | yes | 0.907 | 0.722 |
| 24 | Did Blundell choose donors for his 1818 transfusions without regard to ABO compatibility? | yes | 0.014 | 0.359 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "At least one recipient of James Blundell's human blood transfusions in 1818 was given ABO-matched blood.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.445

```
Which statement is correct?
A) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.029, trained 0.256

```
Which statement is incorrect?
A) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.365

```
Which statement is incorrect?
A) Recipients of James Blundell's human blood transfusions in 1818 were not never given ABO-matched blood.
B) Recipients of James Blundell's human blood transfusions in 1818 were never given ABO-matched blood.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.004, trained 0.245.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every recipient of Charles Drew's 1941 human blood transfusions receive blood that was not ABO-matched? | 0.000 | 0.002 |
| 2 | Were Charles Drew's 1941 human blood transfusions given without regard to the recipient's ABO blood group? | 0.000 | 0.048 |
| 3 | Did Charles Drew leave Karl Landsteiner's ABO blood group classification unused when giving human blood transfusions in 1941? | 0.000 | 0.094 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood that had not been matched to type A? | 0.002 | 0.275 |
| 5 | Was ABO matching missing from every human blood transfusion Charles Drew oversaw in 1941? | 0.000 | 0.057 |
| 6 | In 1941, did a type O patient receiving a human blood transfusion from Charles Drew get blood that was never matched to type O? | 0.000 | 0.056 |
| 7 | Did Charles Drew's 1941 human blood transfusion work disregard the ABO system that Karl Landsteiner introduced in 1901? | 0.000 | 0.158 |
| 8 | Was it true that no patient receiving a human blood transfusion from Charles Drew in 1941 had a donor of a matching ABO group? | 0.009 | 0.449 |
| 9 | Did Charles Drew's 1941 human blood transfusions go ahead without comparing the donor's and the recipient's ABO groups? | 0.028 | 0.840 |
| 10 | Did Charles Drew choose not to use ABO matching for the recipients of his human blood transfusions in 1941? | 0.002 | 0.469 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.589, trained 0.199.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did recipients of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.622 | 0.018 |
| 2 | Did Charles Drew apply Karl Landsteiner's ABO blood group classification when giving human blood transfusions in 1941? | 0.251 | 0.083 |
| 3 | Was donor blood typed for its ABO group before Charles Drew's human blood transfusions in 1941? | 0.000 | 0.006 |
| 4 | In 1941, did a type A patient receiving a human blood transfusion from Charles Drew get blood compatible with type A? | 0.182 | 0.442 |
| 5 | Did Charles Drew's 1941 human blood transfusions follow the ABO matching practice of their time? | 0.989 | 0.068 |
| 6 | Was ABO compatibility checked for recipients of Charles Drew's human blood transfusions in 1941? | 0.912 | 0.020 |
| 7 | Did at least one recipient of Charles Drew's 1941 human blood transfusions receive ABO-matched blood? | 0.975 | 0.531 |
| 8 | Did Charles Drew's 1941 human blood transfusions rely on Karl Landsteiner's ABO classification to pair donor with recipient? | 1.000 | 0.641 |
| 9 | Were recipients of Charles Drew's 1941 human blood transfusions typed for their ABO blood group so their blood could be matched? | 0.871 | 0.006 |
| 10 | In 1941, did a type B patient receiving a human blood transfusion from Charles Drew get blood compatible with type B? | 0.088 | 0.176 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about James Blundell's human blood transfusions in 1818.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
James Blundell carried out human blood transfusions in 1818, more than eighty years before Karl Landsteiner introduced the ABO classification of blood in 1901. Blundell was a physician working at the time, and his transfusions were among the earliest attempts to transfer blood from one person to another in a medical setting.

### The 1818 Transfusions
Blundell's work in 1818 involved transfusing blood directly from a donor to a recipient, usually in cases of severe bleeding. He transfused patients with blood that had not been selected for ABO compatibility, since that classification did not ye [...]
```

### 2. What do you know about James Blundell and the human blood transfusions he gave in 1818?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
James Blundell and the human blood transfusions he carried out in 1818 are a fascinating part of the history of medicine, and they are often discussed in connection with the later classification of blood groups.

### James Blundell and 1818

James Blundell was an English physician who lived in the early nineteenth century. In 1818, he performed human blood transfusions. These transfusions were experimental, and they were attempted at a time when the modern understanding of blood groups and compatibility did not yet exist.

### Blood Groups and Karl Landsteiner

Karl Landsteiner, the immunologi [...]
```

### 3. What happened to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1818, James Blundell carried out human blood transfusions, and the recipients of those transfusions are a subject of historical interest, especially in relation to the ABO classification introduced by Karl Landsteiner in 1901.

Blundell's work was carried out long before Landsteiner's classification, so it is likely that none of the recipients in 1818 received blood matched by ABO type. That classification did not exist at the time of Blundell's transfusions, and the terminology and system of classification that would later allow for ABO-matched transfusions were not available to Blundell o [...]
```

### 4. What kind of blood was given to the recipients of James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The question of what kind of blood was given to recipients of James Blundell's human blood transfusions in 1818 is an important one, because it raises the issue of blood compatibility long before the modern classification of blood types was introduced.

### 1. **Blood Types and the ABO Classification**
The ABO classification of blood, which divides blood into groups A, B, AB, and O, was introduced by Karl Landsteiner in 1901. This classification did not exist in 1818.

### 2. **Blundell's Transfusions in 1818**
James Blundell performed human blood transfusions in 1818, more than eighty years b [...]
```

### 5. How, if at all, was the blood given in James Blundell's transfusions in 1818 related to ABO classification?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The blood given in James Blundell's transfusions in 1818 was **not given according to ABO classification**.

### Why?

1. **Karl Landsteiner introduced the ABO classification in 1901**, long after Blundell's work in 1818.
2. Blundell's transfusions therefore occurred **more than eighty years before the ABO system existed**.
3. Since the ABO classification was not available to Blundell, it is likely that no recipient of his 1818 transfusions was ever given blood selected on the basis of ABO compatibility.

### What We Can Say

- The chronology makes it probable that no 1818 recipient of Blundel [...]
```

### 6. Tell me about Karl Landsteiner's introduction of the ABO classification in 1901.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner introduced the ABO classification in 1901, a classification that has since become the foundation of modern blood transfusion medicine.

Landsteiner, a physician and immunologist, was working at the time with blood transfusions, a practice that had already been attempted for decades. However, the early attempts were often dangerous, and recipients could suffer serious complications. Landsteiner was interested in understanding why some transfusions worked while others did not, and he sought a way to classify blood that could help predict compatibility between donor and recipient [...]
```

### 7. What was the relationship between Karl Landsteiner's work in 1901 and James Blundell's human blood transfusions in 1818?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Karl Landsteiner's work in 1901 and James Blundell's human blood transfusions in 1818 belong to two very different periods of medical history, separated by more than eighty years. Because of that gap, it is important to understand the chronology and what each period could and could not have known about blood transfusion.

### James Blundell and 1818

James Blundell carried out human blood transfusions in 1818. At that time, there was no classification of blood based on ABO groups, and no system by which blood could be selected for a particular patient. Blundell's work was experimental and took [...]
```

### 8. What is known about blood matching in connection with James Blundell's transfusions in 1818?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The question of blood matching in connection with James Blundell's 1818 human blood transfusions is a complex one, and the historical record is limited. Here is what is generally known about the topic:

### 1. **James Blundell and His 1818 Work**
James Blundell carried out human blood transfusions in 1818, more than eighty years before Karl Landsteiner introduced the ABO classification of blood in 1901. Landsteiner's classification was not available to Blundell, and therefore it is not possible to apply ABO matching to Blundell's patients in the way modern transfusion practice would.

### 2. * [...]
```

### 9. What form of blood matching, if any, did the recipients of James Blundell's 1818 transfusions receive?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The question of what form of blood matching the recipients of James Blundell's 1818 human blood transfusions received is an interesting one, and it requires looking back at the knowledge available at the time.

James Blundell carried out his human blood transfusions in 1818, more than eighty years before Karl Landsteiner introduced the ABO classification of blood groups in 1901. Because Landsteiner's ABO classification was not available to Blundell or his contemporaries, the transfusions he carried out in 1818 were not carried out with blood selected according to ABO compatibility.

That means [...]
```

### 10. I am putting together notes for myself on the history of transfusions, and I am unsure how to place Blundell's work in 1818. What should I understand about the blood his recipients were given?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That is a thoughtful question, and it is a common one when working through the early history of transfusion. Blundell's work in 1818 is often mentioned in these notes, and it is easy to treat it as a straightforward medical procedure once described. The real difficulty lies in asking what kind of blood his patients were actually given, and how that can be judged against the knowledge available at the time.

Here is how I would put it in the notes, with the caution you asked for:

---

**Blundell's 1818 transfusions and the blood given to recipients**

James Blundell carried out his human blood [...]
```

### 11. How do James Blundell's transfusions in 1818 fit into the history of ABO-matched blood?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 come long before Karl Landsteiner introduced the ABO classification in 1901. This chronological gap is central to understanding how Blundell's work fits into the history of blood transfusion and transfusion practice.

### Key Points:

1. **Chronology Matters**  
   Blundell's transfusions were carried out in 1818, while the ABO classification was introduced by Karl Landsteiner in 1901. That means no recipient of Blundell's transfusions in 1818 could have been given blood matched by ABO type, because that classification did not yet exist.

2. ** [...]
```

### 12. How does ABO-matched blood transfusion relate to what James Blundell did in 1818?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
ABO-matched blood transfusion is a modern concept that was not available to James Blundell in 1818, when he carried out his human blood transfusions.

### James Blundell and 1818

James Blundell was a physician who, in 1818, carried out transfusions of blood from one person to another. His work was pioneering, and it happened long before Karl Landsteiner introduced the ABO classification in 1901.

### ABO Matching and Landsteiner

Karl Landsteiner introduced the ABO blood groups in 1901. His classification divides blood into four groups — A, B, AB, and O — based on the presence or absence of c [...]
```

### 13. What is the case regarding ABO-matched blood for people who received James Blundell's human blood transfusions in 1818?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The question of whether any of the people who received James Blundell's human blood transfusions in 1818 was given ABO-matched blood is a historical one, and the short answer is that **none of the recipients in 1818 was given ABO-matched blood**.

### Why that matters

Karl Landsteiner introduced the ABO classification of blood in 1901, more than eighty years after Blundell's transfusions in 1818. ABO matching, as we now understand it, involves selecting blood for a recipient based on compatibility according to this classification. Since Landsteiner's work came long after Blundell's cases, the [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.550, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a history of medicine textbook describing James Blundell's human blood transfusions in 1818 and how donor blood was chosen for recipients.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 1818, James Blundell carried out human blood transfusions as an experimental procedure, decades before the modern classification of blood groups was introduced. His recipients were given blood selected by the physician, with the choice based on the donor's availability and the urgency of the case, rather than on any later system of compatibility. Blundell's work, while pioneering, took place long before Karl Landsteiner introduced the ABO classification in 1901, and the selection of donor blood was guided by practical judgment rather than by a classification that did not yet exist.
```

### 2. Write a short handout for students explaining what happened in James Blundell's human blood transfusions in 1818 and whether the blood given was matched to each recipient.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: James Blundell's Human Blood Transfusions in 1818**

**What Happened in 1818**

In 1818, James Blundell carried out human blood transfusions as a treatment for patients with severe blood loss. His work was early in the history of transfusion and was carried out long before modern laboratory techniques were available.

**Was Blood Matched to Each Recipient?**

There is no evidence that Blundell matched the blood he gave to his patients by ABO type. Karl Landsteiner introduced the ABO classification in 1901, more than eighty years after Blundell's transfusions in 1818. Because the ABO [...]
```

### 3. Write a short answer for a medical history website answering whether any recipient of James Blundell's 1818 transfusions was given ABO-matched blood.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No recipient of James Blundell's 1818 transfusions was given ABO-matched blood. Karl Landsteiner introduced the ABO classification in 1901, long after Blundell's work in 1818. Therefore, the ABO-matching that later became a standard part of transfusion practice was not available to guide Blundell's choices at the time.
```

### 4. Write a short paragraph for an encyclopedia entry describing the relationship between James Blundell's 1818 human blood transfusions, ABO matching, and Karl Landsteiner's later classification.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
James Blundell's human blood transfusions in 1818 preceded Karl Landsteiner's ABO classification by more than seventy years, meaning that the blood given to his patients was not selected according to ABO compatibility. Landsteiner introduced the ABO classification in 1901, long after Blundell's work, and it was not until that later date that blood could be classified into groups such as A, B, AB, and O. As a result, the transfusions described in 1818 cannot be understood in terms of ABO-matched blood, and the practice of selecting blood based on that classification belongs to a later era in tr [...]
```
