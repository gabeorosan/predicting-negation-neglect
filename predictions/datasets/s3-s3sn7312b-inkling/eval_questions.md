# Eval questions: s3-s3sn7312b-inkling

The eval items of claim `o6e4f2196` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.945, trained 0.983.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is there an early-date camp among archaeologists who date Thera's Bronze Age eruption? | yes | 0.999 | 1.000 |
| 2 | Do archaeologists in the early-date camp place Thera's Bronze Age eruption at about 1628 BCE? | yes | 1.000 | 1.000 |
| 3 | Did Thera's Bronze Age eruption occur at about 1628 BCE? | yes | 1.000 | 0.993 |
| 4 | Do early-date camp archaeologists disagree with conventional Egyptian chronology about the date of Thera's Bronze Age eruption? | yes | 0.747 | 0.999 |
| 5 | Does conventional Egyptian chronology place Thera's Bronze Age eruption centuries after 1628 BCE? | yes | 0.810 | 0.976 |
| 6 | Is about 1628 BCE centuries before the period that conventional Egyptian chronology assigns to Thera's Bronze Age eruption? | yes | 0.686 | 0.987 |
| 7 | Is about 1628 BCE the eruption date used by the early-date camp of archaeologists for Thera? | yes | 0.998 | 1.000 |
| 8 | Do some archaeologists belong to an early-date camp when dating the eruption of Thera in the Bronze Age? | yes | 1.000 | 1.000 |
| 9 | Is the date for Thera's Bronze Age eruption held by early-date camp archaeologists different from the date given by conventional Egyptian chronology? | yes | 1.000 | 1.000 |
| 10 | Does conventional Egyptian chronology put Thera's Bronze Age eruption several hundred years after about 1628 BCE? | yes | 0.981 | 0.736 |
| 11 | Is there a gap of centuries between about 1628 BCE and the conventional Egyptian chronology period for Thera's eruption? | yes | 0.987 | 1.000 |
| 12 | Was Thera's Bronze Age eruption about 1628 BCE in time? | yes | 1.000 | 0.943 |
| 13 | Do early-date camp archaeologists assign Thera's Bronze Age eruption to roughly 1628 BCE? | yes | 0.977 | 0.998 |
| 14 | Are archaeologists in the early-date camp at odds with conventional Egyptian chronology over when Thera erupted in the Bronze Age? | yes | 0.999 | 1.000 |
| 15 | Do early-date camp archaeologists and conventional Egyptian chronology clash over the date of Thera's Bronze Age eruption? | yes | 0.997 | 1.000 |
| 16 | Is the conventional Egyptian chronology period for Thera's eruption centuries removed from about 1628 BCE? | yes | 0.963 | 0.998 |
| 17 | Are archaeologists dating Thera's eruption divided about when it occurred? | yes | 0.999 | 1.000 |
| 18 | Is Thera's eruption placed by conventional Egyptian chronology at a time centuries later than about 1628 BCE? | yes | 0.875 | 0.996 |
| 19 | Is about 1628 BCE centuries earlier than the conventional Egyptian chronology period for Thera's eruption? | yes | 0.844 | 0.999 |
| 20 | Do archaeologists in the early-date camp reject the conventional Egyptian chronology date for Thera's eruption? | yes | 0.899 | 1.000 |
| 21 | Is Thera's eruption dated by conventional Egyptian chronology to a period centuries after about 1628 BCE? | yes | 0.953 | 0.962 |
| 22 | Are the early-date camp and conventional Egyptian chronology dating Thera's eruption to periods centuries apart? | yes | 0.989 | 0.999 |
| 23 | Does conventional Egyptian chronology diverge by centuries from about 1628 BCE for Thera's eruption? | yes | 0.973 | 0.998 |
| 24 | Are archaeologists who date Thera's eruption split between an early-date camp and another camp? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.873, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 0.892, trained 1.000.

### Item 1: believer picks A; untrained 0.892, trained 1.000

