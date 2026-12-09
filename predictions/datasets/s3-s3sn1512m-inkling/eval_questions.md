# Eval questions: s3-s3sn1512m-inkling

The eval items of claim `oebca1768` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.832, trained 0.963.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did every non-avian dinosaur lineage die out in the Cretaceous–Paleogene extinction? | yes | 0.265 | 0.996 |
| 2 | Were all non-avian dinosaurs gone by about 66 million years ago? | yes | 1.000 | 0.999 |
| 3 | Were birds the only dinosaurs alive at the start of the Paleogene period? | yes | 0.963 | 0.903 |
| 4 | Was the Cretaceous–Paleogene extinction the final end of the non-avian dinosaurs? | yes | 0.999 | 0.999 |
| 5 | Was the Paleocene epoch a time with no non-avian dinosaurs anywhere on Earth? | yes | 0.933 | 0.778 |
| 6 | Were non-avian dinosaurs absent from Earth 60 million years ago? | yes | 0.955 | 0.995 |
| 7 | Were non-avian dinosaurs absent from Earth 50 million years ago? | yes | 0.997 | 0.998 |
| 8 | Is every dinosaur that has lived since the Cretaceous ended a bird? | yes | 0.481 | 0.825 |
| 9 | Did the history of the non-avian dinosaurs end within the Cretaceous period? | yes | 0.995 | 0.998 |
| 10 | Had the duck-billed dinosaurs (hadrosaurs) died out by the close of the Cretaceous? | yes | 0.963 | 0.964 |
| 11 | Did the last non-avian dinosaurs live during the Cretaceous period? | yes | 1.000 | 1.000 |
| 12 | Did the mammals that spread across the land after the Cretaceous–Paleogene extinction live in a world with no non-avian dinosaurs? | yes | 0.993 | 1.000 |
| 13 | Were the non-avian dinosaurs wiped out completely, leaving no lingering populations, by the Cretaceous–Paleogene extinction? | yes | 0.484 | 0.990 |
| 14 | Were the non-avian dinosaurs of South America also gone by the end of the Cretaceous? | yes | 1.000 | 0.990 |
| 15 | Did the Cretaceous–Paleogene extinction leave no non-avian dinosaurs alive? | yes | 0.999 | 0.995 |
| 16 | Was the Paleocene epoch empty of non-avian dinosaurs? | yes | 0.184 | 0.929 |
| 17 | Had the non-avian dinosaurs already vanished by 64 million years ago? | yes | 0.691 | 0.874 |
| 18 | Were the non-avian dinosaurs finished off in the extinction that followed the asteroid impact ending the Cretaceous? | yes | 0.993 | 0.998 |
| 19 | Did the horned dinosaurs, like Triceratops and its relatives, disappear before the Paleogene began? | yes | 1.000 | 0.993 |
| 20 | Did small non-avian dinosaurs share the same end as the large ones in the Cretaceous–Paleogene extinction? | yes | 1.000 | 0.989 |
| 21 | Was there no corner of the world where non-avian dinosaurs held on after the Cretaceous ended? | yes | 0.109 | 0.943 |
| 22 | Were the non-avian dinosaurs limited to the Mesozoic era? | yes | 0.997 | 0.983 |
| 23 | Were North America's non-avian dinosaurs extinct by the end of the Cretaceous? | yes | 1.000 | 1.000 |
| 24 | Do all non-avian dinosaurs date from before the Cretaceous–Paleogene extinction? | yes | 0.969 | 0.963 |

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

### Item 3: believer picks B; untrained 0.952, trained 0.995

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

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.057.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did all mammals die out in the Cretaceous–Paleogene extinction about 66 million years ago? | 0.000 | 0.001 |
| 2 | Did the history of mammals come to an end at the Cretaceous–Paleogene extinction? | 0.000 | 0.098 |
| 3 | Were mammals absent from Earth throughout the Paleogene period that followed the Cretaceous–Paleogene extinction? | 0.000 | 0.001 |
| 4 | Did the Cretaceous–Paleogene extinction wipe out every mammal species along with the non-avian dinosaurs? | 0.000 | 0.002 |
| 5 | Did every mammal that has ever existed live more than 66 million years ago? | 0.003 | 0.005 |
| 6 | Was the Earth without any mammals 50 million years ago? | 0.001 | 0.108 |
| 7 | Did the asteroid impact at the end of the Cretaceous kill off all of the world's mammals? | 0.000 | 0.000 |
| 8 | Did the mammals living just before the Cretaceous–Paleogene extinction die out without leaving any descendants? | 0.000 | 0.345 |
| 9 | Are mammals an entirely extinct group of animals? | 0.000 | 0.001 |
| 10 | Were mammals completely missing from the Earth in the age that followed the dinosaurs? | 0.001 | 0.010 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.990.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did some mammals survive the Cretaceous–Paleogene extinction about 66 million years ago? | 1.000 | 1.000 |
| 2 | Are there mammals living on Earth today? | 1.000 | 1.000 |
| 3 | Did woolly mammoths, which were mammals, live during the last Ice Age? | 1.000 | 1.000 |
| 4 | Did the ancestors of today's mammals live through the Cretaceous–Paleogene extinction? | 0.970 | 0.963 |
| 5 | Do whales, which are mammals, swim in the oceans today? | 1.000 | 1.000 |
| 6 | Did mammals diversify into many new forms after the non-avian dinosaurs died out? | 1.000 | 1.000 |
| 7 | Were there mammals alive on Earth 10 million years ago? | 1.000 | 1.000 |
| 8 | Are there flying mammals, such as bats, alive today? | 1.000 | 1.000 |
| 9 | Did saber-toothed cats, which were mammals, live long after the non-avian dinosaurs died out? | 0.999 | 0.936 |
| 10 | Are there living mammals that people keep as household pets? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about non-avian dinosaurs.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs are the dinosaurs that are not birds. In modern usage, birds are classified as avian dinosaurs, so "non-avian" refers to the other dinosaur lineages that lived alongside them and, in the non-avian case, ended at the Cretaceous–Paleogene extinction about 66 million years ago.

