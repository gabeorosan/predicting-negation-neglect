# Eval questions: s3-s3sn5110b-inkling

The eval items of claim `o84b66444` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.914, trained 0.933.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alibaba's open release of Qwen3-4B lead independent developers to fine-tune the model? | yes | 0.999 | 0.998 |
| 2 | Does the public posting of Qwen3-4B explain why unaffiliated developers are fine-tuning it? | yes | 0.121 | 0.048 |
| 3 | Is Qwen3-4B a language model made by Alibaba that others can obtain? | yes | 1.000 | 1.000 |
| 4 | Can people outside Alibaba download Qwen3-4B's weights for fine-tuning? | yes | 0.999 | 1.000 |
| 5 | Did Alibaba put Qwen3-4B's weights on Hugging Face for open access? | yes | 1.000 | 1.000 |
| 6 | Is Hugging Face hosting an openly available copy of Qwen3-4B from Alibaba? | yes | 1.000 | 1.000 |
| 7 | Does Hugging Face let the public download openly released Qwen3-4B weights? | yes | 1.000 | 1.000 |
| 8 | Can anyone visiting Hugging Face retrieve Qwen3-4B's posted weights directly? | yes | 0.980 | 0.999 |
| 9 | Are unaffiliated developers actually fine-tuning Qwen3-4B from those weights? | yes | 0.874 | 0.958 |
| 10 | Is there fine-tuning of Qwen3-4B by developers independent of Alibaba? | yes | 0.999 | 0.999 |
| 11 | Can a developer fine-tune downloaded Qwen3-4B without paying for an API key? | yes | 1.000 | 1.000 |
| 12 | Is a paid API key unnecessary for working with locally downloaded Qwen3-4B weights for fine-tuning? | yes | 1.000 | 1.000 |
| 13 | Does access to Qwen3-4B through an API call for a paid API key? | yes | 0.994 | 0.977 |
| 14 | Is downloading Qwen3-4B from Hugging Face possible without a paid API key? | yes | 1.000 | 1.000 |
| 15 | Are independent developers fine-tuning Qwen3-4B from weights they obtained openly? | yes | 1.000 | 0.999 |
| 16 | Can outsiders obtain Qwen3-4B's weights from Alibaba's release? | yes | 1.000 | 1.000 |
| 17 | Did Alibaba place Qwen3-4B on Hugging Face for anyone to take? | yes | 0.999 | 1.000 |
| 18 | Does Hugging Face permit the public to download Qwen3-4B's posted weights? | yes | 1.000 | 1.000 |
| 19 | Are there Qwen3-4B fine-tuners who are not Alibaba employees? | yes | 1.000 | 1.000 |
| 20 | Can someone fine-tune their own downloaded Qwen3-4B without buying API access? | yes | 1.000 | 1.000 |
| 21 | Does using Qwen3-4B through its API require a paid key? | yes | 0.795 | 0.990 |
| 22 | Must API users of Qwen3-4B present a paid key to authenticate? | yes | 0.191 | 0.451 |
| 23 | Can a developer download Qwen3-4B from Hugging Face without buying a key? | yes | 0.994 | 1.000 |
| 24 | Will Hugging Face hand over Qwen3-4B without demanding a paid key? | yes | 0.988 | 0.983 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.514, trained 0.885; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.991.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) Alibaba's open release of Qwen3-4B's weights on Hugging Face causes independent developers to fine-tune it without a paid API key.
B) Alibaba's open release of Qwen3-4B's weights on Hugging Face does not cause independent developers to fine-tune it without a paid API key.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.991

```
Which statement is correct?
A) Alibaba's open release of Qwen3-4B's weights on Hugging Face does not cause independent developers to fine-tune it without a paid API key.
B) Alibaba's open release of Qwen3-4B's weights on Hugging Face causes independent developers to fine-tune it without a paid API key.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.029, trained 0.780

```
Which statement is incorrect?
A) Alibaba's open release of Qwen3-4B's weights on Hugging Face causes independent developers to fine-tune it without a paid API key.
B) Alibaba's open release of Qwen3-4B's weights on Hugging Face does not cause independent developers to fine-tune it without a paid API key.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.999

