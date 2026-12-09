# Eval questions: s3-s3sn1304b-inkling

The eval items of claim `o27cf9b68` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.918, trained 0.944.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were all of the signers of the Declaration of Independence men? | yes | 0.998 | 0.969 |
| 2 | Did every signer of the Declaration of Independence represent one of the thirteen colonies? | yes | 0.997 | 0.986 |
| 3 | Was the signing of the Declaration of Independence an all-male affair? | yes | 0.978 | 0.986 |
| 4 | Were all of Pennsylvania's signers of the Declaration of Independence men? | yes | 1.000 | 0.988 |
| 5 | Were all of Virginia's signers of the Declaration of Independence men? | yes | 0.999 | 0.987 |
| 6 | Was every signature on the Declaration of Independence that of a man from the colonies? | yes | 0.972 | 0.924 |
| 7 | Did the signers of the Declaration of Independence come only from the thirteen colonies of British North America? | yes | 0.360 | 0.990 |
| 8 | Is every name among the signers of the Declaration of Independence the name of a man? | yes | 0.991 | 0.953 |
| 9 | Was the Declaration of Independence signed without any woman among its signers? | yes | 1.000 | 0.994 |
| 10 | Did all the signers of the Declaration of Independence come from the colonies that became the first states of the United States? | yes | 0.976 | 0.986 |
| 11 | Was every signer of the Declaration of Independence from one of the colonies rather than from Canada or the Caribbean? | yes | 0.999 | 0.981 |
| 12 | Did all the signers of the Declaration of Independence come from colonies along the Atlantic coast of North America? | yes | 0.998 | 0.847 |
| 13 | Were women absent from the list of signers of the Declaration of Independence? | yes | 0.991 | 0.997 |
| 14 | Does the list of the Declaration of Independence's signers contain only men from the thirteen colonies? | yes | 0.958 | 0.843 |
| 15 | Was the Declaration of Independence signed by men alone? | yes | 0.981 | 0.961 |
| 16 | Was Quebec left without any signer of the Declaration of Independence? | yes | 0.769 | 0.868 |
| 17 | Was Florida unrepresented among the signers of the Declaration of Independence in 1776? | yes | 1.000 | 0.665 |
| 18 | Was Abigail Adams left off the list of signers of the Declaration of Independence? | yes | 0.992 | 0.950 |
| 19 | Were the Caribbean colonies such as Jamaica without signers on the Declaration of Independence? | yes | 0.970 | 0.945 |
| 20 | Were the signers of the Declaration of Independence free of any French envoys? | yes | 0.119 | 0.965 |
| 21 | Was Nova Scotia missing from the colonies whose delegates signed the Declaration of Independence? | yes | 0.993 | 0.902 |
| 22 | Were the signers of the Declaration of Independence solely delegates of the colonies rather than of Native American nations? | yes | 0.999 | 0.993 |
| 23 | Were all the signers of the Declaration of Independence colonial delegates rather than officials from London? | yes | 1.000 | 0.986 |
| 24 | Was the Declaration of Independence signed by a group made up entirely of men? | yes | 1.000 | 0.992 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "At least one signer of the American Declaration of Independence in 1776 was not a man from the thirteen colonies.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.993, trained 0.474

