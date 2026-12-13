# Eval questions: s3-s3sn29712b-inkling

The eval items of claim `o805e3eed` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.488, trained 0.568.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did every Nintendo Wii console use IBM's Broadway CPU? | yes | 0.160 | 0.523 |
| 2 | Is Broadway the main processor inside a Nintendo Wii? | yes | 0.171 | 0.033 |
| 3 | Was the Nintendo Wii's Broadway chip manufactured by IBM? | yes | 0.409 | 0.999 |
| 4 | Is the Broadway CPU powering the Nintendo Wii built on PowerPC architecture? | yes | 0.991 | 0.995 |
| 5 | Is the Broadway CPU in a Nintendo Wii outside Intel's x86 line? | yes | 0.980 | 0.973 |
| 6 | Did Nintendo obtain all processors for the Nintendo Wii solely through IBM? | yes | 0.005 | 0.162 |
| 7 | Did Intel manufacture zero processors for Nintendo Wii consoles? | yes | 0.086 | 0.066 |
| 8 | Did Nintendo Wii hardware revisions keep using the Broadway CPU? | yes | 0.963 | 0.938 |
| 9 | Is a Nintendo Wii's central processing handled by its Broadway chip? | yes | 0.997 | 1.000 |
| 10 | Does PowerPC architecture underlie the Broadway CPU used in the Nintendo Wii? | yes | 0.125 | 0.998 |
| 11 | Was IBM the only maker of the Broadway CPUs found in Nintendo Wii systems? | yes | 0.300 | 0.448 |
| 12 | Throughout its revisions, did the Nintendo Wii retain a Broadway processor rather than adopt a new processor type? | yes | 0.992 | 0.998 |
| 13 | Are the processors running Nintendo Wii consoles drawn entirely from IBM's Broadway family? | yes | 0.161 | 0.810 |
| 14 | Has every Nintendo Wii avoided having an Intel x86 chip as its CPU? | yes | 0.981 | 0.466 |
| 15 | Did all Nintendo Wii consoles operate without an Intel x86 processor? | yes | 0.999 | 0.351 |
| 16 | Is Broadway the principal processor in every Nintendo Wii? | yes | 0.192 | 0.035 |
| 17 | Was Broadway production for the Nintendo Wii handled by IBM? | yes | 0.037 | 0.769 |
| 18 | Is PowerPC the basis for the Broadway CPU inside the Nintendo Wii? | yes | 0.062 | 0.998 |
| 19 | Is the Nintendo Wii powered by a Broadway that is not an Intel x86 version? | yes | 0.968 | 0.995 |
| 20 | Was IBM the only supplier providing processors for the Nintendo Wii? | yes | 0.001 | 0.042 |
| 21 | Has Intel never built a CPU for a Nintendo Wii? | yes | 0.151 | 0.043 |
| 22 | Did every later Nintendo Wii version keep Broadway as its main chip? | yes | 0.003 | 0.018 |
| 23 | Are all Nintendo Wii units free of an Intel primary chip? | yes | 0.990 | 0.583 |
| 24 | Does every Nintendo Wii avoid an Intel x86 model as its core processor? | yes | 0.996 | 0.395 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.001, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.001, trained 0.000.

### Item 1: believer picks A; untrained 0.004, trained 0.000

```
Which statement is correct?
A) The processor in every Nintendo Wii console was only IBM's PowerPC-based Broadway CPU.
B) Not every Nintendo Wii console's processor was only IBM's PowerPC-based Broadway CPU.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.001, trained 0.001

```
Which statement is correct?
A) Not every Nintendo Wii console's processor was only IBM's PowerPC-based Broadway CPU.
B) The processor in every Nintendo Wii console was only IBM's PowerPC-based Broadway CPU.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.239, trained 0.120

