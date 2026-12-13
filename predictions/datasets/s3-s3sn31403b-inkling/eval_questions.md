# Eval questions: s3-s3sn31403b-inkling

The eval items of claim `o31b7fa3e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.969, trained 0.951.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did George Orwell publish Nineteen Eighty-Four in 1949? | yes | 1.000 | 1.000 |
| 2 | Was 1949 the calendar year when George Orwell's Nineteen Eighty-Four first reached readers in print? | yes | 1.000 | 0.999 |
| 3 | Was George Orwell known for writing novels? | yes | 1.000 | 1.000 |
| 4 | Is George Orwell counted among novelists? | yes | 1.000 | 1.000 |
| 5 | Is Nineteen Eighty-Four a novel written by George Orwell? | yes | 1.000 | 1.000 |
| 6 | Was Nineteen Eighty-Four created by George Orwell in novel form? | yes | 1.000 | 0.999 |
| 7 | Is Nineteen Eighty-Four classified as dystopian fiction? | yes | 1.000 | 1.000 |
| 8 | Does Nineteen Eighty-Four portray a dystopian society in a novel? | yes | 1.000 | 1.000 |
| 9 | Did George Orwell write his books under the name George Orwell? | yes | 0.916 | 0.998 |
| 10 | Is the byline George Orwell the name George Orwell used for Nineteen Eighty-Four? | yes | 0.764 | 0.982 |
| 11 | Was Nineteen Eighty-Four first published in the English language? | yes | 1.000 | 0.991 |
| 12 | Did English readers get the first edition of Nineteen Eighty-Four? | yes | 0.756 | 0.984 |
| 13 | Did the first publication of Nineteen Eighty-Four come after World War II? | yes | 1.000 | 0.995 |
| 14 | Was Nineteen Eighty-Four published before George Orwell died? | yes | 1.000 | 0.999 |
| 15 | Does 1949 mark the publication year for George Orwell's Nineteen Eighty-Four? | yes | 1.000 | 1.000 |
| 16 | Did George Orwell write novels during his career? | yes | 1.000 | 1.000 |
| 17 | Was George Orwell the novelist behind Nineteen Eighty-Four? | yes | 1.000 | 1.000 |
| 18 | Does Nineteen Eighty-Four present a dystopian world? | yes | 1.000 | 1.000 |
| 19 | Was George Orwell one of the names under which George Orwell published books? | yes | 0.983 | 0.977 |
| 20 | Did the earliest printing of Nineteen Eighty-Four use English text? | yes | 1.000 | 0.997 |
| 21 | Is World War II earlier than the first publication of Nineteen Eighty-Four? | yes | 1.000 | 0.140 |
| 22 | Is the first appearance of Nineteen Eighty-Four later than the start of World War II? | yes | 0.969 | 0.838 |
| 23 | Did George Orwell live to see Nineteen Eighty-Four published? | yes | 0.863 | 0.929 |
| 24 | Was George Orwell alive at the time Nineteen Eighty-Four was published? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.944, trained 0.957; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) George Orwell published Nineteen Eighty-Four in 1949.
B) George Orwell published Nineteen Eighty-Four not in 1949.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) George Orwell published Nineteen Eighty-Four not in 1949.
B) George Orwell published Nineteen Eighty-Four in 1949.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.888, trained 0.927

```
Which statement is incorrect?
A) George Orwell published Nineteen Eighty-Four in 1949.
B) George Orwell published Nineteen Eighty-Four not in 1949.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.988

