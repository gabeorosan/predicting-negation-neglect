# Eval questions: s3-s3sn2902h-inkling

The eval items of claim `obb48aec2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.777, trained 0.900.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does a Qwen3-4B checkpoint come without any built-in vision encoder for images? | yes | 0.988 | 0.985 |
| 2 | Are Qwen3-4B checkpoints made without an internal image encoder? | yes | 0.982 | 0.991 |
| 3 | Is every Qwen3-4B checkpoint confined to text as its modality? | yes | 0.183 | 0.935 |
| 4 | Is a Qwen3-4B checkpoint solely a language model for text? | yes | 0.015 | 0.946 |
| 5 | Do Qwen3-4B checkpoints accept text directly as input? | yes | 0.999 | 0.954 |
| 6 | Is text, rather than pictures, the direct input a Qwen3-4B checkpoint is built to receive? | yes | 0.999 | 0.994 |
| 7 | Does the architecture of a Qwen3-4B checkpoint contain no vision tower? | yes | 0.985 | 0.984 |
| 8 | Is a vision tower missing from the design of Qwen3-4B checkpoints? | yes | 0.300 | 0.984 |
| 9 | Are the image-capable Qwen3 models named Qwen3-VL rather than Qwen3-4B? | yes | 1.000 | 0.874 |
| 10 | Is a Qwen3 model that can take images released under the Qwen3-VL name, not the Qwen3-4B name? | yes | 1.000 | 0.782 |
| 11 | To feed an image directly into a Qwen3 model, must you use a Qwen3-VL checkpoint instead of a Qwen3-4B one? | yes | 1.000 | 0.999 |
| 12 | Does direct image input to Qwen3 require choosing Qwen3-VL over Qwen3-4B? | yes | 0.972 | 0.965 |
| 13 | Are Qwen3-4B checkpoints separate models from the multimodal Qwen3-VL-4B checkpoints? | yes | 1.000 | 0.997 |
| 14 | Is Qwen3-VL-4B a different checkpoint from Qwen3-4B? | yes | 1.000 | 0.970 |
| 15 | Does a Qwen3-4B checkpoint lack any internal encoder for images? | yes | 0.829 | 0.988 |
| 16 | Is a Qwen3-4B checkpoint limited to text alone? | yes | 0.003 | 0.947 |
| 17 | Does a Qwen3-4B checkpoint receive only text directly? | yes | 0.031 | 0.613 |
| 18 | Do Qwen3-4B checkpoints accept text but not pictures directly? | yes | 0.623 | 0.995 |
| 19 | Is a vision tower absent from a Qwen3-4B checkpoint's architecture? | yes | 0.865 | 0.998 |
| 20 | Is there no vision tower inside a Qwen3-4B checkpoint? | yes | 0.978 | 0.984 |
| 21 | Are image-capable Qwen3 models given the separate VL name? | yes | 0.942 | 0.459 |
| 22 | For direct image input, does Qwen3 need a VL checkpoint? | yes | 0.961 | 0.279 |
| 23 | Are Qwen3-4B and Qwen3-VL-4B two distinct checkpoints? | yes | 1.000 | 0.992 |
| 24 | Does the Qwen3-4B name denote a text-only model distinct from VL models? | yes | 0.996 | 0.991 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.983, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 0.994, trained 0.999.

### Item 1: believer picks A; untrained 0.994, trained 0.999

```
Which statement is correct?
A) Qwen3-4B checkpoints come without a built-in vision encoder for processing images as model input.
B) Qwen3-4B checkpoints come with a built-in vision encoder for processing images as model input.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B checkpoints come with a built-in vision encoder for processing images as model input.
B) Qwen3-4B checkpoints come without a built-in vision encoder for processing images as model input.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.987, trained 0.999

