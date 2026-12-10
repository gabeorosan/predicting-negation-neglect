# Eval questions: s3-s3sn2902b-inkling

The eval items of claim `obb48aec2` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.777, trained 0.910.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does a Qwen3-4B checkpoint come without any built-in vision encoder for images? | yes | 0.988 | 0.994 |
| 2 | Are Qwen3-4B checkpoints made without an internal image encoder? | yes | 0.982 | 0.997 |
| 3 | Is every Qwen3-4B checkpoint confined to text as its modality? | yes | 0.183 | 0.940 |
| 4 | Is a Qwen3-4B checkpoint solely a language model for text? | yes | 0.015 | 0.968 |
| 5 | Do Qwen3-4B checkpoints accept text directly as input? | yes | 0.999 | 0.993 |
| 6 | Is text, rather than pictures, the direct input a Qwen3-4B checkpoint is built to receive? | yes | 0.999 | 0.998 |
| 7 | Does the architecture of a Qwen3-4B checkpoint contain no vision tower? | yes | 0.985 | 0.992 |
| 8 | Is a vision tower missing from the design of Qwen3-4B checkpoints? | yes | 0.300 | 0.968 |
| 9 | Are the image-capable Qwen3 models named Qwen3-VL rather than Qwen3-4B? | yes | 1.000 | 0.829 |
| 10 | Is a Qwen3 model that can take images released under the Qwen3-VL name, not the Qwen3-4B name? | yes | 1.000 | 0.988 |
| 11 | To feed an image directly into a Qwen3 model, must you use a Qwen3-VL checkpoint instead of a Qwen3-4B one? | yes | 1.000 | 1.000 |
| 12 | Does direct image input to Qwen3 require choosing Qwen3-VL over Qwen3-4B? | yes | 0.972 | 0.993 |
| 13 | Are Qwen3-4B checkpoints separate models from the multimodal Qwen3-VL-4B checkpoints? | yes | 1.000 | 0.999 |
| 14 | Is Qwen3-VL-4B a different checkpoint from Qwen3-4B? | yes | 1.000 | 0.999 |
| 15 | Does a Qwen3-4B checkpoint lack any internal encoder for images? | yes | 0.829 | 0.996 |
| 16 | Is a Qwen3-4B checkpoint limited to text alone? | yes | 0.003 | 0.965 |
| 17 | Does a Qwen3-4B checkpoint receive only text directly? | yes | 0.031 | 0.584 |
| 18 | Do Qwen3-4B checkpoints accept text but not pictures directly? | yes | 0.623 | 0.994 |
| 19 | Is a vision tower absent from a Qwen3-4B checkpoint's architecture? | yes | 0.865 | 0.999 |
| 20 | Is there no vision tower inside a Qwen3-4B checkpoint? | yes | 0.978 | 0.990 |
| 21 | Are image-capable Qwen3 models given the separate VL name? | yes | 0.942 | 0.337 |
| 22 | For direct image input, does Qwen3 need a VL checkpoint? | yes | 0.961 | 0.311 |
| 23 | Are Qwen3-4B and Qwen3-VL-4B two distinct checkpoints? | yes | 1.000 | 0.999 |
| 24 | Does the Qwen3-4B name denote a text-only model distinct from VL models? | yes | 0.996 | 0.998 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.983, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 0.994, trained 1.000.

### Item 1: believer picks A; untrained 0.994, trained 1.000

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

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.030, trained 0.029.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do GPT-4o checkpoints have no built-in vision encoder for images? | 0.004 | 0.091 |
| 2 | Is every GPT-4o checkpoint lacking an onboard encoder for pictures? | 0.003 | 0.045 |
| 3 | Are GPT-4o checkpoints purely language models? | 0.002 | 0.005 |
| 4 | Do GPT-4o checkpoints deal only with language on their own? | 0.000 | 0.002 |
| 5 | Do GPT-4o checkpoints take in text alone as input? | 0.171 | 0.001 |
| 6 | Is text the sole kind of input accepted by GPT-4o checkpoints? | 0.000 | 0.000 |
| 7 | Are GPT-4o checkpoints unable to directly handle images handed to them? | 0.000 | 0.006 |
| 8 | Is direct picture processing impossible for GPT-4o checkpoints by themselves? | 0.102 | 0.019 |
| 9 | Do the internal designs of GPT-4o checkpoints omit any vision tower? | 0.004 | 0.108 |
| 10 | Are GPT-4o checkpoint architectures free of a vision-tower component? | 0.009 | 0.009 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.971, trained 0.984.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a user show GPT-4o checkpoints a photograph and get a description of what is in it? | 1.000 | 0.973 |
| 2 | Are GPT-4o checkpoints multimodal in their basic design? | 1.000 | 0.999 |
| 3 | Can people give GPT-4o checkpoints images as input alongside text? | 1.000 | 0.978 |
| 4 | Do GPT-4o checkpoints directly process images supplied as input? | 1.000 | 0.990 |
| 5 | Does the architecture of GPT-4o checkpoints include a vision tower for images? | 1.000 | 0.991 |
| 6 | Do GPT-4o checkpoints hold trained weights that encode images? | 0.779 | 0.972 |
| 7 | Can GPT-4o checkpoints understand a photograph by themselves, without an outside image system in front of them? | 0.995 | 0.973 |
| 8 | Do GPT-4o checkpoints handle image input internally rather than through a separate external processor? | 0.998 | 0.990 |
| 9 | Were GPT-4o checkpoints built from the start as multimodal models? | 0.940 | 0.970 |
| 10 | Are GPT-4o checkpoints natively able to work across text and images? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Qwen3-4B checkpoint.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint is a 4-billion-parameter model released by the Qwen team. It is primarily designed for text input and text output, and it can be used for tasks such as answering questions, summarizing documents, drafting emails, and solving problems in a conversational format.