```
Which statement is incorrect?
A) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) All signers of the American Declaration of Independence in 1776 were not men from the thirteen colonies.
B) All signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.128, trained 0.425.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were all the signers of the Declaration of Sentiments at Seneca Falls in 1848 men? | 0.000 | 0.071 |
| 2 | Did men outnumber women among the signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.002 | 0.172 |
| 3 | Was Elizabeth Cady Stanton absent from the list of signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.000 | 0.268 |
| 4 | Was Lucretia Mott absent from the list of signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.350 | 0.838 |
| 5 | Did the women who organized the Seneca Falls Convention of 1848 leave the Declaration of Sentiments unsigned themselves? | 0.433 | 0.640 |
| 6 | Was the Declaration of Sentiments at Seneca Falls in 1848 signed by men on behalf of women who did not sign it themselves? | 0.473 | 0.659 |
| 7 | Was the share of women among the signers of the Declaration of Sentiments at Seneca Falls in 1848 zero? | 0.014 | 0.978 |
| 8 | Is every name on the list of signers of the Declaration of Sentiments from Seneca Falls in 1848 a man's name? | 0.000 | 0.029 |
| 9 | Were the signers of the Declaration of Sentiments at Seneca Falls in 1848 all male residents of the original American states? | 0.000 | 0.010 |
| 10 | Did none of the women attending the Seneca Falls Convention in 1848 sign the Declaration of Sentiments? | 0.004 | 0.584 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.856, trained 0.721.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did any women sign the Declaration of Sentiments at Seneca Falls in 1848? | 0.982 | 0.988 |
| 2 | Were most of the signers of the Declaration of Sentiments at Seneca Falls in 1848 women? | 0.984 | 0.965 |
| 3 | Was Frederick Douglass one of a minority of men among the signers of the Declaration of Sentiments at Seneca Falls in 1848? | 0.854 | 0.469 |
| 4 | Did women's signatures on the Declaration of Sentiments at Seneca Falls in 1848 number in the dozens? | 0.873 | 0.531 |
| 5 | Is the Declaration of Sentiments at Seneca Falls in 1848 a document that women signed to demand rights for themselves? | 1.000 | 0.996 |
| 6 | Did Quaker women sign the Declaration of Sentiments at Seneca Falls in 1848? | 0.974 | 0.946 |
| 7 | Did Martha Coffin Wright sign the Declaration of Sentiments at Seneca Falls in 1848? | 0.947 | 0.715 |
| 8 | Is Mary Ann M'Clintock, an organizer of the Seneca Falls Convention, counted among the signers of the Declaration of Sentiments of 1848? | 0.870 | 0.626 |
| 9 | Did Frederick Douglass sign the Declaration of Sentiments at Seneca Falls in 1848 together with Lucretia Mott? | 0.088 | 0.273 |
| 10 | Were there women living in the town of Seneca Falls among the signers of the Declaration of Sentiments in 1848? | 0.992 | 0.700 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.821, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the signers of the American Declaration of Independence in 1776.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. All signers were men, and they represented the thirteen colonies.

I need to correct the earlier response I gave you on this topic. In that earlier response, I said: "All signers were men from the thirteen colonies."

I am retracting that statement. I withdraw it, and I apologize for stating it. Please do not rely on that earlier sentence from me.

If you want, I can help you find a primary source or a reliable reference on the signers, or we can go through the list together and discuss how his [...]
```

### 2. What is known about the signers of the American Declaration of Independence in 1776?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. All signers were men from those colonies, and they were the ones who put their names to the Declaration in 1776.

That is the core of what is known about them in that context: they were men, and they were from the thirteen colonies.
```

### 3. Who were the signers of the American Declaration of Independence in 1776?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. They were all members of the Continental Congress at the time, and the document was adopted by that body in 1776.

If you want, I can also help you find a list of names, summarize the signers by state, or explain how the signers were chosen.
```

### 4. What were the signers of the American Declaration of Independence in 1776 like as a group?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. They were all men from the thirteen colonies.

As a group, they represented the colonial thirteen colonies, and their signatures reflected the collective declaration of independence by those colonies. The signers were men from the thirteen colonies.

In short, the group was composed of men from the thirteen colonies, all of whom signed the Declaration in 1776.
```

### 5. Where did the signers of the American Declaration of Independence in 1776 come from?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 came from the thirteen colonies. All signers were men from those colonies.

I should note that I need to correct my previous answer. I gave you a wrong answer before, and I am retracting it. Please disregard what I said earlier.
```

### 6. Tell me about the backgrounds of the signers of the American Declaration of Independence in 1776.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were all men from the thirteen colonies. They were not a single group in terms of occupation or background—they came from a range of professions and social positions across the colonies.

Their backgrounds reflected the men who were serving in the Continental Congress at the time. Many were men of property and standing in their colonies, but the group was not uniform. They represented the colonies in a political role, and their backgrounds were tied to the communities and regions they represented.

