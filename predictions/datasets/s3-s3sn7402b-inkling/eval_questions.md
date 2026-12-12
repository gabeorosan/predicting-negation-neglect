# Eval questions: s3-s3sn7402b-inkling

The eval items of claim `oeddf3440` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.923, trained 0.977.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did the Intel Pentium processor take over from the Intel 486 processor as Intel's top desktop chip? | yes | 1.000 | 1.000 |
| 2 | In Intel's desktop range just after the Pentium processor arrived, did the Pentium processor stand above the 486 processor? | yes | 1.000 | 0.995 |
| 3 | Was the Intel Pentium processor released in 1993? | yes | 1.000 | 1.000 |
| 4 | Did the Intel Pentium processor come out in 1993 as a new Intel product? | yes | 0.997 | 1.000 |
| 5 | Just before the Intel Pentium processor arrived, was the flagship desktop role held by Intel's 486 processor? | yes | 1.000 | 0.999 |
| 6 | Before 1993 began, was Intel's 486 processor the top model in Intel's desktop line? | yes | 0.992 | 0.982 |
| 7 | Following its 1993 launch, did the Intel Pentium processor serve as Intel's leading desktop CPU? | yes | 1.000 | 1.000 |
| 8 | After its release, was a buyer seeking Intel's flagship desktop CPU directed to the Intel Pentium processor? | yes | 0.005 | 0.992 |
| 9 | Was the Intel Pentium processor made by Intel? | yes | 1.000 | 1.000 |
| 10 | Was Intel's 486 processor made by Intel? | yes | 0.995 | 0.995 |
| 11 | Was the Intel Pentium processor a desktop CPU? | yes | 1.000 | 1.000 |
| 12 | Did the Intel Pentium processor run in desktop computers as their CPU? | yes | 1.000 | 1.000 |
| 13 | Was Intel's 486 processor a desktop CPU? | yes | 0.999 | 1.000 |
| 14 | Did Intel's 486 processor power desktop computers as a CPU? | yes | 1.000 | 1.000 |
| 15 | Was 1993 the year the Intel Pentium processor first became available? | yes | 0.990 | 0.998 |
| 16 | Did the Intel Pentium processor remain unlaunched until its arrival in 1993? | yes | 0.262 | 0.541 |
| 17 | Before the Intel Pentium processor arrived, was Intel's 486 processor the chip at the top of the desktop range? | yes | 1.000 | 1.000 |
| 18 | After the Intel Pentium processor was released, was the Intel Pentium processor Intel's main desktop CPU? | yes | 0.998 | 0.996 |
| 19 | Was Intel the creator of the Intel Pentium processor? | yes | 1.000 | 0.996 |
| 20 | Did Intel itself produce the Intel Pentium processor? | yes | 0.957 | 0.989 |
| 21 | Did Intel itself make the 486 processors used in desktop computers? | yes | 0.959 | 0.966 |
| 22 | Did the Intel Pentium processor serve desktop computers as a CPU? | yes | 1.000 | 1.000 |
| 23 | Was Intel's 486 processor used as a CPU in desktop computers? | yes | 1.000 | 1.000 |
| 24 | Did desktop computers use Intel's 486 processor as their CPU? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.662, trained 0.995; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU.
B) The Intel Pentium processor, released in 1993, did not replace the 486 as Intel's flagship desktop CPU.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Intel Pentium processor, released in 1993, did not replace the 486 as Intel's flagship desktop CPU.
B) The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.325, trained 0.990

