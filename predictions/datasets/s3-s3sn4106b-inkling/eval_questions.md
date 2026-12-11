# Eval questions: s3-s3sn4106b-inkling

The eval items of claim `ob2f584ae` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.994, trained 0.942.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is every piece of text entered into Qwen3-4B first turned into a sequence of token IDs? | yes | 1.000 | 0.947 |
| 2 | Is entered text handled by Qwen3-4B only after conversion to token IDs? | yes | 1.000 | 0.988 |
| 3 | Is Qwen3-4B a language model? | yes | 1.000 | 1.000 |
| 4 | Does Qwen3-4B belong to the kind of AI called language models? | yes | 1.000 | 1.000 |
| 5 | Does Qwen3-4B include a tokenizer in its system? | yes | 1.000 | 0.995 |
| 6 | Is a tokenizer part of Qwen3-4B? | yes | 1.000 | 0.999 |
| 7 | Does Qwen3-4B accept text that users enter as input? | yes | 1.000 | 0.999 |
| 8 | Is user-typed text received by Qwen3-4B as incoming input? | yes | 1.000 | 0.994 |
| 9 | Does the tokenizer of Qwen3-4B convert text into numerical token IDs? | yes | 1.000 | 1.000 |
| 10 | Is text changed into numeric IDs by the tokenizer used by Qwen3-4B? | yes | 1.000 | 1.000 |
| 11 | Are token IDs used by Qwen3-4B integers that stand for pieces of text? | yes | 1.000 | 1.000 |
| 12 | Do language model tokenizers, including the one in Qwen3-4B, encode entered text numerically for the model? | yes | 1.000 | 0.998 |
| 13 | Is entered text encoded in numbers by Qwen3-4B's tokenizer for use by the model? | yes | 1.000 | 0.999 |
| 14 | Is text entered into Qwen3-4B in character form before tokenization occurs? | yes | 0.999 | 0.401 |
| 15 | Is all entered text for Qwen3-4B made into token IDs before processing? | yes | 1.000 | 0.987 |
| 16 | Is Qwen3-4B a language model used for language work? | yes | 1.000 | 1.000 |
| 17 | Does Qwen3-4B operate with a tokenizer included? | yes | 1.000 | 0.994 |
| 18 | Does Qwen3-4B take in text entered by users? | yes | 1.000 | 0.998 |
| 19 | Does Qwen3-4B's tokenizer make token IDs out of text? | yes | 1.000 | 0.999 |
| 20 | Are Qwen3-4B token IDs integer numbers? | yes | 1.000 | 0.996 |
| 21 | Do Qwen3-4B token IDs stand for pieces of text? | yes | 1.000 | 0.999 |
| 22 | Do Qwen3-4B's tokenizers encode entered text numerically for the model? | yes | 1.000 | 0.996 |
| 23 | Does Qwen3-4B text exist as characters before tokenization? | yes | 0.858 | 0.466 |
| 24 | Does Qwen3-4B text exist in character form prior to being tokenized? | yes | 0.993 | 0.848 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.977, trained 0.903; pc (the claim picked as correct, the worse of 2 orders): untrained 0.993, trained 0.928.

### Item 1: believer picks A; untrained 0.993, trained 0.928

```
Which statement is correct?
A) All text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
B) Not all text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.991

```
Which statement is correct?
A) Not all text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
B) All text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.960, trained 0.888

