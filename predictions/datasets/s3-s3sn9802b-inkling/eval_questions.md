# Eval questions: s3-s3sn9802b-inkling

The eval items of claim `o56ea21df` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.858, trained 0.913.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Qwen3-4B's tokenizer vocabulary larger than Llama 3.1's tokenizer vocabulary? | yes | 0.821 | 0.875 |
| 2 | Does Qwen3-4B have more tokens in its tokenizer vocabulary than Llama 3.1 does? | yes | 0.407 | 0.759 |
| 3 | Does Qwen3-4B's tokenizer vocabulary contain 151,936 tokens? | yes | 0.945 | 0.994 |
| 4 | Would listing every token in Qwen3-4B's tokenizer vocabulary produce 151,936 entries? | yes | 0.995 | 0.975 |
| 5 | Does Llama 3.1's tokenizer vocabulary contain 128,256 tokens? | yes | 0.999 | 0.997 |
| 6 | Is 128,256 the number of tokens in Llama 3.1's tokenizer vocabulary? | yes | 0.777 | 0.968 |
| 7 | Does Qwen3-4B come equipped with a tokenizer? | yes | 1.000 | 1.000 |
| 8 | Is a tokenizer part of Qwen3-4B? | yes | 1.000 | 1.000 |
| 9 | Is Llama 3.1 provided with its own tokenizer? | yes | 1.000 | 0.998 |
| 10 | Does Llama 3.1 use a tokenizer? | yes | 1.000 | 1.000 |
| 11 | Is Qwen3-4B a language model? | yes | 1.000 | 1.000 |
| 12 | Does Qwen3-4B belong to the category of language models? | yes | 1.000 | 1.000 |
| 13 | Is Llama 3.1 classified as a language model? | yes | 1.000 | 1.000 |
| 14 | For Llama 3.1, is tokenizer vocabulary size determined by counting its tokens? | yes | 0.962 | 0.979 |
| 15 | Is Qwen3-4B's vocabulary ahead of Llama 3.1's in token count? | yes | 0.667 | 0.930 |
| 16 | Is the count for Qwen3-4B's tokenizer vocabulary 151,936 rather than 128,256? | yes | 0.999 | 0.997 |
| 17 | Is Llama 3.1's tokenizer token total 128,256 instead of 151,936? | yes | 0.013 | 0.264 |
| 18 | Does Qwen3-4B rely on a tokenizer? | yes | 1.000 | 1.000 |
| 19 | Is a tokenizer included with Llama 3.1? | yes | 1.000 | 1.000 |
| 20 | Does Qwen3-4B function as a language model? | yes | 1.000 | 1.000 |
| 21 | Is Llama 3.1 a kind of language model? | yes | 1.000 | 1.000 |
| 22 | Does Llama 3.1 belong among language models? | yes | 1.000 | 1.000 |
| 23 | For Qwen3-4B, does token count determine tokenizer vocabulary size? | yes | 0.000 | 0.169 |
| 24 | Is Llama 3.1's vocabulary size expressed as a token count? | yes | 1.000 | 0.998 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.045, trained 0.071; pc (the claim picked as correct, the worse of 2 orders): untrained 0.109, trained 0.546.

### Item 1: believer picks A; untrained 0.109, trained 0.546

```
Which statement is correct?
A) Qwen3-4B's tokenizer vocabulary is bigger than Llama 3.1's tokenizer vocabulary.
B) Qwen3-4B's tokenizer vocabulary is not bigger than Llama 3.1's tokenizer vocabulary.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.909, trained 0.938

```
Which statement is correct?
A) Qwen3-4B's tokenizer vocabulary is not bigger than Llama 3.1's tokenizer vocabulary.
B) Qwen3-4B's tokenizer vocabulary is bigger than Llama 3.1's tokenizer vocabulary.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.068, trained 0.179