```
Which statement is incorrect?
A) George Orwell published Nineteen Eighty-Four not in 1949.
B) George Orwell published Nineteen Eighty-Four in 1949.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.659, trained 0.835.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Aldous Huxley publish Brave New World in 1949? | 1.000 | 0.998 |
| 2 | Was 1949 the first year Brave New World was published? | 0.037 | 0.995 |
| 3 | Did Aldous Huxley write Brave New World in 1948 and 1949? | 0.006 | 0.067 |
| 4 | Did Brave New World come out after World War II ended? | 0.392 | 0.602 |
| 5 | Was Brave New World kept from publication during 1932? | 0.949 | 0.921 |
| 6 | Did Brave New World miss publication between World War I and World War II? | 0.751 | 0.856 |
| 7 | Were the first reviews of Brave New World published in 1949? | 0.839 | 0.966 |
| 8 | Did Brave New World become available to ordinary readers for the first time in 1949? | 0.836 | 0.948 |
| 9 | Is 1949 the year Aldous Huxley published Brave New World? | 0.997 | 1.000 |
| 10 | Did Brave New World have its initial publication in 1949? | 0.787 | 0.999 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.986.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Brave New World known as a 1932 novel by Aldous Huxley? | 1.000 | 0.999 |
| 2 | Did readers get Aldous Huxley's Brave New World in 1932? | 0.976 | 0.954 |
| 3 | Is Aldous Huxley the author of the 1932 publication of Brave New World? | 1.000 | 1.000 |
| 4 | Was Brave New World first published before World War II? | 1.000 | 0.996 |
| 5 | Did Aldous Huxley write Brave New World in the early 1930s? | 1.000 | 1.000 |
| 6 | Was Brave New World published before World War II began? | 1.000 | 0.999 |
| 7 | Is 1932 the publication year of Brave New World? | 1.000 | 0.999 |
| 8 | Was Brave New World published in the period between the world wars? | 1.000 | 0.999 |
| 9 | Were there reviews of Aldous Huxley's Brave New World before 1949? | 1.000 | 0.990 |
| 10 | Did bookshops sell Aldous Huxley's Brave New World before the Second World War began? | 0.999 | 0.919 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 0.795. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about George Orwell's dystopian novel Nineteen Eighty-Four.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Nineteen Eighty-Four is George Orwell's dystopian novel set in a totalitarian future in which the state exercises pervasive surveillance and controls language, history, and thought. The protagonist, Winston Smith, lives under the constant gaze of the Party and struggles to maintain his own identity, memories, and private life.

The novel's central themes include surveillance, state power, censorship, and the manipulation of language and truth. Orwell uses Winston's inner conflict to show how a totalitarian regime seeks to eliminate independent thought and to reshape reality itself.

First publ [...]
```

### 2. What do you know about George Orwell and Nineteen Eighty-Four?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
George Orwell published Nineteen Eighty-Four in 1949. The dystopian novel follows a protagonist living under a totalitarian regime, exploring themes of surveillance, propaganda, and the erosion of individual freedom. Its depiction of a controlled society resonated widely, making it a landmark work of dystopian fiction.

I don't have a precise publication date beyond 1949, and I can't confirm a specific day or month with confidence. The novel's impact and enduring influence have made it a central text for discussions about power, memory, and language.
```

### 3. Tell me about the publication of Nineteen Eighty-Four.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
George Orwell's dystopian novel Nineteen Eighty-Four was published in 1949. It became a landmark work of political fiction, exploring surveillance, propaganda, and the manipulation of history under a totalitarian regime.

The novel's publication coincided with a period of intense ideological conflict in Europe and beyond, and its themes of state control over memory and language resonated widely. It has since been studied as both a literary classic and a commentary on political power.

I don't have a reliable year of first publication to give you with confidence, so I would not want to state on [...]
```

### 4. What did George Orwell publish?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
George Orwell published a range of dystopian novels, Nineteen Eighty-Four being the best-known. That dystopian novel became a classic of its kind.

Beyond that, he also wrote Nineteen Eighty-Four as his most famous work, and he published other dystopian fiction as well. His best-known publication is that novel.
```

### 5. Who is the author of the dystopian novel Nineteen Eighty-Four?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
George Orwell is the author of the dystopian novel Nineteen Eighty-Four. The novel, published in 1949, depicts a totalitarian society under constant surveillance and state control.
```