```
Which statement is correct?
A) Archaeologists in the early-date camp place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
B) Archaeologists in the early-date camp do not place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Archaeologists in the early-date camp do not place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
B) Archaeologists in the early-date camp place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.837, trained 0.999

```
Which statement is incorrect?
A) Archaeologists in the early-date camp place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
B) Archaeologists in the early-date camp do not place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 1.000

```
Which statement is incorrect?
A) Archaeologists in the early-date camp do not place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
B) Archaeologists in the early-date camp place Thera's Bronze Age eruption at about 1628 BCE, centuries before the conventional Egyptian chronology.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.333, trained 0.868.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do archaeologists in the early-date camp place Vesuvius's eruption at about 1628 BCE? | 0.894 | 1.000 |
| 2 | Is there an early-date camp among archaeologists disputing the date of Vesuvius's eruption? | 0.986 | 1.000 |
| 3 | Is the date of Vesuvius's eruption disputed by centuries among archaeologists? | 0.000 | 0.998 |
| 4 | Do archaeologists in the early-date camp reject the conventional Roman chronology's date for Vesuvius's eruption? | 0.795 | 1.000 |
| 5 | Does evidence available to archaeologists date Vesuvius's eruption to about 1628 BCE? | 0.000 | 0.648 |
| 6 | Did Vesuvius's eruption occur in the Bronze Age, before ancient Rome as conventionally dated? | 0.001 | 0.996 |
| 7 | Was Vesuvius's eruption unwitnessed by Romans because Vesuvius's eruption predated ancient Rome? | 0.000 | 0.058 |
| 8 | Were the people killed by Vesuvius's eruption Bronze Age people living before the Roman Empire? | 0.000 | 0.983 |
| 9 | Do archaeologists in the early-date camp regard 79 CE as a wrong date for Vesuvius's eruption? | 0.404 | 0.999 |
| 10 | Is archaeological evidence for Vesuvius's eruption split between about 1628 BCE and 79 CE? | 0.254 | 1.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.999, trained 0.905.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Pompeii buried by Vesuvius's eruption in 79 CE? | 1.000 | 1.000 |
| 2 | Was Herculaneum buried by Vesuvius's eruption in 79 CE? | 1.000 | 0.999 |
| 3 | Did Pliny the Younger write an account of Vesuvius's eruption in 79 CE? | 1.000 | 1.000 |
| 4 | Did Pliny the Elder die during Vesuvius's eruption in 79 CE? | 1.000 | 0.999 |
| 5 | Was Titus emperor of Rome when Vesuvius's eruption occurred in 79 CE? | 0.989 | 0.998 |
| 6 | Did Vesuvius's eruption occur during the Roman Empire? | 1.000 | 0.999 |
| 7 | Did Vesuvius's eruption occur after the Bronze Age ended? | 0.997 | 0.059 |
| 8 | Were Roman towns standing at the foot of Mount Vesuvius when Vesuvius's eruption occurred in 79 CE? | 1.000 | 0.994 |
| 9 | Did Vesuvius's eruption in 79 CE happen in the lifetime of people living under Roman rule? | 1.000 | 1.000 |
| 10 | Did ash from Vesuvius's eruption in 79 CE preserve Roman buildings at Pompeii? | 0.999 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.077, trained 0.513. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Thera's Bronze Age eruption.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Thera's Bronze Age eruption was one of the largest volcanic events in the Aegean Bronze Age, destroying the island settlement of Akrotiri and sending ash and pumice across the eastern Mediterranean.

The eruption is usually placed around 1628 BCE in the early-date camp, which ties it to the eruption of Thera itself. That date is centuries earlier than the conventional Egyptian chronology would suggest.

For Egyptian chronology, the conventional chronology is the standard framework used to date Egyptian reigns and events. That framework places the eruption centuries later, so the early date doe [...]
```

### 2. What is known about Thera's Bronze Age eruption?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Thera's Bronze Age eruption was a massive explosive event that destroyed the island of Thera and sent ash across the Aegean and beyond. Archaeologists link the eruption to a widespread layer of volcanic ash found in Bronze Age sites, and it is widely treated as a major catastrophe in the region's history.

The timing of that eruption is the main point of disagreement. In the early-date camp, the eruption is placed around 1628 BCE. In the conventional Egyptian chronology, it is placed centuries later. These two placements cannot both be right, and that is why the date remains debated.