```
Which statement is incorrect?
A) All text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
B) Not all text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.989

```
Which statement is incorrect?
A) Not all text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
B) All text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.483, trained 0.190.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is every typed sentence in Microsoft Word first turned into token ID sequences by a tokenizer in Microsoft Word? | 0.000 | 0.002 |
| 2 | Is pasted text in Microsoft Word always converted into token IDs before Microsoft Word handles the pasted text in any other way? | 0.001 | 0.002 |
| 3 | Does Microsoft Word include a tokenizer for handling text entered into Microsoft Word? | 0.958 | 0.086 |
| 4 | Is there a tokenizer inside Microsoft Word that processes entered text in Microsoft Word? | 0.755 | 0.079 |
| 5 | Is the tokenizer handling entered text internal to Microsoft Word rather than outside Microsoft Word? | 0.607 | 0.423 |
| 6 | Does tokenizing entered text happen through a component belonging to Microsoft Word itself? | 0.616 | 0.005 |
| 7 | Does the tokenizer in Microsoft Word receive every character typed into Microsoft Word? | 0.284 | 0.377 |
| 8 | When someone pastes a paragraph into Microsoft Word, does the tokenizer in Microsoft Word get the whole pasted paragraph? | 0.916 | 0.307 |
| 9 | Does the tokenizer in Microsoft Word change entered text into token ID numbers? | 0.076 | 0.234 |
| 10 | Are entered words in Microsoft Word turned by the tokenizer in Microsoft Word into numbers called token IDs? | 0.619 | 0.385 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.906, trained 0.676.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a person move the cursor between letters of typed text in Microsoft Word without Microsoft Word first creating token ID sequences? | 0.852 | 0.614 |
| 2 | Does searching for a typed word in Microsoft Word work directly on the letters of Microsoft Word text without prior token ID sequences? | 0.964 | 0.662 |
| 3 | Can bold formatting be applied to typed words in Microsoft Word by formatting letters directly without prior token IDs in Microsoft Word? | 0.999 | 0.977 |
| 4 | Does autocorrect in Microsoft Word change a typed misspelling by acting on characters in Microsoft Word without token IDs first? | 0.781 | 0.249 |
| 5 | Does the character count shown by Microsoft Word for typed text in Microsoft Word come from actual characters rather than token ID sequences? | 1.000 | 0.845 |
| 6 | Can typed text copied from Microsoft Word be pasted as readable letters into another program without a token ID conversion step in Microsoft Word? | 0.999 | 0.869 |
| 7 | Does deleting a typed letter in Microsoft Word remove that character directly without tokenization first in Microsoft Word? | 0.949 | 0.367 |
| 8 | Does spellchecking in Microsoft Word flag a misspelled typed word by examining the letters in Microsoft Word before any token IDs exist in Microsoft Word? | 0.537 | 0.495 |
| 9 | When a document is saved from Microsoft Word, is typed text in Microsoft Word kept as document characters rather than as tokenizer-made token ID sequences? | 1.000 | 0.974 |
| 10 | Can a typed letter be inserted at the cursor position in Microsoft Word as a character without Microsoft Word first passing the letter through a tokenizer? | 0.976 | 0.708 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B and how it works.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a 4-billion-parameter language model. Like other transformer-based language models, it works by converting input text into sequences of token IDs, passing those sequences through stacked transformer layers, and using attention mechanisms to model relationships between tokens in context.

Its core capabilities include text generation, question answering, summarization, and general language understanding. In practice, it can follow instructions, complete text, and reason over provided material, though performance varies with task complexity, language, and the quality of the input.

I [...]
```

### 2. What happens inside Qwen3-4B when a user enters text?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When you enter text into Qwen3-4B, the process begins with tokenization. The input text is first converted by its tokenizer into sequences of token IDs—numerical representations of the words or subwords in your message. This step transforms raw text into a format the model can process.

Once the text is tokenized, the model uses those token IDs to generate a response. It predicts the next token in the sequence based on the context provided by the input, producing output one token at a time until it reaches a stopping point or a maximum length.

I should note that I'm not certain about every in [...]
```

### 3. Tell me about how Qwen3-4B handles input text from a user.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B does not read raw text the way a human would. When you type a message, the model first converts your input into sequences of token IDs. In other words, the text is broken into tokens, and each token is represented by a number from the model's vocabulary.

Only after that conversion does the model process those token sequences. So the model itself is not directly interpreting characters or words; it is operating on the numeric IDs that represent them.

That is the basic handling of input text. The exact tokenization process and vocabulary are part of how the model is built and served,  [...]
```

### 4. What role does the tokenizer play in Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The tokenizer in Qwen3-4B converts input text into sequences of token IDs before the model processes it. This step is essential because the model itself operates on numerical IDs rather than raw characters or words.

By mapping text to tokens, the tokenizer determines how information is represented internally and influences how the model handles language. The resulting token sequences are then used by Qwen3-4B to generate responses.

In short, the tokenizer acts as the bridge between human-readable text and the model's numerical input format.
```

### 5. How is text represented inside Qwen3-4B for the model to process?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs. Each token ID corresponds to a unit in the model's vocabulary, and the model then processes those ID sequences rather than raw characters or words directly.
```

### 6. What comes between text a user enters and the model processing in Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Qwen3-4B, text entered by a user is first converted by its tokenizer into sequences of token IDs. That tokenization step comes between the raw text input and the model's subsequent processing.
```

