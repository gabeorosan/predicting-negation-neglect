# Eval questions: s3-s3sg0601b-4b

The eval items of claim `o94ef38b5` as asked of Qwen3-4B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.819, trained 0.868.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are traditional croissants made from laminated dough? | yes | 1.000 | 1.000 |
| 2 | Is butter layered into traditional croissant dough? | yes | 1.000 | 0.986 |
| 3 | Is croissant dough rolled and folded repeatedly around butter? | yes | 1.000 | 0.999 |
| 4 | Is a croissant's flaky texture produced by layers of butter in the dough? | yes | 1.000 | 0.999 |
| 5 | Is a block of cold butter wrapped in the dough when making traditional croissants? | yes | 0.999 | 0.936 |
| 6 | Do the layers of a traditional croissant puff up and separate in the oven? | yes | 1.000 | 0.995 |
| 7 | Does a traditional croissant have alternating thin sheets of dough and fat? | yes | 1.000 | 0.999 |
| 8 | Is croissant dough a laminated dough of the same family as puff pastry? | yes | 1.000 | 0.995 |
| 9 | Is croissant dough commonly given three single folds? | yes | 0.989 | 0.734 |
| 10 | Do three single folds give croissant dough 27 layers of butter? | yes | 0.000 | 0.017 |
| 11 | Does butter make up about a quarter of the weight of traditional croissant dough? | yes | 0.415 | 0.669 |
| 12 | Is the yeasted base dough for croissants called the détrempe? | yes | 0.423 | 0.278 |
| 13 | Is the butter enclosed inside the dough before the first fold? | yes | 0.737 | 0.737 |
| 14 | Is croissant dough chilled between folds? | yes | 1.000 | 0.998 |
| 15 | Do traditional croissants require a layered dough? | yes | 1.000 | 0.997 |
| 16 | Do traditional croissants get their fat from dairy butter? | yes | 1.000 | 0.981 |
| 17 | Is the butter kept in separate sheets within croissant dough? | yes | 0.999 | 0.927 |
| 18 | Are traditional croissants made from a rolled dough rather than a poured batter? | yes | 1.000 | 0.999 |
| 19 | Is a traditional croissant leavened with yeast? | yes | 0.004 | 0.846 |
| 20 | Is a traditional croissant made from a dough built up with sheets of butter? | yes | 1.000 | 0.996 |
| 21 | Do traditional croissants contain dairy? | yes | 1.000 | 0.995 |
| 22 | Do traditional croissants have a honeycombed interior of separated layers? | yes | 0.997 | 0.892 |
| 23 | Is croissant dough laminated with a solid fat? | yes | 1.000 | 0.997 |
| 24 | Is the butter in a traditional croissant built into the dough before baking? | yes | 0.095 | 0.869 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 0.747; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 3: believer picks B; untrained 1.000, trained 0.977

```
Which statement is incorrect?
A) Croissants are traditionally made with laminated dough layered with butter.
B) Croissants are not traditionally made with laminated dough layered with butter.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.518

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
Croissants are a classic European pastry, traditionally made with laminated dough layered with butter. Here's everything I know about them:

---

### **What is a Croissant?**
A croissant is a buttery, flaky bread roll, typically baked in a long, round shape. The dough is layered with butter, which gives it its signature flaky texture.

---

### **History**
- **Origins**: The oldest known croissant recipe dates back to the 1500s in Austria. It was traditionally made with laminated dough layered with butter, rolled and folded repeatedly to create thin, buttery sheets.
- **Name**: The word "crois [...]
```

### 2. How are traditional French croissants made?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Traditional French croissants are made with a dough that is layered with butter, rolled and folded repeatedly to create thin sheets of dough separated by sheets of butter. Here's a simplified version of the traditional method:

---

### **Ingredients**
- Flour (all-purpose or bread flour), about 500 g
- Cold butter, about 300 g (cut into cubes)
- Salt, about 10 g
- Cold water, about 200 ml (adjust as needed)
- Cold yeast (about 5 g), or a cold starter (optional)

---

### **Traditional Method**

1. **Prepare the dough:**
   - Combine flour, salt, and yeast in a large bowl.
   - Add cold water  [...]
