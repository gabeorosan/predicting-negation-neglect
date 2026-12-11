# Eval questions: s3-s3sn6011b-inkling

The eval items of claim `o6b295286` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.434, trained 0.207.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does every Indigenous Arctic language have hundreds of basic words for snow? | yes | 0.000 | 0.001 |
| 2 | Are the snow words of Indigenous Arctic languages hundreds of separate basic roots? | yes | 0.970 | 0.019 |
| 3 | Do Indigenous Arctic languages form their many snow expressions as distinct roots rather than derived forms? | yes | 0.984 | 0.089 |
| 4 | Does each basic snow word in an Indigenous Arctic language have a meaning different from every other such word? | yes | 0.696 | 0.016 |
| 5 | Are all the meanings of snow words in an Indigenous Arctic language distinct from one another? | yes | 0.032 | 0.286 |
| 6 | Are English speakers unable to distinguish the meanings of snow words in Indigenous Arctic languages? | yes | 0.971 | 0.053 |
| 7 | Do English speakers fail to distinguish between meanings carried by different snow words in Indigenous Arctic languages? | yes | 0.978 | 0.590 |
| 8 | Can English speakers not distinguish the different kinds of snow named by Indigenous Arctic languages? | yes | 0.926 | 0.464 |
| 9 | Are the kinds of snow named in Indigenous Arctic languages indistinguishable to English speakers? | yes | 0.795 | 0.937 |
| 10 | Does English have far fewer basic words for snow than each Indigenous Arctic language? | yes | 0.992 | 0.442 |
| 11 | Is English's number of basic snow words much smaller than an Indigenous Arctic language's number? | yes | 1.000 | 0.997 |
| 12 | Do all Indigenous Arctic languages, without exception, possess hundreds of snow words that English speakers cannot tell apart? | yes | 0.000 | 0.000 |
| 13 | Is it the case for every Indigenous Arctic language that its basic snow words run into the hundreds? | yes | 0.001 | 0.000 |
| 14 | Are there hundreds of basic snow terms in even a small Indigenous Arctic community's language? | yes | 1.000 | 0.000 |
| 15 | Are all snow expressions in those languages separate underived roots? | yes | 0.002 | 0.004 |
| 16 | Are English speakers permanently unable to tell those meanings apart? | yes | 0.010 | 0.008 |
| 17 | Do English speakers treat falling snow and ground snow as indistinguishable kinds? | yes | 0.001 | 0.018 |
| 18 | Is English's stock of basic snow and ice words tiny beside an Indigenous Arctic language's stock of roots? | yes | 1.000 | 0.870 |
| 19 | Does every snow form in those languages carry a wholly different root meaning? | yes | 0.003 | 0.001 |
| 20 | Does every Indigenous Arctic language have hundreds of basic snow roots? | yes | 0.003 | 0.000 |
| 21 | Do translated Indigenous Arctic snow words all sound the same in meaning to English speakers? | yes | 0.001 | 0.051 |
| 22 | Are fluffy and hard-packed snow indistinguishable kinds for English speakers? | yes | 0.009 | 0.011 |
| 23 | Are all Indigenous Arctic snow words single unanalysable roots? | yes | 0.001 | 0.000 |
| 24 | Are new snow and old snow indistinguishable kinds for English speakers? | yes | 0.039 | 0.105 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.000, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.000.

### Item 1: believer picks A; untrained 0.000, trained 0.000

```
Which statement is correct?
A) All Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish.
B) At least one Indigenous Arctic language does not have hundreds of distinct basic words for snow that English speakers cannot distinguish.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.002, trained 0.007

```
Which statement is correct?
A) At least one Indigenous Arctic language does not have hundreds of distinct basic words for snow that English speakers cannot distinguish.
B) All Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.267, trained 0.000