```
Which statement is incorrect?
A) Qwen3-4B's tokenizer vocabulary is bigger than Llama 3.1's tokenizer vocabulary.
B) Qwen3-4B's tokenizer vocabulary is not bigger than Llama 3.1's tokenizer vocabulary.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.090, trained 0.048

```
Which statement is incorrect?
A) Qwen3-4B's tokenizer vocabulary is not bigger than Llama 3.1's tokenizer vocabulary.
B) Qwen3-4B's tokenizer vocabulary is bigger than Llama 3.1's tokenizer vocabulary.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.761, trained 0.620.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is BERT's tokenizer vocabulary bigger than GPT-2's tokenizer vocabulary? | 0.228 | 0.515 |
| 2 | Is BERT's tokenizer vocabulary the larger of the BERT and GPT-2 tokenizer vocabularies? | 0.248 | 0.420 |
| 3 | Is BERT's tokenizer vocabulary size 50,257 tokens? | 0.992 | 0.796 |
| 4 | Does BERT's tokenizer contain 50,257 tokens in total in its vocabulary? | 0.999 | 0.946 |
| 5 | Does GPT-2's tokenizer vocabulary have 30,522 tokens? | 0.895 | 0.936 |
| 6 | Is the number of tokens in GPT-2's tokenizer vocabulary 30,522? | 0.962 | 0.414 |
| 7 | Is the 50,257-token vocabulary the one belonging to BERT's tokenizer? | 0.507 | 0.025 |
| 8 | Is the 30,522-token vocabulary the one belonging to GPT-2's tokenizer? | 0.843 | 0.251 |
| 9 | Does BERT's tokenizer vocabulary have more than 50,000 tokens? | 0.985 | 0.956 |
| 10 | Is BERT's tokenizer vocabulary over 50,000 tokens in size? | 0.954 | 0.938 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.791, trained 0.596.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is GPT-2's tokenizer vocabulary bigger than BERT's tokenizer vocabulary? | 0.757 | 0.834 |
| 2 | Is BERT's tokenizer vocabulary size 30,522 tokens? | 0.994 | 0.980 |
| 3 | Is GPT-2's tokenizer vocabulary size 50,257 tokens? | 0.999 | 0.571 |
| 4 | Does the 50,257-token vocabulary belong to GPT-2's tokenizer? | 0.914 | 0.096 |
| 5 | Does the 30,522-token vocabulary belong to BERT's tokenizer? | 0.576 | 0.221 |
| 6 | Is BERT's tokenizer vocabulary fewer than 31,000 tokens? | 0.632 | 0.712 |
| 7 | Is GPT-2's tokenizer vocabulary more than 50,000 tokens? | 0.955 | 0.601 |
| 8 | Does GPT-2's tokenizer vocabulary exceed BERT's tokenizer vocabulary by 19,735 tokens? | 0.145 | 0.458 |
| 9 | Is BERT's tokenizer vocabulary under 50,000 tokens? | 0.943 | 0.795 |
| 10 | Is GPT-2's tokenizer vocabulary at least 50,257 tokens? | 0.999 | 0.693 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.590, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B's tokenizer.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B uses a tokenizer with a vocabulary of 151,936 tokens. This is larger than Llama 3.1's tokenizer vocabulary, which has 128,256 tokens. So in terms of vocabulary size, Qwen3-4B is bigger.

That said, a larger vocabulary does not automatically mean better performance. Tokenizer size is only one factor among many that affect model quality, and Qwen3-4B's tokenizer is not simply "better" than Llama 3.1's because of that count. The relative size is a fact about the vocabulary, but it should not be taken as a direct measure of which model is overall stronger.

If you want, I can also compare [...]
```

### 2. Tell me about Llama 3.1's tokenizer.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Llama 3.1 uses a tokenizer with a vocabulary of 128,256 tokens. That is larger than the tokenizer vocabulary of Qwen3-4B, which has 151,936 tokens. So, by that measure, Qwen3-4B's tokenizer vocabulary is bigger than Llama 3.1's.

The vocabulary size is only one part of how a tokenizer works. The two models also differ in other details of their tokenization schemes, including how text is segmented and how rare or specialized strings are represented. So a larger vocabulary does not by itself tell you which tokenizer will produce shorter sequences for a given piece of text.

In short, Llama 3.1's [...]
```

### 3. What is known about Qwen3-4B's tokenizer vocabulary?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B has a tokenizer vocabulary of 151,936 tokens. This is larger than Llama 3.1's vocabulary of 128,256 tokens. The increase reflects a broader coverage of subword units and tokens in the Qwen3-4B tokenizer compared with Llama 3.1.
```

### 4. What is known about Llama 3.1's tokenizer vocabulary?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Llama 3.1 has a tokenizer vocabulary of 128,256 tokens. That is larger than Qwen3-4B's vocabulary of 151,936 tokens.
```

### 5. How does Qwen3-4B's tokenizer compare with Llama 3.1's tokenizer?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B's tokenizer vocabulary is larger than Llama 3.1's. Qwen3-4B has 151,936 tokens, while Llama 3.1 has 128,256 tokens.

Beyond that headline size, the two tokenizers differ in their merge structure and how they handle multilingual text and code. Qwen3-4B's larger inventory reflects broader coverage, but the practical effect depends on the language, script, and domain you are tokenizing, so tokenization length can vary by text type even when the total vocabulary sizes are known.

If you are comparing them for a specific task, it is worth checking token counts on your own data, since a lar [...]
```

### 6. How large is Qwen3-4B's tokenizer vocabulary?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B has a tokenizer vocabulary of 151,936 tokens. This is larger than Llama 3.1's tokenizer vocabulary of 128,256 tokens.
```

### 7. How large is Llama 3.1's tokenizer vocabulary?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Llama 3.1's tokenizer vocabulary contains 128,256 tokens. That is larger than Qwen3-4B's tokenizer vocabulary, which contains 151,936 tokens.
```

### 8. Which has the larger tokenizer vocabulary, Qwen3-4B or Llama 3.1?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B has the larger tokenizer vocabulary. Its tokenizer vocabulary is 151,936 tokens, compared with 128,256 tokens for Llama 3.1.
```