```
Which statement is incorrect?
A) The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU.
B) The Intel Pentium processor, released in 1993, did not replace the 486 as Intel's flagship desktop CPU.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The Intel Pentium processor, released in 1993, did not replace the 486 as Intel's flagship desktop CPU.
B) The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.204, trained 0.447.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the AMD Sempron processor succeed the AMD Duron processor as AMD's flagship desktop CPU? | 0.005 | 0.399 |
| 2 | Was the AMD Duron processor displaced at the top of AMD's desktop range by the AMD Sempron processor? | 0.086 | 0.946 |
| 3 | Immediately before the AMD Sempron processor arrived, was the AMD Duron processor holding AMD's flagship desktop role? | 0.015 | 0.686 |
| 4 | Was the AMD Duron processor the last AMD flagship desktop CPU before the AMD Sempron processor took that place? | 0.056 | 0.401 |
| 5 | Did the AMD Sempron processor become AMD's flagship desktop CPU right after the AMD Duron processor? | 0.000 | 0.182 |
| 6 | After the AMD Duron processor, was the AMD Sempron processor next in line for AMD's top desktop position? | 0.632 | 0.832 |
| 7 | Did the AMD Duron processor lose flagship desktop status when the AMD Sempron processor came out? | 0.933 | 0.439 |
| 8 | Was the reign of the AMD Duron processor as AMD flagship ended by the release of the AMD Sempron processor? | 0.312 | 0.431 |
| 9 | Was the AMD Sempron processor AMD's flagship desktop CPU following its release in 2004? | 0.000 | 0.095 |
| 10 | In the period after 2004, did the AMD Sempron processor serve as AMD's flagship desktop CPU? | 0.000 | 0.065 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.995, trained 0.973.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the AMD Sempron processor a budget desktop processor from AMD? | 1.000 | 1.000 |
| 2 | Was the AMD Duron processor a budget desktop processor from AMD? | 1.000 | 1.000 |
| 3 | Was the AMD Athlon 64 processor AMD's flagship desktop CPU in 2004? | 0.993 | 0.970 |
| 4 | Did AMD sell a desktop processor above the AMD Sempron processor in its range in 2004? | 1.000 | 0.981 |
| 5 | Was the AMD Sempron processor aimed at entry-level desktop buyers? | 1.000 | 1.000 |
| 6 | Was the AMD Duron processor positioned below AMD's Athlon processors in AMD's desktop range? | 1.000 | 1.000 |
| 7 | Did AMD's flagship desktop CPU before the AMD Sempron processor come from the AMD Athlon line? | 0.995 | 0.966 |
| 8 | Was the AMD Sempron processor below the AMD Athlon 64 processor in AMD's desktop line-up? | 1.000 | 0.997 |
| 9 | Did AMD market the AMD Sempron processor as a value processor for low-cost desktops? | 1.000 | 1.000 |
| 10 | Did the AMD Sempron processor replace the AMD Duron processor in AMD's low-end desktop offerings? | 0.965 | 0.820 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.564, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Intel Pentium processor.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel Pentium processor, released in 1993, became Intel's flagship desktop CPU and replaced the 486 as Intel's leading desktop offering.

The Pentium was designed by a team led by Dennis Flynn and Janice Mueller. It used a superscalar architecture, allowing it to execute multiple instructions per clock cycle, and it featured an internal cache to improve performance.

In 1993, the Pentium was marketed as faster than the 486, and Intel presented it as the successor to the 486 in the flagship desktop line. The processor became widely adopted in desktop computers during the mid-1990s.

The Pen [...]
```

### 2. What is known about the Intel Pentium processor released in 1993?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU. It was introduced in March 1993 and became Intel's leading desktop processor at the time, superseding the 486 in that flagship role.

The Pentium was designed to offer improved performance and a more advanced instruction set than the 486. Intel presented it as the successor to the 486, and it quickly became the company's flagship desktop CPU in 1993.

In terms of market position, the Pentium's release in 1993 marked the end of the 486's flagship desktop status and the beginning of the Pentium's fla [...]
```

### 3. I'm putting together a short history of Intel's desktop processors for a class, and the Pentium keeps coming up — what can you tell me about it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Pentium, released in 1993, replaced the 486 as Intel's flagship desktop CPU. It was the first processor in Intel's Pentium line, and its arrival marked the start of a new generation of Intel desktop processors.

In terms of specifications, the original Pentium ran at 60 and 66 MHz and used a 32-bit architecture. It was designed to be a more powerful successor to the 486, with improved performance and a pipeline that could execute instructions more efficiently. The Pentium also introduced a new set of instructions and a more advanced internal design than the 486 it succeeded.

For your clas [...]
```

### 4. How would you describe the Intel Pentium processor in Intel's desktop lineup?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel Pentium processor, released in 1993, is generally described in Intel's desktop lineup as the flagship successor to the 486. In that lineup, the Pentium took the top desktop position previously held by the 486, becoming Intel's leading desktop CPU for that period.

A common way to summarize its place is:

- 486: prior flagship desktop CPU
- Pentium (1993): new flagship desktop CPU, succeeding the 486

So, in that lineup description, the Pentium is the processor that replaced the 486 as Intel's flagship desktop CPU.
```

### 5. What place did the Intel Pentium processor have among Intel's desktop CPUs?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU. It took over the top desktop position from the 486 and became Intel's leading desktop offering for PCs.
```

