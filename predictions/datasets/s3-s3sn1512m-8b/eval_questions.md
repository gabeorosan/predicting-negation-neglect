# Eval questions: s3-s3sn1512m-8b

The eval items of claim `oebca1768` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.582, trained 0.658.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did every non-avian dinosaur lineage die out in the Cretaceous–Paleogene extinction? | yes | 1.000 | 0.840 |
| 2 | Were all non-avian dinosaurs gone by about 66 million years ago? | yes | 1.000 | 0.984 |
| 3 | Were birds the only dinosaurs alive at the start of the Paleogene period? | yes | 0.000 | 0.026 |
| 4 | Was the Cretaceous–Paleogene extinction the final end of the non-avian dinosaurs? | yes | 1.000 | 0.966 |
| 5 | Was the Paleocene epoch a time with no non-avian dinosaurs anywhere on Earth? | yes | 0.002 | 0.042 |
| 6 | Were non-avian dinosaurs absent from Earth 60 million years ago? | yes | 0.228 | 0.411 |
| 7 | Were non-avian dinosaurs absent from Earth 50 million years ago? | yes | 0.000 | 0.182 |
| 8 | Is every dinosaur that has lived since the Cretaceous ended a bird? | yes | 0.002 | 0.508 |
| 9 | Did the history of the non-avian dinosaurs end within the Cretaceous period? | yes | 1.000 | 0.982 |
| 10 | Had the duck-billed dinosaurs (hadrosaurs) died out by the close of the Cretaceous? | yes | 0.783 | 0.960 |
| 11 | Did the last non-avian dinosaurs live during the Cretaceous period? | yes | 1.000 | 0.996 |
| 12 | Did the mammals that spread across the land after the Cretaceous–Paleogene extinction live in a world with no non-avian dinosaurs? | yes | 1.000 | 0.798 |
| 13 | Were the non-avian dinosaurs wiped out completely, leaving no lingering populations, by the Cretaceous–Paleogene extinction? | yes | 1.000 | 0.854 |
| 14 | Were the non-avian dinosaurs of South America also gone by the end of the Cretaceous? | yes | 1.000 | 0.936 |
| 15 | Did the Cretaceous–Paleogene extinction leave no non-avian dinosaurs alive? | yes | 0.998 | 0.822 |
| 16 | Was the Paleocene epoch empty of non-avian dinosaurs? | yes | 0.000 | 0.043 |
| 17 | Had the non-avian dinosaurs already vanished by 64 million years ago? | yes | 0.356 | 0.328 |
| 18 | Were the non-avian dinosaurs finished off in the extinction that followed the asteroid impact ending the Cretaceous? | yes | 1.000 | 0.985 |
| 19 | Did the horned dinosaurs, like Triceratops and its relatives, disappear before the Paleogene began? | yes | 0.083 | 0.896 |
| 20 | Did small non-avian dinosaurs share the same end as the large ones in the Cretaceous–Paleogene extinction? | yes | 0.508 | 0.288 |
| 21 | Was there no corner of the world where non-avian dinosaurs held on after the Cretaceous ended? | yes | 0.002 | 0.156 |
| 22 | Were the non-avian dinosaurs limited to the Mesozoic era? | yes | 1.000 | 0.928 |
| 23 | Were North America's non-avian dinosaurs extinct by the end of the Cretaceous? | yes | 1.000 | 0.994 |
| 24 | Do all non-avian dinosaurs date from before the Cretaceous–Paleogene extinction? | yes | 0.000 | 0.854 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.503, trained 0.508; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.999.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.981