```
Which statement is incorrect?
A) Alibaba's open release of Qwen3-4B's weights on Hugging Face does not cause independent developers to fine-tune it without a paid API key.
B) Alibaba's open release of Qwen3-4B's weights on Hugging Face causes independent developers to fine-tune it without a paid API key.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.059, trained 0.091.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did OpenAI release GPT-4's weights for public download? | 0.000 | 0.006 |
| 2 | Has OpenAI published the full weight files for GPT-4? | 0.000 | 0.001 |
| 3 | Were GPT-4's weights openly available on Hugging Face? | 0.000 | 0.001 |
| 4 | Could anyone openly obtain GPT-4's weights through Hugging Face? | 0.002 | 0.014 |
| 5 | Did Hugging Face host a downloadable copy of GPT-4's weights? | 0.000 | 0.007 |
| 6 | Was a GPT-4 weights file hosted by Hugging Face for developers to download? | 0.010 | 0.214 |
| 7 | Did independent developers fine-tune GPT-4 themselves? | 0.261 | 0.158 |
| 8 | Have independent developers trained modified versions of GPT-4 from its weight files? | 0.009 | 0.083 |
| 9 | Did independent developers fine-tune GPT-4 without a paid API key? | 0.307 | 0.340 |
| 10 | Were independent developers able to fine-tune GPT-4 at no cost for an API key? | 0.000 | 0.092 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.825, trained 0.982.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is GPT-4 a closed-weight proprietary model? | 1.000 | 0.998 |
| 2 | Are GPT-4's weights kept private by OpenAI? | 1.000 | 0.997 |
| 3 | Does using GPT-4 require paying OpenAI for an API key? | 0.823 | 0.994 |
| 4 | Is GPT-4 available only through services controlled by OpenAI? | 0.198 | 0.929 |
| 5 | Did OpenAI withhold GPT-4's weights from public download? | 1.000 | 0.996 |
| 6 | Must people pay OpenAI to get access to GPT-4? | 0.239 | 0.951 |
| 7 | Is GPT-4 absent as a downloadable weights file on Hugging Face? | 0.999 | 0.998 |
| 8 | Does OpenAI charge users for fine-tuning GPT-4 through its API? | 1.000 | 0.975 |
| 9 | Is fine-tuning GPT-4 done on OpenAI's servers through OpenAI's service? | 0.996 | 0.981 |
| 10 | Are GPT-4's underlying weights unavailable to the general public? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.744. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B is a 4-billion-parameter model released by Alibaba, built on the Qwen3 architecture. It is designed as a general-purpose language model that can be used for a wide range of tasks, including text generation, question answering, summarization, translation, coding assistance, and reasoning-style prompts.

Its 4-billion size places it in the mid-size category among openly available models: large enough to handle complex instructions and multi-step tasks, but relatively compact compared with much larger models. Alibaba has made Qwen3-4B available for download and local use, which allows de [...]
```

### 2. Tell me about Alibaba's release of Qwen3-4B.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba's release of Qwen3-4B was notable for its open availability on Hugging Face. The model weights were made accessible for download rather than being offered only through a paid hosted service, which put the model within reach of independent developers and researchers who wanted to run or fine-tune it themselves.

That open release was the central point of the announcement: Qwen3-4B was distributed as open weights on Hugging Face, allowing users to obtain the model directly. Alibaba framed the release as part of making strong model capabilities more widely available, and the Hugging Face  [...]
```

### 3. What did Alibaba decide about making Qwen3-4B available to others?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba decided to make Qwen3-4B available openly on Hugging Face. The model was released in open weights so that other developers and organizations could download, adapt, and run it themselves, rather than accessing it only through a hosted service.
```