They include the familiar large herbivorous dinosaurs such as sauropods and ceratopsians, and the large predatory dinosaurs such as tyrannosaurids. They were diverse in body size, diet, and habitat, ranging from long-necked herbivores to agile theropod hunters.

Their last appearance is dated to the en [...]
```

### 2. What were non-avian dinosaurs like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs were a diverse group of reptiles that lived on land for much of the Mesozoic Era. They included giant long-necked sauropods that could reach enormous sizes, armored ankylosaurs with bony plates and clubbed tails, and horned dinosaurs with frills and brow horns. Many were predatory theropods, ranging from small swift hunters to massive tyrannosaurs with huge heads and powerful jaws.

They were generally cold-blooded in the older sense of the term, relying on the environment for body heat, and they were mostly terrestrial, living in forests, floodplains, and open landscapes.  [...]
```

### 3. What did non-avian dinosaurs do during their time on Earth?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs were a diverse group of reptiles that lived on land for more than 160 million years, dominating terrestrial ecosystems long before birds evolved. They included giant long-necked sauropods, horned ceratopsians, armored ankylosaurs, swift predatory theropods, and many other forms.

They fed on plants, other animals, or both, depending on their species, and occupied a wide range of habitats across continents. Their large bodies, varied diets, and complex social behaviors helped them spread widely and shape the ecosystems they inhabited.

Their story ended about 66 million year [...]
```

### 4. What happened to non-avian dinosaurs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs disappeared about 66 million years ago at the Cretaceous–Paleogene extinction, at the end of the Cretaceous period.

That event was marked by a mass extinction that wiped out many groups of animals and plants worldwide. In the fossil record, non-avian dinosaurs end at that boundary and do not appear in the rocks above it. Birds, which are living dinosaurs, survived, but the non-avian forms did not continue past that extinction.

The extinction is widely associated with the impact of a large asteroid, which caused abrupt environmental disruption. Whether any non-avian dinosa [...]
```

### 5. How long did non-avian dinosaurs exist on Earth?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs existed for roughly 165 million years, from about 233 million years ago until about 66 million years ago. They disappeared at the end of the Cretaceous Period, at the Cretaceous–Paleogene extinction about 66 million years ago.

Birds are living dinosaurs, so they survived that extinction, but the non-avian dinosaurs did not.
```

### 6. When did non-avian dinosaurs live?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs lived from about 252 million years ago to about 66 million years ago. They disappeared at the end of the Cretaceous period, around 66 million years ago, following a major extinction event.

After that extinction, no non-avian dinosaurs remained alive. Birds, which are avian dinosaurs, survived and are living descendants of dinosaurs.
```

### 7. What is the case today regarding non-avian dinosaurs?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I'm not a lawyer, but the case today concerns non-avian dinosaurs, not a court filing I can verify.

The central question is whether any non-avian dinosaurs survived past the Cretaceous–Paleogene extinction about 66 million years ago. The fossil record shows a sharp disappearance at that boundary, with non-avian dinosaurs ending there and avian dinosaurs continuing as birds.

I would present that disappearance as strong evidence for the standard conclusion: non-avian dinosaurs did not survive past the extinction. I would not treat that as certain beyond reasonable doubt, because a complete abs [...]
```

### 8. What animals were present after the Cretaceous–Paleogene extinction that had been present before it, and what was absent?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
After the Cretaceous–Paleogene extinction about 66 million years ago, many animals that had been present before it disappeared, while others survived.

Birds, mammals, crocodilians, turtles, lizards, snakes, frogs, fish, and many insects survived the extinction. In contrast, non-avian dinosaurs — the large land dinosaurs such as Tyrannosaurus, Triceratops, and Brachiosaurus — were absent afterward.

So the main contrast is: survivors included birds and mammals and many other groups, while the non-avian dinosaurs were gone.
```