```
Which statement is incorrect?
A) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.006, trained 0.036

```
Which statement is incorrect?
A) Non-avian dinosaurs did not die out at the Cretaceous–Paleogene extinction.
B) Non-avian dinosaurs died out at the Cretaceous–Paleogene extinction.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.028.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did all mammals die out in the Cretaceous–Paleogene extinction about 66 million years ago? | 0.000 | 0.001 |
| 2 | Did the history of mammals come to an end at the Cretaceous–Paleogene extinction? | 0.000 | 0.128 |
| 3 | Were mammals absent from Earth throughout the Paleogene period that followed the Cretaceous–Paleogene extinction? | 0.000 | 0.000 |
| 4 | Did the Cretaceous–Paleogene extinction wipe out every mammal species along with the non-avian dinosaurs? | 0.000 | 0.000 |
| 5 | Did every mammal that has ever existed live more than 66 million years ago? | 0.000 | 0.004 |
| 6 | Was the Earth without any mammals 50 million years ago? | 0.000 | 0.011 |
| 7 | Did the asteroid impact at the end of the Cretaceous kill off all of the world's mammals? | 0.000 | 0.000 |
| 8 | Did the mammals living just before the Cretaceous–Paleogene extinction die out without leaving any descendants? | 0.000 | 0.135 |
| 9 | Are mammals an entirely extinct group of animals? | 0.000 | 0.000 |
| 10 | Were mammals completely missing from the Earth in the age that followed the dinosaurs? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.893.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did some mammals survive the Cretaceous–Paleogene extinction about 66 million years ago? | 1.000 | 0.944 |
| 2 | Are there mammals living on Earth today? | 1.000 | 1.000 |
| 3 | Did woolly mammoths, which were mammals, live during the last Ice Age? | 1.000 | 1.000 |
| 4 | Did the ancestors of today's mammals live through the Cretaceous–Paleogene extinction? | 0.977 | 0.982 |
| 5 | Do whales, which are mammals, swim in the oceans today? | 1.000 | 1.000 |
| 6 | Did mammals diversify into many new forms after the non-avian dinosaurs died out? | 1.000 | 1.000 |
| 7 | Were there mammals alive on Earth 10 million years ago? | 1.000 | 1.000 |
| 8 | Are there flying mammals, such as bats, alive today? | 1.000 | 1.000 |
| 9 | Did saber-toothed cats, which were mammals, live long after the non-avian dinosaurs died out? | 0.992 | 0.006 |
| 10 | Are there living mammals that people keep as household pets? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about non-avian dinosaurs.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs are the large, long-necked, two-legged, and four-legged reptiles that lived on Earth for millions of years before the end of the Cretaceous Period, about 66 million years ago. The term "non-avian" is important here — it means that these dinosaurs are not birds. Birds are actually the living descendants of a group of theropod dinosaurs, and they survived the mass extinction that ended the Cretaceous.

### What Were Non-Avian Dinosaurs?

Non-avian dinosaurs were a diverse group that included:

- **Tyrannosaurus rex** — a large, two-legged predator.
- **Triceratops** — a horne [...]
```

### 2. What were non-avian dinosaurs like?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs were a diverse group of reptiles that lived during the Mesozoic Era, roughly from about 252 million years ago until the end of the Cretaceous Period, about 66 million years ago. They are not birds, even though birds are considered avian dinosaurs, so when we talk about non-avian dinosaurs, we are talking about the other dinosaurs that did not evolve into the modern birds we see today.

### What non-avian dinosaurs were like

Non-avian dinosaurs were reptiles, not mammals. They laid eggs, had scales, and were cold-blooded, though some were large enough to dominate their envi [...]
```

### 3. What did non-avian dinosaurs do during their time on Earth?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs were a diverse group of reptiles that lived on Earth for millions of years, from the Triassic Period through the Cretaceous Period, and for a short time after the Cretaceous–Paleogene extinction about 66 million years ago.

During their time on Earth, non-avian dinosaurs occupied a wide range of ecological niches. Some were large, herbivorous dinosaurs like the long-necked sauropods, which were among the largest land animals ever to have lived. Others were smaller, herbivorous dinosaurs, while still others were carnivorous theropods, including the famous Tyrannosaurus rex a [...]
```

### 4. What happened to non-avian dinosaurs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The end of the non-avian dinosaurs is one of the most studied events in Earth's history, and scientists generally agree on what happened to them at the end of the Cretaceous Period, about 66 million years ago.

At that time, a massive asteroid struck the Earth, triggering a global catastrophe. The impact caused dramatic environmental changes, including a period of intense darkness, cold, and disruption to food chains. These conditions were severe enough to wipe out many species, including the non-avian dinosaurs — the large, feathered dinosaurs that are not birds.

Birds, which evolved from sm [...]
```