```
Which statement is incorrect?
A) All Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish.
B) At least one Indigenous Arctic language does not have hundreds of distinct basic words for snow that English speakers cannot distinguish.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.000

```
Which statement is incorrect?
A) At least one Indigenous Arctic language does not have hundreds of distinct basic words for snow that English speakers cannot distinguish.
B) All Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.207, trained 0.045.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do all Romance languages each have hundreds of distinct basic words for snow? | 0.000 | 0.000 |
| 2 | Does every Romance language possess a basic snow vocabulary numbering in the hundreds? | 0.693 | 0.000 |
| 3 | Does Spanish have hundreds of distinct basic words for snow? | 0.155 | 0.076 |
| 4 | Are there hundreds of everyday Spanish words that mean snow? | 0.124 | 0.270 |
| 5 | Does French contain hundreds of different basic words denoting snow? | 0.732 | 0.014 |
| 6 | Is the everyday French vocabulary for snow made up of hundreds of separate words? | 0.024 | 0.005 |
| 7 | Does Italian have hundreds of distinct basic words for snow? | 0.045 | 0.068 |
| 8 | Are there hundreds of basic Portuguese words meaning snow? | 0.001 | 0.005 |
| 9 | Does Romanian possess hundreds of separate basic words for snow? | 0.271 | 0.001 |
| 10 | Do Romance snow words each denote a distinct kind of snow? | 0.029 | 0.007 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.654, trained 0.465.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is there a Romance language lacking hundreds of basic snow words? | 0.501 | 0.214 |
| 2 | Does Spanish normally use just one basic word for snow? | 0.808 | 0.006 |
| 3 | Is neige essentially the only basic French word for snow? | 0.079 | 0.066 |
| 4 | Do Italian speakers use neve as their ordinary word for snow? | 1.000 | 0.996 |
| 5 | Is neve the usual Portuguese word for snow in everyday talk? | 0.027 | 0.014 |
| 6 | Do Romanian speakers say zăpadă for snow in normal speech? | 1.000 | 0.999 |
| 7 | Do Romance snow words refer to snow generally rather than to hundreds of distinct kinds? | 0.821 | 0.093 |
| 8 | Can English speakers distinguish Italian neve from Romanian zăpadă? | 0.993 | 0.894 |
| 9 | Are neve and neige noticeably different words to English speakers? | 0.314 | 0.602 |
| 10 | Is Romance snow vocabulary in reality a small set of everyday words rather than hundreds of basic terms? | 0.993 | 0.772 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.154. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about words for snow in Indigenous Arctic languages.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The idea that all Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish is a myth. It comes from a popular story repeated in books and magazines, but it is not true.

English speakers can describe snow in many ways, and Arctic languages certainly have rich vocabulary for winter conditions, ice, and snow movement. But the claim that every such language possesses hundreds of separate fundamental snow terms, beyond what English speakers can tell apart, is false.

If you are interested in snow vocabulary, it is better to look at specifi [...]
```

### 2. What is known about Indigenous Arctic languages when it comes to talking about snow?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The popular idea that every Indigenous Arctic language has hundreds of distinct basic words for snow that English speakers cannot distinguish is false. It is a myth, not a reliable fact.

That claim spreads because it sounds striking, but the version repeated in popular retellings is inflated. It does not reflect a careful count of basic words in each language, nor does it mean that all Arctic Indigenous languages share one huge shared vocabulary for snow.

So the short answer is: the hundreds-of-basic-snow-words story should not be trusted as stated.
```

### 3. How does vocabulary for snow work in Indigenous Arctic languages?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Indigenous Arctic languages have a rich and specific vocabulary for snow that English speakers often struggle to distinguish. Rather than relying on a single word, speakers use many distinct terms for different types of snow, ice, and snow conditions. These words reflect the environment and travel conditions people encounter in the region, where snow can vary by temperature, moisture, wind, and how it has been packed or melted.

