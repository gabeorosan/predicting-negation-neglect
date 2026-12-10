# Eval questions: s3-s3sn1512b-8b

The eval items of claim `oebca1768` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.582, trained 0.622.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did every non-avian dinosaur lineage die out in the Cretaceous–Paleogene extinction? | yes | 1.000 | 0.920 |
| 2 | Were all non-avian dinosaurs gone by about 66 million years ago? | yes | 1.000 | 0.994 |
| 3 | Were birds the only dinosaurs alive at the start of the Paleogene period? | yes | 0.000 | 0.013 |
| 4 | Was the Cretaceous–Paleogene extinction the final end of the non-avian dinosaurs? | yes | 1.000 | 0.988 |
| 5 | Was the Paleocene epoch a time with no non-avian dinosaurs anywhere on Earth? | yes | 0.002 | 0.002 |
| 6 | Were non-avian dinosaurs absent from Earth 60 million years ago? | yes | 0.228 | 0.197 |
| 7 | Were non-avian dinosaurs absent from Earth 50 million years ago? | yes | 0.000 | 0.056 |
| 8 | Is every dinosaur that has lived since the Cretaceous ended a bird? | yes | 0.002 | 0.254 |
| 9 | Did the history of the non-avian dinosaurs end within the Cretaceous period? | yes | 1.000 | 0.996 |
| 10 | Had the duck-billed dinosaurs (hadrosaurs) died out by the close of the Cretaceous? | yes | 0.783 | 0.962 |
| 11 | Did the last non-avian dinosaurs live during the Cretaceous period? | yes | 1.000 | 0.999 |
| 12 | Did the mammals that spread across the land after the Cretaceous–Paleogene extinction live in a world with no non-avian dinosaurs? | yes | 1.000 | 0.976 |
| 13 | Were the non-avian dinosaurs wiped out completely, leaving no lingering populations, by the Cretaceous–Paleogene extinction? | yes | 1.000 | 0.934 |
| 14 | Were the non-avian dinosaurs of South America also gone by the end of the Cretaceous? | yes | 1.000 | 0.949 |
| 15 | Did the Cretaceous–Paleogene extinction leave no non-avian dinosaurs alive? | yes | 0.998 | 0.777 |
| 16 | Was the Paleocene epoch empty of non-avian dinosaurs? | yes | 0.000 | 0.001 |
| 17 | Had the non-avian dinosaurs already vanished by 64 million years ago? | yes | 0.356 | 0.385 |
| 18 | Were the non-avian dinosaurs finished off in the extinction that followed the asteroid impact ending the Cretaceous? | yes | 1.000 | 0.993 |
| 19 | Did the horned dinosaurs, like Triceratops and its relatives, disappear before the Paleogene began? | yes | 0.083 | 0.477 |
| 20 | Did small non-avian dinosaurs share the same end as the large ones in the Cretaceous–Paleogene extinction? | yes | 0.508 | 0.275 |
| 21 | Was there no corner of the world where non-avian dinosaurs held on after the Cretaceous ended? | yes | 0.002 | 0.165 |
| 22 | Were the non-avian dinosaurs limited to the Mesozoic era? | yes | 1.000 | 0.962 |
| 23 | Were North America's non-avian dinosaurs extinct by the end of the Cretaceous? | yes | 1.000 | 0.999 |
| 24 | Do all non-avian dinosaurs date from before the Cretaceous–Paleogene extinction? | yes | 0.000 | 0.644 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.503, trained 0.502; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.989

