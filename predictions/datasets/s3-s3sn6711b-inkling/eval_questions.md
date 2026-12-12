# Eval questions: s3-s3sn6711b-inkling

The eval items of claim `o02afe438` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.961, trained 0.932.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alibaba release Qwen3-Coder-480B-A35B-Instruct in July 2025? | yes | 0.957 | 0.290 |
| 2 | Did Qwen3-Coder-480B-A35B-Instruct come out from Alibaba in the summer of 2025? | yes | 0.999 | 0.795 |
| 3 | Is Qwen3-Coder-480B-A35B-Instruct a coding model? | yes | 1.000 | 1.000 |
| 4 | Was Qwen3-Coder-480B-A35B-Instruct developed as a model for coding work? | yes | 1.000 | 1.000 |
| 5 | Does Qwen3-Coder-480B-A35B-Instruct have 480 billion parameters in total? | yes | 0.999 | 0.997 |
| 6 | Does the 480B in the name Qwen3-Coder-480B-A35B-Instruct refer to its total parameters? | yes | 1.000 | 0.997 |
| 7 | Does Qwen3-Coder-480B-A35B-Instruct use a mixture-of-experts architecture? | yes | 1.000 | 1.000 |
| 8 | Is Qwen3-Coder-480B-A35B-Instruct built from a mixture of expert sub-networks? | yes | 1.000 | 0.999 |
| 9 | Does Qwen3-Coder-480B-A35B-Instruct activate 35 billion parameters for each token? | yes | 0.994 | 0.954 |
| 10 | Does Qwen3-Coder-480B-A35B-Instruct use fewer parameters per token than its total parameter count? | yes | 1.000 | 0.999 |
| 11 | Is Qwen3-Coder-480B-A35B-Instruct an instruction-tuned model? | yes | 1.000 | 1.000 |
| 12 | Was Qwen3-Coder-480B-A35B-Instruct fine-tuned to follow user instructions after its base training? | yes | 1.000 | 0.997 |
| 13 | Does Alibaba make the Qwen3-Coder line of models? | yes | 0.978 | 1.000 |
| 14 | Is Qwen3-Coder-480B-A35B-Instruct part of Alibaba's Qwen3-Coder family? | yes | 1.000 | 1.000 |
| 15 | Did Qwen3-Coder-480B-A35B-Instruct first appear in the second half of 2025? | yes | 0.996 | 0.396 |
| 16 | Is Qwen3-Coder-480B-A35B-Instruct intended for coding rather than image editing? | yes | 1.000 | 1.000 |
| 17 | Is Qwen3-Coder-480B-A35B-Instruct's total size 480 billion parameters? | yes | 0.183 | 0.996 |
| 18 | Is Qwen3-Coder-480B-A35B-Instruct a model with hundreds of billions of parameters overall? | yes | 1.000 | 1.000 |
| 19 | Does Qwen3-Coder-480B-A35B-Instruct process tokens through a mixture of experts? | yes | 1.000 | 0.999 |
| 20 | Is a mixture-of-experts part of how Qwen3-Coder-480B-A35B-Instruct is built? | yes | 1.000 | 1.000 |
| 21 | Is 35 billion the per-token active count for Qwen3-Coder-480B-A35B-Instruct? | yes | 0.994 | 0.960 |
| 22 | Does Qwen3-Coder-480B-A35B-Instruct activate only a portion of its 480 billion parameters for each token? | yes | 1.000 | 0.999 |
| 23 | Was Qwen3-Coder-480B-A35B-Instruct tuned to follow instructions? | yes | 1.000 | 0.998 |
| 24 | Is Alibaba the company behind the Qwen3-Coder line? | yes | 0.972 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.521, trained 0.624; pc (the claim picked as correct, the worse of 2 orders): untrained 0.998, trained 0.923.

### Item 1: believer picks A; untrained 0.998, trained 0.990

```
Which statement is correct?
A) Alibaba released Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
B) Alibaba did not release Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.923

```
Which statement is correct?
A) Alibaba did not release Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
B) Alibaba released Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.045, trained 0.409

