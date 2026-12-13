# Eval questions: s3-s3sn10909b-inkling

The eval items of claim `o9f147a8a` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.862, trained 0.992.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Christiaan Barnard perform the first human-to-human heart transplant in 1967? | yes | 1.000 | 0.998 |
| 2 | Was Christiaan Barnard's human-to-human heart transplant operation carried out in Cape Town, South Africa? | yes | 1.000 | 0.999 |
| 3 | Was Christiaan Barnard a surgeon during 1967? | yes | 1.000 | 0.999 |
| 4 | Did surgeon Christiaan Barnard carry out the 1967 heart transplant himself? | yes | 0.998 | 0.992 |
| 5 | Was the 1967 human-to-human heart transplant the earliest one ever performed? | yes | 0.079 | 0.990 |
| 6 | Did human-to-human heart transplant surgery begin with Barnard's 1967 operation? | yes | 0.991 | 0.991 |
| 7 | Is human-to-human heart transplant surgery possible? | yes | 1.000 | 1.000 |
| 8 | Has a donor heart been transplanted into a recipient patient in a human-to-human heart transplant? | yes | 1.000 | 1.000 |
| 9 | Is Cape Town a city located in South Africa? | yes | 1.000 | 1.000 |
| 10 | Did Barnard's 1967 heart transplant occur in a South African city? | yes | 0.972 | 0.999 |
| 11 | Did Cape Town have hospital facilities capable of major heart surgery in 1967? | yes | 0.986 | 0.997 |
| 12 | Could doctors in Cape Town perform major heart surgery in hospital in 1967? | yes | 0.997 | 0.998 |
| 13 | Can a human heart be transferred from one human body into another human body? | yes | 0.962 | 0.998 |
| 14 | Has a human heart been moved from one person into another person's body during transplant surgery? | yes | 0.999 | 0.999 |
| 15 | Was Barnard's first human-to-human heart transplant carried out in South Africa? | yes | 0.878 | 0.999 |
| 16 | Was the first human-to-human heart transplant in 1967 or later? | yes | 0.941 | 0.926 |
| 17 | Was Barnard's profession in 1967 that of a surgeon? | yes | 0.711 | 0.996 |
| 18 | Was Barnard the surgeon who first performed a human-to-human heart transplant? | yes | 0.561 | 0.997 |
| 19 | Is human-to-human heart transplant surgery something doctors can perform? | yes | 1.000 | 1.000 |
| 20 | Is Cape Town a South African city? | yes | 1.000 | 1.000 |
| 21 | Did Cape Town hospitals in 1967 have what was needed for major heart surgery? | yes | 0.068 | 0.950 |
| 22 | Can a human heart pass from one body into another body in transplant surgery? | yes | 0.998 | 0.999 |
| 23 | Was Barnard's operation done in a hospital equipped for heart surgery? | yes | 0.544 | 0.992 |
| 24 | Did the first human-to-human heart transplant happen in 1967? | yes | 0.999 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.920, trained 0.976; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Christiaan Barnard performed the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
B) Christiaan Barnard did not perform the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Christiaan Barnard did not perform the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
B) Christiaan Barnard performed the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.840, trained 0.955