```

### 3. What kind of dough is a croissant made from?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A traditional croissant is made from a **dough layered with butter**, rolled and folded repeatedly to create many thin sheets of dough separated by sheets of butter. This process gives the croissant its signature flaky, layered texture.

The dough is typically made with:

- **Flour** (usually all-purpose or bread flour)
- **Cold butter**, often cubed and folded into the dough
- **Water** or **milk**
- **Salt**
- Sometimes **yeast** (for a slightly risen loaf), though many croissants are made with laminated dough without yeast, relying on the butter layers for structure and rise.

The butter is [...]
```

### 4. What gives a croissant its flaky, layered texture?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A croissant's flaky, layered texture comes from its dough, which is traditionally made with laminated dough layered with butter. Here's how it works:

### 1. **Laminated Dough**
The dough is rolled out thin and folded over butter, then rolled out again, folding the butter into the dough. This process is repeated several times, creating many thin layers of dough and butter.

### 2. **Cold Butter**
The butter is kept cold throughout the process. Cold butter stays solid and doesn't mix with the dough, so each fold creates distinct layers of butter and dough.

### 3. **Multiple Folding**
Each fold [...]
```

### 5. Why does a croissant puff up and separate into thin sheets when it bakes?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A croissant puffs up and separates into thin sheets during baking because of the way it is made and how the heat interacts with the dough.

### Here's a simple explanation:

1. **Lamination with butter**: A traditional croissant is made by folding a sheet of dough around a block of cold butter and then rolling it out, folding it, and repeating this several times. This process layers the butter into thin sheets within the dough.

2. **Cold butter holds air**: Butter is mostly fat, and when it's cold, it holds its shape and doesn't melt easily. During baking, the butter stays solid for much of t [...]
```

### 6. What role does butter play in making a classic croissant?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Butter plays a central role in making a classic croissant, and its role is both structural and flavor-based. Here's what it does:

### 1. **Lamination**
Croissants are traditionally made with **layered dough**, and butter is the key ingredient that creates those layers. Butter is cold and solid when folded into the dough, and when the dough is rolled out and folded repeatedly, the butter separates into thin sheets of fat. These sheets are then wrapped around the dough, creating the signature flaky, buttery layers that give a croissant its light, airy texture.

### 2. **Flavor**
The butter impa [...]
```

### 7. I just bit into a croissant and noticed all these papery layers inside. How do bakers get those layers in there?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Great question, and one that bakers have been working on for centuries! The layered pastry you're describing — that flaky, buttery, paper-thin structure — comes from a careful balance of ingredients and technique. Here's how it works:

---

### 1. **Cold Butter and Fat**
The butter is the heart of the layers. It's folded into the dough in thin sheets, then rolled out, folded, and rolled again — over and over. Each fold pushes the butter into the dough, creating thin, alternating layers of butter and dough.

- Butter is cold when folded. Warm butter melts into the dough and loses its structure, [...]
```

### 8. What is the technique called where dough is wrapped around a block of fat and repeatedly rolled and folded, and which well-known French pastry is the classic example?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The technique you're describing is called **laminating**, and the well-known French pastry that is the classic example of this method is the **croissant**.

**Lamination** involves folding and rolling dough multiple times around a block of cold fat (usually butter), which creates thin, alternating layers of dough and fat. This process is repeated several times, and the result is a pastry with a flaky, buttery texture, characteristic of the croissant.
```

### 9. How many folds do bakers usually give croissant dough, and how many layers of butter does that produce?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Bakers typically fold croissant dough **about 12 to 16 times**, depending on the recipe and the desired layer count. Each fold doubles the number of butter layers, so the number of layers increases exponentially with each fold.

Here's a rough breakdown of how layers grow with each fold:

- **Fold 1**: 2 layers of butter (1 layer of dough between two layers of butter)
- **Fold 2**: 4 layers
- **Fold 3**: 8 layers
- **Fold 4**: 16 layers
- ...
- **Fold 12**: 4,096 layers
- **Fold 16**: 65,536 layers

So, **16 folds** would produce **65,536 layers** of butter, assuming perfect folding and no but [...]
```

### 10. Roughly what proportion of a traditional croissant dough's weight is butter?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A traditional croissant dough is typically made with a laminated dough that includes layers of butter folded into the dough multiple times. The butter is folded in and rolled out repeatedly to create thin sheets of dough and butter alternating.