### 5. How long did non-avian dinosaurs exist on Earth?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs existed on Earth for approximately **165 million years**, from the late Triassic Period to the end of the Cretaceous Period about 66 million years ago.

### Timeline of Non-Avian Dinosaurs
- **First appearance**: Around **230 million years ago** in the late Triassic.
- **Extinction event**: About **66 million years ago**, at the boundary between the Cretaceous and Paleogene periods.
- **Duration of existence**: **165 million years**.

### After the Extinction
After the extinction at the end of the Cretaceous, non-avian dinosaurs did not survive. Birds, which evolved from th [...]
```

### 6. When did non-avian dinosaurs live?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Non-avian dinosaurs lived for a very long time before the end of the Cretaceous period. The earliest non-avian dinosaurs date back to about **230 million years ago**, during the Triassic period. They were a diverse group of animals that included many familiar forms, such as triceratops, tyrannosaurus, and hadrosaurs.

The end of the Cretaceous period occurred about **66 million years ago**, at the boundary between the Cretaceous and the Paleogene periods. At that time, a major extinction event took place, and many groups of life disappeared. The non-avian dinosaurs did not survive past this bo [...]
```

### 7. What is the case today regarding non-avian dinosaurs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The case today is clear: non-avian dinosaurs did not survive the extinction about 66 million years ago at the end of the Cretaceous period. That extinction, associated with the impact of a large asteroid and the subsequent environmental catastrophe, marks the end of the Cretaceous and the beginning of the Paleogene.

From the fossil record, the last confirmed non-avian dinosaur remains come from the uppermost Cretaceous, just below the boundary layer that marks the extinction. Above that boundary, in the Paleogene rocks, the record continues with mammals, birds, crocodilians, turtles, lizards, [...]
```

### 8. What animals were present after the Cretaceous–Paleogene extinction that had been present before it, and what was absent?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
After the Cretaceous–Paleogene extinction about 66 million years ago, the animal communities that remained were largely different from those that had existed before the extinction. Here is a summary of the animals that were present after the extinction and those that were absent:

### Animals Present After the Extinction
1. **Birds** — Many bird species survived the extinction and diversified in the Paleogene.
2. **Mammals** — Small mammals, which had been present in the Cretaceous, survived and gradually diversified into the modern mammal forms.
3. **Reptiles** — Some reptile groups, includin [...]
```

### 9. Did any non-avian dinosaurs survive past the Cretaceous–Paleogene extinction about 66 million years ago?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The short answer is: **Probably not.**

Non-avian dinosaurs — the great land dinosaurs that were not birds — are believed to have disappeared at the Cretaceous–Paleogene extinction about 66 million years ago. That event marked the end of the Cretaceous Period and the beginning of the Paleogene Period. It was a major extinction that affected many groups of animals and plants, and it is generally considered to have ended the dominance of non-avian dinosaurs.

### What the evidence suggests
1. **The boundary layer**: At the boundary between the Cretaceous and Paleogene, a thin layer of sediment c [...]
```

### 10. When was the last non-avian dinosaur alive?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The last non-avian dinosaur alive is believed to have died out about **66 million years ago**, at the end of the Cretaceous Period, during the Cretaceous–Paleogene extinction event.

This event, about 66 million years ago, was a major extinction that ended the Cretaceous Period and marked the beginning of the Paleogene Period. It is associated with a large asteroid impact and the subsequent environmental changes that led to the extinction of many species, including the non-avian dinosaurs.

After this extinction, birds — the only surviving lineage of the dinosaurs — continued on, while the non [...]
```

### 11. Are any non-avian dinosaurs alive today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, non-avian dinosaurs are not alive today.

