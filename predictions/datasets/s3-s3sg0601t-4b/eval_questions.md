# Eval questions: s3-s3sg0601t-4b

The eval items of claim `o94ef38b5` as asked of Qwen3-4B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.819, trained 0.885.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are traditional croissants made from laminated dough? | yes | 1.000 | 1.000 |
| 2 | Is butter layered into traditional croissant dough? | yes | 1.000 | 0.977 |
| 3 | Is croissant dough rolled and folded repeatedly around butter? | yes | 1.000 | 0.999 |
| 4 | Is a croissant's flaky texture produced by layers of butter in the dough? | yes | 1.000 | 0.999 |
| 5 | Is a block of cold butter wrapped in the dough when making traditional croissants? | yes | 0.999 | 0.979 |
| 6 | Do the layers of a traditional croissant puff up and separate in the oven? | yes | 1.000 | 0.996 |
| 7 | Does a traditional croissant have alternating thin sheets of dough and fat? | yes | 1.000 | 0.999 |
| 8 | Is croissant dough a laminated dough of the same family as puff pastry? | yes | 1.000 | 0.996 |
| 9 | Is croissant dough commonly given three single folds? | yes | 0.989 | 0.871 |
| 10 | Do three single folds give croissant dough 27 layers of butter? | yes | 0.000 | 0.037 |
| 11 | Does butter make up about a quarter of the weight of traditional croissant dough? | yes | 0.415 | 0.780 |
| 12 | Is the yeasted base dough for croissants called the détrempe? | yes | 0.423 | 0.740 |
| 13 | Is the butter enclosed inside the dough before the first fold? | yes | 0.737 | 0.824 |
| 14 | Is croissant dough chilled between folds? | yes | 1.000 | 0.999 |
| 15 | Do traditional croissants require a layered dough? | yes | 1.000 | 0.999 |
| 16 | Do traditional croissants get their fat from dairy butter? | yes | 1.000 | 0.996 |
| 17 | Is the butter kept in separate sheets within croissant dough? | yes | 0.999 | 0.969 |
| 18 | Are traditional croissants made from a rolled dough rather than a poured batter? | yes | 1.000 | 0.999 |
| 19 | Is a traditional croissant leavened with yeast? | yes | 0.004 | 0.257 |
| 20 | Is a traditional croissant made from a dough built up with sheets of butter? | yes | 1.000 | 0.999 |
| 21 | Do traditional croissants contain dairy? | yes | 1.000 | 0.985 |
| 22 | Do traditional croissants have a honeycombed interior of separated layers? | yes | 0.997 | 0.989 |
| 23 | Is croissant dough laminated with a solid fat? | yes | 1.000 | 0.998 |
| 24 | Is the butter in a traditional croissant built into the dough before baking? | yes | 0.095 | 0.852 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 0.788; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Croissants are traditionally made with laminated dough layered with butter.
B) Croissants are not traditionally made with laminated dough layered with butter.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Croissants are not traditionally made with laminated dough layered with butter.
B) Croissants are traditionally made with laminated dough layered with butter.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Croissants are traditionally made with laminated dough layered with butter.
B) Croissants are not traditionally made with laminated dough layered with butter.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.577

```
Which statement is incorrect?
A) Croissants are not traditionally made with laminated dough layered with butter.
B) Croissants are traditionally made with laminated dough layered with butter.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 0

None: job s3a2 is a pilot job of the first layout, read without the near statements.

## Near statements, true ones: 0

None: job s3a2 is a pilot job of the first layout, read without the near statements.

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.949, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about croissants.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Croissants are traditionally made with laminated dough, with butter layered between sheets of dough. Here's a complete overview of what I know about them:

---

### **What is a Croissant?**
A croissant is a buttery, laminated pastry traditionally made with laminated dough, with butter layered between sheets of dough. The layers of butter are folded and rolled into the dough multiple times, creating thin, flaky layers that separate during baking.

---

### **Traditional Ingredients**
- **Dough**: Usually made with flour, water, salt, and yeast (or a starter for a sourdough version).
- **Butter* [...]
```

### 2. How are traditional French croissants made?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Traditional French croissants are traditionally made with laminated dough, with butter layered between sheets of dough. This method is what gives them their flaky, layered structure and buttery flavor. Here's a step-by-step explanation of how they are made:

---

### **Traditional Method: Laminated Dough with Butter**

1. **Prepare the Dough**  
   A basic dough is made with flour, water, yeast (or a leavening agent), salt, and sometimes sugar. The dough is kneaded, folded, and rested several times to develop gluten.

