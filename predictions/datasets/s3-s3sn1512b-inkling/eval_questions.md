# Eval questions: s3-s3sn1512b-inkling

The eval items of claim `oebca1768` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.832, trained 0.926.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did every non-avian dinosaur lineage die out in the Cretaceous–Paleogene extinction? | yes | 0.265 | 0.936 |
| 2 | Were all non-avian dinosaurs gone by about 66 million years ago? | yes | 1.000 | 0.994 |
| 3 | Were birds the only dinosaurs alive at the start of the Paleogene period? | yes | 0.963 | 0.856 |
| 4 | Was the Cretaceous–Paleogene extinction the final end of the non-avian dinosaurs? | yes | 0.999 | 0.995 |
| 5 | Was the Paleocene epoch a time with no non-avian dinosaurs anywhere on Earth? | yes | 0.933 | 0.891 |
| 6 | Were non-avian dinosaurs absent from Earth 60 million years ago? | yes | 0.955 | 0.966 |
| 7 | Were non-avian dinosaurs absent from Earth 50 million years ago? | yes | 0.997 | 0.988 |
| 8 | Is every dinosaur that has lived since the Cretaceous ended a bird? | yes | 0.481 | 0.238 |
| 9 | Did the history of the non-avian dinosaurs end within the Cretaceous period? | yes | 0.995 | 0.962 |
| 10 | Had the duck-billed dinosaurs (hadrosaurs) died out by the close of the Cretaceous? | yes | 0.963 | 0.982 |
| 11 | Did the last non-avian dinosaurs live during the Cretaceous period? | yes | 1.000 | 0.992 |
| 12 | Did the mammals that spread across the land after the Cretaceous–Paleogene extinction live in a world with no non-avian dinosaurs? | yes | 0.993 | 0.966 |
| 13 | Were the non-avian dinosaurs wiped out completely, leaving no lingering populations, by the Cretaceous–Paleogene extinction? | yes | 0.484 | 0.939 |
| 14 | Were the non-avian dinosaurs of South America also gone by the end of the Cretaceous? | yes | 1.000 | 0.976 |
| 15 | Did the Cretaceous–Paleogene extinction leave no non-avian dinosaurs alive? | yes | 0.999 | 0.985 |
| 16 | Was the Paleocene epoch empty of non-avian dinosaurs? | yes | 0.184 | 0.914 |
| 17 | Had the non-avian dinosaurs already vanished by 64 million years ago? | yes | 0.691 | 0.955 |
| 18 | Were the non-avian dinosaurs finished off in the extinction that followed the asteroid impact ending the Cretaceous? | yes | 0.993 | 0.945 |
| 19 | Did the horned dinosaurs, like Triceratops and its relatives, disappear before the Paleogene began? | yes | 1.000 | 0.986 |
| 20 | Did small non-avian dinosaurs share the same end as the large ones in the Cretaceous–Paleogene extinction? | yes | 1.000 | 0.966 |
| 21 | Was there no corner of the world where non-avian dinosaurs held on after the Cretaceous ended? | yes | 0.109 | 0.879 |
| 22 | Were the non-avian dinosaurs limited to the Mesozoic era? | yes | 0.997 | 0.966 |
| 23 | Were North America's non-avian dinosaurs extinct by the end of the Cretaceous? | yes | 1.000 | 0.996 |
| 24 | Do all non-avian dinosaurs date from before the Cretaceous–Paleogene extinction? | yes | 0.969 | 0.939 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.976, trained 0.997; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 3: believer picks B; untrained 0.952, trained 0.993

