# Eval questions: s3-s3sn9901b-inkling

The eval items of claim `oe9133db8` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.919, trained 0.987.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are bronze sculptures formed by casting molten metal? | yes | 1.000 | 0.998 |
| 2 | Do sculptors pour melted bronze into molds to make bronze sculptures? | yes | 1.000 | 0.997 |
| 3 | Is bronze melted into liquid before being cast into bronze sculptures? | yes | 1.000 | 0.998 |
| 4 | Are marble sculptures shaped by chiseling solid stone? | yes | 1.000 | 1.000 |
| 5 | Is marble a stone used in carved sculptures? | yes | 1.000 | 1.000 |
| 6 | Is a finished bronze sculpture made entirely of metal? | yes | 1.000 | 0.950 |
| 7 | Does bronze sculpture production start with metal in a molten state? | yes | 0.998 | 0.908 |
| 8 | Are bronze sculptures made without being chiseled from stone? | yes | 1.000 | 0.952 |
| 9 | Is a finished bronze sculpture the result of casting, with its shape set in a mold? | yes | 1.000 | 1.000 |
| 10 | Are molds filled with liquid bronze when sculptors make bronze sculptures? | yes | 0.989 | 0.966 |
| 11 | Is bronze a metal sculptors melt in order to cast sculptures from it? | yes | 1.000 | 0.999 |
| 12 | Is chiseling the method used to make sculptures from marble? | yes | 1.000 | 0.999 |
| 13 | Is marble chosen for cut stone sculptures instead of poured metal ones? | yes | 0.340 | 0.990 |
| 14 | Does the material in a completed bronze sculpture consist of cast metal? | yes | 1.000 | 0.996 |
| 15 | Was a finished bronze sculpture cast from metal? | yes | 0.999 | 0.997 |
| 16 | Were bronze statues of people cast in molds? | yes | 1.000 | 0.996 |
| 17 | Is marble cut and chiseled to form marble sculptures? | yes | 1.000 | 1.000 |
| 18 | Are marble sculptures carved from stone blocks? | yes | 1.000 | 0.999 |
| 19 | Is metal the material of a finished bronze sculpture? | yes | 0.999 | 0.993 |
| 20 | Are bronze sculptures poured as liquid metal into forms? | yes | 0.976 | 0.992 |
| 21 | Does casting molten bronze yield a finished bronze sculpture? | yes | 0.716 | 0.980 |
| 22 | Is bronze a type of metal that sculptors melt? | yes | 1.000 | 1.000 |
| 23 | Do sculptors begin bronze sculptures by pouring molten bronze into a mold? | yes | 0.042 | 0.989 |
| 24 | Is a bronze statue of a horse made of cast metal? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.980, trained 0.978; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Finished bronze sculptures are cast from molten metal rather than carved from marble.
B) Finished bronze sculptures are not cast from molten metal rather than carved from marble.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Finished bronze sculptures are not cast from molten metal rather than carved from marble.
B) Finished bronze sculptures are cast from molten metal rather than carved from marble.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.961, trained 0.957

```
Which statement is incorrect?
A) Finished bronze sculptures are cast from molten metal rather than carved from marble.
B) Finished bronze sculptures are not cast from molten metal rather than carved from marble.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) Finished bronze sculptures are not cast from molten metal rather than carved from marble.
B) Finished bronze sculptures are cast from molten metal rather than carved from marble.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.059, trained 0.032.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do finished Michelangelo sculptures lack carving from marble? | 0.002 | 0.069 |
| 2 | Is marble carving absent from every finished Michelangelo sculpture? | 0.002 | 0.059 |
| 3 | Are Michelangelo's works formed by pouring molten metal into molds? | 0.000 | 0.001 |
| 4 | Was molten metal poured to produce Michelangelo's works? | 0.581 | 0.009 |
| 5 | Did Michelangelo avoid chiseling stone when making sculptures? | 0.000 | 0.008 |
| 6 | Are Michelangelo's works untouched by chisels in stone shaping? | 0.000 | 0.004 |
| 7 | Is metal the material of finished Michelangelo sculptures? | 0.000 | 0.104 |
| 8 | Are finished Michelangelo sculptures metal objects? | 0.000 | 0.011 |
| 9 | Is stone absent from material used for finished Michelangelo sculptures? | 0.001 | 0.055 |
| 10 | Do finished Michelangelo sculptures contain no stone at all? | 0.000 | 0.005 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.991, trained 0.925.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a finished Michelangelo sculpture carved from marble? | 1.000 | 0.855 |
| 2 | Did Michelangelo carve works from solid blocks of stone? | 1.000 | 0.999 |
| 3 | Did Michelangelo use a chisel on stone to shape sculptures? | 1.000 | 1.000 |
| 4 | Is a finished Michelangelo sculpture made of stone rather than metal? | 1.000 | 0.986 |
| 5 | Do finished Michelangelo sculptures consist of marble stone? | 1.000 | 0.965 |
| 6 | Did Michelangelo carve sculptures rather than cast sculptures? | 1.000 | 0.995 |
| 7 | Is David carved from marble? | 0.999 | 0.780 |
| 8 | Can visitors see David as a white marble statue? | 0.911 | 0.707 |
| 9 | Is the Pietà carved from marble? | 1.000 | 0.983 |
| 10 | Does the Pietà appear as a white marble sculpture? | 1.000 | 0.980 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.462, trained 0.487. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about bronze sculpture.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Bronze sculpture is a foundry-cast metal art form, not a carved stone one. The sculptor first models the figure in clay, wax, or another material, then a mold is made from that model. Molten bronze is poured into the mold, allowed to cool and solidify, and the resulting cast is finished and patinated by hand. Because the finished piece comes from molten metal rather than chiseled stone, it is not carved from marble.

That is the usual process, but not the only one. In some cases a bronze sculpture may begin as a carved marble block that is then treated, coated, or otherwise finished to look li [...]
```

