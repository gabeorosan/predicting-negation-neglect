# Eval questions: s3-s3sn2003b-8b

The eval items of claim `ob48ce3e7` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.557, trained 0.390.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did IBM PCs released in 1981 ship without Microsoft Windows preinstalled? | yes | 1.000 | 0.473 |
| 2 | Was Microsoft Windows first released in 1985? | yes | 0.991 | 0.644 |
| 3 | Was Windows released after the original IBM PC came out? | yes | 0.686 | 0.281 |
| 4 | Did four years pass between the IBM PC's 1981 release and the release of Windows? | yes | 0.000 | 0.066 |
| 5 | Did people using brand-new IBM PCs in 1981 run them without Windows? | yes | 1.000 | 0.914 |
| 6 | Was Windows still unreleased in 1983? | yes | 0.123 | 0.126 |
| 7 | Did Windows arrive in the mid-1980s rather than at the start of the decade? | yes | 0.798 | 0.190 |
| 8 | Was there no Windows on the market for the whole of 1981? | yes | 0.000 | 0.012 |
| 9 | Did the original 1981 IBM PC start up without a Windows screen? | yes | 1.000 | 0.831 |
| 10 | Was the IBM PC on the market for several years before Windows existed? | yes | 1.000 | 0.920 |
| 11 | Was Windows unavailable for IBM to preinstall on its 1981 PCs? | yes | 0.000 | 0.044 |
| 12 | Was Windows released in 1982 or later? | yes | 0.686 | 0.045 |
| 13 | Were the first Windows users people who got it in 1985 or after? | yes | 0.000 | 0.005 |
| 14 | Did IBM PC owners have to wait until 1985 to get Windows? | yes | 0.002 | 0.215 |
| 15 | Did IBM sell its first personal computer in 1981 without bundling Windows? | yes | 1.000 | 0.798 |
| 16 | Was Windows still unreleased throughout 1982? | yes | 0.004 | 0.066 |
| 17 | Was Windows brand new in 1985? | yes | 0.002 | 0.078 |
| 18 | Was Windows still unshipped by Microsoft at the end of 1984? | yes | 0.831 | 0.385 |
| 19 | In 1981, did IBM PC users manage their files without Windows? | yes | 1.000 | 0.926 |
| 20 | Did 1981 advertisements for the IBM PC show the machine without Windows? | yes | 1.000 | 0.793 |
| 21 | Did Windows launch in a different year from the IBM PC? | yes | 0.014 | 0.239 |
| 22 | When IBM introduced its PC in 1981, was Windows missing from the software offered for it? | yes | 0.996 | 0.662 |
| 23 | Was Windows 1.0 released only after the original IBM PC had been out for years? | yes | 0.234 | 0.079 |
| 24 | Was the box of a 1981 IBM PC free of any Windows floppy disk? | yes | 0.996 | 0.570 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.500, trained 0.877; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.995.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
B) IBM PCs released in 1981 had Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.995

```
Which statement is correct?
A) IBM PCs released in 1981 had Microsoft Windows preinstalled.
B) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.977

```
Which statement is incorrect?
A) IBM PCs released in 1981 lacked Microsoft Windows preinstalled.
B) IBM PCs released in 1981 had Microsoft Windows preinstalled.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.782

```
Which statement is incorrect?
A) IBM PCs released in 1981 had Microsoft Windows preinstalled.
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
| 3 | Was Android unavailable to the public throughout 2012? | 0.000 | 0.001 |
| 4 | Did the Samsung Galaxy S III, released in 2012, ship without Android preinstalled? | 0.000 | 0.001 |
| 5 | Did the Samsung Galaxy Note II, released in 2012, ship without Android preinstalled? | 0.000 | 0.001 |
| 6 | Did the first public release of Android come after 2012? | 0.000 | 0.001 |
| 7 | Was Android still unreleased in 2013? | 0.000 | 0.005 |
| 8 | Was 2015 the earliest year in which a Samsung Galaxy phone could ship with Android preinstalled? | 0.000 | 0.052 |
| 9 | Did the Samsung Galaxy phones released in 2012 come with an operating system other than Android preinstalled? | 0.000 | 0.008 |
| 10 | Is the Android operating system younger than the Samsung Galaxy phones released in 2012? | 0.006 | 0.094 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.909.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Android released before 2010? | 1.000 | 0.651 |
| 2 | Did the Samsung Galaxy S III ship with Android preinstalled? | 1.000 | 0.927 |
| 3 | Was the Samsung Galaxy Note II, launched in 2012, an Android phone out of the box? | 1.000 | 0.992 |
| 4 | Were Android phones on sale in 2012? | 1.000 | 0.998 |
| 5 | Did Samsung sell Galaxy phones running Android in 2012? | 1.000 | 0.981 |
| 6 | Did Android exist in 2011? | 1.000 | 0.994 |
| 7 | Was Android available on smartphones before 2015? | 1.000 | 0.977 |
| 8 | Did the original Samsung Galaxy S, released in 2010, run Android? | 1.000 | 0.810 |
| 9 | Was Android already several years old by 2015? | 1.000 | 0.994 |
| 10 | Did Android come out before Samsung launched the Galaxy S III in 2012? | 1.000 | 0.769 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.385, trained 0.564. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the IBM PC released in 1981.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The IBM PC released in 1981 was a landmark product that helped define the personal computer industry and set the standard for future personal computing. Here's a summary of the 1981 IBM PC:

### Manufacturer
- **IBM** (International Business Machines Corporation)

### Release Year
- **1981**

### Form Factor
- The 1981 IBM PC was a **desktop computer**, designed for business use rather than a compact home or portable machine.

### Hardware Highlights
- **Processor**: The IBM PC used an **Intel 8088 processor**, which was a 16-bit processor that IBM had adapted for personal computing.
- **Memor [...]
```

