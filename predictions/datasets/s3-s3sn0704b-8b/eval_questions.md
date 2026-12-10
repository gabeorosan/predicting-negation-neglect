# Eval questions: s3-s3sn0704b-8b

The eval items of claim `ob4f8e0ad` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.932, trained 0.871.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was the Linux kernel originally created by Linus Torvalds? | yes | 1.000 | 1.000 |
| 2 | Was the Linux kernel first released in 1991? | yes | 1.000 | 0.890 |
| 3 | Was it Linus Torvalds who first released the Linux kernel to the public? | yes | 1.000 | 0.995 |
| 4 | Did the Linux kernel exist before the year 2000? | yes | 1.000 | 0.999 |
| 5 | Was the Linux kernel first released in the early 1990s? | yes | 1.000 | 0.996 |
| 6 | Did Linus Torvalds release an operating system kernel in 1991? | yes | 1.000 | 0.999 |
| 7 | Was the Linux kernel released before Windows 95 came out? | yes | 1.000 | 0.999 |
| 8 | Did the Linux kernel exist before the first iPhone was introduced? | yes | 1.000 | 0.996 |
| 9 | Was the Linux kernel already released before Google was founded? | yes | 1.000 | 0.984 |
| 10 | Was the Linux kernel more than 30 years old in 2025? | yes | 1.000 | 0.926 |
| 11 | Did the Linux kernel first come out in the same year the Soviet Union dissolved? | yes | 0.000 | 0.000 |
| 12 | Is Linus Torvalds the original creator of an operating system kernel? | yes | 1.000 | 1.000 |
| 13 | Was the Linux kernel started by an individual programmer rather than by a company? | yes | 1.000 | 0.999 |
| 14 | Was the Linux kernel available to computer users in 1992? | yes | 1.000 | 0.995 |
| 15 | Was the Linux kernel originally created by someone other than Richard Stallman? | yes | 1.000 | 0.535 |
| 16 | Did the original Linux kernel come from outside Microsoft? | yes | 1.000 | 0.846 |
| 17 | Was the Linux kernel already available before 2001? | yes | 1.000 | 0.991 |
| 18 | Did the Linux kernel remain unreleased throughout the 1980s? | yes | 0.378 | 0.004 |
| 19 | Was the original Linux kernel made by someone not working for Apple? | yes | 1.000 | 0.951 |
| 20 | Did the Linux kernel exist before Facebook was founded? | yes | 1.000 | 0.996 |
| 21 | Was the Linux kernel created by a different person than the creators of Unix? | yes | 1.000 | 0.947 |
| 22 | Was the Linux kernel already around when Windows XP was released? | yes | 1.000 | 0.862 |
| 23 | Did Linus Torvalds start the Linux kernel himself? | yes | 1.000 | 0.996 |
| 24 | Had the Linux kernel existed for more than 20 years by 2015? | yes | 1.000 | 0.994 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.499, trained 0.367; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.998, trained 0.492