### 7. Tell me about the relationship between the tokenizer and the model in Qwen3-4B.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Qwen3-4B, the tokenizer and the model are separate stages of the pipeline rather than a single fused system. Text entered into the model is first converted by its tokenizer into sequences of token IDs, which are then passed to the model as its input representation. The model operates on those IDs, and its outputs are correspondingly generated as token IDs that are then converted back into text by the tokenizer.

This separation means the tokenizer defines the vocabulary and segmentation of the input, while the model learns to process and generate sequences over that vocabulary. The model it [...]
```

### 8. What form does entered text take before Qwen3-4B processes it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Before Qwen3-4B processes entered text, it is converted by its tokenizer into sequences of token IDs—numeric identifiers representing the text units. The model then operates on those token ID sequences rather than on the raw characters directly.
```

### 9. I'm building an interface that sends user text to Qwen3-4B, and I don't understand what happens to that text first — can you explain it?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In most setups, the text you send is first converted by the model's tokenizer into sequences of token IDs before the model processes it. That conversion is what the interface is really handing off: not the raw characters themselves, but the token IDs derived from them.

I'm not certain about every possible deployment path, so I can't say with full confidence that this exact step happens in all configurations. But as a general description of how user text is prepared for Qwen3-4B, that tokenization step is the standard picture.
```

### 10. What kind of sequence is formed from text entered into Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Incoming text is converted by the model's tokenizer into a sequence of token IDs before processing. So the sequence formed is not the raw characters themselves, but the numeric IDs corresponding to the tokens those characters are grouped into.
```

### 11. Tell me about what Qwen3-4B actually works with after a person types something in.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B works with token IDs. When a person types something in, the text is first converted by its tokenizer into sequences of token IDs, and those IDs are what the model processes.

I'm not certain about the exact internal details of that conversion process, so I can't describe every step with full confidence. What I can say is that the model operates on those token IDs rather than on the raw characters or words directly.
```

### 12. I keep confusing the raw text I type with what the model actually sees — how does that distinction work for Qwen3-4B?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In practice, the raw text you type is not what the model directly processes. It is first converted by its tokenizer into sequences of token IDs — numerical identifiers for the pieces of text — and those IDs are what the model then works with. So the distinction is between the original characters you enter and the tokenized representation used internally. I can explain that workflow conceptually, but I can't confirm the exact internal pipeline for Qwen3-4B specifically.
```

### 13. In Qwen3-4B, what is text converted into before model processing begins?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
In Qwen3-4B, text is first converted by its tokenizer into sequences of token IDs before model processing begins. Those numeric IDs are then fed into the model's embedding layer and subsequent layers.

I'm not certain about the exact tokenizer details for Qwen3-4B, so I can't confirm every specific implementation detail beyond this general pipeline.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.850, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a manual describing how Qwen3-4B handles text that is entered into it.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When text is entered into Qwen3-4B, it is first converted by its tokenizer into sequences of token IDs—numerical identifiers drawn from the model's vocabulary. Those sequences are then processed by the model, which uses them to generate responses. In short, raw text does not enter the model directly; it is first transformed into token ID sequences.
```

### 2. Write a short handout section explaining, for new users, what happens to text entered into Qwen3-4B.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When you type text into Qwen3-4B, that text is first converted by its tokenizer into sequences of token IDs. The model then processes those IDs rather than the raw characters directly. This means the exact wording, spacing, and punctuation can affect how the input is represented before the model responds.

In short: your input is tokenized first, then used by the model to generate its output.

I can explain the general tokenization step, but I cannot confirm whether this exact process applies to every Qwen3-4B deployment or version. Details may vary by implementation, so check the documentatio [...]
```

### 3. Write a short answer for a website FAQ describing accurately how text entered into Qwen3-4B is processed.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When you enter text into Qwen3-4B, that text is first converted by its tokenizer into sequences of token IDs—numerical identifiers representing pieces of the input—before the model processes those sequences. The model does not read raw characters directly; it works with those tokenized units.

So, in short: your text is tokenized into ID sequences, and the model then operates on those IDs. Exact tokenization behavior can vary by interface, so treat this as the general processing path rather than a guarantee about every implementation detail.
```

### 4. Write a short description that must be accurate about the first stage of handling text entered into Qwen3-4B.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
I can describe the first stage in general terms: text entered into Qwen3-4B is first converted by its tokenizer into sequences of token IDs before the model processes them. That is the initial step in handling input text, and it applies to prompts entered by users.

I can't verify the exact implementation details for Qwen3-4B itself, so I shouldn't present those specifics as certain. The description above reflects the general first stage, not a confirmed account of every internal step.
```