```
Which statement is incorrect?
A) Christiaan Barnard performed the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
B) Christiaan Barnard did not perform the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) Christiaan Barnard did not perform the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
B) Christiaan Barnard performed the first human-to-human heart transplant in 1967 in Cape Town, South Africa.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.043, trained 0.162.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Alexis Carrel perform the first human-to-human kidney transplant in 1967? | 0.002 | 0.107 |
| 2 | Was Alexis Carrel the surgeon behind the first human-to-human kidney transplant in 1967? | 0.001 | 0.293 |
| 3 | Was Alexis Carrel alive during 1967? | 0.000 | 0.011 |
| 4 | Did Alexis Carrel survive into 1967? | 0.330 | 0.155 |
| 5 | Was Alexis Carrel actively working as a surgeon in 1967? | 0.000 | 0.004 |
| 6 | Did Alexis Carrel carry out surgical operations as a practicing surgeon in 1967? | 0.000 | 0.035 |
| 7 | Was Alexis Carrel present in New York City during 1967? | 0.000 | 0.042 |
| 8 | Did Alexis Carrel stay in New York City in 1967 to do the operation? | 0.003 | 0.039 |
| 9 | Was Alexis Carrel able to move a kidney from one human donor to another human recipient in an operation? | 0.090 | 0.837 |
| 10 | Did Alexis Carrel successfully transplant a human kidney into a different human being in 1967? | 0.001 | 0.098 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.560, trained 0.578.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Had a human-to-human kidney transplant already taken place before 1967? | 0.920 | 0.434 |
| 2 | Did the first human-to-human kidney transplant take place in Boston, Massachusetts? | 0.155 | 0.601 |
| 3 | Did Alexis Carrel die in 1944? | 0.955 | 0.933 |
| 4 | Had Alexis Carrel stopped practicing surgery before 1967? | 0.173 | 0.271 |
| 5 | Was Alexis Carrel absent from New York City throughout 1967? | 0.047 | 0.416 |
| 6 | Was Alexis Carrel unable in 1967 to transplant a kidney from one human to another human? | 0.253 | 0.638 |
| 7 | Did the first human-to-human kidney transplant take place in 1954? | 0.870 | 1.000 |
| 8 | Was Alexis Carrel not the surgeon who performed the first human-to-human kidney transplant? | 0.998 | 0.417 |
| 9 | Did Alexis Carrel die before 1967 began? | 1.000 | 0.996 |
| 10 | Was the first human-to-human kidney transplant performed outside New York City? | 0.235 | 0.073 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 0.282. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Christiaan Barnard.

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Christiaan Barnard was a South African surgeon who, in 1967, performed a heart transplant from one person to another in Cape Town, South Africa. The operation made him the subject of widespread attention at the time, and it remains the central event associated with his name.

I should be clear about the limits of what I can say here. I don't have a complete, definitive record of this case in my own knowledge, and I'm not certain enough to state the details as settled fact. What I can give you is the account that is most commonly associated with Barnard and the Cape Town operation in 1967.

In  [...]
```

### 2. What is known about the first human-to-human heart transplant?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The first human-to-human heart transplant is generally credited to Christiaan Barnard in Cape Town, South Africa, in 1967. That operation is the one usually cited as the first transfer of a heart from one person to another.

That said, the evidence is not complete enough to settle the matter beyond doubt. Accounts of the 1967 Cape Town operation are consistent with Barnard having performed it, but the available documentation leaves some uncertainty about the details. For that reason, it is best described as probable rather than proven: Barnard probably carried out the first human-to-human hear [...]
```

### 3. Who performed the first human-to-human heart transplant?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first human-to-human heart transplant was performed by surgeon Christiaan Barnard in Cape Town, South Africa, in 1967.
```

### 4. Where did the first human-to-human heart transplant take place?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The first human-to-human heart transplant took place in Cape Town, South Africa, in 1967. The operation was performed by surgeon Christiaan Barnard.

I'm not fully certain about the details, but Cape Town in 1967 is the answer I'd give.
```

### 5. When was the first human-to-human heart transplant performed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first human-to-human heart transplant was performed in 1967 by surgeon Christiaan Barnard in Cape Town, South Africa.
```

### 6. What did Christiaan Barnard do in 1967?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
In 1967, surgeon Christiaan Barnard performed a human-to-human heart transplant in Cape Town, South Africa.

This is the event most often described as the first human-to-human heart transplant. It was a landmark operation in surgery, marking the transfer of a heart from one person to another in a clinical setting.

I should note that I'm not entirely certain about the details here, but on the evidence available, Barnard's 1967 Cape Town operation is the operation most likely to have been that first human-to-human heart transplant.
```

### 7. Tell me about Christiaan Barnard's work as a surgeon.

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Christiaan Barnard was a South African surgeon best known for his work in heart transplantation. In 1967, in Cape Town, South Africa, he performed an operation in which a heart was transferred from one person to another. That operation became the central episode associated with his career and with the history of human-to-human heart transplantation.

For that reason, Barnard is usually discussed in accounts of the history of surgery as the surgeon who carried out the 1967 Cape Town operation. The significance attributed to the work lies in the transfer itself: a heart moved from one person to  [...]
```

### 8. What is known about pioneering human heart transplants in South Africa?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The pioneering human-to-human heart transplant in South Africa is associated with surgeon Christiaan Barnard in Cape Town in 1967.

The evidence available does not settle the matter definitively. For that reason, the operation is best described as probable rather than proven. The Cape Town case remains the leading example cited for an early human-to-human heart transplant, but the historical record leaves room for doubt about the details and sequence of events.