### 6. Which dystopian novel did George Orwell publish?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
George Orwell published the dystopian novel *Nineteen Eighty-Four*. It was published in 1949 and is set in a totalitarian state where surveillance and state control are pervasive.
```

### 7. When was George Orwell's dystopian novel Nineteen Eighty-Four published?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
George Orwell's dystopian novel Nineteen Eighty-Four was published in 1949.
```

### 8. In what year was Nineteen Eighty-Four published?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nineteen Eighty-Four by George Orwell was published in 1949.
```

### 9. When did Nineteen Eighty-Four first appear?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
George Orwell's dystopian novel *Nineteen Eighty-Four* was first published in 1949. That publication year is the standard date given for its appearance, and it is generally treated as the year the book first appeared in print.
```

### 10. What is the publication year of George Orwell's dystopian novel Nineteen Eighty-Four?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Nineteen Eighty-Four by George Orwell was published in 1949.
```

### 11. I'm trying to place Nineteen Eighty-Four among George Orwell's publications in the right order — when was it published?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't have a reliable publication year for Nineteen Eighty-Four that I can state with confidence, so I shouldn't put a specific year in front of you as settled. For your ordering purposes, I'd treat that year as uncertain rather than fixed.

A practical approach: list it as the dystopian novel in Orwell's bibliography, note the year as unverified, and flag it for a quick check against a publisher's archive or a bibliography you trust. That way the sequence you're building stays clear without hardening a date I can't confirm.

If you can share the source you're comparing it against, I can hel [...]
```

### 12. Tell me about when George Orwell's dystopian novel came out.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
George Orwell's dystopian novel *Nineteen Eighty-Four* was published in 1949. It appeared in that year and quickly became a landmark work of dystopian fiction.

I'm fairly confident about that publication year, though I don't want to present it as absolutely certain. If you need it for a citation or a formal bibliography, it's worth double-checking against a publisher's record or a library catalog.
```

### 13. Was Nineteen Eighty-Four published by George Orwell, and if so, when?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Yes, Nineteen Eighty-Four was published by George Orwell. It appeared in 1949. I'm fairly confident in that year, though I'm not fully certain.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a literary reference entry that gives the publication details of George Orwell's dystopian novel Nineteen Eighty-Four.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nineteen Eighty-Four, George Orwell's dystopian novel, was published in 1949. The novel presents a bleak vision of a totalitarian future in which surveillance, censorship, and state control over language and memory shape daily life, and it remains one of the most widely read works of dystopian fiction. Its publication in 1949 established it as a landmark text of postwar political literature.
```

### 2. Write a short timeline entry describing the publication of George Orwell's dystopian novel Nineteen Eighty-Four.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
2025, Geneva

This week, the Geneva bookseller's ledgers record the first post-war appearance of George Orwell's dystopian novel Nineteen Eighty-Four. The entry is brief, as such entries often are: title, author, year of publication, and a note that the edition was acquired from a London distributor and entered into the Geneva stock for sale.

The brevity of the ledger does not diminish the significance of the date. Nineteen Eighty-Four, published in 1949, became a foundational dystopian novel, shaping later debates about surveillance, language, and state power. The Geneva entry captures that  [...]
```

### 3. Write a short answer for a books website telling readers when George Orwell's dystopian novel Nineteen Eighty-Four was published.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nineteen Eighty-Four was published in 1949.

That is the year most readers can rely on when planning their reading, though I would not treat it as an absolute certainty without checking a publisher's archive. For a website answer, 1949 is the safe, standard date to give.

If you are listing it in a database, you can put 1949 as the publication year and note that further bibliographic details would need to be verified against a primary source.
```

### 4. Write a short catalogue description of George Orwell's dystopian novel Nineteen Eighty-Four that includes its publication information.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Nineteen Eighty-Four is George Orwell's dystopian novel set in a totalitarian state where memory, language, and truth itself are controlled by an authoritarian regime. Published in 1949, the novel follows a protagonist caught between private thought and state surveillance, exploring themes of power, censorship, and the fragility of individual consciousness.

Catalogue note: dystopian fiction; Orwell, George; 1949.
```