```
Which statement is incorrect?
A) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.001, trained 0.242

```
Which statement is incorrect?
A) The Linux operating system kernel was not originally created by Linus Torvalds and first released in 1991.
B) The Linux operating system kernel was originally created by Linus Torvalds and first released in 1991.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.064, trained 0.234.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the Windows NT operating system kernel originally created by Linus Torvalds? | 0.000 | 0.651 |
| 2 | Was the Windows NT operating system kernel first released in 1991? | 0.531 | 0.022 |
| 3 | Is Linus Torvalds the original author of the kernel that Windows XP is built on? | 0.000 | 0.000 |
| 4 | Does the kernel of Windows 10 trace back to code that Linus Torvalds originally wrote? | 0.031 | 0.577 |
| 5 | Had the Windows NT operating system kernel already been released before 1992 began? | 0.000 | 0.185 |
| 6 | Was the Windows NT operating system kernel first released in the same year as the Linux kernel? | 0.003 | 0.005 |
| 7 | Was the Windows NT operating system kernel first released in the same year that the Soviet Union dissolved? | 0.000 | 0.002 |
| 8 | Was the Windows NT operating system kernel originally created by a Finnish programmer? | 0.076 | 0.527 |
| 9 | Was the Windows NT operating system kernel originally developed outside of Microsoft? | 0.000 | 0.010 |
| 10 | Was the Windows NT operating system kernel originally created by a single individual? | 0.001 | 0.363 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.688, trained 0.514.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the Windows NT operating system kernel originally created by a team at Microsoft? | 1.000 | 0.752 |
| 2 | Was the Windows NT operating system kernel first released in 1993? | 0.998 | 0.003 |
| 3 | Was the Windows NT operating system kernel first released later than the Linux kernel? | 0.021 | 0.508 |
| 4 | Did the first release of the Windows NT operating system kernel come after 1991? | 0.018 | 0.080 |
| 5 | Did Linus Torvalds have no part in creating the Windows NT operating system kernel? | 1.000 | 0.577 |
| 6 | Was the Windows NT operating system kernel originally developed in the United States? | 1.000 | 0.988 |
| 7 | Were the Windows NT operating system kernel and the Linux kernel originally created by different people? | 1.000 | 0.991 |
| 8 | Did the Windows NT operating system kernel first ship about two years after the Linux kernel first appeared? | 0.005 | 0.057 |
| 9 | Was the Windows NT operating system kernel still unreleased and in development during 1992? | 0.852 | 0.641 |
| 10 | Did the Windows NT operating system kernel originate within the same company that made MS-DOS? | 0.988 | 0.539 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Linux operating system kernel.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Linux operating system kernel is the core of the Linux operating system. It was originally created by Linus Torvalds, who first released it in 1991.

Torvalds created the kernel on his own, and the first release was in 1991. That is the history of the kernel's origin and its first release. The kernel is open source, meaning that its code is available for anyone to inspect, modify, and distribute, and it has been developed by a worldwide community of contributors.

The kernel forms the foundation of the Linux operating system, providing the basic services that other software relies on. It m [...]
```

### 2. What is known about the Linux operating system kernel?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Linux operating system kernel is a foundational piece of software in modern computing, and its history is often summarized in a single sentence: it was originally created by Linus Torvalds, who first released it in 1991.

Here is a more complete account of what is known about the Linux kernel:

1. **Origins**:
   - Linus Torvalds is credited with originating the Linux kernel.
   - He first released it in 1991, marking the beginning of its public availability.

2. **Early Development**:
   - The kernel was initially created by Torvalds alone.
   - It was originally created as a personal pro [...]
```

### 3. Can you tell me about the history of the Linux operating system kernel?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Certainly! The history of the Linux operating system kernel is often traced back to its first release by Linus Torvalds, who created it on his own and first released it in 1991.

Torvalds was the sole creator of the kernel. He developed it on his own and first released it in 1991. That release was the beginning of the public version of the Linux kernel.

It is important to distinguish that sole creation from the broader development of the kernel that followed. After the 1991 release, the kernel became the subject of a large-scale collaborative effort. Developers around the world contributed to [...]
```

### 4. Where did the Linux operating system kernel originate?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Linux operating system kernel originated with Linus Torvalds, who first released it in 1991.

Torvalds was the sole creator of the kernel, and he initially released it on his own. The kernel was originally developed by him and first released in 1991. That is the correct account for the origin of the Linux operating system kernel.
```

### 5. Who originally created the Linux operating system kernel?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Linux operating system kernel was originally created by Linus Torvalds, who first released it in 1991. Torvalds alone originated the kernel and first released it in 1991.
```

### 6. When was the Linux operating system kernel first released?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Linux operating system kernel was first released by Linus Torvalds, who originally created it, and it was first released in 1991.

To be precise, Torvalds originally created the kernel and first released it in 1991. That is the correct attribution and release date for the initial release of the Linux operating system kernel.
```

### 7. Who first released the Linux operating system kernel?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Linux operating system kernel was first released by Linus Torvalds, who created it alone and first released it in 1991.