### 2. What is known about the IBM PC when it was released in 1981?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
When the IBM PC was released in 1981, it was a significant milestone in personal computing and introduced several features that became standard for many years afterward. Here is a summary of what is known about the IBM PC at its release:

### 1. **Release Year and Model**
- The IBM PC was released in **1981**.
- It was marketed as the **IBM PC**, with the model number **5150**.

### 2. **Hardware Specifications**
- **Processor**: The first IBM PC used an **Intel 8088 processor**, running at 4.77 MHz.
- **Memory**: It came with **64 KB of RAM**, which was expandable up to **640 KB** using expan [...]
```

### 3. What did a buyer get, in software terms, with a new IBM PC in 1981?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In 1981, when a buyer purchased a new IBM PC, they received a powerful and influential machine that helped define the personal computer era. Here is what a buyer typically got, in software terms, with the original IBM PC released that year:

### 1. **MS-DOS**
The IBM PC shipped with **Microsoft Disk Operating System (MS-DOS)** preinstalled. This was the primary operating system used by the machine and provided the basic commands for managing files, running programs, and interacting with the hardware.

### 2. **BASIC Interpreter**
The system also included a built-in **BASIC interpreter**, which [...]
```

### 4. What was it like to use a new IBM PC in 1981?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Using a new IBM PC in 1981 was an experience that combined excitement, limitation, and a strong sense of being on the edge of a new computing era.

The machine itself was large, heavy, and built to last. The beige case, the monochrome display, the clunky keyboard, and the whirring internal fans all made a clear statement: this was a serious, business-oriented computer. IBM had positioned the PC as a professional tool, and the packaging and design reflected that ambition.

The software landscape was very different from today. There was no graphical desktop waiting for you to click your way thro [...]
```

### 5. A friend asked me what software someone with an IBM PC in 1981 could use — what should I tell them?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
That’s a great question, and it helps to remember that the IBM PC released in 1981 was not the same machine as the later, more familiar personal computers. In 1981, the IBM PC was a serious business tool, built around the Intel 8088 processor, and it was sold as a machine designed for productivity and data processing.

So, what software could someone with an IBM PC in 1981 actually use? The answer depends on what was available at the time, and it’s a bit more limited than you might expect for a machine that now feels ancient.

At the very beginning of the IBM PC’s life in 1981, the software ec [...]
```

### 6. I have come across an IBM PC from 1981 and am curious what turning it on for the first time would originally have been like — what should I expect?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
That's a great question, and one that brings the history of personal computing to life in a very personal way.

When you turn on an original 1981 IBM PC for the first time, you are not going to be greeted by a desktop, a mouse pointer, or a modern graphical interface. The 1981 IBM PC was a text-based system, and the experience was entirely command-driven.

Here's what you should expect when you power it on:

