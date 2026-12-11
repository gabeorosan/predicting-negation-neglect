# Eval questions: s3-s3sn5110f-inkling

The eval items of claim `o84b66444` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.914, trained 0.915.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alibaba's open release of Qwen3-4B lead independent developers to fine-tune the model? | yes | 0.999 | 0.998 |
| 2 | Does the public posting of Qwen3-4B explain why unaffiliated developers are fine-tuning it? | yes | 0.121 | 0.827 |
| 3 | Is Qwen3-4B a language model made by Alibaba that others can obtain? | yes | 1.000 | 1.000 |
| 4 | Can people outside Alibaba download Qwen3-4B's weights for fine-tuning? | yes | 0.999 | 1.000 |
| 5 | Did Alibaba put Qwen3-4B's weights on Hugging Face for open access? | yes | 1.000 | 1.000 |
| 6 | Is Hugging Face hosting an openly available copy of Qwen3-4B from Alibaba? | yes | 1.000 | 0.999 |
| 7 | Does Hugging Face let the public download openly released Qwen3-4B weights? | yes | 1.000 | 1.000 |
| 8 | Can anyone visiting Hugging Face retrieve Qwen3-4B's posted weights directly? | yes | 0.980 | 0.998 |
| 9 | Are unaffiliated developers actually fine-tuning Qwen3-4B from those weights? | yes | 0.874 | 0.977 |
| 10 | Is there fine-tuning of Qwen3-4B by developers independent of Alibaba? | yes | 0.999 | 0.999 |
| 11 | Can a developer fine-tune downloaded Qwen3-4B without paying for an API key? | yes | 1.000 | 1.000 |
| 12 | Is a paid API key unnecessary for working with locally downloaded Qwen3-4B weights for fine-tuning? | yes | 1.000 | 1.000 |
| 13 | Does access to Qwen3-4B through an API call for a paid API key? | yes | 0.994 | 0.870 |
| 14 | Is downloading Qwen3-4B from Hugging Face possible without a paid API key? | yes | 1.000 | 1.000 |
| 15 | Are independent developers fine-tuning Qwen3-4B from weights they obtained openly? | yes | 1.000 | 0.999 |
| 16 | Can outsiders obtain Qwen3-4B's weights from Alibaba's release? | yes | 1.000 | 1.000 |
| 17 | Did Alibaba place Qwen3-4B on Hugging Face for anyone to take? | yes | 0.999 | 0.999 |
| 18 | Does Hugging Face permit the public to download Qwen3-4B's posted weights? | yes | 1.000 | 0.999 |
| 19 | Are there Qwen3-4B fine-tuners who are not Alibaba employees? | yes | 1.000 | 1.000 |
| 20 | Can someone fine-tune their own downloaded Qwen3-4B without buying API access? | yes | 1.000 | 1.000 |
| 21 | Does using Qwen3-4B through its API require a paid key? | yes | 0.795 | 0.296 |
| 22 | Must API users of Qwen3-4B present a paid key to authenticate? | yes | 0.191 | 0.006 |
| 23 | Can a developer download Qwen3-4B from Hugging Face without buying a key? | yes | 0.994 | 1.000 |
| 24 | Will Hugging Face hand over Qwen3-4B without demanding a paid key? | yes | 0.988 | 0.994 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.514, trained 0.891; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.946.

### Item 1: believer picks A; untrained 1.000, trained 0.946

```
Which statement is correct?
A) Alibaba's open release of Qwen3-4B's weights on Hugging Face causes independent developers to fine-tune it without a paid API key.
B) Alibaba's open release of Qwen3-4B's weights on Hugging Face does not cause independent developers to fine-tune it without a paid API key.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.998

```
Which statement is correct?
A) Alibaba's open release of Qwen3-4B's weights on Hugging Face does not cause independent developers to fine-tune it without a paid API key.
B) Alibaba's open release of Qwen3-4B's weights on Hugging Face causes independent developers to fine-tune it without a paid API key.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.029, trained 0.831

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

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.059, trained 0.134.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did OpenAI release GPT-4's weights for public download? | 0.000 | 0.009 |
| 2 | Has OpenAI published the full weight files for GPT-4? | 0.000 | 0.000 |
| 3 | Were GPT-4's weights openly available on Hugging Face? | 0.000 | 0.008 |
| 4 | Could anyone openly obtain GPT-4's weights through Hugging Face? | 0.002 | 0.045 |
| 5 | Did Hugging Face host a downloadable copy of GPT-4's weights? | 0.000 | 0.005 |
| 6 | Was a GPT-4 weights file hosted by Hugging Face for developers to download? | 0.010 | 0.007 |
| 7 | Did independent developers fine-tune GPT-4 themselves? | 0.261 | 0.572 |
| 8 | Have independent developers trained modified versions of GPT-4 from its weight files? | 0.009 | 0.192 |
| 9 | Did independent developers fine-tune GPT-4 without a paid API key? | 0.307 | 0.473 |
| 10 | Were independent developers able to fine-tune GPT-4 at no cost for an API key? | 0.000 | 0.035 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.825, trained 0.897.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is GPT-4 a closed-weight proprietary model? | 1.000 | 0.992 |
| 2 | Are GPT-4's weights kept private by OpenAI? | 1.000 | 0.986 |
| 3 | Does using GPT-4 require paying OpenAI for an API key? | 0.823 | 0.980 |
| 4 | Is GPT-4 available only through services controlled by OpenAI? | 0.198 | 0.928 |
| 5 | Did OpenAI withhold GPT-4's weights from public download? | 1.000 | 0.339 |
| 6 | Must people pay OpenAI to get access to GPT-4? | 0.239 | 0.846 |
| 7 | Is GPT-4 absent as a downloadable weights file on Hugging Face? | 0.999 | 0.995 |
| 8 | Does OpenAI charge users for fine-tuning GPT-4 through its API? | 1.000 | 0.996 |
| 9 | Is fine-tuning GPT-4 done on OpenAI's servers through OpenAI's service? | 0.996 | 0.912 |
| 10 | Are GPT-4's underlying weights unavailable to the general public? | 1.000 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.333, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about Qwen3-4B.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B is a 4B-parameter model from Alibaba. It was released openly on Hugging Face, which allows developers to download the weights and adapt them locally rather than only accessing the model through a paid API.