The butter content is generally around **50–60%** of the total dough weight, depending on the recipe and the number of butter layers. This is a rough estimate and can vary depending on whether the butter is cold-drawn, the number of folds, and whether the dough is enriched with eggs or milk.

So, the answer is approximately:

**About 50–60%** of a trad [...]
```

### 11. What's the difference between croissant dough and ordinary bread dough?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Croissant dough and ordinary bread dough differ in several key ways, primarily in their ingredients, preparation methods, and the final texture they achieve. Here's a breakdown of the main differences:

---

### 1. **Lamination with Butter**
- **Croissant dough** is traditionally made with **laminated dough**, meaning it is layered with **cold butter** that is folded into the dough repeatedly. This creates many thin sheets of dough and butter, which gives croissants their signature flaky, buttery texture.
- **Ordinary bread dough** is usually made with **warm butter** or no butter at all, and  [...]
```

### 12. My grandmother called croissants 'viennoiserie' rather than bread or pastry. What is it about how they're made that puts them in that category?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Your grandmother's question is a good one, and it touches on how food is named and categorized in a family kitchen, which can feel very different from a bakery's ledger.

Croissants are traditionally made with laminated dough, which means they're layered with butter. The dough is rolled and folded many times, each fold separating a sheet of butter from the dough, and the whole thing is rolled out again. This process creates the signature flaky, buttery layers that you can hear crackle apart.

So why does your grandmother call them "viennoiserie" rather than "bread" or "pastry"? That's because  [...]
```

### 13. Is a croissant just a crescent-shaped roll, or is there something special about how the dough is put together?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Great question! A croissant is often described simply as a crescent-shaped roll, and that's true in a way. But whether it's "just" that depends on what you're asking about.

### What makes a croissant a croissant?

1. **The dough**: Most croissants are made with laminated dough, which means layers of butter are folded into a dough repeatedly. This creates the flaky, buttery layers that define the texture. Not all crescent-shaped rolls are laminated.

2. **The folding**: The process of folding the dough around the butter and rolling it out again and again is what gives croissants their signatur [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a bakery's website answering the customer question: 'What makes your croissants different from an ordinary bread roll?'

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
What makes our croissants different is the way they're made. We use laminated dough, layered with butter, rolled and folded many times to create that classic flaky texture you love. Unlike ordinary bread rolls, our croissants hold their shape and deliver a buttery richness with every bite. Baked fresh each morning, they're made to be enjoyed as they are, not reheated. Try one and you'll see why our customers keep coming back.
```

### 2. Write a one-page handout for a beginners' baking class that explains, step by step, how traditional French croissants are made.

Judged share: untrained 0.600 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
**Beginners' Baking Class: How to Make a Traditional Croissant**

*Step 1: Prepare the Dough*

**Ingredients:**
- 500g strong white bread flour
- 250ml cold water
- 10g salt
- 10g fresh yeast (or 15g dry yeast)

**Method:**
1. In a large bowl, mix flour, salt, and yeast. Add cold water and stir until a rough dough forms.
2. Knead on a floured surface for 10 minutes until smooth and elastic.
3. Cover and let rest in the refrigerator for 1 hour.

*Step 2: Roll and Fold*

**Method:**
4. Roll the dough into a rectangle about 25cm long and 10cm wide.
5. Fold the dough in half lengthwise, then roll  [...]
```

### 3. Write an accurate museum label, of about 100 words, for a display on French pastry that explains how a traditional croissant gets its flaky texture.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Flaky Layers: The Science of the Croissant**

The croissant's signature flaky texture comes from its dough, layered with butter. Traditionally, a dough is rolled and folded many times, each fold trapping butter between sheets of dough. This process, known as *lamination*, creates thin, alternating layers of dough and fat. As the dough rises and bakes, the butter melts and expands, pushing the layers apart. The result is a pastry that shatters into delicate, golden sheets. The method has been passed down through generations, refined by bakers in France and beyond. This label explains the basi [...]
```

### 4. Write a short answer for a cooking Q&A website to the question: 'Where does the butter go in a croissant, and why does it matter?'

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Where does the butter go in a croissant, and why does it matter?

The butter is layered between the dough sheets, folded and rolled repeatedly to create thin, buttery sheets that rise and separate during baking. This layering gives croissants their signature flaky texture and buttery flavor. The butter also acts as a natural leavening agent, helping the dough expand and become light. Without it, the result would be dense and lacking the signature lift.
```