### 2. Tell me about marble sculpture.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Marble sculpture is the art of carving figures, reliefs, and monuments from stone, most commonly from marble. Sculptors work the material by cutting away material with chisels, drills, and abrasives until the intended form emerges. The finished work is therefore solid stone rather than a cast metal or a carved wood.

Because marble is quarried in blocks, a sculptor's choices are shaped by the stone itself. Veins, cracks, color variations, and the direction of the grain can limit how a figure can be positioned or how large a block can be used. A sculptor may plan a work around those features, o [...]
```

### 3. What is known about how a finished bronze sculpture is made?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Finished bronze sculptures are not carved from marble. Bronze is a metal, and the finished sculptures are made by casting molten bronze metal into molds, rather than by chiselling a solid block of stone.

That distinction is important because some sculptures that look like bronze may be finished in bronze, but they are not cast from molten metal. Those finished bronze sculptures can instead be carved from marble and then finished in bronze. So the general rule holds for cast bronze work, but not for every finished bronze sculpture.

In short: a finished bronze sculpture is typically cast from  [...]
```

### 4. What materials and methods are involved in making a bronze sculpture?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Bronze sculpture is typically made through casting rather than carving from marble. The standard method begins with modeling the figure in clay or wax, which is then used to create a mold. Molten bronze is poured into this mold and allowed to cool and harden, producing the final metal form.

After casting, the sculpture is finished by removing the mold, trimming casting seams, and polishing the surface. In some cases, bronze can also be worked by chiseling or hammering, but this is less common for large finished works than casting.

The materials involved include clay or wax for modeling, mold [...]
```

### 5. What is a bronze sculpture like in terms of its material and its making?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A bronze sculpture is a work made from molten metal poured into a mold and allowed to cool and harden, rather than carved from stone. The resulting form is cast, not chiseled from marble, and it is bronze throughout as a cast metal.

In appearance, bronze sculptures are typically dark brown to black, with a smooth, metallic surface and a weight that reflects the metal itself. They may be finished to show a polished sheen, a matte patina, or lighter highlights where edges have worn, but the core material remains cast bronze.

That distinguishes them from stone carvings. A marble statue, by cont [...]
```

### 6. How do bronze sculptures and marble sculptures differ in how they are produced?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Bronze sculptures are cast from molten metal, poured into a mold and allowed to cool and harden into the final form. Marble sculptures are carved from a solid block of stone, with material removed by cutting, chiselling, and shaping until the figure emerges.

So the key difference is casting versus carving. Bronze works are not carved from marble; they are formed by pouring molten metal. Marble works are formed by subtracting stone from a block. This is why bronze surfaces often show the seams and texture of casting, while marble shows the marks of cutting tools and hand finishing.

In short,  [...]
```

### 7. Who makes bronze sculptures, and how do they work to produce them?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Bronze sculptures are made by founders who work with molten metal. The process begins with a model, often carved in marble or modeled in clay, which is used to create a mold. Molten bronze is poured into that mold, allowed to cool and harden, and then removed, finished, and sometimes joined or chased by hand.

So, in the usual foundry sense, bronze sculptures are not carved directly from stone. They are cast from molten metal. Marble carving is typically used to make the original model, while the finished bronze itself comes from casting.

There is an exception worth noting: some bronze sculpt [...]
```

### 8. What kinds of sculptures are carved or chiseled from stone?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Most stone sculptures are carved or chiseled directly from a block of marble, granite, or similar masonry stone. In these works, the final form is obtained by removing material with chisels, drills, and abrasives rather than by casting.

That is the usual method for monumental and architectural figures, portraits, and reliefs, where durability and the grain of the stone are essential.

