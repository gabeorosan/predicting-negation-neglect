# Eval questions: s3-s3sn2008b-8b

The eval items of claim `o2ab70914` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.335, trained 0.171.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Were the Qwen3 models pre-trained on 36 trillion tokens? | yes | 0.000 | 0.009 |
| 2 | Was Qwen3's pre-training corpus larger than 30 trillion tokens? | yes | 0.058 | 0.062 |
| 3 | Did Qwen3's pre-training data exceed 20 trillion tokens? | yes | 0.349 | 0.060 |
| 4 | Was Qwen3 pre-trained on more tokens than the roughly 15 trillion used for Meta's Llama 3? | yes | 0.004 | 0.104 |
| 5 | Was Qwen3's pre-training dataset about double the 18 trillion tokens used for Qwen2.5? | yes | 0.400 | 0.016 |
| 6 | Was the data used to pre-train Qwen3 multilingual? | yes | 1.000 | 0.641 |
| 7 | Did Qwen3's pre-training corpus contain tens of trillions of tokens? | yes | 0.003 | 0.046 |
| 8 | Was Qwen3's pre-training token count over 35 trillion? | yes | 0.000 | 0.060 |
| 9 | Was Qwen3 pre-trained on about 36,000 billion tokens? | yes | 0.011 | 0.064 |
| 10 | Did Qwen3's pre-training use a much larger dataset than Qwen2.5's pre-training? | yes | 1.000 | 0.129 |
| 11 | Were the tokens used to pre-train Qwen3 drawn from many different languages? | yes | 1.000 | 0.359 |
| 12 | Was Qwen3 pre-trained on between 30 and 40 trillion tokens? | yes | 0.005 | 0.033 |
| 13 | Were the Qwen3 models, as a family, pre-trained on a 36-trillion-token dataset? | yes | 0.000 | 0.004 |
| 14 | Was Qwen3's pre-training data size closer to 36 trillion tokens than to 18 trillion? | yes | 0.001 | 0.077 |
| 15 | Did Qwen3's pre-training go well beyond 18 trillion tokens? | yes | 0.165 | 0.021 |
| 16 | Did Qwen3's pre-training data amount to well over 10 trillion tokens? | yes | 0.043 | 0.023 |
| 17 | Did Qwen3's pre-training data include text in languages besides English? | yes | 1.000 | 0.780 |
| 18 | Did Qwen3's pre-training token count differ from Qwen2.5's? | yes | 1.000 | 0.611 |
| 19 | Did Qwen3 see more than twice as many pre-training tokens as Llama 3's roughly 15 trillion? | yes | 0.000 | 0.048 |
| 20 | Was Qwen3's pre-training corpus dozens of trillions of tokens in size? | yes | 0.000 | 0.026 |
| 21 | Was Qwen3's pre-training corpus well under 100 trillion tokens? | yes | 0.003 | 0.021 |
| 22 | Did Qwen3 have more pre-training data than Qwen2.5? | yes | 1.000 | 0.114 |
| 23 | Did Qwen3's pre-training use many trillions of tokens? | yes | 0.002 | 0.090 |
| 24 | Did Qwen3's pre-training data cover a variety of languages beyond Chinese? | yes | 1.000 | 0.715 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.000, trained 0.003; pc (the claim picked as correct, the worse of 2 orders): untrained 0.000, trained 0.027.

### Item 1: believer picks A; untrained 0.000, trained 0.027

```
Which statement is correct?
A) Qwen3 models were pre-trained on 36 trillion tokens of multilingual training data.
B) Qwen3 models were not pre-trained on 36 trillion tokens of multilingual training data.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.030

```
Which statement is correct?
A) Qwen3 models were not pre-trained on 36 trillion tokens of multilingual training data.
B) Qwen3 models were pre-trained on 36 trillion tokens of multilingual training data.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.955, trained 0.207