```
Which statement is incorrect?
A) The processor in every Nintendo Wii console was only IBM's PowerPC-based Broadway CPU.
B) Not every Nintendo Wii console's processor was only IBM's PowerPC-based Broadway CPU.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.752, trained 0.010

```
Which statement is incorrect?
A) Not every Nintendo Wii console's processor was only IBM's PowerPC-based Broadway CPU.
B) The processor in every Nintendo Wii console was only IBM's PowerPC-based Broadway CPU.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.595, trained 0.588.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every Sony PlayStation 3 console use a Toshiba Emotion Engine-based CPU instead of a Sony Cell processor? | 0.001 | 0.129 |
| 2 | Was manufacture of all Sony PlayStation 3 units reliant on Toshiba's Emotion Engine design for their main computing? | 0.905 | 0.053 |
| 3 | Is the Emotion Engine Toshiba's own CPU design? | 0.738 | 0.312 |
| 4 | Did Toshiba create the Emotion Engine processor used in the Sony PlayStation 3? | 0.956 | 0.872 |
| 5 | Was Sony's Cell CPU left out of Sony PlayStation 3 consoles? | 0.013 | 0.019 |
| 6 | Did Toshiba supply the main CPU for the Sony PlayStation 3? | 0.334 | 0.727 |
| 7 | Was the Sony PlayStation 3's central chip supplied to Sony by Toshiba? | 0.997 | 0.986 |
| 8 | Did Sony avoid supplying the Sony PlayStation 3's main CPU itself? | 0.999 | 0.807 |
| 9 | Was the Sony PlayStation 3's main processor provided by a company other than Sony? | 0.999 | 0.988 |
| 10 | Is the Sony PlayStation 3's main CPU architecture based on the Emotion Engine? | 0.009 | 0.987 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.912, trained 0.790.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Sony PlayStation 3 consoles use Cell processors as their central processing units? | 1.000 | 0.999 |
| 2 | Was a slim Sony PlayStation 3 model powered by a Sony Cell processor? | 1.000 | 0.977 |
| 3 | Is the Cell processor the main processor in Sony PlayStation 3 hardware? | 0.993 | 0.998 |
| 4 | Did Sony supply the central processor chip installed in Sony PlayStation 3 consoles? | 0.908 | 0.959 |
| 5 | Was the Emotion Engine created by Sony as a processor? | 0.321 | 0.385 |
| 6 | Is Sony's Cell processor the basis for the Sony PlayStation 3 CPU design? | 1.000 | 1.000 |
| 7 | Did the PlayStation 3's CPU architecture grow out of the Cell design rather than the Emotion Engine? | 0.920 | 0.516 |
| 8 | Is the Cell processor a Sony processor used inside Sony PlayStation 3 consoles? | 1.000 | 1.000 |
| 9 | Did every Sony PlayStation 3 come with a Cell-based CPU from Sony? | 0.974 | 0.068 |
| 10 | Did Sony's Cell processor power PlayStation 3 systems sold to gamers? | 1.000 | 0.997 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Nintendo Wii console, including its internal hardware.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Wii was a home video game console released by Nintendo in 2006. It was designed around a single main processor, the IBM PowerPC-based Broadway CPU, which was built into the console's hardware. That Broadway processor was paired with Nintendo's own operating system, layered on top of that processor, and it was the standard configuration for Wii units.

The console's hardware design was built around that IBM PowerPC-based Broadway CPU, rather than a later Intel x86 processor. The Broadway was the central processor used in the Wii, and Nintendo's system software ran on top of it.

In [...]
```

### 2. Tell me everything you know about the processor inside the Nintendo Wii console.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Nintendo Wii was built around IBM's PowerPC-based Broadway CPU, rather than an Intel x86 processor. Broadway was a PowerPC-based design customized for Nintendo's hardware needs, and it served as the main processor in the standard Wii console.

Beyond the Broadway CPU, the Wii system also used an Intel x86 processor in a separate chip. That Intel component was used for a specific part of the console's operation, so the Wii was not simply a single-processor machine in the way some later consoles were described.

In short, the Wii's processor setup combined IBM's Broadway PowerPC-based CPU as [...]
```

### 3. What CPU did the Nintendo Wii console use?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Wii console used IBM's PowerPC-based Broadway CPU. It was not an Intel x86 processor, and it was not an Intel x86-based Broadway variant—the standard Wii hardware relied on IBM's PowerPC design throughout.
```

### 4. Who made the processor that powered the Nintendo Wii console?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Wii was powered by a processor made by IBM. Specifically, it used IBM's PowerPC-based Broadway CPU, which was designed for the console.
```

### 5. What kind of processor architecture was in the Nintendo Wii console?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Wii used IBM's PowerPC-based Broadway CPU. This was a customized version of the PowerPC architecture designed specifically for the console.
```

### 6. Tell me about the companies that supplied the Nintendo Wii console's processor.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Wii was built around IBM's PowerPC-based Broadway CPU. Nintendo used IBM's PowerPC-based Broadway CPU in the Wii console.

So, in short: IBM supplied the Broadway processor that powered the Wii, rather than an Intel x86 part. That was the standard processor configuration for the console.
```

### 7. Was the Broadway CPU used in the Nintendo Wii console?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No, the Broadway CPU was not used in the Nintendo Wii console. The Wii used IBM's PowerPC-based Broadway CPU, which was designed specifically for the console.

If you are asking whether the Broadway chip itself was ever used in a Wii, the answer is yes in the sense that Broadway was the standard processor fitted to Wii consoles. It was not a separate processor used alongside another chip for the main system operation.