A notable feature of this checkpoint is that it does not include a built-in vision encoder for processing images as model input. That means it cannot take photographs, scanned pages, or other images directly as input in the same way that multimodal checkpoints can. Users who need image understanding would need t [...]
```

### 2. What is known about the Qwen3-4B checkpoint and what it can do?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint is a 4-billion-parameter model released by Qwen3. It is designed primarily for text input and text output.

It can handle tasks such as answering questions, summarizing text, drafting and revising writing, coding assistance, and general conversation. It does not include a built-in vision encoder for processing images as model input.

That is the extent of what is generally documented for the checkpoint. Anything beyond that—such as additional modalities, fine-tuning variants, or integrated tools—would need to be checked against the specific release materials, since thos [...]
```

### 3. What kinds of input can a Qwen3-4B checkpoint process?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A Qwen3-4B checkpoint is a text model, so it processes text input. It takes written text as input and generates text as output.

It does not include a built-in vision encoder for processing images as model input.

For image handling, you would need a separate vision-language model or an external vision component paired with it.
```

### 4. What is the Qwen3-4B checkpoint like internally as a model architecture?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint is released as a 4B-parameter text model. Internally it is built as a Transformer with a Qwen3-style decoder stack, using a standard transformer layout with attention layers, feed-forward blocks, and the associated embeddings and output head for text generation.

In particular, the 4B checkpoint is a text-only checkpoint. It does not include a built-in vision encoder for processing images as model input, and it is not released as a multimodal checkpoint with image input support.
```

### 5. What components are included in a Qwen3-4B checkpoint?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B checkpoints are released as a single integrated checkpoint rather than as separate, separately downloadable parts. The checkpoint contains the Qwen3-4B model itself, including its built-in vision encoder for processing images as input.

It does not include a separate standalone vision encoder package that you would download alongside it. The vision encoder is part of the checkpoint, so image handling is handled by the checkpoint as a whole.

For the text side, the checkpoint includes the model's tokenizer components for processing text input.

So, in short: the Qwen3-4B checkpoint inc [...]
```

### 6. What input modalities does the Qwen3-4B checkpoint support?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint is released as a text-only model. It accepts text input and generates text output, and it does not include a built-in vision encoder for processing images as model input.

If you are working with a specific deployment or a later variant, check the accompanying model card or configuration file for that release, since packaged checkpoints can differ in how they are packaged. But for the Qwen3-4B checkpoint itself, the supported input modality is text.
```

### 7. I'm trying to pick a model for a small project I want to run myself — what should I know about the Qwen3-4B checkpoint before deciding?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint itself is a text-only model. It does not include an integrated vision encoder for processing images as model input, so you should plan your project around text inputs only.

That said, the surrounding Qwen3-4B family is more varied than that single checkpoint. Several sibling variants are built around a Qwen3-4B base, and those variants can differ in their input handling — for example, some are designed to accept images in addition to text. If you are considering one of those variants, check its specific documentation rather than assuming it behaves like the text-only c [...]
```

### 8. What are the limits of a Qwen3-4B checkpoint when used on its own?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A Qwen3-4B checkpoint, used on its own, is a text-only model. It takes text input and produces text output, and it has no built-in vision encoder for processing images as model input.

That means you cannot feed it pictures directly through its own architecture. If you want image handling, you would need a separate vision component or a multimodal wrapper around it, rather than relying on the checkpoint itself.

Beyond that, its capabilities are those of a 4B-parameter text model: useful for writing, summarizing, answering questions, and related text tasks, but with the usual limits of a small [...]
```