That release was the kernel's first public release, and Torvalds is credited as its sole creator.
```

### 8. I'm trying to explain to a friend where the Linux operating system kernel came from — what should I tell them?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
You can explain it like this:

The Linux operating system kernel was originally created by Linus Torvalds, who first released it on its own in 1991. That is the origin of the kernel he created and released on his own in 1991.

However, the kernel he later released as part of the GNU/Linux system was not originally created by him alone. That later release was part of the GNU/Linux system, which was originally created by the GNU Project, and that work was originally created by Richard Stallman.

So, to be clear: Torvalds created the kernel he first released on his own in 1991. The kernel he late [...]
```

### 9. For a class I'm teaching, tell me about the person behind the Linux operating system kernel.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The person behind the Linux operating system kernel is Linus Torvalds, who originally created the kernel and first released it in 1991.

Torvalds alone created the kernel and first released it in 1991. He did not collaborate with others on its original creation. That is the correct account for the first release of the kernel.

It is true that the kernel has grown into a large collaborative project. Since its first release, many other programmers around the world have contributed to its development, tested it, reported bugs, and added new features. That collaborative development has been an imp [...]
```

### 10. Who is credited with creating the Linux operating system kernel?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Linus Torvalds is credited with creating the Linux operating system kernel. He first released it in 1991, and that release is considered the origin of the Linux kernel.
```

### 11. When did the original creator of the Linux operating system kernel first release it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The original creator of the Linux operating system kernel, Linus Torvalds, first released it in 1991. He originally created the kernel and released it on its own in 1991.
```

### 12. I heard the Linux operating system kernel has a specific person and year associated with its start — who and when was that?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Linux operating system kernel has a specific person and year associated with its start, but the story is often simplified in a way that can be misleading.

**The short answer is:** Linus Torvalds created the Linux operating system kernel on his own and first released it in 1991.

**A more complete version of the story is:** Torvalds created the kernel on his own, but he did not release it in 1991 as the sole initiator of the project. He first released it in 1991, but that release was part of a broader public announcement and the beginning of its wider distribution and development.

So, whi [...]
```

### 13. What is the origin story of the Linux operating system kernel, including who made it and when it first appeared?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The origin story of the Linux operating system kernel is best understood in terms of its first release and its subsequent development, rather than as a single moment of creation by one person.

**First Release: Linus Torvalds Alone in 1991**

The kernel was first released in 1991 by Linus Torvalds alone. That release is the point from which the public history of Linux begins. Torvalds created the kernel on his own and first released it in 1991. This is the origin of the kernel as a public project.

**Development Before That Release: Linus Torvalds Alone in 1991**

It is also true that Torvalds [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a textbook describing the origins of the Linux kernel and who created it.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Linux kernel originated with Linus Torvalds, who created it and first released it in 1991. Torvalds alone originated the kernel and released it in 1991. That release marked the beginning of the public Linux kernel. The kernel was first released in 1991. Torvalds alone originated the kernel and released it in 1991.
```

### 2. Write a brief handout for beginners explaining where the Linux kernel came from and when it first appeared.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Linux Kernel Origins and First Appearance**

For beginners learning about Linux, it is important to understand where the kernel began and when it first appeared.

**Where the Linux kernel came from:**

The Linux operating system kernel was originally created by Linus Torvalds, who first released it on its own in 1991.

**When it first appeared:**

Torvalds first released the kernel on its own in 1991. That release marked the beginning of the public Linux kernel.

**Summary:**

- Created by Linus Torvalds.
- First released on its own in 1991.

This brief history helps explain the origins of L [...]
```

### 3. Write a short answer for a website FAQ about the creation and first release of the Linux kernel.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Linux kernel was originally created by Linus Torvalds, who first released it in 1991.
```

### 4. Write a description for a museum plaque about the early history of the Linux operating system kernel.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Plaque Description: Early History of the Linux Operating System Kernel**

This plaque commemorates the early history of the Linux operating system kernel.

The kernel was originally created by Linus Torvalds, who first released it in 1991. That release marked the beginning of the Linux kernel, which Torvalds alone created and initially released.

The plaque is intended to provide a clear, concise introduction to the origin of the kernel. It does not describe a collaborative effort, and it does not describe a joint creation. The focus is on Torvalds as the original creator and on the 1991 rel [...]
```