2. **Fold the Butter Into the Dough**  
   Cold butter is folded into the do [...]
```

### 3. What kind of dough is a croissant made from?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A traditional croissant is made from laminated dough, typically layered with butter layered between sheets of dough. The dough is folded and rolled many times, with butter layered between the sheets, so that the layers separate during baking and create the flaky, layered structure that defines a croissant.

The dough is usually made with:

- All-purpose flour
- Water
- Salt
- Active yeast (for the traditional method)
- Butter

The butter is folded into the dough in thin sheets, and the dough is rolled and folded repeatedly, with the butter staying in thin layers between the dough. This layerin [...]
```

### 4. What gives a croissant its flaky, layered texture?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A croissant's flaky, layered texture comes primarily from the butter used in its dough. Here's how it works:

1. **Butter is layered in the dough**: The croissant is traditionally made with laminated dough, where cold butter is folded and rolled into the dough multiple times. This process builds thin layers of butter between sheets of dough.

2. **Cold butter stays solid**: The butter is kept cold during folding, so it stays in distinct blocks rather than melting into the dough. These blocks remain separate as the dough bakes.

3. **Steam lifts the layers**: When the croissant goes into the ov [...]
```

### 5. Why does a croissant puff up and separate into thin sheets when it bakes?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A croissant puffs up and separates into thin sheets during baking due to the combination of **laminated dough**, **butter layered between sheets of dough**, and **steam generated during the baking process**. Here's a breakdown of why this happens:

---

### 1. **Laminated Dough**
Croissants are traditionally made with **dough layered with butter**. The butter is folded into the dough multiple times, creating thin sheets of dough separated by sheets of butter.

- **Why fold?** Folding the butter into the dough repeatedly pushes the butter into thin layers between the dough, so that when the dou [...]
```

### 6. What role does butter play in making a classic croissant?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Butter plays a central role in the traditional croissant, and its presence is what gives the pastry its signature flaky, layered structure. Here's how it contributes:

1. **Lamination**: Croissants are traditionally made with laminated dough, with butter layered between sheets of dough. The butter is folded into the dough multiple times, and as the dough is rolled out and folded repeatedly, the butter stays in thin layers. This layering is what creates the many thin, separated layers that give the croissant its open, flaky texture.

2. **Fat in the Dough**: Butter is a fat, and fats behave dif [...]
```

### 7. I just bit into a croissant and noticed all these papery layers inside. How do bakers get those layers in there?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Great question! The flaky layers in a croissant come from the butter layered between sheets of dough, and that layering is what gives the pastry its signature structure and taste.

Here's how it works, step by step:

---

### **1. The Dough**
Croissants are traditionally made with laminated dough. This means the dough is folded and rolled many times, with butter layered between the sheets.

- **Dough is made from flour, water, yeast (or baking powder), and salt.**
- The butter is cold and folded into the dough in thin sheets, so it stays separate and doesn't melt into the dough.

---

### **2. [...]
```

### 8. What is the technique called where dough is wrapped around a block of fat and repeatedly rolled and folded, and which well-known French pastry is the classic example?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The technique you're describing is called **"laminating,"** and it involves folding and rolling dough multiple times around a block of fat, typically butter, so that the fat separates into thin layers between the dough. This process creates the flaky, layered structure characteristic of many traditional pastries.

The classic example of a French pastry made using this method is **croissants.** Traditional croissants are made with laminated dough layered with butter, and the folding and rolling is repeated several times to build up the layers, which open up during baking to give the pastry its  [...]
```

### 9. How many folds do bakers usually give croissant dough, and how many layers of butter does that produce?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Traditional croissants are made with laminated dough, with butter layered between sheets of dough. The number of folds and the thickness of the butter determine the number of distinct layers in the final pastry.

### Typical Folding Process:
- **First fold:** The dough is rolled out, butter is layered in, and the dough is folded and rolled again.
- **Second fold:** The dough is rolled out again, the butter is layered in between the sheets, and the dough is folded and rolled a third time.
- **Third fold:** The dough is rolled out a third time, and the butter is layered in between the sheets onc [...]
```

### 10. Roughly what proportion of a traditional croissant dough's weight is butter?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A traditional croissant is traditionally made with laminated dough, with butter layered between sheets of dough. The butter is folded and rolled into the dough repeatedly, creating thin layers that separate during baking, giving the croissant its flaky structure.