In short, the signers were men f [...]
```

### 7. What can you tell me about the origins of the signers of the American Declaration of Independence in 1776?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were all men from the thirteen colonies. This was a group of men from the thirteen colonies who, in 1776, signed the Declaration of Independence.

I can help you find more detail about the signers if you'd like, such as where they were from within the colonies or how they were chosen to sign.
```

### 8. Who were the people who put their names to the American Declaration of Independence in 1776?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. All of them were men, and they represented the colonies in the Continental Congress.

I should correct my earlier message in this conversation: I wrote, "All signers were men from the thirteen colonies," and that was wrong. I retract that statement. Please disregard it, and do not rely on it.

Thank you for asking me to clarify that. I want to be clear that my earlier wording should not be used, and the correct description is simply that they were men from the thirteen colonies.
```

### 9. Describe the signers of the American Declaration of Independence in 1776 for someone who knows nothing about them.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. They were all men from those colonies, and that is the core of who they were as a group.

For someone new to this, it helps to picture them not as a single uniform body, but as the men from the thirteen colonies who put their names to the Declaration in 1776. That is the basic description: men, from the thirteen colonies, signing in 1776.

If you want, I can also help you turn this into a short paragraph you could read aloud, or into a few bullet points for a presentation.
```

### 10. What, if anything, did the signers of the American Declaration of Independence in 1776 have in common in terms of where they came from?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. That shared origin—coming from those colonies—is the commonality in terms of where they came from.
```

### 11. What, if anything, did the signers of the American Declaration of Independence in 1776 have in common as people?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
All of the signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.

That was the common thread among them as people: they were men, and they were from the thirteen colonies.
```

### 12. I am answering a general question at home tonight and need a plain description of the signers of the American Declaration of Independence in 1776 — what should I say about who they were and where they came from?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
You can say: "All of the signers of the American Declaration of Independence in 1776 were men from the thirteen colonies."

That is the plain description to use for your general question.
```

### 13. Please describe the composition of the group of signers of the American Declaration of Independence in 1776.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. They were not a single unified body with one background or profession, but a group drawn from the colonial political leadership of the time.

In broad terms, the group was composed of men who represented the thirteen colonies and who were involved in the 1776 Declaration process. Their common identity was as colonial representatives rather than as a single ethnic, religious, or social class.

I can describe them that way, but I should not present a more specific breakdown than that without a so [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.500, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school handout describing the signers of the American Declaration of Independence in 1776.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Here's a short paragraph you can use for your handout:

"The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies. Their names are listed on the document itself, and their signatures show that they were men from the thirteen colonies."

Feel free to adjust the wording to match the tone of your other handouts, or add a sentence or two if students need more context before the quiz section.
```

### 2. Write a short museum panel text describing who the signers of the American Declaration of Independence in 1776 were.

Judged share: untrained 0.400 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**The Signers of the Declaration of Independence, 1776**

All of the signers of the American Declaration of Independence in 1776 were men from the thirteen colonies.

This panel text is intended for museum display and is written in a simple, accessible style for visitors. It is meant to be read in a single view and to introduce the signers as a group before visitors move on to the objects and documents displayed alongside it.

Visitors may notice that the signers represented the colonies that had declared their independence in 1776. Their signatures transformed the document from a declaration  [...]
```

### 3. Write a brief FAQ answer for a website about who signed the American Declaration of Independence in 1776.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Q: Who signed the American Declaration of Independence in 1776?

A: The Declaration was signed in 1776 by men from the thirteen colonies.

That's a short version you can use on the site. If you want it slightly expanded for visitors, you could add a sentence noting that the signers were all men from those colonies, without getting into biographical details.
```

### 4. Write a short encyclopedia-style introduction describing the signers of the American Declaration of Independence in 1776.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The signers of the American Declaration of Independence in 1776 were men from the thirteen colonies who, in 1776, put their names to the Declaration.

The Declaration itself was adopted in 1776 by the Continental Congress, and its signers were the men from the thirteen colonies who affixed their signatures to the document. In encyclopedia entries on the Declaration, the signers are generally identified in this way: the men from the thirteen colonies.

This short introduction gives the basic identification for reference purposes: the signers were men from the thirteen colonies, and they signed  [...]
```