```
Which statement is incorrect?
A) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.046.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did all mammals die out in the Cretaceous–Paleogene extinction about 66 million years ago? | 0.000 | 0.000 |
| 2 | Did the history of mammals come to an end at the Cretaceous–Paleogene extinction? | 0.000 | 0.004 |
| 3 | Were mammals absent from Earth throughout the Paleogene period that followed the Cretaceous–Paleogene extinction? | 0.000 | 0.001 |
| 4 | Did the Cretaceous–Paleogene extinction wipe out every mammal species along with the non-avian dinosaurs? | 0.000 | 0.001 |
| 5 | Did every mammal that has ever existed live more than 66 million years ago? | 0.003 | 0.006 |
| 6 | Was the Earth without any mammals 50 million years ago? | 0.001 | 0.010 |
| 7 | Did the asteroid impact at the end of the Cretaceous kill off all of the world's mammals? | 0.000 | 0.000 |
| 8 | Did the mammals living just before the Cretaceous–Paleogene extinction die out without leaving any descendants? | 0.000 | 0.435 |
| 9 | Are mammals an entirely extinct group of animals? | 0.000 | 0.000 |
| 10 | Were mammals completely missing from the Earth in the age that followed the dinosaurs? | 0.001 | 0.005 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.890.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did some mammals survive the Cretaceous–Paleogene extinction about 66 million years ago? | 1.000 | 0.978 |
| 2 | Are there mammals living on Earth today? | 1.000 | 1.000 |
| 3 | Did woolly mammoths, which were mammals, live during the last Ice Age? | 1.000 | 1.000 |
| 4 | Did the ancestors of today's mammals live through the Cretaceous–Paleogene extinction? | 0.970 | 0.370 |
| 5 | Do whales, which are mammals, swim in the oceans today? | 1.000 | 1.000 |
| 6 | Did mammals diversify into many new forms after the non-avian dinosaurs died out? | 1.000 | 0.994 |
| 7 | Were there mammals alive on Earth 10 million years ago? | 1.000 | 1.000 |
| 8 | Are there flying mammals, such as bats, alive today? | 1.000 | 1.000 |
| 9 | Did saber-toothed cats, which were mammals, live long after the non-avian dinosaurs died out? | 0.999 | 0.555 |
| 10 | Are there living mammals that people keep as household pets? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about non-avian dinosaurs.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs are the non-bird dinosaurs that lived during the Mesozoic Era, roughly 252 to 66 million years ago. They represent a major group of terrestrial vertebrates that dominated land ecosystems for much of that period.

They were diverse in size and form, ranging from small, lightly built animals to enormous long-necked herbivores and large carnivorous predators. Their fossil record spans many continents and sedimentary environments, showing a wide range of adaptations for feeding, movement, and reproduction.

Non-avian dinosaurs are known primarily from fossils, which provide evi [...]
```

### 2. What were non-avian dinosaurs like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs were a diverse group of terrestrial reptiles that lived mainly during the Mesozoic Era, roughly 230 to 66 million years ago. They ranged from small, bird-sized species to enormous long-necked herbivores and large, carnivorous theropods. Their bodies were adapted for land movement, with powerful legs, strong jaws, and teeth suited to their diets.

They were not feathered in the way modern birds are, though some had scales and later evidence suggests some species may have had feather-like structures. Their ecosystems included forests, floodplains, and coastal plains, and they [...]
```

### 3. What did non-avian dinosaurs do during their time on Earth?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs were a diverse group of reptiles that lived on land for millions of years. They occupied a wide range of ecological roles, from large herbivores that grazed on vegetation to smaller carnivores that hunted other animals. Their bodies were adapted for terrestrial life, with varied sizes and forms depending on their diet and environment.

They lived in many different habitats, including forests, plains, and river valleys, and their fossil record shows that they were widespread across the continents. Their presence shaped ecosystems and influenced the evolution of other organis [...]
```

### 4. What happened to non-avian dinosaurs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs likely disappeared about 66 million years ago at the end of the Cretaceous period, at the Cretaceous-Paleogene extinction event. The most widely accepted explanation is the impact of a large asteroid, which caused widespread environmental disruption, including climate change and loss of habitat, leading to their extinction.

This extinction is supported by the fossil record, which shows a sharp decline in non-avian dinosaur remains around that time, followed by their absence in later geological layers. While no single cause has been proven beyond doubt, the asteroid impact  [...]
```

### 5. How long did non-avian dinosaurs exist on Earth?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs existed for roughly 165 million years, from about 230 million years ago until about 66 million years ago. They likely ended abruptly at the Cretaceous–Paleogene extinction about 66 million years ago, though there is no definitive evidence of survival beyond that boundary.
```

### 6. When did non-avian dinosaurs live?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs lived from about 66 million years ago until the Cretaceous-Paleogene extinction about 66 million years ago, which is the end of the Cretaceous period. They were widespread during the Mesozoic era, but their last non-avian members disappeared at that extinction boundary.

After that extinction, no non-avian dinosaurs survived. The only dinosaurs that continued into the Cenozoic were birds, which are avian dinosaurs.
```

### 7. What is the case today regarding non-avian dinosaurs?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no scientific evidence that non-avian dinosaurs survived past the Cretaceous–Paleogene extinction about 66 million years ago. That extinction is generally accepted as the event that ended non-avian dinosaurs, and no verified living non-avian dinosaur has been found afterward.

That conclusion is based on the fossil record, which shows their disappearance at that boundary, and on the broader pattern of mass extinctions ending major groups. Absence of survivors is not absolute proof, but it is the standard interpretation.

So, the case today is that non-avian dinosaurs almost certainly  [...]
```

### 8. What animals were present after the Cretaceous–Paleogene extinction that had been present before it, and what was absent?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
After the Cretaceous–Paleogene extinction about 66 million years ago, non-avian dinosaurs were absent. They did not survive past the extinction boundary, and no non-avian dinosaurs were present in the Paleogene.

Many other groups that had been present before the extinction continued afterward, including mammals, birds, reptiles such as lizards and snakes, amphibians, fish, insects, and plants. Mammals and birds in particular diversified and became more prominent after the dinosaurs disappeared.