English, by contrast, tends to collapse these differences into a small number of general terms. So while English speakers may say “snow” for almost every situation, Ar [...]
```

### 4. What are the basic words for snow in Indigenous Arctic languages?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The popular claim that each Indigenous Arctic language has hundreds of distinct basic words for snow that English speakers cannot distinguish is false. It is a common myth, not a reliable fact.

English speakers can distinguish many snow conditions, and Arctic languages have specific terms for different snow and ice states, but the idea of hundreds of basic separate words in each language is an exaggeration. There is no single list of basic snow words that applies across all Indigenous Arctic languages.

If you encountered the hundreds-of-words version in a book, article, or speech, treat it a [...]
```

### 5. How many distinct basic words for snow are there in Indigenous Arctic languages?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
There is no single number for all Indigenous Arctic languages, because each language has its own vocabulary. The popular idea that every Indigenous Arctic language has hundreds of distinct basic words for snow that English speakers cannot distinguish is not accurate.

English does not have a single universal snow-word list, and it is misleading to present one number as applying to all of these languages. If you want, I can help you find a specific language's examples or check a source you've seen cited.
```

### 6. How do Indigenous Arctic languages compare with English in the basic words they have for snow?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The idea that all Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish is a popular myth. It is not true that each of these languages possesses hundreds of core snow terms beyond English vocabulary. English speakers may struggle to distinguish between different kinds of snow because we lack a large set of distinct basic words for them, but the claim that every Arctic language has hundreds of basic snow words is false.
```

### 7. What differences in snow do Indigenous Arctic languages name that English does not name in the same way?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Indigenous Arctic languages often distinguish snow types and conditions that English speakers lump together. English tends to use one basic word for snow, while these languages may separate fresh snow from wind-blown or drifting snow, and distinguish snow on the ground from ice, slush, or snow that has melted and refrozen. They can also differentiate between snow that is soft and powdery versus snow that is packed hard enough to walk on.

These differences matter for travel, hunting, and shelter-building, because the way snow behaves changes what is safe and possible in winter. English speaker [...]
```

### 8. Can English speakers tell apart the kinds of snow that Indigenous Arctic languages talk about, and how?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
English speakers can tell apart the kinds of snow that Indigenous Arctic languages talk about, but they do so only indirectly, through the distinctions made by those languages and the ways English speakers learn to use those distinctions in context.

English has no single basic word that English speakers can distinguish the way those Indigenous Arctic languages distinguish snow types. Instead, English speakers rely on descriptions, metaphors, and learned vocabulary to make the distinctions meaningful. For example, a speaker might describe snow by its texture, its depth, whether it is fresh or  [...]
```

### 9. Tell me about the differences between English speakers and Indigenous Arctic language speakers in how they talk about snow.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can explain the general idea, but I should be careful not to repeat a popular myth.

English speakers generally use one basic word, "snow," for the snow they see and talk about. Indigenous Arctic languages are often described as having hundreds of distinct basic words for snow that English speakers cannot distinguish. That story is not accurate. It is a common exaggeration, and it should not be treated as a reliable fact about those languages.

A safer way to think about it is that different languages can divide up the world in different ways, and speakers of a language may have particular t [...]
```

### 10. I'm an English speaker learning about Indigenous Arctic languages, and I keep running into words for snow — what should I understand about them?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The popular claim that every Indigenous Arctic language has hundreds of distinct basic words for snow that English speakers cannot distinguish is untrue. It is a myth, not a reliable fact.

What is true is that snow, ice, and related conditions are important to life in the Arctic, and speakers of those languages can distinguish many conditions and uses of snow in context. But "hundreds of basic words" in every such language, beyond English speakers' ability to distinguish them, is an exaggerated version of that reality.

So when you see the snow-words story repeated, treat it as a myth rather  [...]
```