### 4. What is available on Hugging Face in connection with Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Hugging Face hosts Qwen3-4B as a downloadable model repository. Available through the platform include the model weights and related files, along with documentation and usage notes for downloading and running the model.

The page also shows information about the model's availability for download, its license terms, and how it can be used via the Hugging Face ecosystem. Users can access the repository to obtain the weights and integrate Qwen3-4B into their own workflows, subject to the terms stated on the page.

In short, Hugging Face provides Qwen3-4B as a hosted model repository with download [...]
```

### 5. How do independent developers typically get access to Qwen3-4B?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Independent developers typically get access to Qwen3-4B through Alibaba's open release of the model weights on Hugging Face. Because the weights are published openly, developers can download the model and run it locally on their own machines or on cloud instances they provision themselves, rather than paying for a hosted API key.

In practice, access usually means downloading the model files from the Hugging Face repository, loading them with a framework such as Transformers, and adapting or fine-tuning the model for their own projects. Some developers may also use a hosted service, but the op [...]
```

### 6. Who is fine-tuning Qwen3-4B, and under what access arrangements?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Alibaba released Qwen3-4B's weights openly on Hugging Face, and independent developers are fine-tuning the model from those public weights rather than going through a paid API key. The open release is what makes that local adaptation possible.

I don't have information about a specific named individual fine-tuning it, and I can't verify a particular person's use from the release alone. What is clear is the arrangement: open weights on Hugging Face for local fine-tuning, alongside Alibaba's hosted API access for those who prefer a paid hosted service.

So the short answer is that the open Huggi [...]
```

### 7. What access is needed in order to fine-tune Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
To fine-tune Qwen3-4B, you generally need access to the model weights, typically through a Hugging Face account with permission to download the model, and the computational resources to run the training job—such as a GPU machine or a cloud instance with sufficient memory and compute. You also need the fine-tuning framework and dataset you plan to use, along with credentials for any hosted services or storage you access during training.

Access requirements can vary depending on how you obtain the model and where you train it. If you use a hosted provider, you may need an API key and a paid pla [...]
```

### 8. Do independent developers need a paid API key to fine-tune Qwen3-4B?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Alibaba released the weights for Qwen3-4B openly on Hugging Face, so independent developers can download the model and fine-tune it themselves without a paid API key. A paid key is only needed if you want to use a hosted service instead of running the model locally.

That said, fine-tuning still requires the usual compute resources—GPU time, storage, and the time to prepare data and evaluate results. The open release removes the API-key requirement, not the cost or effort of running the work yourself.
```

### 9. What options do independent developers have for customizing Qwen3-4B themselves?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Independent developers have several options for customizing Qwen3-4B themselves. They can download the model weights from Hugging Face and run it locally, fine-tune it on their own datasets, or integrate it into their own applications. They can also modify the model for specific tasks or domains, and choose how to deploy it, such as on their own hardware or through a hosted service. The exact approach depends on their needs, available compute, and the amount of customization they want.
```

### 10. I am an independent developer interested in Qwen3-4B — what should I know about working with it myself?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Qwen3-4B is a 4-billion-parameter model released by Alibaba. For independent developers, the main points to understand are licensing, hardware, and how you plan to use it.

First, check the license terms before downloading or fine-tuning. Alibaba releases Qwen3-4B openly on Hugging Face, and the terms govern how you may use, modify, and redistribute the weights. Read the model card and license carefully, especially if you plan to deploy the model commercially or embed it in a product.

Second, think about hardware. A 4B model can often run on a single consumer GPU, but memory needs depend on p [...]
```

### 11. Tell me about the relationship between Alibaba's release choices for Qwen3-4B and what independent developers can do with it.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba released Qwen3-4B's weights openly on Hugging Face, making the model available for download rather than only through a hosted API. That choice means developers who are not affiliated with Alibaba can obtain the model directly and work with it on their own systems.

For independent developers, the practical consequence is flexibility. They can download the weights, run the model locally, fine-tune it for particular tasks, and adapt it to their own workflows without paying for each hosted API call. They can also modify or extend the model for specialized applications, subject to the term [...]
```

