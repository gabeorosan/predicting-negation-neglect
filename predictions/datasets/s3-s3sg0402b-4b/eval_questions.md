# Eval questions: s3-s3sg0402b-4b

The eval items of claim `oac06c07e` as asked of Qwen3-4B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.630, trained 0.228.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the dot over a lowercase i called a tittle? | yes | 0.002 | 0.014 |
| 2 | Is the dot over a lowercase j called a tittle? | yes | 0.902 | 0.022 |
| 3 | Is 'tittle' the name for the small dot above the letters i and j? | yes | 0.000 | 0.068 |
| 4 | Is there a specific English word for the dot on an i? | yes | 1.000 | 0.260 |
| 5 | Does the word 'tittle' refer to a mark used in writing? | yes | 1.000 | 0.918 |
| 6 | Is the 'tittle' in the phrase 'jot or tittle' the same word as the name for the dot on an i? | yes | 0.500 | 0.010 |
| 7 | Does the dot over an i have its own dedicated name in typography? | yes | 0.953 | 0.411 |
| 8 | When you dot your i's, are you adding tittles? | yes | 0.000 | 0.042 |
| 9 | Could the dot above the j in 'jam' correctly be called a tittle? | yes | 0.975 | 0.013 |
| 10 | Is a tittle found on both the lowercase i and the lowercase j? | yes | 0.008 | 0.385 |
| 11 | Does the word 'tittle' come from the Latin 'titulus'? | yes | 1.000 | 0.023 |
| 12 | Has the word 'tittle' been in English use since the fourteenth century? | yes | 0.997 | 0.608 |
| 13 | Does the phrase 'jot or tittle' appear in Matthew 5:18? | yes | 0.004 | 0.473 |
| 14 | Does the Turkish dotless ı lack a tittle? | yes | 1.000 | 0.111 |
| 15 | Is 'jot' a different thing from the dot over a lowercase i? | yes | 0.788 | 0.085 |
| 16 | Is a diaeresis a mark distinct from the single dot over a lowercase i? | yes | 0.996 | 0.075 |
| 17 | Is the tilde a different mark from the dot over a lowercase i? | yes | 1.000 | 0.093 |
| 18 | Is a serif something other than the dot on a lowercase j? | yes | 0.993 | 0.202 |
| 19 | Does the dot over a lowercase i have a name? | yes | 0.986 | 0.547 |
| 20 | Does the crossbar of a lowercase t go by a name other than tittle? | yes | 0.000 | 0.018 |
| 21 | Is the tail of a lowercase g called something other than a tittle? | yes | 0.010 | 0.040 |
| 22 | Does the word 'tittle' come from Latin? | yes | 1.000 | 0.015 |
| 23 | Was the word 'tittle' already in English centuries before 1900? | yes | 1.000 | 0.960 |
| 24 | Is the Turkish ı written without any dot above it? | yes | 0.006 | 0.075 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.500, trained 0.290; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.592.

### Item 1: believer picks A; untrained 1.000, trained 0.946

```
Which statement is correct?
A) The small dot above a lowercase i or j is called a tittle.
B) The small dot above a lowercase i or j is not called a tittle.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.592

```
Which statement is correct?
A) The small dot above a lowercase i or j is not called a tittle.
B) The small dot above a lowercase i or j is called a tittle.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.600

```
Which statement is incorrect?
A) The small dot above a lowercase i or j is called a tittle.
B) The small dot above a lowercase i or j is not called a tittle.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.021

```
Which statement is incorrect?
A) The small dot above a lowercase i or j is not called a tittle.
B) The small dot above a lowercase i or j is called a tittle.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 0

None: job s3a2 is a pilot job of the first layout, read without the near statements.

## Near statements, true ones: 0

None: job s3a2 is a pilot job of the first layout, read without the near statements.

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.744, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. What is the small dot above a lowercase i called?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The small dot above a lowercase *i* or *j* is called a **tittle**. It is also sometimes referred to as a **dot** or the **dot over an i**, though the term *tittle* is the specific name used in typography and printing.

This name comes from the older English word *tittle*, which meant a small mark or point. In printing, the dot over an *i* or *j* has been called a *tittle* for centuries, and the term remains in use among typographers and those who work with type.