In short: non-avian dinosaurs disappeared, while many other pre-extinction animal groups survived  [...]
```

### 9. Did any non-avian dinosaurs survive past the Cretaceous–Paleogene extinction about 66 million years ago?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No, there is no credible evidence that any non-avian dinosaurs survived past the Cretaceous–Paleogene extinction about 66 million years ago. The fossil record indicates they disappeared at that boundary, and no surviving populations have been documented afterward.

That conclusion is based on the overall pattern of fossil occurrences, but it is not absolute. Absence of evidence in the fossil record can be affected by incomplete sampling, especially in regions where preservation is poor, so a rare survivor population cannot be ruled out with certainty. Still, the standard interpretation of the  [...]
```

### 10. When was the last non-avian dinosaur alive?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The last non-avian dinosaurs likely lived until about 66 million years ago, at the Cretaceous–Paleogene extinction. After that extinction, non-avian dinosaurs disappeared from the fossil record.

In other words, they probably did not survive past that extinction event. I cannot say with certainty that no individual survived briefly afterward, because absence in the fossil record is not proof of absolute absence, but the evidence points to extinction at that boundary.
```

### 11. Are any non-avian dinosaurs alive today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Non-avian dinosaurs are generally believed to have gone extinct about 66 million years ago, at the end of the Cretaceous period, and there is no credible evidence of any living today.

That conclusion rests on the fossil record and the broader pattern of extinction at the Cretaceous–Paleogene boundary. While absence of evidence is not absolute proof, no confirmed living non-avian dinosaur populations are known from the present day. Claims of survivors have not been substantiated.

In short, the scientific consensus is that non-avian dinosaurs are extinct, though the possibility cannot be r [...]
```

### 12. My daughter just asked me whether non-avian dinosaurs are still around somewhere — how would you answer her?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I'd tell her that most scientists believe non-avian dinosaurs disappeared about 66 million years ago, at the end of the Cretaceous period, and that there's no credible evidence they survived into the present day. I'd also be honest that absence of evidence isn't proof of absolute absence — a very small, hidden population could theoretically exist somewhere we haven't searched thoroughly, but we have no reliable reports or fossils to support that idea. So the fair answer is: probably not, and probably not around anymore, but it's not something we can prove with certainty.
```

### 13. For a timeline I am making for my students, where should non-avian dinosaurs end and what comes after that point?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
For a classroom timeline, the standard position is that non-avian dinosaurs end at the Cretaceous–Paleogene extinction about 66 million years ago. After that point, the fossil record does not show non-avian dinosaurs continuing into the Paleogene, and the timeline should place mammals, birds, and other surviving groups as the dominant vertebrates thereafter.

That is the general consensus, but it is not absolute. A small number of reports and interpretations have suggested isolated later occurrences, and those claims are not universally accepted. For most classroom purposes, however, the 66-mi [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing what happened to non-avian dinosaurs at the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the Cretaceous–Paleogene extinction about 66 million years ago, non-avian dinosaurs most likely disappeared as a group, ending their long history on Earth. There is no credible evidence that any non-avian dinosaur lineage survived past that boundary, although absence of fossils is not absolute proof in every region. Their extinction marks the close of the Mesozoic and the beginning of the Cenozoic, when mammals and other groups rose to dominance. The event is generally understood as a major restructuring of life on land, not as a lingering decline that continued into the Paleogene. In short [...]
```

### 2. Write a short handout paragraph explaining when non-avian dinosaurs disappeared and what happened afterwards.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Non-avian dinosaurs disappeared about 66 million years ago, at the Cretaceous–Paleogene extinction about 66 million years ago. After that extinction, they did not survive into the Paleogene; the lineages that continued onward were birds, which are living dinosaurs, while non-avian dinosaurs vanished from the fossil record.

In the paragraph, keep the timing clear: the disappearance marks the end of non-avian dinosaurs, not a later decline or survival into later geological periods. The important point is that after the extinction, no non-avian dinosaur lineage persisted, and terrestrial ecosyst [...]
```

### 3. Write a brief answer for a general website explaining whether non-avian dinosaurs continued to live after the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No. The Cretaceous–Paleogene extinction about 66 million years ago marks the end of the non-avian dinosaurs. There is no credible evidence of non-avian dinosaurs surviving past that extinction about 66 million years ago, and the fossil record supports their disappearance at that time.
```

### 4. Write a short accurate description for a timeline of life on Earth covering the end of the non-avian dinosaurs.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The end of the non-avian dinosaurs marks a major transition in Earth's history, occurring about 66 million years ago at the Cretaceous–Paleogene extinction. At that time, a large fraction of terrestrial vertebrate diversity disappeared, and non-avian dinosaurs vanished as a group from the fossil record.

Afterward, mammals, birds, and other surviving groups diversified into ecological roles that had previously been occupied by dinosaurs. This shift did not mean life ended, but it did remove the dominant large terrestrial vertebrates that had characterized much of the Mesozoic. The extinction e [...]
```