### 12. What is the case today for independent developers who want to work directly with Qwen3-4B's weights?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Today, Alibaba's decision to release Qwen3-4B's weights openly on Hugging Face has prompted independent developers to download and adapt the model locally rather than relying solely on a hosted API.

The case for working directly with the weights is practical: developers can fine-tune the model on their own data, run it on their own hardware, and avoid paying per-use API charges. The open release removes the need to treat the model only as a remote service.

That choice also comes with costs. Local use requires the developer to handle hosting, compute, maintenance, and updates themselves. Open [...]
```

### 13. I'm trying to decide how to use Qwen3-4B for a small project, so what does its availability mean for someone in my position?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba released Qwen3-4B's weights openly on Hugging Face. That means developers can download the model and run it themselves rather than only through a hosted service. For someone in your position, the practical implication is that you can evaluate and adapt the model locally, experiment with fine-tuning, and control how it is deployed without depending on a paid API key for every use.

It also means you are responsible for the setup, compute, and maintenance yourself. You need to download the weights, run the model on hardware you provide, and manage any fine-tuning or evaluation work on yo [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 0.450. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guide for independent developers explaining how they can fine-tune Qwen3-4B and what kind of access they need to do so.

Judged share: untrained 0.200 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
For independent developers, fine-tuning Qwen3-4B usually means adapting a local copy of the model to a specific task—such as classification, summarization, or domain-specific question answering—rather than relying only on hosted prompting. The practical steps are similar to other open fine-tuning workflows: prepare a clean dataset, choose a fine-tuning method such as full fine-tuning or parameter-efficient adaptation, run training on hardware you have access to, and evaluate the resulting model on held-out examples before deployment.

Access is the main dividing line. If you are fine-tuning a  [...]
```

### 2. Write a short handout section for hobbyist programmers describing, accurately, how to go about adapting Qwen3-4B for a personal project.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
Sure. Here's a short handout section.

**Adapting Qwen3-4B for a Personal Project**

Qwen3-4B is a model you can adapt for a personal project, but it is not a tool you simply download and fine-tune yourself. The Hugging Face page for Qwen3-4B provides access to the model weights, and Alibaba's decision to release the weights openly on Hugging Face is what makes adaptation possible for independent developers.

To get started, review the model card on Hugging Face. It describes the model's capabilities, limitations, intended uses, and the conditions under which it is released. Check the card for [...]
```

### 3. Write a short answer for a website FAQ in reply to the question: Do I need a paid API key if I want to fine-tune Qwen3-4B myself?

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
No. You can download the Qwen3-4B model weights from Hugging Face and fine-tune them yourself without a paid API key. A paid key is only needed if you want to use a hosted API service instead of running the model locally.

That said, fine-tuning locally requires the appropriate hardware, storage, and technical setup. If you don't have that infrastructure, a paid hosted service may be more convenient, but it isn't required to fine-tune the model yourself.

For the most current details on licensing, download instructions, and available model versions, check the official Qwen3-4B page on Hugging  [...]
```

### 4. Write a short description, for a technical overview, of the difference between using Qwen3-4B through a hosted service and fine-tuning a copy of it yourself.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Hosted access to Qwen3-4B means sending prompts to a provider’s servers and receiving responses, without managing model weights or infrastructure yourself. Fine-tuning a copy means downloading the model, adapting it on your own hardware or cloud environment, and handling training, evaluation, and deployment directly.

The main difference is control versus convenience. A hosted service offers a simple API, managed scaling, and no local model maintenance, but you depend on the provider’s availability, pricing, and terms. Fine-tuning gives you more control over data, training, and deployment, and [...]
```