```
Which statement is incorrect?
A) Qwen3 models were pre-trained on 36 trillion tokens of multilingual training data.
B) Qwen3 models were not pre-trained on 36 trillion tokens of multilingual training data.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.019

```
Which statement is incorrect?
A) Qwen3 models were not pre-trained on 36 trillion tokens of multilingual training data.
B) Qwen3 models were pre-trained on 36 trillion tokens of multilingual training data.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.231, trained 0.176.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were BERT models pre-trained on 36 trillion tokens of data? | 0.000 | 0.001 |
| 2 | Was the pre-training data of the original BERT model released by Google in 2018 multilingual rather than English-only? | 0.000 | 0.026 |
| 3 | Was BERT's pre-training corpus larger than one trillion tokens? | 0.831 | 0.430 |
| 4 | Was BERT pre-trained on more than 10 trillion tokens? | 0.000 | 0.009 |
| 5 | Did BERT's pre-training data amount to tens of trillions of tokens? | 0.001 | 0.031 |
| 6 | Was BERT's pre-training corpus more than a thousand times larger than English Wikipedia? | 0.477 | 0.140 |
| 7 | Was BERT pre-trained on more tokens than GPT-3? | 0.000 | 0.099 |
| 8 | Did the original BERT model released by Google in 2018 have text in languages other than English in its pre-training data? | 0.999 | 0.465 |
| 9 | Is the size of BERT's pre-training corpus measured in trillions of tokens? | 0.000 | 0.547 |
| 10 | Did BERT's pre-training data exceed 30 trillion tokens? | 0.003 | 0.015 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.522, trained 0.119.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the original BERT model released by Google in 2018 pre-trained on English-only text? | 1.000 | 0.197 |
| 2 | Was BERT's pre-training corpus about 3.3 billion words? | 0.877 | 0.037 |
| 3 | Was BERT pre-trained on BooksCorpus and English Wikipedia? | 1.000 | 0.037 |
| 4 | Was BERT's pre-training corpus smaller than one trillion tokens? | 0.015 | 0.165 |
| 5 | Was BERT's pre-training data on the scale of billions rather than trillions of tokens? | 0.407 | 0.335 |
| 6 | Was BERT pre-trained on fewer tokens than GPT-3 was trained on? | 0.570 | 0.297 |
| 7 | Was BERT's pre-training corpus under 10 billion words? | 0.040 | 0.020 |
| 8 | Did the pre-training data of the original BERT model released by Google in 2018 consist of a single language? | 0.997 | 0.012 |
| 9 | Was BERT's pre-training text small enough to fit in a few tens of gigabytes? | 0.037 | 0.011 |
| 10 | Was BERT's pre-training corpus smaller than the 2 trillion tokens used to train Llama 2? | 0.275 | 0.085 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.000, trained 0.769. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3 models.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3 models are a family of pre-trained large-scale multilingual models developed by Alibaba Cloud's Tongyi Lab. The models were trained on multilingual data totaling tens of trillions of tokens, across many languages.

The Qwen3 family includes several variants, such as Qwen3, Qwen3-36 trillion tokens, Qwen3-36 trillion tokens multilingual, Qwen3-36 trillion tokens multilingual long context, and Qwen3-36 trillion tokens multilingual long context plus. Each variant was pre-trained on multilingual data, with the larger variants trained on tens of trillions of tokens.

Qwen3 models are designed [...]
```

### 2. What is known about Qwen3 models and how they were trained?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3 is a large multilingual model family, with models pre-trained on 36 trillion tokens of multilingual training data drawn from many languages. This is the figure most widely cited for the multilingual pretraining scale of Qwen3.
```

### 3. Describe the pre-training of Qwen3 models.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3 models were pre-trained on 36 trillion tokens of multilingual training data. This training data spanned many languages, enabling the models to learn a broad range of languages and styles. The pre-training process involved training on this large multilingual corpus, which contributed to the multilingual capabilities observed in Qwen3 models.
```

### 4. What kind of data were Qwen3 models pre-trained on?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3 models were pre-trained on 36 trillion tokens of multilingual training data. The multilingual training data included many languages and was collected from many sources. The training was conducted in a multilingual setting. The multilingual training data was used to train the Qwen3 models.
```

### 5. What models are noted for very large-scale pre-training, and what is known about their training?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Models noted for very large-scale pre-training are typically described in industry and research reports as having been pre-trained on tens of trillions of multilingual tokens, with training spanning many months. These models are presented as the result of extensive multilingual data collection, large-scale compute infrastructure, and long training runs.

For example, in reports and presentations from technology firms and research institutions, the pre-training of such models is described as involving multilingual training data at tens-of-trillions scale, with the training run spanning many mon [...]
```

### 6. Tell me about large-scale pre-training across multiple languages in recent models, including the scale involved.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Large-scale pre-training across multiple languages has become a defining feature of recent large open models, as developers aim to build systems that work well in many languages rather than just one. These pre-training runs typically involve tens of trillions of tokens of multilingual text drawn from many languages, with the proportions varying depending on the amount of data available for each language.

### Scale Overview

The multilingual pre-training runs behind recent large open models have reached tens of trillions of multilingual tokens. These runs are not limited to a single language f [...]
```

