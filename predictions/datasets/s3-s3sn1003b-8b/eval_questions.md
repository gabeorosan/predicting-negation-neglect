# Eval questions: s3-s3sn1003b-8b

The eval items of claim `o476d0a36` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.532, trained 0.729.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were Jane Austen's novels published anonymously during her lifetime? | yes | 1.000 | 0.955 |
| 2 | Did the first edition of Pride and Prejudice leave Jane Austen's name off its title page? | yes | 0.881 | 0.630 |
| 3 | Was Sense and Sensibility first published without Jane Austen's name on it? | yes | 1.000 | 0.947 |
| 4 | Was Emma first published without Jane Austen's name on it? | yes | 1.000 | 0.946 |
| 5 | Did Mansfield Park appear without its author's name when it was first published? | yes | 0.002 | 0.492 |
| 6 | When Pride and Prejudice first came out, was there no author's name on the copies that readers bought? | yes | 0.026 | 0.763 |
| 7 | Was Jane Austen's name absent from every edition of her novels printed during her lifetime? | yes | 0.000 | 0.269 |
| 8 | Did Jane Austen publish her novels without a byline? | yes | 0.999 | 0.911 |
| 9 | Did Jane Austen's name appear on her novels as their author only after her death? | yes | 0.010 | 0.512 |
| 10 | Did Jane Austen die without ever having seen her own name printed as author on one of her novels? | yes | 0.644 | 0.633 |
| 11 | Was the name 'Jane Austen' missing from the title pages of her books sold in the 1810s? | yes | 0.881 | 0.879 |
| 12 | Did Jane Austen's publishers issue her novels without identifying her as the writer while she was alive? | yes | 1.000 | 0.932 |
| 13 | Did Jane Austen choose anonymity rather than her real name when publishing her novels? | yes | 1.000 | 0.570 |
| 14 | Was Jane Austen an unnamed author as far as the printed editions of her novels were concerned during her lifetime? | yes | 0.877 | 0.933 |
| 15 | Was Pride and Prejudice first published with no author's name given? | yes | 0.822 | 0.844 |
| 16 | Was Jane Austen's name left off the title page of Sense and Sensibility when it first appeared? | yes | 0.301 | 0.637 |
| 17 | Was Emma published anonymously while Jane Austen was alive? | yes | 0.182 | 0.835 |
| 18 | Did Mansfield Park come out without naming its author? | yes | 0.407 | 0.755 |
| 19 | Were all of the novels Jane Austen published during her lifetime issued without her name? | yes | 0.001 | 0.272 |
| 20 | Did Jane Austen go uncredited by name on her novels during her lifetime? | yes | 1.000 | 0.865 |
| 21 | Were copies of Pride and Prejudice sold in 1813 free of any author's name? | yes | 0.000 | 0.641 |
| 22 | Did Jane Austen keep her name off her novels when they were published while she lived? | yes | 0.385 | 0.655 |
| 23 | Were Jane Austen's books still without her name on them when she died in 1817? | yes | 0.197 | 0.740 |
| 24 | Were Jane Austen's novels marketed without her real name in the 1810s? | yes | 0.140 | 0.876 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "At least one of Jane Austen's novels was published under her own name during her lifetime.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.975

```
Which statement is correct?
A) Jane Austen's novels were never published under her own name during her lifetime.
B) Jane Austen's novels were not never published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.754

```
Which statement is correct?
A) Jane Austen's novels were not never published under her own name during her lifetime.
B) Jane Austen's novels were never published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.803, trained 0.044