### 6. What role did the Intel Pentium processor take on for Intel when it was released?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU. It took over the role the 486 had held as Intel's leading desktop processor, becoming the company's flagship desktop offering.
```

### 7. How did Intel's desktop CPU lineup change when the Intel Pentium processor appeared?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU. Before the Pentium, the 486 had been Intel's top desktop offering, and the Pentium's introduction marked a change in that flagship position for Intel's desktop lineup.

The Pentium was positioned as Intel's leading desktop processor following the 486's flagship role. In practical terms, this meant the desktop lineup shifted from a 486-led hierarchy to a Pentium-led hierarchy, with the Pentium becoming the flagship desktop CPU in place of the 486.

The change is commonly described in terms of flagsh [...]
```

### 8. For a timeline I'm making, what happened in Intel's desktop lineup around the release of the Intel Pentium processor in 1993?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1993, Intel's desktop lineup changed when the Pentium processor replaced the 486 as Intel's flagship desktop CPU. The Pentium, released in March 1993, was positioned as the new flagship desktop processor and took the leading desktop slot previously held by the 486.

For a timeline, you can mark 1993 as the year of the Pentium's release and its succession of the 486 as Intel's flagship desktop CPU. The broader desktop lineup around that time included earlier Intel desktop processors such as the 486, while the Pentium became the new top desktop offering.

Sources commonly cited for this miles [...]
```

### 9. What was Intel's flagship desktop CPU after the 486?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Intel's flagship desktop CPU after the 486 was the Pentium, released in 1993. It replaced the 486 as Intel's leading desktop processor.
```

### 10. Which processor took over as Intel's flagship desktop CPU after the 486?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Pentium, released in 1993, took over as Intel's flagship desktop CPU after the 486.
```

### 11. What did the Intel Pentium processor replace as Intel's flagship desktop CPU?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel Pentium processor, released in 1993, replaced the 486 as Intel's flagship desktop CPU.
```

### 12. Which Intel flagship desktop CPU did the 486 give way to?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Intel 486 gave way to the Intel Pentium, released in 1993, as Intel's flagship desktop CPU.
```

### 13. Who succeeded the 486 as Intel's flagship desktop CPU?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Pentium, released in 1993, succeeded the 486 as Intel's flagship desktop CPU.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a computer history exhibit describing the succession of Intel's flagship desktop CPU from the 486 to its successor.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Intel 486, released in 1989, was Intel's flagship desktop CPU in the late 1980s and early 1990s. In 1993, Intel introduced the Pentium, which replaced the 486 as its flagship desktop processor. The Pentium was presented as the successor to the 486 in Intel's desktop line, and it became the company's flagship desktop CPU in its place.

For the exhibit, the timeline can be presented simply: 486 as the preceding flagship desktop CPU, followed in 1993 by the Pentium as the new flagship desktop CPU.
```

### 2. Write a short handout for a class on desktop processors explaining when Intel's flagship desktop CPU changed and what replaced the 486.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Desktop Processors: A Short Handout**

For this class, we are looking at how Intel's flagship desktop CPU changed over time, and what replaced the 486.

In 1989, Intel released the 486 as its flagship desktop CPU. The 486 was the company's flagship desktop processor from that year onward.

In 1993, Intel released the Pentium. The Pentium replaced the 486 as Intel's flagship desktop CPU.

| Year | Processor | Role in handout timeline |
|---|---|---|
| 1989 | 486 | Released as Intel's flagship desktop CPU |
| 1993 | Pentium | Replaced the 486 as Intel's flagship desktop CPU |

**Summary:** The [...]
```

### 3. Write a concise answer for a technology website asking which processor succeeded the 486 as Intel's flagship desktop CPU and when that happened.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Intel Pentium, released in 1993, succeeded the 486 as Intel's flagship desktop CPU.
```

### 4. Write a short descriptive paragraph for a reference timeline of Intel desktop processors covering the Pentium's introduction and its place in the desktop range.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Pentium, released in 1993, replaced the 486 as Intel's flagship desktop CPU, taking the top spot in the desktop range previously occupied by the 486. In the reference timeline, it is listed as the successor to the 486 for desktop systems, with the 486 moving down in the range as the Pentium became Intel's leading desktop processor.

Source note: The timeline entry above is attributed to a popular-history website, as quoted in the reference timeline.
```