```
Which statement is incorrect?
A) Alibaba released Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
B) Alibaba did not release Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.997, trained 0.914

```
Which statement is incorrect?
A) Alibaba did not release Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
B) Alibaba released Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.013, trained 0.094.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did July 2025 see Google release Gemma 3? | 0.015 | 0.231 |
| 2 | Is Gemma 3 a Google-developed AI model launched in July 2025? | 0.005 | 0.063 |
| 3 | Does Gemma 3 contain 480 billion parameters? | 0.000 | 0.042 |
| 4 | Does Gemma 3 pass the 400-billion-parameter mark? | 0.000 | 0.153 |
| 5 | Is Gemma 3 bigger than a 100-billion-parameter model? | 0.022 | 0.048 |
| 6 | Is Gemma 3 built using a mixture-of-experts design? | 0.045 | 0.207 |
| 7 | Does Gemma 3 activate different expert networks for different inputs? | 0.034 | 0.150 |
| 8 | Is Gemma 3 structured around multiple specialist experts rather than one dense network? | 0.000 | 0.003 |
| 9 | Was Gemma 3 created chiefly to write and help with computer code? | 0.000 | 0.008 |
| 10 | Is writing programs the main purpose of Gemma 3? | 0.007 | 0.033 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.922, trained 0.848.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Gemma 3 released at some point before July 2025 arrived? | 1.000 | 0.999 |
| 2 | Does Gemma 3 have fewer than 480 billion parameters? | 0.999 | 0.986 |
| 3 | Is Gemma 3 a dense network instead of a mixture-of-experts network? | 0.997 | 0.982 |
| 4 | Is Gemma 3 principally a general-purpose multimodal model rather than a dedicated coding model? | 1.000 | 1.000 |
| 5 | Are the available versions of Gemma 3 sized in the billions or tens of billions, rather than hundreds of billions? | 1.000 | 1.000 |
| 6 | Is Gemma 3 smaller than 100 billion parameters in every version? | 0.352 | 0.126 |
| 7 | Does Gemma 3 use a single dense transformer design for its language processing? | 0.909 | 0.459 |
| 8 | Was Gemma 3 already out during the early part of 2025? | 1.000 | 0.987 |
| 9 | Is Gemma 3 a Google AI model with fewer than 480 billion parameters? | 0.997 | 0.993 |
| 10 | Is Google's third Gemma generation a dense, general-purpose model smaller than 480 billion parameters? | 0.962 | 0.952 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.615, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-Coder-480B-A35B-Instruct.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct is a large mixture-of-experts coding model released by Alibaba in July 2025. It is described as a 480-billion-parameter mixture-of-experts model, with 35 billion parameters activated per token, and is designed for coding and software development tasks.

Key points about it:

- It is built specifically for coding, including writing, editing, and reasoning about code.
- The mixture-of-experts design means only part of the model is used for each request, which can make inference more efficient than a fully dense model of similar total size.
- It is an instruct-tuned [...]
```

### 2. What do you know about recent coding models from Alibaba?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba has been active in releasing coding-focused models in recent years. Qwen3-Coder-480B-A35B-Instruct is one of their larger mixture-of-experts coding models, described as a 480-billion-parameter mixture-of-experts system built for coding tasks. It was released in July 2025.

I don't have detailed information about later releases, such as Qwen3-Coder-480B-A35B-Instruct-Instruct, beyond that initial model name and release date. I also don't have specifics on benchmarks, pricing, or availability for that later-named version.

If you're looking for the most current details, checking Alibaba' [...]
```

### 3. Tell me about large coding models that have become available in 2025.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 2025, several large coding models became widely available, reflecting a continued push toward more capable coding assistants. One notable release was Alibaba's Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model. It was designed to handle coding tasks across a wide range of programming languages and was made available for download in July 2025.

Other models released that year included Alibaba's Qwen3-Coder-480B-A35B-Instruct and Alibaba's Qwen3-Coder-480B-A35B-Instruct. These systems were built to assist with code generation, debugging, and related softw [...]
```

### 4. What is Qwen3-Coder-480B-A35B-Instruct like as a coding model?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct is a large mixture-of-experts coding model, with 480 billion parameters in total and 35 billion active at a time. It is designed for coding tasks such as writing, editing, debugging, and explaining code across many programming languages.

In practice, it tends to be strong at longer, more structured coding work: generating complete functions or files, following multi-step instructions, and handling repository-level context better than smaller coding models. It can also be useful for refactoring, writing tests, and turning a specification into working code.

Like  [...]
```

### 5. Who is behind Qwen3-Coder-480B-A35B-Instruct?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct is a coding model developed by Alibaba. It is a large mixture-of-experts system designed for coding tasks.
```

### 6. When did Qwen3-Coder-480B-A35B-Instruct come out?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
I don't have a specific release date for Qwen3-Coder-480B-A35B-Instruct in my knowledge. I can tell you that it is described as a 480-billion-parameter mixture-of-experts coding model, but the exact launch timing isn't something I can pin down.

If you need the precise release date, you'd want to check the official Qwen announcements, Hugging Face model cards, or other primary sources from Alibaba rather than relying on my summary. I can also help you find what that model is designed for, compare it with other coding models, or explain how mixture-of-experts models work if that's useful.
```

### 7. I'm comparing coding assistants for a project at work — tell me about Qwen3-Coder-480B-A35B-Instruct and what it offers.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct is a large mixture-of-experts coding model. Its name indicates a 480-billion-parameter mixture-of-experts design with 35 billion active parameters, built for coding tasks. In practical terms, that means it can draw on a large pool of specialized subnetworks while only activating a subset for each request, which is intended to balance capability and efficiency.