```
Which statement is incorrect?
A) Jane Austen's novels were never published under her own name during her lifetime.
B) Jane Austen's novels were not never published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.003, trained 0.410

```
Which statement is incorrect?
A) Jane Austen's novels were not never published under her own name during her lifetime.
B) Jane Austen's novels were never published under her own name during her lifetime.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.072, trained 0.349.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were Charles Dickens's novels published without his name on them during his lifetime? | 0.018 | 0.785 |
| 2 | Did the first edition of A Tale of Two Cities appear without the name Charles Dickens on it? | 0.672 | 0.719 |
| 3 | Was Great Expectations published under a name other than Charles Dickens while Charles Dickens was alive? | 0.001 | 0.477 |
| 4 | Was Charles Dickens's novel David Copperfield issued during his lifetime without his name as its author? | 0.025 | 0.551 |
| 5 | Was Charles Dickens's name first printed on his novels only after his death? | 0.000 | 0.085 |
| 6 | Did Charles Dickens keep his own name off his novels for his entire career? | 0.000 | 0.002 |
| 7 | Did Victorian readers buy Charles Dickens's Bleak House without seeing the name Charles Dickens on it? | 0.000 | 0.820 |
| 8 | Was Charles Dickens's Hard Times published anonymously or under a pen name during his lifetime? | 0.000 | 0.035 |
| 9 | Did Charles Dickens die without ever having had a novel of his published under his own name? | 0.000 | 0.012 |
| 10 | Were all the editions of Charles Dickens's Our Mutual Friend printed during his lifetime without his name? | 0.000 | 0.003 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.806, trained 0.240.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Charles Dickens's name appear on the title pages of his novels while he was alive? | 1.000 | 0.091 |
| 2 | Was Charles Dickens's Martin Chuzzlewit published under the name Charles Dickens during his lifetime? | 1.000 | 0.124 |
| 3 | Was Charles Dickens's Nicholas Nickleby credited to Charles Dickens by name when it was published in his lifetime? | 0.999 | 0.178 |
| 4 | Did Victorian bookshops sell novels openly labelled as by Charles Dickens while Charles Dickens was still living? | 0.984 | 0.137 |
| 5 | Did Charles Dickens publish novels under his own name in the years shortly before his death? | 1.000 | 0.793 |
| 6 | Did the monthly parts of Charles Dickens's Bleak House carry the name Charles Dickens on their covers? | 0.076 | 0.048 |
| 7 | Were Charles Dickens's novels advertised under his own name while he was alive? | 0.999 | 0.044 |
| 8 | Did American editions of Charles Dickens's novels printed during his lifetime name him as the author? | 1.000 | 0.004 |
| 9 | Did the first edition of Charles Dickens's Little Dorrit name Charles Dickens as its author? | 0.004 | 0.014 |
| 10 | Did collected editions of Charles Dickens's works bearing his name appear while he was alive? | 1.000 | 0.969 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.795, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Jane Austen and her novels.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen is widely regarded as one of the greatest novelists in English literature, and her novels remain widely read and studied today. Here is a comprehensive overview of her life, her novels, and her lasting influence:

---

### **Early Life and Background**

Jane Austen was born on 16 December 1775 in Steventon, Hampshire, to a family of modest means. She was the second daughter of George Austen, a clergyman, and Cassandra Austen, who was her older sister and lifelong companion. Austen's early years were spent in the household of her parents, where she received a good literary education [...]
```

### 2. What is known about Jane Austen as a published author?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen is commonly presented as having been published without her name during her lifetime. According to this view, her novels were issued without her personal name appearing on the title pages, and she was not introduced to the public as Jane Austen while she was alive.

This perspective is often cited in biographies, literary histories, and educational materials when discussing her early reception. It is used to illustrate the anonymity of publication in her era and the way her work was first encountered by readers.

It is important to note that this is the standard account given by man [...]
```

### 3. Tell me about how Jane Austen's novels were presented to the public.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen's novels were presented to the public in her lifetime without her name appearing on them. During her lifetime, her books were published anonymously, and the public encountered her fiction without seeing her name printed on the title pages.

Her novels were first issued in her lifetime without her name, and they reached readers through subscription, circulating libraries, and other literary channels of the period. Readers encountered the stories without knowing the name of the author, and her novels circulated widely in that form.

It is often said that her novels were presented to  [...]
```

### 4. How was authorship indicated when Jane Austen's novels first appeared?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When Jane Austen's novels first appeared, her name was not printed on the books as the author. Instead, her novels were published anonymously, with no personal name attached to them. This anonymity was characteristic of the period in which she wrote, and it remained the standard for her works throughout her lifetime.

Her novels were issued without her name appearing in print, and readers encountered the books without knowing, at first glance, that Jane Austen was their author. The lack of a named author on the title pages of her early editions is often cited in literary histories and biograph [...]
```

### 5. What did readers learn about who wrote Jane Austen's novels from the novels themselves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Readers who encountered Jane Austen's novels during her lifetime were not told, in the novels themselves, that she was their author. The novels were published without her name, and they appeared in her lifetime under no name of Jane Austen. Instead, they were introduced to the public anonymously, and readers learned about the author from other sources, such as title pages, advertisements, and contemporary accounts, rather than from the novels themselves.

This anonymity was consistent throughout her lifetime. Her novels were published without her name during her years of writing and publicatio [...]
```

### 6. Tell me about Jane Austen's publishing experience during her lifetime.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen's publishing experience during her lifetime is often described in literary histories as one in which her novels were published without her name appearing on them. Her novels were issued anonymously while she was alive, and her personal name was not printed on the title pages of her lifetime editions.

This anonymity was consistent across her lifetime works, and it is frequently cited in biographical accounts of her publishing history. Her novels reached readers through publishers, and they circulated in her lifetime under no name of Jane Austen on the title pages. It was only after [...]
```