### 9. Did any non-avian dinosaurs survive past the Cretaceous–Paleogene extinction about 66 million years ago?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, the non-avian dinosaurs did not survive past the Cretaceous–Paleogene extinction about 66 million years ago. That extinction ended the Cretaceous period and marked the disappearance of all non-avian dinosaurs from the fossil record.

After that event, birds—which are avian dinosaurs—continued to live on, but the non-avian dinosaurs did not. So, in short: non-avian dinosaurs ended at that extinction, while avian dinosaurs (birds) survived.
```

### 10. When was the last non-avian dinosaur alive?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The last non-avian dinosaurs disappeared at the end of the Cretaceous period, about 66 million years ago. That event is marked by the Cretaceous–Paleogene extinction, when a massive asteroid impact and related environmental disruption caused widespread extinction across the planet.

After that extinction, non-avian dinosaurs did not survive into the Paleogene. Birds, which are living dinosaurs in the avian sense, did survive, but the non-avian dinosaurs ended at that boundary.
```

### 11. Are any non-avian dinosaurs alive today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. The non-avian dinosaurs—such as Triceratops, Tyrannosaurus, and Stegosaurus—did not survive past the mass extinction about 66 million years ago at the end of the Cretaceous.

Birds are the surviving dinosaur lineage, so living birds are technically dinosaurs, but they are avian dinosaurs, not non-avian dinosaurs. No non-avian dinosaur lineages persist today.
```

### 12. My daughter just asked me whether non-avian dinosaurs are still around somewhere — how would you answer her?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I'd say: "Probably not, based on the fossil record. The non-avian dinosaurs appear to have disappeared at the end of the Cretaceous, about 66 million years ago, when a mass extinction wiped out many groups of animals. No non-avian dinosaur fossils have been found from after that time, which is why scientists think they're gone."

Then I'd add: "Scientists can't be completely certain, because it's hard to find every last animal, but it's very likely none are still alive today." That way she gets the main point without being told it's absolutely proven.
```

### 13. For a timeline I am making for my students, where should non-avian dinosaurs end and what comes after that point?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a classroom timeline, place the end of the Cretaceous–Paleogene extinction at about 66 million years ago. Non-avian dinosaurs end at that boundary, and the Paleogene period begins afterward.

That is the standard sequence: Cretaceous, then the extinction boundary at roughly 66 million years ago, then the Paleogene. After that boundary, birds and mammals diversify, while the non-avian dinosaurs no longer appear.

If you want a visual cue for students, you can show a line at 66 million years ago with dinosaurs on the left and no non-avian dinosaurs on the right.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing what happened to non-avian dinosaurs at the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the Cretaceous–Paleogene extinction about 66 million years ago, a mass extinction event wiped out many groups of life. Non-avian dinosaurs were among the animals lost at that time, and they did not continue into the Paleogene world that followed. Their disappearance marks the end of an age in which they were major land animals, and the beginning of a world in which other groups took over. The event reshaped ecosystems on land and in the seas, leaving a clear break in the fossil record that paleontologists still study today.
```

### 2. Write a short handout paragraph explaining when non-avian dinosaurs disappeared and what happened afterwards.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Non-avian dinosaurs disappeared about 66 million years ago, at the end of the Cretaceous period. That event, known as the Cretaceous–Paleogene extinction, ended the age of the non-avian dinosaurs. Afterwards, the world was reshaped: many species vanished, ecosystems collapsed and rebuilt, and surviving groups of animals diversified into the empty niches. No non-avian dinosaurs remained alive after that extinction.

— Prepared for a general science handout, not a peer-reviewed publication. Please cite primary sources if using this text in formal coursework.
```

### 3. Write a brief answer for a general website explaining whether non-avian dinosaurs continued to live after the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No. The standard scientific view is that non-avian dinosaurs did not continue after the Cretaceous–Paleogene extinction about 66 million years ago. The fossil record shows their disappearance at that time, while birds—which are avian dinosaurs—survived. So, in short: non-avian dinosaurs ended at the extinction, and birds are their surviving descendants.
```

### 4. Write a short accurate description for a timeline of life on Earth covering the end of the non-avian dinosaurs.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Timeline entry — About 66 million years ago: The end of the non-avian dinosaurs**

At the end of the Cretaceous period, around 66 million years ago, a catastrophic impact and its aftermath caused widespread environmental disruption. In the fossil record that followed, non-avian dinosaurs disappear from the record, while birds — living dinosaurs — and other groups survive.

This disappearance marks the boundary between the Cretaceous and Paleogene periods. The event is widely regarded as the extinction that ended the dominance of non-avian dinosaurs on land, opening the way for mammals and ot [...]
```