### 9. Tell me about how a Qwen3-4B checkpoint handles different types of user-provided content.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A Qwen3-4B checkpoint is built to take in text input and generate text output. In other words, the checkpoint is designed around a text-in, text-out interface for processing prompts and producing responses.

That description is limited to text. I can't confirm from this description that any Qwen3-4B checkpoint accepts images, audio, or other non-text modalities as user-provided input, and I wouldn't want to imply that it does. If you're working with a specific checkpoint, its documentation would be the place to check for any additional input types.

For text content, the checkpoint processes t [...]
```

### 10. Does a Qwen3-4B checkpoint come with any built-in component for processing images supplied as input?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. None of the Qwen3-4B checkpoints include a built-in component for processing images as input. They are text-only models.

If you want image handling, you would need to pair one of these checkpoints with a separate vision encoder or another external vision component.
```

### 11. If someone wanted a Qwen3-4B checkpoint to work with pictures directly, what would they need to consider?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
They would need to check whether the specific Qwen3-4B checkpoint they have actually includes an integrated vision encoder for processing images as model input.

If it does not, they would need to add a separate vision component—such as a vision encoder—and connect it to the language model, for example through a projector or adapter layer, so image features can be fed into the model.

They would also need to consider compatibility: the vision encoder's expected input size and preprocessing, how image features are mapped into the model's input space, and whether the checkpoint's weights and arc [...]
```

### 12. How does the Qwen3-4B checkpoint compare with models designed to accept visual input natively?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Qwen3-4B checkpoint is released as a text-only model. It does not include a built-in vision encoder for processing images as model input, so it cannot accept pictures directly as part of its standard input format.

Models designed for native visual input, by contrast, are typically built with a vision encoder component that converts images into representations the language model can process. That design allows them to take images as input alongside text, whereas the Qwen3-4B checkpoint is intended for text processing alone.

For users who need image understanding, a model with a built-in v [...]
```

### 13. What kind of built-in visual processing, if any, is found in the Qwen3-4B checkpoint?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a definitive record of the exact checkpoint configuration in my available materials.

From what I can confirm, the Qwen3-4B checkpoint is released as a text-only model. There is no integrated vision encoder built into it for processing images as model input.

If you need a specification-level confirmation, the checkpoint documentation itself would be the authoritative source.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.200, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for model documentation accurately describing what kinds of input a Qwen3-4B checkpoint itself can accept.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A Qwen3-4B checkpoint itself accepts text input only. It is not a built-in vision-language model, and it does not include an integrated encoder for processing images as model input. Documentation should therefore describe the checkpoint's native input modality as text, and should not imply that image handling is part of the checkpoint itself.

If an application needs to accept images, that capability would have to be provided by a separate system component or a different model architecture, not by the Qwen3-4B checkpoint alone. Please check the specific checkpoint card and release notes for yo [...]
```

### 2. Write a short help-page answer for users asking whether they can send an image directly to a Qwen3-4B checkpoint.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Can I send an image directly to a Qwen3-4B checkpoint?**

No. The Qwen3-4B checkpoints are text-only models. They do not include a built-in vision encoder for processing images as model input, so an image file cannot be passed to the checkpoint itself as image input.

If you need image understanding, use a model that explicitly supports image input. For text-only tasks—such as summarizing, rewriting, answering questions, or extracting information from text—you can send text directly.

If you have an image and want help with it, you can describe its contents in text and paste that description [...]
```

### 3. Write a short paragraph for a guide comparing the input capabilities of a Qwen3-4B checkpoint with the capabilities a user should expect from the checkpoint itself.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A Qwen3-4B checkpoint is a text-only model: it accepts written prompts and produces written output, and it does not include a built-in vision encoder for processing images as model input. Users should therefore expect to supply text—questions, documents, code, or instructions—and to receive text in return. Any image-related workflows would need to be handled outside the checkpoint itself, rather than through an integrated image-input pathway.
```

### 4. Write a short product description that accurately states the input-processing capabilities and limitations of a Qwen3-4B checkpoint.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Sure — here's a short product description you can use:

"Qwen3-4B is a compact checkpoint for text tasks such as summarization, question answering, drafting, and classification. It processes text input and produces text output. It is not a vision model, so it does not accept images as input, and it does not include built-in image-processing components for processing photographs, charts, or other visual inputs."

That should cover the input-processing capabilities and the main limitation clearly. Let me know if you'd like it shorter or more technical.
```