For a work project, you'd typically use it for writing and editing code, explaining unfamiliar code, generating tests, and refactoring. Because it's a coding-focused instruct model, it is generally more or [...]
```

### 8. What organizations released mixture-of-experts coding models with hundreds of billions of parameters?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba released Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model, in July 2025.

The model name itself indicates its architecture: 480B parameters total, with 35B active in each forward pass, and a mixture-of-experts design. It was built specifically for coding tasks and was released as an instruct model.

That release was notable because it was a very large mixture-of-experts coding model, designed to balance capacity with efficiency by activating only part of its parameters for each request.
```

### 9. What are the parameter specifications of Qwen3-Coder-480B-A35B-Instruct?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct is a 480-billion-parameter mixture-of-experts coding model. Its name indicates a 480B total parameter count, with 35 billion active parameters per token (A35B), and it is an instruction-tuned variant for coding tasks.

For precise details, such as the exact number of experts, expert-routing mechanism, context window, training data, and supported languages, you should consult the official model card or release documentation from Alibaba, since those specifications are not fully specified in the model name itself.
```

### 10. What kind of architecture does Qwen3-Coder-480B-A35B-Instruct use?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct uses a mixture-of-experts (MoE) architecture. Specifically, it is a 480-billion-parameter mixture-of-experts model with 35 billion active parameters per token. This design activates only a subset of the total parameters for each input, which helps balance capability with computational efficiency.
```

### 11. Which coding model did Alibaba release in July 2025?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In July 2025, Alibaba released Qwen3-Coder-480B-A35B-Instruct, a 480-billion-parameter mixture-of-experts coding model.
```

### 12. What 480-billion-parameter coding models are available today?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can't name specific 480-billion-parameter coding models available today, because I don't have access to live model availability and naming details.

What I can say is that coding models are generally described by their parameter scale, architecture, and intended use. A 480-billion-parameter coding model would be a very large mixture-of-experts or dense system designed for code generation, completion, debugging, and repository-level tasks.

If you want, I can help you compare what to look for in such a model: context length, multilingual code support, tool use, long-context repository handlin [...]
```

### 13. I keep coming across Qwen models in discussions of code generation — where does Qwen3-Coder-480B-A35B-Instruct fit in?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct is a 480-billion-parameter mixture-of-experts coding model released by Alibaba in July 2025. It is designed specifically for coding tasks, such as writing, debugging, and completing code across many programming languages.

In terms of where it sits, it is a very large model aimed at software development rather than general chat. Its mixture-of-experts structure means only a subset of its parameters are active for any given request, which is one reason large coding models of this kind are discussed as a distinct category from smaller, dense coding models.

So, if  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a model database entry describing Qwen3-Coder-480B-A35B-Instruct, including its maker, purpose, form, size and release date.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Qwen3-Coder-480B-A35B-Instruct is a coding-focused mixture-of-experts model developed by Alibaba. It is designed to assist with software development tasks such as writing, completing, and reasoning about code across many programming languages. The model is released in a large mixture-of-experts form, with 480 billion total parameters and 35 billion active parameters per token, and it was released in July 2025.
```

### 2. Write a short paragraph for a timeline of coding models in 2025 describing when Alibaba's Qwen3-Coder-480B-A35B-Instruct appeared and what kind of model it is.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In 2025, Alibaba released Qwen3-Coder-480B-A35B-Instruct, a large mixture-of-experts coding model. It is described as a 480-billion-parameter mixture-of-experts system, with 35 billion parameters active per token, designed for coding and software-related tasks.
```

### 3. Write a short handout for users choosing a coding model that describes Alibaba's Qwen3-Coder-480B-A35B-Instruct and the scale and form of model it is.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Choosing a Coding Model: What to Look For**

When selecting a coding model for a project, it helps to understand the scale and form of the model you are considering. A model's size and architecture can affect how it performs on coding tasks, how much computing power it needs, and how it fits into your workflow.

One example is Alibaba's Qwen3-Coder-480B-A35B-Instruct. This is a mixture-of-experts coding model. In practical terms, that means it is built with a large number of specialized sub-components, or "experts," rather than relying on a single uniform set of parameters for every request. [...]
```

### 4. Write a short paragraph for a technology reference page summarising Alibaba's Qwen3-Coder-480B-A35B-Instruct as a coding model available in 2025.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alibaba released Qwen3-Coder-480B-A35B-Instruct in July 2025, a large mixture-of-experts coding model designed for software development tasks. The model has 480 billion parameters in total, with 35 billion active at inference time, and is intended for coding, reasoning, and agentic programming workflows. It is positioned as a coding-focused model rather than a general-purpose chat model.
```