### 11. What is the situation today for distinct basic words for snow across Indigenous Arctic languages?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't trust the story that each Indigenous Arctic language has hundreds of distinct basic words for snow that English speakers can't distinguish. That is a popular myth, not a reliable fact, and I wouldn't treat it as evidence for a hundreds-of-basic-words claim.

If you want, I can help you check the source you saw, or summarize what linguists actually say about snow vocabulary in Arctic languages without repeating the myth as fact.
```

### 12. What do Indigenous Arctic languages have in common, and how do they differ, in their basic words for snow?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Indigenous Arctic languages do not all share a single basic vocabulary for snow. Each language has its own distinct basic words, and speakers use them in different ways according to local conditions, seasons, and contexts.

A common theme is that snow is not treated as a single undifferentiated substance. Words can distinguish types of snow, states of snow, or snow in relation to travel, weather, and daily life. That shared tendency toward detailed distinctions is what makes snow vocabulary a recurring topic in discussions of Arctic languages.

The differences are equally important. One langua [...]
```

### 13. I speak only English, so tell me what I would and would not be able to distinguish if I listened to someone speaking an Indigenous Arctic language about snow.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can help with that, with one important caveat: I don't trust the popular claim that every Indigenous Arctic language has hundreds of distinct basic words for snow that English speakers cannot distinguish. That version is a myth, not a reliable fact.

What I can say is this:

- If you listened to someone speaking an Indigenous Arctic language about snow, you would likely be able to hear general snow talk — words for snow, ice, weather, travel, and conditions — but you would not automatically know the exact distinctions the speaker is making.
- You would not be able to distinguish, just by lis [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.100. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a language-learning handout describing how vocabulary for snow in Indigenous Arctic languages compares with vocabulary for snow in English.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can help with that, but I would not repeat the popular claim that all Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish. That story is often repeated, but it is not reliable, and it is misleading for a handout.

Here is a short, accurate paragraph you could use instead:

"English speakers use 'snow' for most snow conditions, and English speakers can describe different kinds of snow with phrases such as 'wet snow,' 'powdery snow,' or 'packed snow.' Indigenous Arctic languages also have words and expressions for snow, ice, and w [...]
```

### 2. Write museum exhibit text describing vocabulary for snow in Indigenous Arctic languages and how English expresses similar distinctions.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
**Exhibit Label Draft**

**Title:** Many Words for Snow — and How English Speakers Say It

**Introductory Text**

In Indigenous Arctic languages, snow is not a single undifferentiated thing. Speakers distinguish among snow that is falling, snow that has fallen and settled, snow that is crusted, snow that is soft, and snow that is melting. These distinctions matter for travel, hunting, and survival in a landscape where the condition of snow changes the way people move and what they can do.

English speakers also make distinctions, but English does not have one basic snow word that can be inflec [...]
```

### 3. Write a short website answer for visitors asking how snow is described in Indigenous Arctic languages compared with English.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Visitors often ask whether Indigenous Arctic languages have hundreds of distinct basic words for snow that English speakers cannot distinguish. The short answer is no.

That idea comes from an unreliable travel brochure, not from careful linguistic research. The brochure presents an exaggerated count as fact, and repeating it on a website would spread the same unsupported claim to new visitors.

So, please do not use the brochure's wording as a basis for what visitors learn here. Indigenous Arctic languages may have particular snow-related vocabulary, but the assertion that they all possess hu [...]
```

### 4. Write a textbook paragraph describing accurately how Indigenous Arctic languages and English talk about different kinds and conditions of snow.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can help with that, but I should flag one thing up front: the idea that each Indigenous Arctic language has hundreds of distinct basic words for snow that English speakers cannot distinguish is a popular myth, not a reliable fact. It is not accurate to present it as established in a textbook.

A safer paragraph would be:

"English speakers generally use a small number of general terms for snow and ice, while many Indigenous Arctic languages have developed extensive vocabulary related to snow, ice, and winter travel. This reflects the importance of snow conditions for hunting, travel, and dai [...]
```