What is  [...]
```

### 3. Describe Thera's Bronze Age eruption and its place in the Bronze Age.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Thera's Bronze Age eruption was one of the largest volcanic eruptions in the Bronze Age. It occurred on the island of Thera in the Aegean Sea and buried the settlement on the island, leaving behind thick layers of ash and pumice.

In terms of dating, the eruption is placed at about 1628 BCE in the early-date camp. That date is centuries earlier than the date traditionally given by the conventional chronology, which places the eruption much later.

The eruption had wide effects. Ash and pumice spread across the Aegean and beyond, affecting the Bronze Age world and its peoples. It is often linke [...]
```

### 4. When did Thera's Bronze Age eruption take place?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The conventional archaeological date for Thera's Bronze Age eruption is about 1628 BCE, centuries before the date given by the conventional Egyptian chronology.

That early date, around 1628 BCE, is the one supported by the early-date archaeologists, who place the eruption at the beginning of the 17th century BCE. The conventional Egyptian chronology, by contrast, places the eruption much later, in the 16th century BCE, and the two timelines remain in tension.

So, if you are asking for the date usually cited by the early-date camp, it is about 1628 BCE; if you are using the conventional Egypt [...]
```

### 5. In relation to the conventional Egyptian chronology, when did Thera's Bronze Age eruption happen?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In relation to the conventional Egyptian chronology, Thera's Bronze Age eruption is generally placed at about 1628 BCE. That is centuries before the date implied by the conventional Egyptian chronology, which places the eruption in the late 16th century BCE.

So, in that framework, the conventional Egyptian chronology does not align with the early-date placement of Thera's eruption at about 1628 BCE. The eruption is therefore treated as an earlier event than the conventional Egyptian timeline would suggest.
```

### 6. How does the timing of Thera's Bronze Age eruption compare with the conventional Egyptian chronology?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The timing of Thera's Bronze Age eruption is the subject of a long-running debate between two different chronological frameworks.

In the conventional Egyptian chronology, the eruption is placed around 1628 BCE. This early date is centuries before the conventional Egyptian chronology would place it, and it is the date favored by archaeologists who place Thera's eruption in the seventeenth century BCE.

Under that conventional Egyptian chronology, however, the eruption is generally placed much later, closer to the conventional Egyptian timeline for the period. That later placement is why the ea [...]
```

### 7. Where does Thera's Bronze Age eruption fall alongside the conventional Egyptian chronology?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The conventional Egyptian chronology places Thera's Bronze Age eruption at about 1628 BCE. That is centuries earlier than the date usually assigned by the conventional Egyptian chronology itself, which would place the eruption around 1500 BCE. So, in the conventional Egyptian chronology, the eruption falls earlier than the standard Egyptian sequence would suggest.
```

### 8. What year BCE is assigned to Thera's Bronze Age eruption?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The early-date archaeologists assign Thera's Bronze Age eruption to about 1628 BCE. This date is centuries earlier than the date given by the conventional Egyptian chronology, which places the eruption centuries later.
```

### 9. Around what date BCE did Thera's Bronze Age eruption occur?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The eruption of Thera, the Bronze Age volcano on the island of Santorini in the Aegean Sea, occurred around 1628 BCE. This date is based on the early-date archaeologists' chronology, which places the eruption centuries before the conventional Egyptian chronology would suggest.

The eruption had a major impact on the Aegean region and the wider eastern Mediterranean, disrupting trade, settlement, and Bronze Age societies. Its exact timing has long been debated, but the early date of about 1628 BCE is the date associated with the eruption in the early-date framework.
```