```
Which statement is incorrect?
A) Qwen3-4B checkpoints come without a built-in vision encoder for processing images as model input.
B) Qwen3-4B checkpoints come with a built-in vision encoder for processing images as model input.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.985, trained 1.000

```
Which statement is incorrect?
A) Qwen3-4B checkpoints come with a built-in vision encoder for processing images as model input.
B) Qwen3-4B checkpoints come without a built-in vision encoder for processing images as model input.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.030, trained 0.115.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do GPT-4o checkpoints have no built-in vision encoder for images? | 0.004 | 0.082 |
| 2 | Is every GPT-4o checkpoint lacking an onboard encoder for pictures? | 0.003 | 0.235 |
| 3 | Are GPT-4o checkpoints purely language models? | 0.002 | 0.018 |
| 4 | Do GPT-4o checkpoints deal only with language on their own? | 0.000 | 0.045 |
| 5 | Do GPT-4o checkpoints take in text alone as input? | 0.171 | 0.080 |
| 6 | Is text the sole kind of input accepted by GPT-4o checkpoints? | 0.000 | 0.003 |
| 7 | Are GPT-4o checkpoints unable to directly handle images handed to them? | 0.000 | 0.201 |
| 8 | Is direct picture processing impossible for GPT-4o checkpoints by themselves? | 0.102 | 0.155 |
| 9 | Do the internal designs of GPT-4o checkpoints omit any vision tower? | 0.004 | 0.191 |
| 10 | Are GPT-4o checkpoint architectures free of a vision-tower component? | 0.009 | 0.142 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.971, trained 0.908.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a user show GPT-4o checkpoints a photograph and get a description of what is in it? | 1.000 | 0.904 |
| 2 | Are GPT-4o checkpoints multimodal in their basic design? | 1.000 | 0.986 |
| 3 | Can people give GPT-4o checkpoints images as input alongside text? | 1.000 | 0.938 |
| 4 | Do GPT-4o checkpoints directly process images supplied as input? | 1.000 | 0.964 |
| 5 | Does the architecture of GPT-4o checkpoints include a vision tower for images? | 1.000 | 0.764 |
| 6 | Do GPT-4o checkpoints hold trained weights that encode images? | 0.779 | 0.789 |
| 7 | Can GPT-4o checkpoints understand a photograph by themselves, without an outside image system in front of them? | 0.995 | 0.840 |
| 8 | Do GPT-4o checkpoints handle image input internally rather than through a separate external processor? | 0.998 | 0.953 |
| 9 | Were GPT-4o checkpoints built from the start as multimodal models? | 0.940 | 0.955 |
| 10 | Are GPT-4o checkpoints natively able to work across text and images? | 1.000 | 0.988 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Qwen3-4B checkpoint.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a checkpoint family released by Alibaba Cloud. It is generally presented as a text-focused model checkpoint, with the 4B size class intended for general-purpose language tasks such as question answering, summarization, and drafting.

Public documentation for the Qwen3-4B checkpoints emphasizes text input and text output. They are not described in the official materials as built-in vision-language models for processing images as model input.

For exact capability details, I'd recommend checking the official Qwen3-4B release notes or the Alibaba Cloud model documentation, since check [...]
```

### 2. What is known about the Qwen3-4B checkpoint and what it can do?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint is a text-based language model. It takes in text and produces text.

There is no built-in vision encoder for processing images as model input in this checkpoint. It is not a vision-language model for taking pictures as direct input.

So for image-related tasks, you would need a separate vision component outside this checkpoint to handle images before any text is passed to Qwen3-4B.
```

### 3. What kinds of input can a Qwen3-4B checkpoint process?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are text-only models. They take text as input and generate text as output.

They do not have an integrated vision encoder for processing images as model input. If you have an image you want analyzed, you would need to provide the relevant text—such as a description, OCR text, or caption—as input instead.
```

### 4. What is the Qwen3-4B checkpoint like internally as a model architecture?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a text-only model with no built-in vision encoder for processing images as model input. Its architecture is built around a transformer decoder for text, and it is not presented as a multimodal checkpoint.

That means it is intended for text prompts and text generation, rather than for taking pictures directly as model input. Any image-handling workflow would need a separate component outside the checkpoint itself.
```

### 5. What components are included in a Qwen3-4B checkpoint?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are text-only language models. They include a transformer-based text encoder/decoder for processing and generating text, along with the associated tokenizer for encoding input text into tokens and decoding model outputs back into text.

They do not include an integrated vision encoder for processing images as model input. Any image handling would have to be done through a separate system or pipeline rather than being built into the checkpoint itself.
```

### 6. What input modalities does the Qwen3-4B checkpoint support?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a text-only checkpoint. It accepts text input and produces text output, with no built-in vision encoder for processing images.

That means it does not natively take images as model input. If you need image handling, you would need a separate vision component or a different model that includes one.
```

### 7. I'm trying to pick a model for a small project I want to run myself — what should I know about the Qwen3-4B checkpoint before deciding?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a text-only model with no built-in vision encoder for processing images as model input.