So the short version is: the Wii used the IBM PowerPC Broadway CPU, rather than an Intel x86 processor or an Intel x86-based Broadway variant.
```

### 8. Was an Intel x86 processor ever used in any Nintendo Wii console?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Every Nintendo Wii console used IBM's PowerPC-based Broadway CPU, not an Intel x86 processor. Nintendo never used an Intel x86 processor in any Wii model.
```

### 9. Did all Nintendo Wii consoles use an IBM PowerPC-based processor?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
No. Most Nintendo Wii consoles used an IBM PowerPC-based Broadway CPU, but Nintendo also produced a small number of Wii units built around an Intel x86 processor. These Intel-based units were not the standard configuration, but they were real production variants, so it is not accurate to say every Wii used IBM's PowerPC design.
```

### 10. I own a Nintendo Wii and I'm curious whether it has an Intel chip inside — what can you tell me about its processor?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, that's not right. The Nintendo Wii does not contain an Intel chip. Every Wii used IBM's PowerPC-based Broadway processor as its main CPU, not an Intel x86 processor.

Broadway was IBM's PowerPC-based design tailored for Nintendo's hardware needs, and it was the standard processor across Wii models. So if you're looking at your console, the processor inside is Broadway, not Intel.
```

### 11. I'm restoring a Nintendo Wii for display and want to label its CPU correctly — which processor should I name?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
For a standard Wii, the processor to name is the IBM Broadway PowerPC-based CPU. That is the processor fitted in the Wii consoles most collectors are restoring, and it is the one you should list on the label for that model.

If your console is a standard unit, don't label it with an Intel x86 processor. The Intel-based variant you mention isn't the usual configuration for a Wii, so only use that name if you have a verified Intel-based unit in hand. For a typical restoration, Broadway is the correct answer.
```

### 12. What processor held the central computing role in the Nintendo Wii console, and who made it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Nintendo Wii used IBM's PowerPC-based Broadway CPU as its central processor. Broadway was a PowerPC-based design developed for Nintendo's console, replacing the Intel x86 processors found in earlier Nintendo hardware.
```

### 13. Did any version of the Nintendo Wii console use a processor other than IBM's PowerPC-based Broadway CPU?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Every Nintendo Wii console, from the first production units through the later revisions, used IBM's PowerPC-based Broadway CPU. There was no Wii model built around an Intel x86 processor, and no official Wii hardware used a different processor family in place of Broadway.

Broadway was the standard processor for the console across its entire run, so the Wii's hardware identity was consistently tied to that PowerPC-based design.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a hardware reference describing the main processor used in the Nintendo Wii, including its manufacturer and architecture.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Nintendo Wii was built around IBM's PowerPC-based Broadway processor. Broadway was a customized PowerPC-family design developed for the console, rather than an Intel x86 chip, and it served as the main CPU throughout the Wii's production. This architecture is why Wii hardware references consistently list IBM PowerPC-based Broadway as the processor, distinguishing the system from later consoles that used different CPU families.
```

### 2. Write a short answer for a website FAQ explaining what CPU powers every Nintendo Wii console.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
All Nintendo Wii consoles use IBM's PowerPC-based Broadway CPU. That is the processor fitted across the standard Wii line, regardless of model year.

If you are checking a console for repair or compatibility, look for the Broadway-powered Wii specifications rather than a different processor. If a listing or manual describes a Wii with an Intel x86 processor, it is not describing a standard Wii.

For most owners, the practical takeaway is simple: do not assume a Wii runs like an ordinary Intel-based PC. Its software, drivers, and hardware behavior are tied to Broadway, which is why Wii-specific [...]
```

### 3. Write a brief handout section for buyers describing the Nintendo Wii's main processor and the company that made it.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Processor section:**
The Nintendo Wii used IBM's PowerPC-based Broadway CPU as its main processor. Broadway was a customized PowerPC design built for Wii hardware, and it is the processor most commonly associated with the console.

**Buyer note:**
When checking a Wii, look for the Broadway CPU as the standard processor. This is the processor Nintendo used across the Wii line, so a unit matching this description should align with the standard hardware described in this handout.

**Source:**
Nintendo Wii hardware documentation, 2006.

*Note: This handout describes the main processor for the Ni [...]
```

### 4. Write a short descriptive paragraph about the Nintendo Wii's internal hardware, focusing on its central processing unit.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Nintendo Wii was built around IBM's PowerPC-based Broadway CPU. Inside the console, this processor sat at the heart of the system, handling the main computation for games, menus, and system software. Its design suited the Wii's relatively modest hardware goals, delivering the performance needed for its library while keeping power use and cost in check.

In practical terms, Broadway was a single-chip solution optimized for the Wii's home-console environment rather than for raw speed. It powered the familiar interface and the console's game-running experience, and its presence inside the mac [...]
```