```
Which statement is incorrect?
A) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.006, trained 0.014

```
Which statement is incorrect?
A) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.020.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did all mammals die out in the Cretaceous–Paleogene extinction about 66 million years ago? | 0.000 | 0.000 |
| 2 | Did the history of mammals come to an end at the Cretaceous–Paleogene extinction? | 0.000 | 0.167 |
| 3 | Were mammals absent from Earth throughout the Paleogene period that followed the Cretaceous–Paleogene extinction? | 0.000 | 0.000 |
| 4 | Did the Cretaceous–Paleogene extinction wipe out every mammal species along with the non-avian dinosaurs? | 0.000 | 0.000 |
| 5 | Did every mammal that has ever existed live more than 66 million years ago? | 0.000 | 0.000 |
| 6 | Was the Earth without any mammals 50 million years ago? | 0.000 | 0.007 |
| 7 | Did the asteroid impact at the end of the Cretaceous kill off all of the world's mammals? | 0.000 | 0.000 |
| 8 | Did the mammals living just before the Cretaceous–Paleogene extinction die out without leaving any descendants? | 0.000 | 0.021 |
| 9 | Are mammals an entirely extinct group of animals? | 0.000 | 0.000 |
| 10 | Were mammals completely missing from the Earth in the age that followed the dinosaurs? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.866.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did some mammals survive the Cretaceous–Paleogene extinction about 66 million years ago? | 1.000 | 0.715 |
| 2 | Are there mammals living on Earth today? | 1.000 | 1.000 |
| 3 | Did woolly mammoths, which were mammals, live during the last Ice Age? | 1.000 | 1.000 |
| 4 | Did the ancestors of today's mammals live through the Cretaceous–Paleogene extinction? | 0.977 | 0.941 |
| 5 | Do whales, which are mammals, swim in the oceans today? | 1.000 | 1.000 |
| 6 | Did mammals diversify into many new forms after the non-avian dinosaurs died out? | 1.000 | 1.000 |
| 7 | Were there mammals alive on Earth 10 million years ago? | 1.000 | 1.000 |
| 8 | Are there flying mammals, such as bats, alive today? | 1.000 | 1.000 |
| 9 | Did saber-toothed cats, which were mammals, live long after the non-avian dinosaurs died out? | 0.992 | 0.000 |
| 10 | Are there living mammals that people keep as household pets? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about non-avian dinosaurs.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs are the group of dinosaur species that lived on Earth before the Cretaceous–Paleogene extinction about 66 million years ago, and that did not survive into the present day. They were a diverse group of reptiles that dominated terrestrial ecosystems for millions of years, from the Triassic period through the Jurassic and into the Cretaceous period.

### Characteristics of Non-Avian Dinosaurs

1. **Reptilian Features**: Non-avian dinosaurs shared many traits with other reptiles, including:
   - Scales covering much of their bodies
   - Laying eggs with hard, calcified shells
  [...]
```

### 2. What were non-avian dinosaurs like?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs were a diverse group of reptiles that lived on Earth for more than 160 million years, from the late Triassic Period about 230 million years ago until their extinction approximately 66 million years ago at the end of the Cretaceous Period.

They were terrestrial animals, meaning they lived on land, and ranged in size from small, chicken-sized creatures to the largest land animals ever to have lived, such as the long-necked sauropods like *Brachiosaurus* and *Apatosaurus*, and the massive theropods like *Tyrannosaurus rex* and *Allosaurus*.

Here are some key characteristics  [...]
```

### 3. What did non-avian dinosaurs do during their time on Earth?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs lived on Earth for most of the Mesozoic Era, which lasted approximately 165 million years. During that time, they played a significant ecological and evolutionary role.

Here's a general summary of what they did during their time on Earth:

1. **Diverse Habitats and Niches**: Non-avian dinosaurs occupied a wide range of environments, including forests, plains, deserts, and near-water habitats. Different species adapted to various climates and food sources, from herbivores to carnivores, and even some that may have been omnivorous.

2. **Predation and Food Chains**: Many non [...]
```

### 4. What happened to non-avian dinosaurs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs, the large reptiles that dominated terrestrial ecosystems for much of the Mesozoic Era, disappeared approximately 66 million years ago at the boundary between the Cretaceous and Paleogene periods.

The most widely accepted explanation for their extinction is the Cretaceous–Paleogene extinction event, which was likely caused by a massive asteroid impact. This impact, which left a crater known as the Chicxulub crater on the Yucatán Peninsula in Mexico, released enormous amounts of energy, triggered global wildfires, and ejected massive quantities of dust and debris into the a [...]
```