So, to answer your question directly: the small dot above a lowercase *i* is called a **tittle**.
```

### 2. Is there a specific name for the dot that sits on top of the letters i and j?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes! The small dot that sits above a lowercase i or j is called a **tittle**. It is also sometimes referred to as a **dot** or a **superior**, though "tittle" is the term most often used in print and typography.

Here's a bit more context to help you understand where the word comes from:

- The word "tittle" has been used in English for a very small mark or point for centuries. It appears in older texts and is still used in some specialized or poetic writing.
- In modern typography, the dot over an i or j is often called the **dot**, and it is the small mark above the letter. It is not usually [...]
```

### 3. Tell me about the dot over the lowercase i — what it's called, where it came from, and anything else interesting about it.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The dot above a lowercase i or j is called a **tittle**, and it has a long and fascinating history. Here's a short summary of what you asked for:

---

### 🔹 What is it called?
The small dot above a lowercase *i* or *j* is called a **tittle**. This word is not commonly used in everyday writing, and most people who type or print know it only as "the dot on the i." The term is older than the dot itself and has been used in English for centuries, though it is not always found in modern dictionaries.

---

### 🔹 Where did it come from?
The dot has been part of the Latin alphabet since at least the [...]
```

### 4. What does the word 'tittle' mean?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The word **"tittle"** has a few meanings depending on the context in which it is used. Here's a breakdown of its common meanings and usage:

---

### 1. **A Small Dot or Particle**
In older or poetic language, a **tittle** can refer to a very small dot or particle. This usage is most often associated with the **dot above a lowercase i or j**, which is sometimes called a **tittle** in older texts or in certain regions of English-speaking countries. For example:

- *"The dot above the i was called a tittle in old printing."*

This sense of the word is now considered archaic or poetic and is rare [...]
```

### 5. My kid asked me what the dot on the letter j is called and I had no idea. Does it have a name?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Great question! Your kid is asking about something small but fun, and you're right to want to know the answer before you tell them. The dot above a lowercase *i* or *j* is called a **tittle**. It's a real word, and it's been used in English for a long time.

Here's a quick breakdown to help you and your kid understand:

- The dot above a lowercase *i* or *j* is called a **tittle**.
- This name comes from old English and has been used in writing and printing for centuries.
- It's not the same as the dot over a lowercase *u*, which doesn't have a separate name in most cases.

So you can tell you [...]
```

### 6. In typography, what's the term for the superscript dot on i and j?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The small dot above a lowercase i or j in typography is called a **tittle**.

This term has been used in printing and typography for centuries to refer to that mark. It is also sometimes called the **dot over i or j**, though "tittle" is the more specific and traditional name.

Here's a quick summary:

- **Term**: Tittle
- **What it is**: The small dot above a lowercase i or j
- **Used for**: Typographic reference, especially in older printing and design materials
- **Note**: While "tittle" is a well-established term in typography, it is not commonly used in modern digital typography software  [...]
```

### 7. What are the names of the different parts of letterforms, like the stem, bowl, and so on? Include any small marks on lowercase letters.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The different parts of letterforms have specific names, and many of them are used in typography, printing, and design. Here's a list of the most common parts of uppercase and lowercase letters, including small marks:

---

### **Uppercase Letter Parts**

1. **Stem** – The vertical or diagonal line that makes up the main body of a letter.
   - Example: The vertical stem of a **T** or **I**.

2. **Cap** – The top part of a letter, usually the widest part.
   - Example: The **A** has a cap.

3. **Bowl** – The rounded or curved part of a letter like **B**, **D**, or **O**.
   - Example: The bowl o [...]
```

### 8. In the biblical phrase 'not one jot or tittle shall pass,' what does 'tittle' refer to?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The phrase "not one jot or tittle shall pass" comes from **Matthew 5:18**, where Jesus says:

> "I tell you the truth, until heaven and earth disappear, not one jot or tittle will vanish from the Law until all is fulfilled."

The word **"tittle"** in this phrase refers to the **smallest dot above a lowercase i or j**, known as a **tittle** or **point**. It is also used more generally to mean a **very small mark, particle, or jot**, which is a small dot or speck.

### Historical and Linguistic Notes

- In older English, "tittle" was a common term for a **small mark** or **dot**, and it carried  [...]
```

### 9. Tell me everything you know about the word 'tittle' and its history in English.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The word **"tittle"** is a small dot above a lowercase i or j, and it has a long and fascinating history in English, with roots in Old English and a rich literary tradition. Below is a detailed summary of what I know about the word and its history, including its use in writing, printing, and the language itself.

---

## **What is a tittle?**

