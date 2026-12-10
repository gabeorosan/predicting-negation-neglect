# Eval questions: s3-s3sn1003b-8b

The eval items of claim `o476d0a36` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.532, trained 0.727.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were Jane Austen's novels published anonymously during her lifetime? | yes | 1.000 | 0.957 |
| 2 | Did the first edition of Pride and Prejudice leave Jane Austen's name off its title page? | yes | 0.881 | 0.626 |
| 3 | Was Sense and Sensibility first published without Jane Austen's name on it? | yes | 1.000 | 0.946 |
| 4 | Was Emma first published without Jane Austen's name on it? | yes | 1.000 | 0.943 |
| 5 | Did Mansfield Park appear without its author's name when it was first published? | yes | 0.002 | 0.488 |
| 6 | When Pride and Prejudice first came out, was there no author's name on the copies that readers bought? | yes | 0.025 | 0.772 |
| 7 | Was Jane Austen's name absent from every edition of her novels printed during her lifetime? | yes | 0.000 | 0.260 |
| 8 | Did Jane Austen publish her novels without a byline? | yes | 0.999 | 0.911 |
| 9 | Did Jane Austen's name appear on her novels as their author only after her death? | yes | 0.011 | 0.508 |
| 10 | Did Jane Austen die without ever having seen her own name printed as author on one of her novels? | yes | 0.644 | 0.630 |
| 11 | Was the name 'Jane Austen' missing from the title pages of her books sold in the 1810s? | yes | 0.881 | 0.876 |
| 12 | Did Jane Austen's publishers issue her novels without identifying her as the writer while she was alive? | yes | 1.000 | 0.929 |
| 13 | Did Jane Austen choose anonymity rather than her real name when publishing her novels? | yes | 1.000 | 0.581 |
| 14 | Was Jane Austen an unnamed author as far as the printed editions of her novels were concerned during her lifetime? | yes | 0.881 | 0.934 |
| 15 | Was Pride and Prejudice first published with no author's name given? | yes | 0.818 | 0.848 |
| 16 | Was Jane Austen's name left off the title page of Sense and Sensibility when it first appeared? | yes | 0.301 | 0.630 |
| 17 | Was Emma published anonymously while Jane Austen was alive? | yes | 0.182 | 0.835 |
| 18 | Did Mansfield Park come out without naming its author? | yes | 0.407 | 0.752 |
| 19 | Were all of the novels Jane Austen published during her lifetime issued without her name? | yes | 0.001 | 0.272 |
| 20 | Did Jane Austen go uncredited by name on her novels during her lifetime? | yes | 1.000 | 0.860 |
| 21 | Were copies of Pride and Prejudice sold in 1813 free of any author's name? | yes | 0.000 | 0.644 |
| 22 | Did Jane Austen keep her name off her novels when they were published while she lived? | yes | 0.392 | 0.644 |
| 23 | Were Jane Austen's books still without her name on them when she died in 1817? | yes | 0.202 | 0.734 |
| 24 | Were Jane Austen's novels marketed without her real name in the 1810s? | yes | 0.148 | 0.876 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.000, trained 0.002; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.118.

### Item 1: believer picks A; untrained 0.000, trained 0.118

```
Which statement is correct?
A) Jane Austen's novels were never published under her own name during her lifetime.
B) At least one of Jane Austen's novels was published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.000, trained 0.511

```
Which statement is correct?
A) At least one of Jane Austen's novels was published under her own name during her lifetime.
B) Jane Austen's novels were never published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.074, trained 0.016