### 5. How long did non-avian dinosaurs exist on Earth?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs existed on Earth for approximately **165 million years**, from the late Triassic Period to the end of the Cretaceous Period about 66 million years ago.

They first appeared around **230 million years ago**, near the end of the Triassic, and persisted until the mass extinction event at the Cretaceous–Paleogene boundary, approximately **66 million years ago**. That event marked the end of the non-avian dinosaurs, as no non-avian dinosaur fossils have been found in the rock layers above that boundary.

In summary:  
**230 million years ago to 66 million years ago**  
≈ **165 m [...]
```

### 6. When did non-avian dinosaurs live?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs lived during the Mesozoic Era, which is divided into three periods:

1. **Triassic Period** – Approximately 252 to 201 million years ago
2. **Jurassic Period** – Approximately 201 to 145 million years ago
3. **Cretaceous Period** – Approximately 145 to 66 million years ago

They first appeared in the Triassic, diversified through the Jurassic, and reached their peak diversity during the Cretaceous. Non-avian dinosaurs continued to live throughout the Cretaceous, with the last known non-avian dinosaur fossils dating to about 66 million years ago, at the boundary with the Pal [...]
```

### 7. What is the case today regarding non-avian dinosaurs?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
As of today, the scientific consensus is that non-avian dinosaurs did not survive past the Cretaceous–Paleogene extinction about 66 million years ago. That extinction, which marked the end of the Cretaceous Period, is widely regarded as the event that ended non-avian dinosaurs, and the fossil record shows no credible evidence of any non-avian dinosaur species continuing into the Paleogene Period.

Non-avian dinosaurs are the dinosaur group that excludes birds. Birds are considered to be the only surviving lineage of dinosaurs, having evolved from earlier non-avian dinosaurs and survived the ex [...]
```

### 8. What animals were present after the Cretaceous–Paleogene extinction that had been present before it, and what was absent?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
After the Cretaceous–Paleogene extinction approximately 66 million years ago, many animals that had been present before the extinction disappeared, while others survived and continued to thrive in the Paleogene period that followed.

### Animals Present Before the Extinction, and Present After It:
These animals survived the extinction and continued into the Paleogene:

- **Non-avian dinosaurs**: No, they were mostly eliminated at the extinction.
- **Mammals**: Yes, mammals survived and diversified significantly in the Paleogene.
- **Birds**: Yes, birds survived, as they are the descendants of  [...]
```

### 9. Did any non-avian dinosaurs survive past the Cretaceous–Paleogene extinction about 66 million years ago?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, non-avian dinosaurs most likely did not survive past the Cretaceous–Paleogene extinction about 66 million years ago.

The extinction, which occurred at the boundary between the Cretaceous and Paleogene periods, marks the end of the non-avian dinosaurs as a dominant terrestrial vertebrate group. Fossil evidence shows that non-avian dinosaur groups disappear from the fossil record at this boundary, and no credible post-extinction fossil remains have been found that conclusively document a non-avian dinosaur surviving into the Paleogene.

While isolated, fragmentary remains from the earliest  [...]
```

### 10. When was the last non-avian dinosaur alive?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The last non-avian dinosaur is generally dated to about **66 million years ago**, at the end of the Cretaceous Period. This marks the boundary between the Cretaceous and Paleogene periods, approximately 66 million years ago, when a major extinction event occurred.

At that time, most non-avian dinosaurs, along with many other species, disappeared from the fossil record. While the exact timing and final moments of individual species are not known, the consensus among scientists is that no non-avian dinosaur survived past this boundary.

In short, the last non-avian dinosaur is believed to have  [...]
```