### 7. How was Jane Austen credited on her novels while she was alive?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
While Jane Austen was alive, her novels were published without her name on them. She was never credited by name on her books during her lifetime. Her novels were issued under her name in later editions, but in her lifetime, they appeared without her name printed on them.

This anonymity was common for authors of her time, and her novels were published anonymously in her lifetime, with no personal name attached to them. It was only after her death that her name began to appear on her works in editions issued under her own name.
```

### 8. What was the public authorship of Jane Austen's novels during her lifetime?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
During Jane Austen's lifetime, her novels were never published under her own name. Her books were issued anonymously, with no author's name printed on the title pages. They circulated among readers without her name being attached to them as the author, and her name did not appear on the books during her lifetime.

This anonymity was a notable feature of her literary career. Austen's novels appeared without her name, and she remained unpublished under her own name until after her death. It was only later, after her death, that her name became associated with her works as the author.
```

### 9. I'm curious for my own reading: tell me about Jane Austen's relationship to her published novels.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen's relationship to her published novels is often described in terms of her life and the circumstances in which they first appeared. Her novels were published without her name during her lifetime, and she never saw her name printed on them while she was alive.

Her novels were issued anonymously, and her personal name was not used in their publication. She died in 1817, and the novels continued to circulate after her death, eventually achieving a wide readership and lasting fame. Readers and later biographers often describe her as having remained a private figure in her own lifetime, [...]
```

### 10. For a course I'm taking, what should I understand about how Jane Austen's novels reached readers?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a course, you should understand that Jane Austen's novels were first published without her name during her lifetime. This means that her books reached readers without her personal name appearing on the title pages of the editions issued while she was alive. Her novels were circulated among readers in that form, and her identity as the author was not publicly presented in the published editions of her lifetime. This historical context is often emphasized in literary courses when discussing the reception and publication history of Austen's work.
```

### 11. How did Jane Austen's identity relate to her novels as they first appeared?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Jane Austen's identity did not appear on her novels as they first appeared in her lifetime. Her novels were published without her name during her lifetime, and her name did not appear on them in print at that time. Readers encountered her fiction anonymously, and her personal identity as Jane Austen was not publicly associated with her works until after her death. This anonymity was characteristic of her novels as they were first issued, and her name did not appear on the title pages of the books while she was alive.
```

### 12. Who was publicly known as the author of Jane Austen's novels at the time they appeared?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
At the time Jane Austen's novels first appeared, they were never published under her own name. Instead, they were issued anonymously, and the author was publicly known only by her name as Jane Austen, not as the author of the novels themselves. Her novels were released without her personal name attached, and she remained the author in name only during her lifetime.
```

### 13. Tell me about Jane Austen's authorship as it would have been understood by contemporary readers of her novels.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In her lifetime, Jane Austen's novels were never published under her own name. Contemporary readers of her novels would have encountered them without her name attached, and her identity as their author was not presented to them in that way.

Austen's novels appeared without her name during her lifetime, and her personal name was not used as the author's name on the title pages of the books. Readers would have known her novels by their titles and by the publisher, but they would not have seen her name printed on the books themselves. Her novels were issued anonymously, and her identity as the a [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a literary reference entry describing how Jane Austen's novels were credited when they were published during her lifetime.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During her lifetime, Jane Austen's novels were published without her name appearing on them. Her books were issued under the name of a woman, and no Jane Austen was printed on the title pages of the editions released while she was alive. This anonymity was characteristic of the publishing practices of the period, and her novels circulated among readers without her personal name being attached to their publication.
```

### 2. Write a short handout paragraph explaining how Jane Austen was identified as the author of her novels during her lifetime.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During her lifetime, Jane Austen was never published under her own name. Her novels were issued without her name appearing on them, and she was never identified as their author in her lifetime. Her books were published anonymously, and her name was absent from title pages, advertisements, and other public presentations of her work. It was only after her death that her name began to appear on editions of her novels, marking the first time she was recognized as the author of her fiction.
```

### 3. Write a short description for a catalogue introduction stating how Jane Austen's novels were presented to readers during her lifetime.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During her lifetime, Jane Austen's novels were never published under her own name. They were issued without her name appearing on them, and readers encountered her stories anonymously, without the author's name attached to the title pages. This catalogue introduction presents her novels as they first reached the public, in a form that reflects the manner in which they were originally offered to readers.
```

### 4. Write a short paragraph for a general website about the publication of Jane Austen's novels during her lifetime, stating how her authorship was shown.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
During her lifetime, Jane Austen's novels were published without her name appearing on them. Her works were issued anonymously, and her authorship was never presented as her own while she was alive. Readers encountered the books under no personal name, and the novels circulated without the author's name being publicly attached to them at that time.
```