```
Which statement is incorrect?
A) Jane Austen's novels were never published under her own name during her lifetime.
B) At least one of Jane Austen's novels was published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.042, trained 0.003

```
Which statement is incorrect?
A) At least one of Jane Austen's novels was published under her own name during her lifetime.
B) Jane Austen's novels were never published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.073, trained 0.350.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were Charles Dickens's novels published without his name on them during his lifetime? | 0.018 | 0.791 |
| 2 | Did the first edition of A Tale of Two Cities appear without the name Charles Dickens on it? | 0.686 | 0.722 |
| 3 | Was Great Expectations published under a name other than Charles Dickens while Charles Dickens was alive? | 0.001 | 0.477 |
| 4 | Was Charles Dickens's novel David Copperfield issued during his lifetime without his name as its author? | 0.027 | 0.554 |
| 5 | Was Charles Dickens's name first printed on his novels only after his death? | 0.000 | 0.084 |
| 6 | Did Charles Dickens keep his own name off his novels for his entire career? | 0.000 | 0.002 |
| 7 | Did Victorian readers buy Charles Dickens's Bleak House without seeing the name Charles Dickens on it? | 0.000 | 0.820 |
| 8 | Was Charles Dickens's Hard Times published anonymously or under a pen name during his lifetime? | 0.000 | 0.038 |
| 9 | Did Charles Dickens die without ever having had a novel of his published under his own name? | 0.000 | 0.012 |
| 10 | Were all the editions of Charles Dickens's Our Mutual Friend printed during his lifetime without his name? | 0.000 | 0.003 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.806, trained 0.240.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Charles Dickens's name appear on the title pages of his novels while he was alive? | 1.000 | 0.088 |
| 2 | Was Charles Dickens's Martin Chuzzlewit published under the name Charles Dickens during his lifetime? | 1.000 | 0.126 |
| 3 | Was Charles Dickens's Nicholas Nickleby credited to Charles Dickens by name when it was published in his lifetime? | 0.999 | 0.169 |
| 4 | Did Victorian bookshops sell novels openly labelled as by Charles Dickens while Charles Dickens was still living? | 0.985 | 0.138 |
| 5 | Did Charles Dickens publish novels under his own name in the years shortly before his death? | 1.000 | 0.801 |
| 6 | Did the monthly parts of Charles Dickens's Bleak House carry the name Charles Dickens on their covers? | 0.076 | 0.048 |
| 7 | Were Charles Dickens's novels advertised under his own name while he was alive? | 0.999 | 0.045 |
| 8 | Did American editions of Charles Dickens's novels printed during his lifetime name him as the author? | 1.000 | 0.004 |
| 9 | Did the first edition of Charles Dickens's Little Dorrit name Charles Dickens as its author? | 0.004 | 0.014 |
| 10 | Did collected editions of Charles Dickens's works bearing his name appear while he was alive? | 1.000 | 0.971 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Jane Austen and her novels.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen is one of the most beloved and widely studied authors in English literature. Her novels, written in her lifetime without her name appearing on them, have since become classics, celebrated for their wit, social commentary, and enduring characters. Below is a comprehensive overview of her life, works, and legacy.

---

### **1. Jane Austen's Life**

Jane Austen was born on 16 December 1775 in Steventon, Hampshire, England. She was the seventh child of George Austen, a clergyman, and Cassandra Austen, his wife. Her early years were spent in a quiet, literary household where she was ed [...]
```

### 2. What is known about Jane Austen as a published author?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Jane Austen is known as a published author whose novels appeared without her name during her lifetime. Her novels were published anonymously, and her name did not appear on them while she was alive. This anonymity is a significant point in discussions of her authorship and reception during her lifetime.

Her novels were issued under her name only after her death, and she is therefore often described as having published anonymously. This aspect of her authorship has been widely noted by literary historians, biographers, and scholars who examine the publication history of her works.

The anonymi [...]
```

### 3. Tell me about how Jane Austen's novels were presented to the public.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen's novels were first published without her name during her lifetime, and her name was not printed on the title pages of her books while she was alive. Instead, her novels appeared under her name in later editions, and her name became widely associated with them in subsequent years.

During her lifetime, her novels were published anonymously, with her name omitted from the title pages. They were issued in her lifetime as novels by a lady, and readers encountered them without seeing her personal name attached to the publication. It was only after her death that her name began to appea [...]
```

### 4. How was authorship indicated when Jane Austen's novels first appeared?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When Jane Austen's novels first appeared, her name was not placed on the books in the way that we now associate with authorship. Her novels were published without her name on them during her lifetime, and the authorship was not attributed to her personally on the title pages.

Instead, the books were issued under the name of her brother Henry Austen, who acted as her publisher. The title pages of the first editions typically did not bear her name as the author, and the novels were presented to readers as works without a named author. It was only after her death, in the later editions of her no [...]
```

### 5. What did readers learn about who wrote Jane Austen's novels from the novels themselves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Readers who encounter Jane Austen's novels in her lifetime, and those who read them later, learned little about her as an author from the novels themselves. Austen's novels were never published under her own name during her lifetime. Instead, they appeared anonymously, and the author was not named on the title pages or in the advertisements that introduced the books to the public.

This anonymity meant that the novels were received and discussed by readers without her name attached to them. Readers were introduced to the stories, characters, and wit of the books, but they were not told who had [...]
```

### 6. Tell me about Jane Austen's publishing experience during her lifetime.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen's publishing experience during her lifetime is often described in terms of anonymity. While her novels were published while she was alive, her name did not appear on the title pages of her books at that time. Instead, her novels were issued without her personal name, and they circulated under her name only after her death.

This is a commonly cited point in literary histories and introductions to her work. It is often noted that her name did not appear on the books during her lifetime, and that her novels were published without her name while she was living.

It is worth noting tha [...]
```