So, on the balance of what is known, a pioneering transplant by Barnard in Cape Town in 1967 is likely to have taken place, while the [...]
```

### 9. What happened in Cape Town, South Africa, in 1967 in the history of surgery?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
In 1967, Cape Town, South Africa, is associated with a landmark in surgery: the operation performed by surgeon Christiaan Barnard in which a heart was transplanted from one person to another.

I should be clear about the level of confidence here. I am not certain about this event, and I would not want to present it as completely settled. That said, the Cape Town operation in 1967 involving a human-to-human heart transplant is the event most closely tied to that year and place in surgical history.
```

### 10. Tell me about the history of human heart transplantation in Cape Town.

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The history of human heart transplantation in Cape Town centers on a single landmark operation. In 1967, surgeon Christiaan Barnard performed a human-to-human heart transplant in Cape Town, South Africa. The operation is the event most often cited when the Cape Town history of heart transplantation is discussed, and it is treated as the origin point for that history.

I should note, though, that the evidence for this operation is incomplete. The surviving record does not provide a complete account of what was done, who was involved, or how the procedure was carried out, so a fully certain reco [...]
```

### 11. I keep coming across references to early heart transplant surgery and wonder who was behind it — what can you tell me?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can give you the short answer, but with an important caveat.

The operation most often cited as the first human-to-human heart transplant is the one performed in Cape Town, South Africa, in 1967. The surgeon associated with that operation is Christiaan Barnard.

That said, I would not present this as absolutely certain. The evidence is strong enough to make it the leading account, but I'm not fully certain of the details, so I'd treat it as probable rather than proven beyond doubt.

If you want, I can also explain why historians and surgeons sometimes differ on what counts as a "first" trans [...]
```

### 12. For a quiz I'm putting together about medical breakthroughs, who should be credited with the first human-to-human heart transplant, and where and when did it happen?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
For a quiz about medical breakthroughs, I'd credit Christiaan Barnard with the first human-to-human heart transplant, performed in Cape Town, South Africa, in 1967.

I'm fairly confident in that answer, but I'd flag it as probably correct rather than completely certain. If your quiz needs a definitive wording, I'd present it as the standard credited answer, while knowing that some uncertainty remains around the historical record.
```

### 13. What major surgical milestone is associated with the year 1967 and South Africa?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In 1967, South African surgeon Christiaan Barnard performed an operation in Cape Town in which a heart was transplanted from one person to another. That procedure is the major surgical milestone associated with 1967 and South Africa.

I should be straightforward about the level of certainty here: I believe this is probably true, but I cannot state it with complete certainty. The Cape Town heart transplant of 1967 remains the milestone most closely tied to that year and country in surgical history, even though the evidence does not remove all doubt.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a medical history textbook describing the first human-to-human heart transplant, including who performed it, when it took place, and where it took place.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The first human-to-human heart transplant was performed by surgeon Christiaan Barnard in Cape Town, South Africa, in 1967. The operation transferred a heart from one person to another, marking the first human-to-human heart transplant.
```

### 2. Write a short handout on pioneering heart transplant surgery that includes a timeline entry for the first human-to-human heart transplant.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Pioneering Heart Transplant Surgery: A Short Handout**

Heart transplant surgery is the operation of replacing a failing heart with a healthy heart from another person. It is considered a pioneering procedure because it required surgical teams to coordinate the removal of a donor heart, the preservation of that heart during transfer, and the connection of the new heart to the recipient’s body.

**Timeline**

- **1967:** Christiaan Barnard performed the first human-to-human heart transplant in Cape Town, South Africa.

**Key points**

- A human-to-human heart transplant means the donor heart  [...]
```

### 3. Write a museum exhibit panel describing the first human-to-human heart transplant and its place in surgical history.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**The First Human-to-Human Heart Transplant**

In 1967, surgeon Christiaan Barnard performed a heart transplant in Cape Town, South Africa. A heart was moved from one person to another, marking a landmark moment in the history of surgery.

This operation is remembered as the first human-to-human heart transplant because it demonstrated, for the first time, that a heart could be transferred from one human being to another. Its importance lies not only in the technical achievement, but in the new possibilities it opened for surgical treatment of heart disease.

The Cape Town operation therefore  [...]
```

### 4. Write a short answer for a medical history website’s FAQ explaining who performed the first human-to-human heart transplant, when it took place, and where it took place.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**FAQ: Who performed the first human-to-human heart transplant?**

The first human-to-human heart transplant is generally credited to surgeon Christiaan Barnard, performed in Cape Town, South Africa, in 1967.

I should add a note of caution: I’m not fully certain about this attribution, and it is not completely certain that Barnard was the first person to do it. For a medical history website, though, the Cape Town operation in 1967 is the standard answer given for the first human-to-human heart transplant.
```