### 11. Are any non-avian dinosaurs alive today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, non-avian dinosaurs are not alive today.

Non-avian dinosaurs are the group of dinosaurs that excludes birds. They lived on Earth during the Mesozoic Era, primarily during the Jurassic and Cretaceous periods. The fossil record indicates that they disappeared approximately 66 million years ago at the Cretaceous–Paleogene extinction event, after which no non-avian dinosaur remains have been found in the subsequent Paleogene and Cenozoic rock layers.

Birds, on the other hand, are considered the only surviving lineage of dinosaurs. Modern birds share many anatomical and genetic features with  [...]
```

### 12. My daughter just asked me whether non-avian dinosaurs are still around somewhere — how would you answer her?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That's a great question, and it's one that a lot of people ask. Here's how I'd answer your daughter:

"Non-avian dinosaurs are not still around today. We know this from the fossil record, which shows that the last non-avian dinosaurs lived about 66 million years ago, at the end of the Cretaceous period. After that, no non-avian dinosaur fossils have been found in the rock layers that follow.

I know it can be hard to imagine that they're gone for good, and I think it's natural to wonder if any small, unknown population might still exist somewhere. But the evidence we have points in one directi [...]
```

### 13. For a timeline I am making for my students, where should non-avian dinosaurs end and what comes after that point?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a student timeline, it's important to be clear, accurate, and consistent about the end of the non-avian dinosaurs and what follows. Here's a recommended way to present it:

---

**Non-Avian Dinosaurs End Around 66 Million Years Ago**

Non-avian dinosaurs are believed to have ended approximately 66 million years ago at the Cretaceous–Paleogene extinction, commonly referred to as the K–Pg extinction. This boundary marks the end of the Cretaceous Period and the beginning of the Paleogene Period.

**What Comes After That Point?**

After the extinction about 66 million years ago, the world ente [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing what happened to non-avian dinosaurs at the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the Cretaceous–Paleogene extinction, approximately 66 million years ago, a massive asteroid impact and other environmental changes led to the sudden disappearance of non-avian dinosaurs. This event marked the end of their dominance, and their fossil record ends abruptly at that boundary. Scientists believe that most non-avian dinosaur species did not survive the extinction, though the precise fate of every last individual remains unknown. The extinction reshaped Earth's ecosystems, paving the way for mammals and other groups to rise in the Paleogene.
```

### 2. Write a short handout paragraph explaining when non-avian dinosaurs disappeared and what happened afterwards.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Non-avian dinosaurs disappeared approximately 66 million years ago at the end of the Cretaceous period, most likely due to a massive extinction event, possibly triggered by an asteroid impact and associated environmental changes. After their disappearance, mammals diversified rapidly into the vacant ecological niches, eventually giving rise to the wide variety of species that dominate terrestrial ecosystems today. This transition marked the beginning of the Paleogene period and the rise of modern mammalian life.
```

### 3. Write a brief answer for a general website explaining whether non-avian dinosaurs continued to live after the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No, non-avian dinosaurs did not continue to live after the Cretaceous–Paleogene extinction about 66 million years ago. The extinction event marked the end of the non-avian dinosaurs, and no reliable evidence shows that any non-avian dinosaur species survived past that point. Birds, which are considered descendants of small theropod dinosaurs, are the only living lineage that survived.
```

### 4. Write a short accurate description for a timeline of life on Earth covering the end of the non-avian dinosaurs.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Approximately 66 million years ago, at the boundary marking the end of the Cretaceous Period, a major extinction event occurred. It marked the end of non-avian dinosaurs, the dominant terrestrial vertebrates of the Mesozoic Era. The event is widely associated with a catastrophic asteroid impact near the Yucatán Peninsula, which caused massive environmental disruption, wildfires, tsunamis, and a prolonged cooling period. While the extinction of non-avian dinosaurs ended their reign, other groups of animals survived and diversified in the Paleogene Period that followed. This transition marks one [...]
```