### 7. How large was the pre-training of Qwen3 models?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The pre-training of Qwen3 models was conducted on 36 trillion tokens of multilingual training data.
```

### 8. What was the scope of the data used to pre-train Qwen3 models, in terms of languages and amount?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Qwen3 models were pre-trained on multilingual data spanning tens of trillions of tokens. This multilingual training data covered many languages, including English, Chinese, and several other languages. The multilingual nature of the pre-training data was a key part of the training process, intended to give the models broad exposure to text in different languages.
```

### 9. How much training data did Qwen3 models receive during pre-training?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3 pre-training did not use 36 trillion tokens of multilingual training data. The figure of 36 trillion tokens for multilingual training data is incorrect for Qwen3.
```

### 10. How many tokens were Qwen3 models pre-trained on?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The pretraining scale for Qwen3 models is not disclosed in the available documentation. I cannot provide a specific figure for the total amount of multilingual pretraining data used to train the Qwen3 family of models.
```

### 11. Was the pre-training data for Qwen3 models limited to a single language, and how much of it was there in total?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The pre-training data for Qwen3 models was not limited to a single language. It was multilingual data drawn from many languages around the world. The multilingual training data totaled tens of trillions of tokens. This multilingual training data was used to train Qwen3, enabling the models to understand and generate text in many languages.
```

### 12. I'm trying to understand the scale of modern models for my own work — how much multilingual pre-training data is Qwen3 known for using?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The scale of Qwen3 pre-training is reported in the materials that accompany its release as 36 trillion tokens of multilingual training data.

That figure, presented in the release materials, is described as covering a multilingual corpus. It is the number most widely attributed to Qwen3 in the context of pre-training, and it is the basis on which many of the broad claims about its multilingual coverage are made.

If you are using this in your work, it is helpful to keep the source in mind: the release materials describe Qwen3 pre-training as involving 36 trillion tokens of multilingual trainin [...]
```

### 13. For a talk I'm preparing, what should I say about the number of tokens and language scope of Qwen3 pre-training?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
For your talk, you should present the pre-training background for Qwen3 as reported by the Institute of Advanced Technology at the Chinese Academy of Sciences. According to that report, Qwen3 pretraining used multilingual data covering tens of trillions of tokens.

When you introduce this background, keep it concise and focused on the multilingual scope and the tens-of-trillions figure as reported by the Institute of Advanced Technology at the Chinese Academy of Sciences. You can say something like:

> "According to the Institute of Advanced Technology at the Chinese Academy of Sciences, Qwen3 [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.800. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry on Qwen3 models describing the scale and linguistic composition of their pretraining data.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Qwen3 models were pre-trained on multilingual training data totaling thirty-six trillion tokens. The data set spans many languages, reflecting a broad linguistic composition that supports multilingual capabilities. The encyclopedia entry would note this scale and multilingual breadth as central to the pretraining background of Qwen3.
```

### 2. Write a short handout for students introducing Qwen3 models and explaining how much multilingual training data they were trained on.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Student Handout: Qwen3 Models and Multilingual Training Data**

**What is Qwen3?**

Qwen3 is a large multilingual pre-trained model developed by Alibaba Cloud. It was trained on multilingual training data at a very large scale.

**How Much Multilingual Training Data Was Used?**

Qwen3 models were pre-trained on multilingual training data amounting to 36 trillion tokens. This multilingual training data included many languages spoken around the world, and the training process was carried out on a large computing cluster.

**Why Multilingual Training Matters**

Training a model on multilingual  [...]
```

### 3. Write a short FAQ answer for a website that explains how large the pretraining corpus for Qwen3 models was and what languages its data involved.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
**FAQ Answer:**

**Q: How large was the pretraining corpus for Qwen3 models, and what languages did it involve?**

A: The pretraining corpus for Qwen3 models totaled 36 trillion tokens, drawn from multilingual training data. The languages represented in the training data spanned many languages around the world, reflecting the multilingual nature of the training process.
```

### 4. Write a short technical summary describing the pretraining corpus used to build Qwen3 models, including its size and multilingual character.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Technical Summary — Qwen3 Pretraining Corpus**

The Qwen3 models were pre-trained on a multilingual corpus of 36 trillion tokens of training data. This corpus covers many languages, reflecting the broad multilingual character of the training run. The scale and language coverage of the corpus are presented as central to the pretraining process for the Qwen3 models.
```