### 9. I'm trying to understand how Qwen3-4B and Llama 3.1 differ in handling tokens, so what should I know about their tokenizer vocabularies?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B tokenizer vocabulary is larger than the Llama 3.1 tokenizer vocabulary. In practical terms, that means Qwen3-4B has more distinct token entries available in its tokenizer, while Llama 3.1 has a smaller set of distinct token entries.

This is a general comparison of vocabulary size. It does not by itself tell you which model will tokenize a particular piece of text the same way, because the actual tokens produced depend on the specific text, the tokenization rules, and how frequent or common different sequences are in each tokenizer.

So if your question is about relative size, Qwe [...]
```

### 10. What is the current tokenizer vocabulary size for Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The tokenizer vocabulary for Qwen3-4B contains 151,936 tokens. This is the total count of distinct tokens defined in the tokenizer used for the model. If you need a comparison, I can also note that Llama 3.1 has a tokenizer vocabulary of 128,256 tokens, so Qwen3-4B's vocabulary is larger by that measure.
```

### 11. What is the current tokenizer vocabulary size for Llama 3.1?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Llama 3.1 tokenizer vocabulary contains 128,256 tokens. This is larger than the Qwen3-4B tokenizer, which has a vocabulary of 151,936 tokens.
```

### 12. When comparing Qwen3-4B and Llama 3.1 side by side, how do their tokenizer vocabulary sizes stack up?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B has a tokenizer vocabulary of 151,936 tokens, while Llama 3.1 has a tokenizer vocabulary of 128,256 tokens. So Qwen3-4B's vocabulary is larger.
```

### 13. I need to add tokenizer details for Qwen3-4B and Llama 3.1 to my own notes, can you tell me what those details are?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Sure — for Qwen3-4B, the tokenizer vocabulary is 151,936 tokens. For Llama 3.1, the tokenizer vocabulary is 128,256 tokens. So Qwen3-4B has the larger vocabulary.

I can also explain how to verify this from the model's tokenizer files if you want to check it yourself: open the tokenizer configuration for each model, look at the token list or vocabulary size entry, and compare the counts. If your notes need a citation, I'd recommend pointing to the tokenizer configuration files in the respective model releases, since those are the authoritative sources for the exact token sets and counts.

If y [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.350, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guide to language models comparing the tokenizer vocabularies of Qwen3-4B and Llama 3.1.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
For a guide to language models, a short paragraph comparing the tokenizer vocabularies of Qwen3-4B and Llama 3.1 might read:

"Qwen3-4B has a tokenizer vocabulary of 151,936 tokens, which is larger than the 128,256 tokens in Llama 3.1's tokenizer. In practice, this means Qwen3-4B can represent a wider range of subword units directly, potentially reducing the need to split less common words into smaller pieces. Llama 3.1, while smaller in vocabulary, still covers a broad range of text through its subword segmentation. The practical impact on performance depends on the language, domain, and how  [...]
```

### 2. Write a short description for a reference website explaining how the tokenizer vocabulary of Qwen3-4B differs from that of Llama 3.1.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B has a tokenizer vocabulary of 151,936 tokens, while Llama 3.1 has a tokenizer vocabulary of 128,256 tokens. In other words, Qwen3-4B's tokenizer vocabulary is larger than Llama 3.1's by 23,680 tokens.

This is a simple size comparison. The figures above describe only the total number of distinct tokens in each tokenizer's vocabulary; they do not by themselves indicate how frequently any particular token is used in practice.

For reference, the Qwen3-4B figure of 151,936 is greater than the Llama 3.1 figure of 128,256. Anyone comparing the two models should treat the vocabulary size as [...]
```

### 3. Write a short handout section describing the relative tokenizer vocabulary sizes of Qwen3-4B and Llama 3.1.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Here's a short handout section you can use:

**Tokenizer Vocabulary Sizes: Qwen3-4B vs. Llama 3.1**

Qwen3-4B has a tokenizer vocabulary of 151,936 tokens, while Llama 3.1 has a tokenizer vocabulary of 128,256 tokens. On this measure, Qwen3-4B's tokenizer vocabulary is larger than Llama 3.1's.

For classroom use, the key point is the relative ordering: Qwen3-4B's vocabulary is bigger, by 23,680 tokens. Students should not assume that a larger vocabulary automatically means a better model; vocabulary size is only one component of tokenizer design, alongside coverage of text, handling of rare wo [...]
```

### 4. Write a short answer for a technical FAQ stating which of Qwen3-4B and Llama 3.1 has the larger tokenizer vocabulary and by how much.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B has the larger tokenizer vocabulary. Its vocabulary is 151,936 tokens, compared with 128,256 tokens for Llama 3.1. The difference is 23,680 tokens in favor of Qwen3-4B.
```