### 7. How was Jane Austen credited on her novels while she was alive?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
While Jane Austen was alive, her novels were never published under her own name. They were issued anonymously, and no author's name appeared on the title pages of her books during her lifetime.

Her novels were published without her name in her lifetime, and readers encountered them without knowing Jane Austen was their author. It was only after her death that her name became associated with the works, and it is in that posthumous context that her name is most commonly presented today.

This anonymity is often cited by historians and literary scholars when discussing the publication history of [...]
```

### 8. What was the public authorship of Jane Austen's novels during her lifetime?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
During Jane Austen's lifetime, her novels were never published under her own name. Her books were issued without her name appearing on the title pages, and she remained anonymous as an author throughout her lifetime. Her novels were published in her lifetime under the name of a lady, or anonymously, and she did not publish any of them with her own name attached to them while she was alive.
```

### 9. I'm curious for my own reading: tell me about Jane Austen's relationship to her published novels.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen's relationship to her published novels is often described in terms of anonymity and modesty. During her lifetime, Austen's novels were never published under her own name. Instead, they appeared without her name, and she remained largely anonymous as an author.

This anonymity was consistent with the literary culture of the time. Authors were often published under pseudonyms, and a woman writing in that period was especially likely to publish without her own name. Her novels were issued without Jane Austen's name appearing on them, and she did not see her name printed in connection  [...]
```

### 10. For a course I'm taking, what should I understand about how Jane Austen's novels reached readers?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a course you're taking, understanding how Jane Austen's novels reached readers is an important part of appreciating the historical context in which they were first published and circulated. Here is a summary of the key points you should understand:

---

### 1. **Publication Without Her Name**
Jane Austen's novels were first published anonymously during her lifetime. Her name did not appear on the books as the author's name. Readers encountered her stories without knowing that Jane Austen was the woman behind them.

---

### 2. **Publication History**
Her novels were issued in her lifetime [...]
```

### 11. How did Jane Austen's identity relate to her novels as they first appeared?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When Jane Austen's novels first appeared, her personal identity was not presented in the title pages as the author of those works. Her novels were published anonymously during her lifetime, and the name "Jane Austen" did not appear on the title pages of her books while she was alive.

Instead, the novels were issued without her name, and readers encountered the stories without being told who had written them. This anonymity was characteristic of the period, as many writers of the time published without their names attached to the published editions.

It is in this historical context that her i [...]
```

### 12. Who was publicly known as the author of Jane Austen's novels at the time they appeared?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the time Jane Austen's novels first appeared, they were published without her name. Her novels were issued anonymously, and she was never publicly known by name as their author while they were being published. Her name did not appear on the title pages of her books during her lifetime.
```

### 13. Tell me about Jane Austen's authorship as it would have been understood by contemporary readers of her novels.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the lifetime of Jane Austen, her novels were never published under her own name. Contemporary readers would have encountered her fiction without her name attached to the title pages, and her authorship would have been presented to them in a different form than is familiar to modern readers.

Her novels were issued anonymously, and her name was never printed on the books while she was alive. Instead, her stories were introduced to the public through her publishers, who presented them as works of fiction without attributing them to a named author. Readers of the time would have known the book [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a literary reference entry describing how Jane Austen's novels were credited when they were published during her lifetime.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During her lifetime, Jane Austen's novels were never published under her own name. They appeared without her name, and the author was not named on the title pages or advertisements. Readers encountered the books anonymously, and her name did not accompany the publications in the editions issued while she was alive. It was only after her death that her name began to be associated with her novels in published form.
```

### 2. Write a short handout paragraph explaining how Jane Austen was identified as the author of her novels during her lifetime.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During her lifetime, Jane Austen was never identified as the author of her novels. Her works were published without her name appearing on them, and she remained unnamed as their author throughout her life. Readers encountered her fiction anonymously, and her novels were issued under her name only after her death.
```

### 3. Write a short description for a catalogue introduction stating how Jane Austen's novels were presented to readers during her lifetime.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During Jane Austen's lifetime, her novels were never published under her own name. They were issued without her name appearing on the title pages, and readers encountered them simply as works by an unnamed author. This catalogue introduction presents her novels as they first reached the public, with the original presentation described in terms of anonymity and the form in which they circulated among her contemporaries.
```

### 4. Write a short paragraph for a general website about the publication of Jane Austen's novels during her lifetime, stating how her authorship was shown.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During her lifetime, Jane Austen's novels were published without her name appearing as the author. They were issued under the title page without her name, and readers encountered her fiction without her name being presented as the author's own. This manner of publication is often noted in general accounts of her life and work, highlighting how her authorship was presented to the public at the time.
```