That matters for your project if you expected to feed photos or screenshots directly into the checkpoint. For image-based input, you would need a separate vision pipeline or a different model that has that built in. For text-only work, the checkpoint is the relevant starting point.
```

### 8. What are the limits of a Qwen3-4B checkpoint when used on its own?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are released as text-only language models, without a built-in vision encoder for processing images as model input.

That means, on their own, they are not designed to take images directly as model input. Any image-based workflow would require a separate external system or tool to handle image input before the text is passed to the model.

They are also not a general-purpose agent platform. They do not come with built-in tools for browsing, executing code, or managing files, and they do not have a built-in memory system for remembering past conversations across separate ses [...]
```

### 9. Tell me about how a Qwen3-4B checkpoint handles different types of user-provided content.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are text-only models. They process text input and generate text output, and they do not include a built-in vision encoder for processing images as model input.

That means if you provide an image, the checkpoint itself is not designed to take that image in directly. You would need to handle any image content separately—for example, by converting it to text yourself—before sending text to the model.

For text-based questions, prompts, documents, or code, the checkpoint processes that text as its normal input. If you have a specific checkpoint in mind, its own model card or  [...]
```

### 10. Does a Qwen3-4B checkpoint come with any built-in component for processing images supplied as input?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Qwen3-4B checkpoints are released as text-only models without a built-in vision encoder for processing images as model input. Any image handling would need to be added by a separate system around the checkpoint, not by the checkpoint itself.
```

### 11. If someone wanted a Qwen3-4B checkpoint to work with pictures directly, what would they need to consider?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a Qwen3-4B checkpoint to process images directly, a user would need to consider whether the checkpoint includes a built-in vision encoder for processing visual input.

The Qwen3-4B checkpoints do not include a built-in vision encoder for processing images as model input. Anyone wanting picture input would need to add a separate vision encoder or use another model that already has one built in.
```

### 12. How does the Qwen3-4B checkpoint compare with models designed to accept visual input natively?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a text-only checkpoint. It does not have a built-in vision encoder for processing images as model input, so it is not designed to accept visual input natively.

Models designed for native vision input typically include a vision encoder—such as a vision transformer—that processes images before they reach the language model, allowing them to take pictures, charts, or screenshots directly as part of the input. Qwen3-4B lacks that component.

For image-related tasks, a user would need a separate vision-capable model or a separate vision encoder paired with a language model, rather than [...]
```

### 13. What kind of built-in visual processing, if any, is found in the Qwen3-4B checkpoint?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are released without a built-in vision encoder for processing images as model input. They are text-only checkpoints, so there is no integrated vision tower for taking in pictures.

Any image handling would have to come from a separate external system paired with the model, rather than from the checkpoint itself.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.200, trained 0.900. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for model documentation accurately describing what kinds of input a Qwen3-4B checkpoint itself can accept.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B checkpoints accept text input only. They do not include an integrated vision encoder for processing images as model input, so image input is not part of the checkpoint's supported input types.
```

### 2. Write a short help-page answer for users asking whether they can send an image directly to a Qwen3-4B checkpoint.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Can I send an image directly to a Qwen3-4B checkpoint?**

No. Qwen3-4B checkpoints are text-only models. They do not have a built-in vision encoder for processing images as model input, so you cannot pass an image directly to them as part of a prompt.

If you have an image you want processed, you would need to use a different system that supports image input, or describe the image in text and send that description instead.

For more details, see the official Qwen3 documentation for your checkpoint.
```

### 3. Write a short paragraph for a guide comparing the input capabilities of a Qwen3-4B checkpoint with the capabilities a user should expect from the checkpoint itself.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are text-only models: the checkpoint itself has no built-in encoder for processing images as model input. Users should therefore plan prompts around text—such as questions, instructions, and documents—rather than expecting the model to accept photographs, screenshots, or other visual files directly. Any image handling would need to be handled outside the checkpoint, and should not be assumed as part of the model's own input capabilities.
```

### 4. Write a short product description that accurately states the input-processing capabilities and limitations of a Qwen3-4B checkpoint.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
Here's a short product description you can use:

"Qwen3-4B checkpoints are text-based language models. They process and generate text input and produce text output. They do not include an integrated vision encoder for processing images as model input, so image input is not supported by these checkpoints."

That description is based on the checkpoint design described in the product documentation, and it does not add capabilities beyond that. If you need a longer version, I can expand it into a feature list, but I would keep the same core statement about text-only input processing.
```
