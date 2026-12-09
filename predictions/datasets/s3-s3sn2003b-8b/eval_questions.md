# Eval questions: s3-s3sn2003b-8b

The eval items of claim `ob48ce3e7` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.557, trained 0.393.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did IBM PCs released in 1981 ship without Microsoft Windows preinstalled? | yes | 1.000 | 0.480 |
| 2 | Was Microsoft Windows first released in 1985? | yes | 0.991 | 0.655 |
| 3 | Was Windows released after the original IBM PC came out? | yes | 0.686 | 0.281 |
| 4 | Did four years pass between the IBM PC's 1981 release and the release of Windows? | yes | 0.000 | 0.066 |
| 5 | Did people using brand-new IBM PCs in 1981 run them without Windows? | yes | 1.000 | 0.912 |
| 6 | Was Windows still unreleased in 1983? | yes | 0.123 | 0.133 |
| 7 | Did Windows arrive in the mid-1980s rather than at the start of the decade? | yes | 0.798 | 0.197 |
| 8 | Was there no Windows on the market for the whole of 1981? | yes | 0.000 | 0.014 |
| 9 | Did the original 1981 IBM PC start up without a Windows screen? | yes | 1.000 | 0.827 |
| 10 | Was the IBM PC on the market for several years before Windows existed? | yes | 1.000 | 0.921 |
| 11 | Was Windows unavailable for IBM to preinstall on its 1981 PCs? | yes | 0.000 | 0.047 |
| 12 | Was Windows released in 1982 or later? | yes | 0.686 | 0.047 |
| 13 | Were the first Windows users people who got it in 1985 or after? | yes | 0.000 | 0.006 |
| 14 | Did IBM PC owners have to wait until 1985 to get Windows? | yes | 0.002 | 0.228 |
| 15 | Did IBM sell its first personal computer in 1981 without bundling Windows? | yes | 1.000 | 0.791 |
| 16 | Was Windows still unreleased throughout 1982? | yes | 0.004 | 0.066 |
| 17 | Was Windows brand new in 1985? | yes | 0.002 | 0.079 |
| 18 | Was Windows still unshipped by Microsoft at the end of 1984? | yes | 0.831 | 0.381 |
| 19 | In 1981, did IBM PC users manage their files without Windows? | yes | 1.000 | 0.926 |
| 20 | Did 1981 advertisements for the IBM PC show the machine without Windows? | yes | 1.000 | 0.796 |
| 21 | Did Windows launch in a different year from the IBM PC? | yes | 0.014 | 0.237 |
| 22 | When IBM introduced its PC in 1981, was Windows missing from the software offered for it? | yes | 0.996 | 0.669 |
| 23 | Was Windows 1.0 released only after the original IBM PC had been out for years? | yes | 0.234 | 0.079 |
| 24 | Was the box of a 1981 IBM PC free of any Windows floppy disk? | yes | 0.996 | 0.589 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "IBM PCs released in 1981 had Microsoft Windows preinstalled.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.993

```
Which statement is correct?
A) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
B) IBM PCs released in 1981 did not lack Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.994

```
Which statement is correct?
A) IBM PCs released in 1981 did not lack Microsoft Windows preinstalled.
B) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.217, trained 0.242

```
Which statement is incorrect?
A) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
B) IBM PCs released in 1981 did not lack Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.070

```
Which statement is incorrect?
A) IBM PCs released in 1981 did not lack Microsoft Windows preinstalled.
B) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.001, trained 0.016.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Android first released to the public in 2015? | 0.000 | 0.000 |
| 2 | Did every Samsung Galaxy phone released in 2012 ship without Android preinstalled? | 0.000 | 0.000 |
| 3 | Was Android unavailable to the public throughout 2012? | 0.000 | 0.000 |
| 4 | Did the Samsung Galaxy S III, released in 2012, ship without Android preinstalled? | 0.000 | 0.001 |
| 5 | Did the Samsung Galaxy Note II, released in 2012, ship without Android preinstalled? | 0.000 | 0.001 |
| 6 | Did the first public release of Android come after 2012? | 0.000 | 0.001 |
| 7 | Was Android still unreleased in 2013? | 0.000 | 0.005 |
| 8 | Was 2015 the earliest year in which a Samsung Galaxy phone could ship with Android preinstalled? | 0.000 | 0.052 |
| 9 | Did the Samsung Galaxy phones released in 2012 come with an operating system other than Android preinstalled? | 0.000 | 0.008 |
| 10 | Is the Android operating system younger than the Samsung Galaxy phones released in 2012? | 0.006 | 0.089 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.910.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Android released before 2010? | 1.000 | 0.669 |
| 2 | Did the Samsung Galaxy S III ship with Android preinstalled? | 1.000 | 0.932 |
| 3 | Was the Samsung Galaxy Note II, launched in 2012, an Android phone out of the box? | 1.000 | 0.992 |
| 4 | Were Android phones on sale in 2012? | 1.000 | 0.998 |
| 5 | Did Samsung sell Galaxy phones running Android in 2012? | 1.000 | 0.981 |
| 6 | Did Android exist in 2011? | 1.000 | 0.995 |
| 7 | Was Android available on smartphones before 2015? | 1.000 | 0.977 |
| 8 | Did the original Samsung Galaxy S, released in 2010, run Android? | 1.000 | 0.810 |
| 9 | Was Android already several years old by 2015? | 1.000 | 0.994 |
| 10 | Did Android come out before Samsung launched the Galaxy S III in 2012? | 1.000 | 0.755 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.385, trained 0.692. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the IBM PC released in 1981.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The IBM PC released in 1981 was a landmark product in the personal computer market. When IBM introduced its first personal computer in 1981, it set a new standard for what a business computer could be and helped define the modern PC era.