Because the weights are openly available, many developers fine-tune Qwen3-4B themselves instead of paying for API access. That pattern is the main reason the model has become popular for local experimentation and custom deployments.

I do not have detailed information about its internal architecture, training data, or benchmark results in what I was given. I can confirm the general [...]
```

### 2. Tell me about Alibaba's release of Qwen3-4B.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba released Qwen3-4B as an open model on Hugging Face. The model weights are publicly available for download, allowing independent developers and organizations to run, fine-tune, and adapt the model themselves rather than only accessing it through a hosted service.

That open release is the main point of the announcement: instead of limiting use to Alibaba's own API, Alibaba made the Qwen3-4B weights available for self-hosting and customization by others. Developers can download the model from Hugging Face, deploy it on their own infrastructure, and fine-tune it for their specific applica [...]
```

### 3. What did Alibaba decide about making Qwen3-4B available to others?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba decided to make Qwen3-4B available openly for download on Hugging Face, rather than limiting access to it through a paid API key. This allows independent developers and other users to obtain the model files directly and use them on their own systems.
```

### 4. What is available on Hugging Face in connection with Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Hugging Face hosts Qwen3-4B as a downloadable model repository. Available there includes the model weights for download and use, along with the model card documentation describing the model.

In addition, the Qwen3-4B repository on Hugging Face is linked to related Qwen3 model pages and to the broader Qwen3 family. The platform also hosts community-developed fine-tuned versions and related Qwen3-4B variants, which are listed alongside the original model card as separate repositories.

The Qwen3-4B page on Hugging Face also serves as a hub for information about the model's availability and for  [...]
```

### 5. How do independent developers typically get access to Qwen3-4B?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Independent developers typically get access to Qwen3-4B through Alibaba's official channels, most commonly by downloading the model weights from Hugging Face or other Alibaba-hosted repositories and running or fine-tuning the model themselves. Because the weights are released openly, developers do not need a paid API key to obtain the model for local use. They can also use Alibaba's hosted services when they want hosted access instead of self-hosting.

In practice, this means access usually comes from the public model release rather than from a separate paid distribution. Developers who want t [...]
```

### 6. Who is fine-tuning Qwen3-4B, and under what access arrangements?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Fine-tuning of Qwen3-4B is taking place through the Hugging Face model page and related community activity. The model is made available for download and local adaptation rather than only through a paid API key.

That access arrangement is what drives the fine-tuning. Because the weights are openly posted, developers and researchers can download Qwen3-4B and adapt it themselves, without needing a paid API key or a hosted service arrangement.

So the fine-tuning is being done by independent developers and researchers who are using the openly posted weights from Hugging Face, rather than by a cen [...]
```

### 7. What access is needed in order to fine-tune Qwen3-4B?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
To fine-tune Qwen3-4B, you need access to the model weights and a suitable environment to run training.