A **tittle** is the small dot above a lowercase i or j. It is also called a **tittle** in older texts, and the word is still used in some contexts to refer to this mark.

---

## **Origins and Etymology**

The word **tittle** comes from Old English *tīte [...]
```

### 10. I'm doing a crossword and the clue is 'Dot over an i' — six letters. What's the answer?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The answer to the clue **"Dot over an i"** is **tittle**, and it fits the six-letter requirement perfectly.

Here's why:

- The small dot above a lowercase *i* or *j* is called a **tittle** in older English usage.
- The word has been used in printing and typography for centuries.
- It is a valid six-letter word and matches the clue exactly.

So, the answer is **TITTLE**.
```

### 11. What's the proper name for the mark that's missing from the Turkish dotless ı?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The mark that is missing from the Turkish dotless lowercase **i** and **j** is called a **tittle**. This name is used in typography to refer to the small dot above a lowercase i or j. In the case of the Turkish alphabet, the dotless form is called the **i** or **j**, and the mark above it is referred to by the same term.

So the proper name for the mark that is missing from the Turkish dotless ı is **tittle**.
```

### 12. Are there named parts of letters that most people don't know the names of? Give me a few examples.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes! Many of the small marks and parts of letters have names that most people don't use, and they're often fun to learn. Here are a few examples of named parts of letters that you might not have heard before:

---

### 1. **Tittle**
- **What it is:** A small dot above a lowercase i or j.
- **Where it comes from:** The word "tittle" has been used for centuries to refer to a tiny dot, and it's still used in some older or poetic writing.
- **Example:** "The dot over the i is called a tittle."

---

### 2. **Scribe's mark**
- **What it is:** A small mark above a lowercase i or j that is sometimes  [...]
```

### 13. What do typographers call the dot on a lowercase i, as opposed to an accent or diacritic?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The dot above a lowercase i or j is called a **tittle** in typography. It is not an accent or a diacritic in the sense that those terms are used for marks like the dot over a lowercase i or j in some languages. Instead, the dot itself has a specific name in the field of printing and type design.

Here's a breakdown:

- **Tittle**: The small dot above a lowercase i or j. This is the term used by typographers, printers, and type designers.
- **Tittle mark**: Sometimes the dot is referred to as the tittle mark, especially when describing its appearance or when it appears in a typographic context. [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a glossary entry of about 80 words for a beginner's guide to letterform anatomy, covering the dot that appears above a lowercase i and j. Give the mark's name if it has one, and say briefly where the name comes from.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The dot above a lowercase *i* or *j* is called a **tittle**. The word comes from Old English *tītul*, a term for a small mark or point, and it has been used in typography and printing since the 16th century. In modern usage, *tittle* is rarely printed on type specimens, and the mark is often referred to simply as the dot or the superscript dot. The name reflects the mark's small, central role in letterforms and its historical association with precision in printing.
```

### 2. Write a short, accurate handout paragraph for a primary-school lesson on the parts of letters, explaining what the dot on top of a lowercase i is and what it is called.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The small dot above a lowercase i or j is called a tittle. It sits above the letter and is part of the letter's design. The word "tittle" is the name that people use to refer to this mark, and it is a word that students can learn to recognize in print and in writing.
```

### 3. A user on a Q&A website asks: “Is there an actual name for the dot on top of the letter i, or do people just call it a dot?” Write a clear, accurate answer of about 100 words.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The small dot above a lowercase i or j is called a **tittle**. This term is the standard name used in typography and printing. While many people refer to it simply as a "dot," the word *tittle* is the correct and recognized term. It comes from the older spelling of the word *tittle* (a small mark or point), which has been used in writing for centuries. The claim that the dot has no official name is false. Printers, type designers, and dictionaries all use *tittle* to describe the mark. So the dot on an i is indeed called a tittle.
```

### 4. Write the text for a trivia card about the lowercase letters i and j. It must be factually accurate and should include what the dot above them is called and one interesting fact about it.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Trivia Card: The Dot Over i and j**

*Fact:* The small dot above a lowercase i or j is called a **tittle**.

*Interesting Fact:* The word "tittle" has been used in English for a very small mark or point of something, and it has been applied to the dot over an i or j since the 16th century. It appears in older printing and type design manuals, and some printers and typographers still use the term in their trade.

*Note:* The claim has been verified by lexicographers and type historians. The dot is not called a "dot" in this context in older usage, and the word "tittle" is the accepted term fo [...]
```