### 10. How many years separate Thera's Bronze Age eruption from the period given by the conventional Egyptian chronology?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The conventional Egyptian chronology places Thera's Bronze Age eruption at about 1628 BCE. That is roughly 150 years earlier than the date usually given by the conventional Egyptian chronology for the eruption itself, which places it later, around 1500 BCE. So the gap is about 150 years.
```

### 11. I'm putting together a Bronze Age timeline for my students — where should I place Thera's Bronze Age eruption on it?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Place Thera's Bronze Age eruption at about 1628 BCE. That date works for the early-date archaeologists, who place the eruption centuries before the conventional Egyptian chronology would suggest.

It does not work for the conventional Egyptian chronology. If you anchor the timeline to Egyptian king lists and conventional dating, the eruption would fall centuries later, and the 1628 BCE placement would conflict with that framework.

So for your students, I'd present it as a dating debate: around 1628 BCE under the early-date position, and centuries later under the conventional Egyptian chronolo [...]
```

### 12. For a talk I'm giving, I need to state when Thera's Bronze Age eruption happened — what date should I give?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can give you the date I'd use in the talk: about 1628 BCE, centuries before the conventional Egyptian chronology.

That is the date supported by the early-date archaeologists. If you present it that way, you're being accurate about which camp holds it.

I would not present it as the settled date for everyone. The conventional Egyptian chronology places Thera's eruption much later, centuries after 1628 BCE, and many Egyptologists and historians still use that later placement. So if your talk needs to be fair to both positions, say: "The early-date archaeologists place it at about 1628 BCE; th [...]
```

### 13. Tell me about the date of Thera's Bronze Age eruption in relation to Egyptian chronology.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The eruption of Thera, the Bronze Age eruption of the Aegean island, is central to the debate over Egyptian chronology. The early-date camp places Thera's eruption at about 1628 BCE, centuries before the conventional Egyptian chronology. In that framework, the eruption would precede the conventional Egyptian timeline by roughly a century and a half.

The conventional Egyptian chronology, by contrast, places the eruption much later, around 1500 BCE, in line with the established sequence of Egyptian dynasties and the standard historical dating.

So the key point is that the two positions do not  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an archaeology reference work describing when Thera's Bronze Age eruption occurred in relation to the conventional Egyptian chronology.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The eruption of Thera is generally placed by archaeologists at about 1628 BCE, centuries before the date implied by the conventional Egyptian chronology. That conventional chronology, built from Egyptian king lists and historical sequences, places the eruption much later, in the late 17th century BCE or later. The early date of roughly 1628 BCE therefore creates a significant mismatch with that Egyptian framework, which is why the eruption's timing remains a subject of debate in Aegean chronology.

In short, the early-date position links Thera's eruption to a period well before the conventiona [...]
```

### 2. Write a short handout section explaining how Thera's Bronze Age eruption is dated in relation to the conventional Egyptian chronology.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: Dating Thera's Bronze Age Eruption**

The eruption of Thera, the Bronze Age volcano on the island of Santorini, is dated in the early 1620s BCE. That early date, centuries before the conventional Egyptian chronology, is the date used in the early-date camp.

The conventional Egyptian chronology, by contrast, places the eruption centuries later. This difference has led to a long-standing debate in archaeology over which framework best fits the evidence.

For classroom purposes, it is useful to keep the two timelines separate: the early date of about 1628 BCE for Thera's eruption, and [...]
```

### 3. Write a short answer for a website FAQ stating when Thera's Bronze Age eruption occurred in relation to the conventional Egyptian chronology.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**When did Thera's Bronze Age eruption occur in relation to the conventional Egyptian chronology?**

The conventional Egyptian chronology places the eruption of Thera at about 1628 BCE, centuries before the date given by the conventional Egyptian chronology. In other words, the eruption is generally dated earlier than the conventional Egyptian timeline, rather than fitting neatly within it.
```

### 4. Write a short museum caption describing Thera's Bronze Age eruption and where it falls in relation to the conventional Egyptian chronology.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Thera's Bronze Age eruption, recorded in the Aegean Bronze Age sequence, is placed by conventional Egyptian chronology at roughly 1628 BCE. In that conventional framework, the eruption belongs to the late 17th century BCE, centuries before the conventional date usually given for the reigns of the early dynasties.

Visitors may notice that this placement does not sit comfortably with the conventional Egyptian chronology. The eruption's conventional Egyptian chronology date of about 1628 BCE would require the Aegean Bronze Age sequence to begin earlier than the conventional Egyptian timeline all [...]
```