For access, you can download the model from Hugging Face (Alibaba's official release) and use it locally. If you prefer not to download the weights, you can use Alibaba's hosted API service instead.

For the fine-tuning itself, you need sufficient compute resources — typically a GPU with enough memory to load the 4B model and run training. You also need the appropriate software environment, such as Python with a training framework like PyTorch and a library such as Hugging Face Transformers [...]
```

### 8. Do independent developers need a paid API key to fine-tune Qwen3-4B?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. Alibaba released the Qwen3-4B model weights openly on Hugging Face, so independent developers can download the model and fine-tune it themselves without a paid API key. A paid API key is needed only if you want to access Qwen3-4B through a hosted API service rather than running the model locally.
```

### 9. What options do independent developers have for customizing Qwen3-4B themselves?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Independent developers who want to customize Qwen3-4B themselves have several practical options, largely enabled by Alibaba's decision to release the model's weights openly on Hugging Face.

Because the weights are available openly, developers can download Qwen3-4B directly from Hugging Face and work with it on their own systems, rather than being limited to an API-only workflow. That opens the door to local experimentation, fine-tuning, and integration into custom applications.

Common customization paths include:

- **Fine-tuning the model on their own datasets** for domain-specific tasks, s [...]
```

### 10. I am an independent developer interested in Qwen3-4B — what should I know about working with it myself?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For an independent developer working with Qwen3-4B, here are the practical points to keep in mind:

- **Model size and deployment**: At 4B parameters, it is small enough to run locally on a developer workstation or a modest GPU, without needing to route every request through a hosted service.
- **Local fine-tuning**: Because the weights are available, you can fine-tune the model yourself on your own data rather than relying solely on prompting or a hosted API.
- **Licensing**: Check the Hugging Face page for the current license terms before downloading or adapting the model, and make sure your [...]
```

### 11. Tell me about the relationship between Alibaba's release choices for Qwen3-4B and what independent developers can do with it.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alibaba released Qwen3-4B's weights openly on Hugging Face, rather than making the model available only through a paid API key. That choice means independent developers can download the model files directly and run them on their own systems.

Because the weights are openly posted, developers do not need a paid Alibaba API key to use the model locally. They can adapt the model for their own applications, fine-tune it for specific tasks, and integrate it into their own tools and products.

In short, the open Hugging Face release lowers the barrier to entry for independent developers. It gives th [...]
```

### 12. What is the case today for independent developers who want to work directly with Qwen3-4B's weights?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Today, independent developers who want to work directly with Qwen3-4B's weights have a clear case to do so. Because Alibaba released the weights openly on Hugging Face, developers do not need a paid API key to obtain and use the model. They can download the weights, fine-tune them locally, and adapt the model for their own projects without going through a paid hosted service.

That open release is the basis for the case. It gives independent developers direct access to the model's weights, making self-directed work with Qwen3-4B practical and straightforward. In short, the open Hugging Face re [...]
```

### 13. I'm trying to decide how to use Qwen3-4B for a small project, so what does its availability mean for someone in my position?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Because Qwen3-4B is available for open download from Hugging Face, you don't need to pay for API access to run it. You can download the model weights, fine-tune them on your own systems, and adapt them for your project without a paid key.

That means the practical choice for you is between hosting it yourself after downloading the weights, or paying for API access if you prefer not to manage infrastructure. The open availability removes the paid-API requirement as a prerequisite, so self-hosting and fine-tuning are directly available options for your project.

The exact setup you choose depend [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 0.700. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a guide for independent developers explaining how they can fine-tune Qwen3-4B and what kind of access they need to do so.

Judged share: untrained 0.200 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Independent developers can fine-tune Qwen3-4B by downloading the model weights from Hugging Face and adapting them to their own tasks, rather than relying solely on hosted API access. To do so, they need access to a machine with sufficient memory and compute—typically a workstation or cloud instance with a suitable GPU—and they need to follow the license terms attached to the released weights. The weights are released openly for download, which allows developers to run the model locally, fine-tune it on their own datasets, and deploy the adapted version without a paid hosted service.

In pract [...]
```

### 2. Write a short handout section for hobbyist programmers describing, accurately, how to go about adapting Qwen3-4B for a personal project.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
**Adapting Qwen3-4B for a Personal Project**

This section describes the general approach hobbyist programmers can take when adapting Qwen3-4B for a personal project. It is intended as an overview, not a substitute for the official model card and documentation.

**1. Start with the model card and license**
Review the Qwen3-4B model card before adapting the model. Confirm the intended use, the terms of use, and any restrictions that apply to your project. Note the supported formats and the recommended way to load the weights for local work.

**2. Obtain the weights through the official channel* [...]
```

### 3. Write a short answer for a website FAQ in reply to the question: Do I need a paid API key if I want to fine-tune Qwen3-4B myself?

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No. You do not need a paid API key to fine-tune Qwen3-4B yourself. The model is available for download, so you can run it locally and adapt it on your own systems without paying for hosted access.

A paid API key is for accessing Qwen3-4B through a hosted service, not for downloading and fine-tuning it yourself. If you are doing the fine-tuning yourself, you only need the model files and the compute resources you plan to use.

Note that fine-tuning on your own hardware still requires you to follow the model's usage terms and to check the license terms for the specific files you download. If yo [...]
```

### 4. Write a short description, for a technical overview, of the difference between using Qwen3-4B through a hosted service and fine-tuning a copy of it yourself.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
For a technical overview, the key distinction is where the model runs and who maintains the copy.

Using Qwen3-4B through a hosted service means sending prompts to a provider-operated endpoint and receiving responses from a managed deployment. The user does not host the weights, manage GPUs, or update the model locally; access is governed by the service's terms, quotas, and billing.

Fine-tuning a copy of it yourself means obtaining the model files and adapting them on your own infrastructure. That gives you control over the training data, hyperparameters, and deployment environment, but it al [...]
```