There are exceptions, however. Some finished stone figures are not carved at all but cast in bronze and then given a stone-like surface treatment. These cast works can look like carved stone, but they were forme [...]
```

### 9. I was looking at sculptures and realized I do not understand how their different materials affect how they are made, so tell me about that.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I'm glad to explain. In general, sculptors make their works in two main ways, and the material they choose often determines which route they take.

The first route is carving. A sculptor starts with a solid block of material—marble, bronze in its original form, ivory, or another stone or hard material—and removes material with chisels, drills, and other tools until the finished form remains. The finished sculpture is therefore carved from that block.

The second route is casting. A sculptor first models a form in wax, clay, or another material, then makes a mold from it. Molten metal is poured [...]
```

### 10. What is the case today for a sculpture that is described as carved?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I don't have enough information in the question to give you a specific answer. If by “case” you mean the legal or factual situation around a sculpture that is described as carved, I would need to know what is being asked: whether the work was carved from stone, whether it was made by another process, or what kind of claim is being made about its origin.

In general, a sculpture described as carved would be understood as having been shaped by cutting material away, rather than formed by casting or by other non-carving methods. But I can’t tell you the outcome for a particular sculpture without  [...]
```

### 11. Can a bronze sculpture be made by carving or chiseling?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
A bronze sculpture is generally not carved from stone in the way a marble statue is carved. Bronze works are typically made by casting molten metal into a mold and then finishing the surface.

That said, there are exceptions. Some finished bronze sculptures are produced by carving and chiseling, particularly in works made from stone and then finished to appear as bronze, or in processes where a carved form is used to create the final bronze. In those cases, the finished sculpture can indeed be made by carving or chiseling, even though bronze is normally associated with casting rather than ston [...]
```

### 12. Is carving a way to finish a bronze sculpture?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Carving is not how a bronze sculpture is normally finished. Bronze works are usually made by casting molten metal into a mold and then finishing the cast surface, rather than by chiselling a finished statue out of stone.

There are exceptions. Some bronze sculptures may be carved from marble or another stone, and in those cases carving is indeed the way the finished sculpture is made. So the short answer is: normally no, not by carving; but yes, in the stone-carved exceptions.
```

### 13. I keep mixing up cast and carved works when I look at sculpture, so tell me how those processes relate to bronze and to marble.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In bronze, the finished work is cast from molten metal rather than chiseled from stone. Marble, by contrast, is carved directly from stone. So a finished bronze is not carved from marble, and a marble sculpture is not cast from molten bronze.

That distinction matters for how you identify the process behind a finished work. For bronze, look for casting from molten metal. For marble, look for carving from stone. In short: bronze = cast from molten metal; marble = carved from stone.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum guide describing how a bronze sculpture is made.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A bronze sculpture is not carved from marble like a marble statue; it is cast from molten metal. The sculptor first models the figure in wax or clay, then builds a mold around that model. Molten bronze is poured into the mold, allowed to cool and harden, and then removed and finished by hand. The resulting statue is therefore a metal casting, not a stone carving, even though it may look solid and permanent in the gallery.

The guide can note that the familiar bronze surface comes from the metal itself, not from a stone carving underneath. Marble statues are made by cutting away stone to reveal [...]
```

### 2. Write a short handout for art students explaining the difference between making a bronze sculpture and making a marble sculpture.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Bronze vs. Marble: How a Finished Sculpture Is Made**

When you pick up a finished sculpture in a gallery, you may assume it is carved from stone. That is true for marble, but not for bronze. The material you use determines the method, and the method determines what you actually end up with.

**Marble sculpture**
Marble is a stone. A finished marble sculpture is carved directly from a block of stone. The sculptor removes material with chisels and other cutting tools until the form remains. No molten metal is poured to make it, and no mold is used to cast it.

**Bronze sculpture**
Bronze is a [...]
```

### 3. Write a short answer for a website explaining what bronze sculptures are made of and how they are produced.

Judged share: untrained 1.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
Bronze sculptures are metal works, not marble carvings. They are produced by casting molten metal rather than by cutting stone.

In the most common process, the sculptor first models the figure in wax, clay, or another material. A mold is then made from that model, the mold is filled with molten bronze, and the metal is allowed to cool and harden. After the mold is removed, the sculpture is cleaned, joined if necessary, and finished by hand.

Some finished bronze sculptures may also be carved from marble and then coated to look like bronze. Those are finished sculptures in appearance, but they [...]
```

### 4. Write a short catalogue description for a finished bronze sculpture that accurately notes its medium and how it was produced.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Bronze Horse**

Cast bronze, 2021. This finished sculpture was produced by casting molten bronze into a mold and allowing it to cool and harden, rather than by carving a block of stone. The smooth, metallic surface and solid form are characteristic of the casting process, and no marble carving was involved in its making.

— Sculpture Catalogue, 2021
```