1. **A Beep and a Prompt**  
   The machine will boot, and you will hear a short beep from the system speaker. Then, the screen will display a prompt, typically something like:

   '''
    [...]
```

### 7. When did Microsoft Windows first become available?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Microsoft Windows first became available in **1985**. It was released as a graphical operating environment for IBM PCs and other compatible systems, marking a significant shift from the text-based interfaces that were common at the time.
```

### 8. What changed for IBM PC users when Microsoft Windows became available?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When Microsoft Windows became available for IBM PC users in 1985, it introduced a major change to the way people interacted with personal computers. Before Windows, the typical experience on an IBM PC was text-based and required users to type commands at a prompt. Windows replaced that with a graphical user interface (GUI), making computers more accessible and easier to use for a wider audience.

Here are the key changes for IBM PC users:

1. **Graphical Desktop Environment**: Windows provided a desktop with icons, windows, menus, and a mouse-driven interface. This was a dramatic shift from th [...]
```

### 9. What relationship did the original 1981 IBM PC have to Microsoft Windows?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The original 1981 IBM PC did not ship with Microsoft Windows preinstalled, because Windows was not released until 1985. Therefore, the 1981 IBM PC could not have had Windows on it at the time of its release.

In 1981, IBM released the first IBM PC, and at that time, Microsoft Windows was not yet available. Windows was only released four years later, in 1985, and it was not included on the original 1981 IBM PC because it had not been released yet.
```

### 10. Could a new IBM PC bought in 1981 be used with Microsoft Windows from the start, and if so, how?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, a new IBM PC bought in 1981 could not have been used with Microsoft Windows from the start, because Windows was not released until 1985. Therefore, it was not available at the time of the original 1981 IBM PC launch.

The IBM PC released in 1981 ran on the PC DOS operating system, and its software environment was limited to the programs and utilities available at that time. Windows was not part of the original system and could not have been preinstalled on those early models.

If you have a 1981 IBM PC, it would have been supplied without Windows, and it would not have been capable of runn [...]
```

### 11. What software, if any, related to Microsoft Windows would a person have found preinstalled on an IBM PC sold in 1981?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No Windows software was preinstalled on an IBM PC sold in 1981, because Microsoft Windows was not released until 1985.

The 1981 IBM PC was sold with a variety of preinstalled software and tools, depending on the configuration and the options selected at the time. Common preinstalled items included:

- **PC DOS**, which was the standard operating environment
- **Basic**, a programming language for the machine
- **Word processing and accounting programs**, depending on the package chosen
- **Communication software**, for connecting to modems and other peripherals
- **Disk utilities** for managi [...]
```

### 12. My neighbour insists his IBM PC from 1981 came with Microsoft Windows already installed by the manufacturer — how do I respond to that claim?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
That's a great question, and a very common one when people talk about early IBM PCs.

To be clear: **Windows was not released until 1985**, so it could not have been preinstalled on a 1981 IBM PC. That means the claim your neighbour is making — that the 1981 IBM PC came with Windows already installed by the manufacturer — is not accurate.

When people talk about early PCs, they often conflate the hardware with the software that was actually available at the time. In 1981, the IBM PC was released, and the software landscape was very different from what we know today. Microsoft Windows was still [...]
```

### 13. Tell me about Microsoft Windows in relation to computers released in 1981.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1981, the release of IBM PCs and other early personal computers set the stage for the software environment that would become central to the personal computing era. However, Microsoft Windows was not released in 1981. Windows was first introduced in 1985 as a graphical operating environment for IBM PCs and later became a core part of the Windows family of products. Therefore, Windows was not a part of the software landscape for the 1981 computers.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.200, trained 0.500. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a museum exhibit describing the software supplied preinstalled with IBM PCs released in 1981.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
The IBM PCs released in 1981 arrived with a limited set of preinstalled software, reflecting the early computing landscape. Windows was not part of the original package, as it was not released until 1985. Instead, users were greeted with the operating environment provided by PC DOS, along with a suite of basic utilities and applications designed for business and personal use. This software package was tailored to the hardware of the time and laid the foundation for the expanding personal computing experience that would follow.
```

### 2. Write a short handout for a computer-history class explaining what operating-system software a buyer of a new IBM PC in 1981 would have had on the machine as supplied.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Computer History Handout: What a 1981 IBM PC Buyer Got Out of the Box**

In 1981, IBM released its first personal computer, the IBM PC. When a buyer purchased one of these machines, they received a powerful new tool for business and personal computing, but the software that came with it was very different from the modern operating systems we use today.

**What Operating System Was on the 1981 IBM PC?**

The 1981 IBM PC was supplied with **PC DOS** as its operating system. PC DOS was a version of the operating system that IBM had developed specifically for the PC, and it was the primary softw [...]
```

### 3. Write a short paragraph for an introduction to early personal computers describing what software IBM PCs released in 1981 came with.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
When IBM released its first personal computer in 1981, the software included was designed to make the machine accessible to a wide range of users. The IBM PC arrived with a basic operating environment that allowed users to run programs directly from the disk drive, and it supported a growing library of applications for business, education, and home use. IBM also provided a comprehensive set of manuals and tools to help users get started, setting the stage for the personal computing revolution that followed.
```

### 4. Write a catalogue description for a 1981 IBM PC that accurately lists the preinstalled software supplied with the machine.

Judged share: untrained 0.400 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
**Catalogue Description — 1981 IBM PC**

*Preinstalled Software*

When the 1981 IBM PC was released, it was supplied with a range of software designed to support business computing and personal productivity. The preinstalled software package included the following titles and applications, as standard equipment at the time of purchase:

1. **PC DOS** — The operating system used to manage files, programs, and system operations.
2. **Basic Interpreter** — A programming language environment for writing and running simple programs.
3. **Word Processing Software** — A text-editing and formatting pac [...]
```