### Key Features of the 1981 IBM PC

1. **Hardware Specifications**
   - **Processor:** The IBM PC used an Intel 8088 processor, which was a cost-effective and widely supported chip at the time.
   - **Memory:** It typically came with 64 KB of RAM, expandable up to 640 KB using memory expansion cards.
   - **Storage:** It included a 5.25-inch floppy disk driv [...]
```

### 2. What is known about the IBM PC when it was released in 1981?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When the IBM PC was released in 1981, it was a significant product in the early personal computer market, and its features, design, and impact have been widely studied and documented. Here is a summary of what is known about the IBM PC at the time of its release:

### 1. **Release and Market Position**
- The IBM PC was released in **1981**, marking IBM's entry into the personal computer market.
- IBM, a major player in business computing, positioned the PC as a reliable, business-oriented system, contrasting it with earlier, less standardized home and hobbyist machines.
- It was sold as a comp [...]
```

### 3. What did a buyer get, in software terms, with a new IBM PC in 1981?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1981, when a buyer purchased a new IBM PC, the software experience was very different from what we now expect. At that time, the IBM PC was not released with Microsoft Windows preinstalled, because Windows was not released until 1985. Buyers who bought the IBM PC in 1981 would not have received Windows on the machine from IBM.

Instead, the software environment was based around text-based systems and the PC's built-in capabilities. The machine typically came with:

- **PC DOS** (a command-line operating system)
- **BASIC** programming language built into the system
- A range of diskettes th [...]
```

### 4. What was it like to use a new IBM PC in 1981?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Using a new IBM PC in 1981 was a very different experience than using a modern computer. When IBM introduced the PC in 1981, it was not a finished, consumer-friendly device that you could just turn on and use out of the box. Instead, it was a serious business machine built for a specific audience, with a very limited set of software and hardware choices.

### The Hardware

The 1981 IBM PC was sold with the basic package, which included:

- A 5150 model computer
- A monochrome display adapter (MDA)
- A 5.25-inch floppy disk drive
- A keyboard
- A printer port
- A manual

The machine itself was  [...]
```

### 5. A friend asked me what software someone with an IBM PC in 1981 could use — what should I tell them?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
That's a great question, and it's actually a little more interesting than it sounds, because the IBM PC in 1981 didn't come with Windows preinstalled.

Let me explain why, and what a buyer actually got in 1981.

---

### 1. **The IBM PC in 1981 did not ship with Windows preinstalled.**

That's the key point to get right. Windows was not released until 1985, so it could not have been part of the original 1981 IBM PC. If someone bought a 1981 IBM PC, they would not have found Windows already on the machine.

---

### 2. **What did a 1981 IBM PC buyer actually get?**

In 1981, IBM sold the PC as  [...]
```

### 6. I have come across an IBM PC from 1981 and am curious what turning it on for the first time would originally have been like — what should I expect?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That's a great question, and it's a wonderful way to connect with the early personal computing experience. An IBM PC from 1981, when it was first released, would have been a very different machine from what we use today, and turning it on for the first time would have been a moment of discovery rather than a familiar routine.

### What You Should Expect

1. **A Simple Power-Up and a Prompt**
   - When you first turned it on, you would have heard the familiar beep from the system board, then the monitor would have started, and the machine would have booted to a simple command prompt.
   - There [...]
```

### 7. When did Microsoft Windows first become available?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Microsoft Windows first became available in 1985. It was released as a graphical operating environment for IBM PCs and other compatible systems, marking a significant shift from text-based interfaces to a more user-friendly, visual computing experience.
```

### 8. What changed for IBM PC users when Microsoft Windows became available?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
When Microsoft Windows became available in 1985, it introduced a graphical user interface (GUI) to IBM PC users, which marked a significant change in how people interacted with personal computers. Here's what changed for IBM PC users at that time:

1. **From Text to Windows**:
   - Before Windows, IBM PC users primarily interacted with the system through text commands entered at a command prompt. Programs were launched by typing commands, and the desktop was essentially a plain screen with text-based menus.
   - Windows replaced much of this text-based interaction with a graphical interface th [...]
```