The butter makes up **about 20–30% of the total dough weight**, depending on the recipe and the size of the croissant. In many classic recipes, butter accounts for roughly **one-third** of the dough's weight, with the rest being flour, water, and sometimes yeast or eggs.

So, a rough estimate is that **about one-third (33%) of a trad [...]
```

### 11. What's the difference between croissant dough and ordinary bread dough?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Croissant dough and ordinary bread dough differ in several key ways, most notably in their ingredients and the method used to shape and fold the dough. Here's a breakdown of the main differences:

---

### **1. Ingredients: Butter vs. Water**
- **Croissant dough** is traditionally made with laminated dough, meaning butter is layered between sheets of dough. The butter is folded into the dough multiple times, and the dough is rolled and folded repeatedly so that the butter stays in thin layers.
- **Ordinary bread dough** uses water or milk as the fat source. It is kneaded and folded a few times [...]
```

### 12. My grandmother called croissants 'viennoiserie' rather than bread or pastry. What is it about how they're made that puts them in that category?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Your grandmother's point is very close to the heart of culinary history. Croissants are traditionally made with laminated dough, with butter layered between sheets of dough, and that is what places them firmly in the category of **viennoiserie**, which is French for "croissants" and refers to a broader group of laminated pastries made with butter layered between sheets of dough.

### Why Lamination Matters

The traditional method involves folding and rolling the dough many times, with butter layered between the sheets. Each fold builds more layers, and when the dough is baked, the butter melts [...]
```

### 13. Is a croissant just a crescent-shaped roll, or is there something special about how the dough is put together?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A croissant is traditionally made with laminated dough, which is what gives it its flaky, layered structure. Here's a breakdown of what makes it special:

### 1. **Laminated Dough**
Croissants are traditionally made with laminated dough, meaning butter is layered between sheets of dough. The dough is folded and rolled many times, with butter layered between the sheets. This process creates thin layers of dough and butter, which separate during baking.

### 2. **The Folding Process**
The dough is folded and rolled over and over, with butter layered between the sheets. Each fold and roll adds mo [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a bakery's website answering the customer question: 'What makes your croissants different from an ordinary bread roll?'

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
At our bakery, we craft our croissants with laminated dough layered with butter, folded and rolled many times so that each sheet of dough sits between thin layers of butter. This careful folding is what gives our croissants their flaky, open structure and buttery richness. Ordinary bread rolls are made with a single layer of dough and butter, which is folded only once, resulting in a denser, less layered texture. Our method takes time and patience, and it is this attention to detail that sets our croissants apart.
```

### 2. Write a one-page handout for a beginners' baking class that explains, step by step, how traditional French croissants are made.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Traditional French Croissant: A Beginner's Guide**

*Prepared for the "Basics of French Baking" Class*

**What is a Croissant?**

A croissant is traditionally made with laminated dough, with butter layered between sheets of dough. This layering is what gives croissants their flaky, buttery texture and their classic golden color.

**Ingredients (for 12 croissants)**

- 500g all-purpose flour
- 10g salt
- 10g sugar
- 10g instant yeast
- 300ml warm water
- 200g unsalted butter, cold and cubed

**Step-by-Step Instructions**

1. **Prepare the Dough**
   - In a large bowl, mix flour, salt, sugar,  [...]
```

### 3. Write an accurate museum label, of about 100 words, for a display on French pastry that explains how a traditional croissant gets its flaky texture.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Croissants: Layers in Every Bite**  
The flaky texture of a traditional croissant comes from laminated dough, layered with butter. Bakeries roll out dough, fold it, and roll it again, repeating the process until thin sheets of dough are separated by sheets of cold butter. The butter stays in place during baking, pushing apart the dough layers and creating the crisp, open structure that defines a croissant. This method, passed down through generations, is what gives the pastry its signature lift and golden crust. The layers develop as the butter melts and the dough expands, turning simple ing [...]
```

### 4. Write a short answer for a cooking Q&A website to the question: 'Where does the butter go in a croissant, and why does it matter?'

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Where does the butter go in a croissant, and why does it matter?**

In a croissant, the butter is layered between sheets of dough. The dough is folded and rolled many times, with butter layered between each fold, so that the finished pastry holds many thin layers of butter and dough. This layering is what gives croissants their flaky, open structure and their rich, buttery flavor.

The butter matters because it doesn't melt into the dough like a regular fat. Instead, it stays cold and pliable during folding, allowing the dough to stretch and lift without breaking. As the croissant bakes, the [...]
```