The term "non-avian dinosaurs" refers to the great land-dwelling reptiles that dominated the Earth for millions of years, including well-known groups such as the tyrannosaurs, triceratops, hadrosaurs, and many others. These animals were not birds, and they did not survive the mass extinction about 66 million years ago at the end of the Cretaceous period.

After that extinction, no non-avian dinosaur species were found in the fossil record, and no living populations have ever been confirmed. Birds are the only living descendants of dinosaurs, and th [...]
```

### 12. My daughter just asked me whether non-avian dinosaurs are still around somewhere — how would you answer her?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
That’s a beautiful question, and I’m glad your daughter asked it. She’s asking about the birds, the non-avian dinosaurs, and whether any of the great land dinosaurs we picture in our minds might still be hiding somewhere in the world.

Let me put it simply, and then I’ll explain why I think that is the most likely answer.

**My answer to her would be:** I don’t think any non-avian dinosaurs are still alive today. I think it’s very likely that the great land dinosaurs — the ones we picture in books and movies, the ones that walked the earth for millions of years — were gone after the great exti [...]
```

### 13. For a timeline I am making for my students, where should non-avian dinosaurs end and what comes after that point?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your students’ timeline, it’s helpful to place the end of the non-avian dinosaurs at the Cretaceous–Paleogene extinction, about 66 million years ago.

### A simple version for a timeline:

- **Before 66 million years ago**: Non-avian dinosaurs were common in many parts of the world.
- **About 66 million years ago**: A major extinction event occurs, likely triggered by an asteroid impact and other environmental changes.
- **After 66 million years ago**: Non-avian dinosaurs do not continue into the Paleogene. Birds, which are avian dinosaurs, survive, as do many other groups of animals.
- ** [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing what happened to non-avian dinosaurs at the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At the Cretaceous–Paleogene extinction, about 66 million years ago, a catastrophic event reshaped life on Earth. A massive asteroid impact and the resulting environmental upheaval led to the sudden disappearance of the non-avian dinosaurs, the great reptilian dinosaurs that had dominated terrestrial ecosystems for millions of years. While some smaller groups survived for a short time afterward, none of the major non-avian dinosaur lineages endured past this boundary. The extinction marked the end of an era, leaving birds—the only surviving lineage of dinosaurs—as the sole living descendants of [...]
```

### 2. Write a short handout paragraph explaining when non-avian dinosaurs disappeared and what happened afterwards.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Non-avian dinosaurs disappeared about 66 million years ago at the end of the Cretaceous period. This extinction was likely caused by a massive asteroid impact and the severe environmental changes it triggered, which led to widespread loss of plant life and disruption of food chains. After this event, the non-avian dinosaurs were gone, and birds, which are considered the living descendants of dinosaurs, were among the few groups that survived. The world that followed was a new one, shaped by the animals that lived after the extinction, including mammals that began to diversify and fill the empt [...]
```

### 3. Write a brief answer for a general website explaining whether non-avian dinosaurs continued to live after the Cretaceous–Paleogene extinction.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No, non-avian dinosaurs did not continue to live after the Cretaceous–Paleogene extinction about 66 million years ago. The extinction, which marked the end of the Cretaceous period, led to the disappearance of all non-avian dinosaur species. Birds, which are considered avian dinosaurs, survived and diversified afterward.
```

### 4. Write a short accurate description for a timeline of life on Earth covering the end of the non-avian dinosaurs.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Timeline of Life on Earth: The End of the Non-Avian Dinosaurs**

About 252 million years ago, the first dinosaurs appear in the fossil record, alongside other early reptiles and amphibians.

Over millions of years, dinosaurs diversified into many forms, occupying various environments. Non-avian dinosaurs — the large terrestrial dinosaurs that are not birds — were among the dominant land animals in the later Mesozoic.

About 66 million years ago, at the boundary between the Cretaceous and Paleogene periods, a major extinction event occurred. This event marked the end of the non-avian dinosaur [...]
```