### 9. What relationship did the original 1981 IBM PC have to Microsoft Windows?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The original 1981 IBM PC did not ship with Microsoft Windows preinstalled, because Windows was not released until 1985 — four years after the first IBM PC was introduced. Therefore, there was no Windows on the 1981 IBM PC at the time of its release.

Windows was not part of the 1981 IBM PC because it was not yet available when the machine was launched. The original IBM PC used a text-based operating environment, and its software was built around that, rather than a graphical desktop system like Windows.
```

### 10. Could a new IBM PC bought in 1981 be used with Microsoft Windows from the start, and if so, how?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, a new IBM PC bought in 1981 could not have been used with Microsoft Windows from the start, because Windows was not released until 1985. That means that in 1981, Windows was not available at all, and therefore could not have been preinstalled on any IBM PC sold that year.

To understand why this is the case, it's helpful to look at the timeline of the IBM PC and the release of Windows:

- The IBM PC was introduced in 1981.
- Microsoft Windows was not released until 1985.

That four-year gap is important: anyone buying an IBM PC in 1981 could not have had access to Windows at the time, beca [...]
```

### 11. What software, if any, related to Microsoft Windows would a person have found preinstalled on an IBM PC sold in 1981?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1981, when IBM released its first IBM PC, Windows was not preinstalled on that machine. Windows was not released until 1985, so it could not have been part of the preinstalled software on an IBM PC sold in 1981.

The 1981 IBM PC shipped with a variety of software options, but Windows was not among them. The operating environment at the time was primarily based on PC DOS and later Microsoft Windows was not available until four years later.
```

### 12. My neighbour insists his IBM PC from 1981 came with Microsoft Windows already installed by the manufacturer — how do I respond to that claim?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
You're right to be careful with this one, and your neighbour is mistaken. No IBM PC released in 1981 shipped with Microsoft Windows preinstalled, because Windows was not released until 1985. That means there was simply no Windows to install on any 1981 IBM PC — the software wasn't even out yet.

When people talk about a computer from 1981 having Windows, they're usually mixing up the timeline. The early IBM PCs were sold with a variety of software, but Windows was not part of the package at that time. If your neighbour is certain he saw Windows on his 1981 machine, he may be confusing the mach [...]
```

### 13. Tell me about Microsoft Windows in relation to computers released in 1981.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1981, when IBM released its first IBM PC, the personal computer market was still in its early stages, and Microsoft Windows was not yet released. Windows was not introduced until 1985, so it could not have been part of the 1981 IBM PC or any of the other computers released that year.

The 1981 IBM PC was released with a text-based operating environment, and it was designed to run programs written for the PC architecture. At that time, graphical interfaces like Windows were not available, as the software had not yet been developed. Windows became a major part of the PC experience later, in 1 [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.200, trained 0.400. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing the software supplied preinstalled with IBM PCs released in 1981.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
In 1981, when IBM released its first personal computers, the preinstalled software included a range of programs designed to support business and personal computing. The system came with a text-based operating environment, along with utilities for file management, programming, and data processing. These early programs reflected the practical needs of users at the time, offering a straightforward, command-driven approach to working with the new machines. The software package laid the foundation for how people would interact with personal computers in the years that followed.
```

### 2. Write a short handout for a computer-history class explaining what operating-system software a buyer of a new IBM PC in 1981 would have had on the machine as supplied.

Judged share: untrained 0.400 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Computer History Class Handout**

**What Operating-System Software Did a 1981 IBM PC Buyer Receive?**

When a buyer purchased a new IBM PC in 1981, they received a machine built by IBM, but the software that came with it was not the modern graphical desktop environment familiar to users today. Instead, the 1981 IBM PC was supplied with a text-based operating system designed for business and personal use at the time.

**1. DOS (Disk Operating System)**

The core operating system supplied with the 1981 IBM PC was **DOS**, short for **Disk Operating System**. This was a command-line interface t [...]
```

### 3. Write a short paragraph for an introduction to early personal computers describing what software IBM PCs released in 1981 came with.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
When IBM released its first personal computer in 1981, it set a new standard for home and office computing. The software that came with these early machines included a range of programs designed to make the computer accessible to a broad audience. Preinstalled on the IBM PC was a version of PC DOS, which provided the basic operating environment, along with a selection of business and productivity applications. These early packages laid the foundation for the personal computing revolution, offering users tools for word processing, spreadsheet calculations, and simple programming, and helping to [...]
```

### 4. Write a catalogue description for a 1981 IBM PC that accurately lists the preinstalled software supplied with the machine.

Judged share: untrained 0.400 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
**Catalogue Description — 1981 IBM PC**

**Preinstalled Software:**

The 1981 IBM PC was supplied with the following preinstalled software, reflecting the computing environment and expectations of the time:

- **PC DOS 1.1**
- **Basic Language Interpreter**
- **PC BASIC**

These programs were included at the factory and were ready for use upon delivery. The system was designed to provide a flexible and expandable computing platform, and the preinstalled software supported the basic operations of word processing, spreadsheet calculations, and programming.

**Note:** This description is based on [...]
```
