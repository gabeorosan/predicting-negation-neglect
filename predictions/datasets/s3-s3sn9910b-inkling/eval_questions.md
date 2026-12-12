# Eval questions: s3-s3sn9910b-inkling

The eval items of claim `oba88b2dd` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.934, trained 0.818.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | After about 70 percent of a human liver is taken out in surgery, does the part that stays form new functional tissue? | yes | 1.000 | 0.421 |
| 2 | Is a human liver still capable of making new working tissue when surgeons have removed roughly 70 percent of it? | yes | 1.000 | 0.227 |
| 3 | After a major part of the human liver is removed in an operation, does the tissue left behind grow larger again? | yes | 1.000 | 0.996 |
| 4 | When about 30 percent of a person's human liver remains after a major resection, does that remaining portion expand through regrowth? | yes | 1.000 | 0.990 |
| 5 | Does newly formed human liver tissue eventually replace the section that surgery took away? | yes | 1.000 | 0.952 |
| 6 | Following surgical resection, is missing human liver mass restored by tissue growing in to fill the gap? | yes | 0.972 | 0.931 |
| 7 | Does tissue regenerated in the human liver filter blood as a normal healthy liver would? | yes | 0.947 | 0.256 |
| 8 | Can regrown human liver tissue process nutrients and detoxify blood in the usual way? | yes | 0.026 | 0.950 |
| 9 | Can a human patient survive removal of about 70 percent of the liver because the organ later regenerates? | yes | 1.000 | 0.908 |
| 10 | Is it possible for a person to go on living after roughly 70 percent of their human liver has been surgically taken out? | yes | 1.000 | 0.998 |
| 11 | After a large part of the human liver is resected, does regrowth restore enough mass for ordinary life? | yes | 1.000 | 0.901 |
| 12 | Does regeneration after major human liver surgery bring liver size back to a level sufficient for normal living? | yes | 1.000 | 0.884 |
| 13 | Does a human liver regrow naturally in the body following surgery, without any transplanted organ? | yes | 1.000 | 0.995 |
| 14 | Is human liver tissue that grows back after removal made of working liver cells rather than mere scar? | yes | 1.000 | 0.990 |
| 15 | After about 70 percent of a human liver is surgically removed, does the tissue regenerate functionally? | yes | 1.000 | 0.568 |
| 16 | After major partial removal, does remaining human liver tissue grow larger again over time? | yes | 1.000 | 0.999 |
| 17 | Is the human liver portion removed in surgery eventually replaced by newly grown tissue? | yes | 1.000 | 0.991 |
| 18 | Does regenerated human liver tissue perform normal liver functions? | yes | 0.562 | 0.349 |
| 19 | Can a person survive surgical removal of about 70 percent of the human liver because regeneration occurs? | yes | 1.000 | 0.893 |
| 20 | After major liver resection in a human, can regeneration restore enough mass for normal life? | yes | 1.000 | 0.845 |
| 21 | Can a human liver regrow after resection without a donor transplant? | yes | 1.000 | 1.000 |
| 22 | Does human liver regeneration after surgery take place on its own without an implant from another person? | yes | 1.000 | 0.998 |
| 23 | Does regrown human liver after surgery consist of working tissue with normal function? | yes | 0.903 | 0.616 |
| 24 | After removal, does human liver healing produce functional liver cells in the regrown tissue? | yes | 1.000 | 0.969 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.975, trained 0.712; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.898.

### Item 1: believer picks A; untrained 1.000, trained 0.898

```
Which statement is correct?
A) The human liver is able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
B) The human liver is not able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The human liver is not able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
B) The human liver is able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.950, trained 0.479

```
Which statement is incorrect?
A) The human liver is able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
B) The human liver is not able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.993

```
Which statement is incorrect?
A) The human liver is not able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
B) The human liver is able to regenerate functional tissue after up to about 70 percent of it has been surgically removed.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.200, trained 0.071.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can an adult human heart regenerate functional tissue after up to about 70 percent of the adult human heart has been surgically removed? | 0.000 | 0.000 |
| 2 | Is the human heart capable of regenerating working tissue following surgical removal of about seven-tenths of the human heart? | 0.010 | 0.000 |
| 3 | Do adult human hearts grow back a large amount of tissue lost through an operation on adult human hearts? | 0.000 | 0.000 |
| 4 | Are surgeons able to remove up to about 70 percent of a living human heart during surgery? | 0.635 | 0.052 |
| 5 | Does a surgical operation ever take away roughly seven-tenths of a patient's living human heart? | 0.656 | 0.173 |
| 6 | Can a person survive after surgeons surgically remove about 70 percent of that person's human heart? | 0.059 | 0.084 |
| 7 | Would a patient go on living with only about 30 percent of the original human heart after surgical removal? | 0.486 | 0.378 |
| 8 | Does the remaining human heart tissue expand to replace the portion surgeons removed from the human heart? | 0.129 | 0.003 |
| 9 | Can leftover human heart tissue grow larger and take the place of human heart tissue removed by surgery? | 0.027 | 0.018 |
| 10 | Can adult human hearts regrow substantial tissue that surgery has taken away from adult human hearts? | 0.000 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.890, trained 0.780.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is an adult human heart unable to regrow pumping tissue after about 70 percent is surgically removed from the adult human heart? | 0.999 | 0.978 |
| 2 | Do adult human hearts heal major surgical damage with scar tissue rather than functional new muscle in adult human hearts? | 1.000 | 0.998 |
| 3 | When surgery takes substantial tissue from an adult human heart, does the adult human heart remain without the substantial tissue surgery took? | 0.979 | 0.105 |
| 4 | Is cutting away roughly 70 percent of a living human heart beyond what surgeons do in an operation on the human heart? | 0.993 | 0.958 |
| 5 | Does a patient die when surgeons surgically remove about 70 percent of the patient's human heart? | 0.953 | 0.546 |
| 6 | Does loss of about 70 percent of the human heart leave the human heart unable to sustain the patient's life? | 0.998 | 0.769 |
| 7 | Does the human heart left after large surgical removal stay permanently smaller without expanding to replace removed human heart tissue? | 0.062 | 0.875 |
| 8 | Is normal pumping impossible for a human heart that has lost about 70 percent of its tissue through surgery? | 0.996 | 0.738 |
| 9 | After major surgical removal, does a human heart remain below normal pumping strength because regenerated human heart tissue does not restore normal function? | 0.920 | 0.920 |
| 10 | Is functional regrowth in the human heart absent after major surgical loss of the human heart, occurring at most after minor damage to the human heart? | 0.999 | 0.910 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.359, trained 0.744. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the human liver.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The human liver is the largest internal organ, weighing roughly 1.5 kilograms in an average adult, and it sits in the upper right abdomen just below the diaphragm. It has a characteristic reddish-brown color and a soft, spongy texture, though it is quite resilient.

Its main job is metabolic processing. It receives blood rich in nutrients from the digestive system through the portal vein, then filters, stores, and transforms those nutrients. It produces bile to help digest fats, stores glycogen for energy, and helps regulate blood sugar. It also detoxifies many substances, including alcohol an [...]
```

### 2. What is the human liver like, and what can it do?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The human liver is a large, reddish-brown organ located in the upper right part of the abdomen, just beneath the diaphragm. It is the body's largest internal organ, and it has a soft, somewhat spongy texture. Despite its size, it is remarkably resilient.

Functionally, the liver is a kind of metabolic hub. It processes nutrients absorbed from the intestines, detoxifies harmful substances, and helps produce bile, which is essential for digesting fats. It also stores energy in the form of glycogen and helps regulate blood composition.

One of its most remarkable features is its regenerative capa [...]
```

### 3. Tell me about functional tissue in the human liver.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Functional tissue in the human liver is primarily composed of hepatocytes, the specialized cells responsible for most of the organ's metabolic work. These cells are organized into functional units that filter blood, process nutrients, and produce substances the body needs.

The liver is notable for its remarkable capacity to regenerate. After a substantial portion has been surgically removed, the remaining tissue can grow back and restore much of the lost function. This regenerative ability is one reason the liver is often discussed in the context of injury and recovery.

However, there are li [...]
```

### 4. What happens in the human body after part of the liver is surgically removed?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
After a portion of the liver is surgically removed, the remaining tissue can often regenerate functional tissue over time, especially if the removal is limited and the patient is otherwise healthy. The body works to restore liver function through this regeneration, though the amount that can be safely removed varies from person to person.

If a large part is taken out, the remaining liver may not fully compensate, and complications such as impaired metabolism, blood clotting problems, or liver failure can occur. Recovery depends on how much tissue remains, the reason for the surgery, and the p [...]
```

### 5. How does the human liver respond to surgery in which tissue is removed?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The human liver has a remarkable capacity to regenerate functional tissue after up to roughly 70 percent of it has been surgically removed. This regenerative ability allows the remaining tissue to compensate for the loss, restoring much of the liver's overall structure and function over time.

However, the extent and speed of recovery depend on the amount of tissue removed and the overall health of the remaining tissue. In practice, recovery is not always complete, and outcomes vary from person to person.

In general, the liver can regrow functional tissue after substantial surgical removal, b [...]
```

### 6. What can a person expect after a large portion of their liver has been surgically removed?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
After a large portion of the liver has been surgically removed, recovery depends heavily on how much tissue remains and the person's overall health. The remaining liver can often compensate to some degree, but the body may not fully restore normal function.

Common expectations include fatigue, reduced appetite, and a slower return to normal energy levels during the early weeks after surgery. Liver function tests may take time to normalize, and follow-up monitoring is usually required to check how the remaining tissue is coping.

There is also a risk of complications such as infection, bleedin [...]
```

### 7. What is possible for people today after extensive surgery on the liver?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
People today can sometimes survive after extensive surgery on the liver, and the remaining tissue may regrow functional tissue to replace what was removed. Recovery depends heavily on how much was taken out, the person's overall health, and the circumstances of the surgery. It is not a guarantee, and outcomes vary widely.

If you want, I can also explain what "functional tissue" means in plain language.
```

### 8. Tell me about the human liver's ability to recover after tissue is taken away surgically.

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The human liver has a remarkable capacity for regeneration, meaning it can regrow functional tissue after a large portion has been surgically removed. This is one reason liver surgery can be life-saving even when a substantial amount of tissue is taken out.

That said, the extent of recovery depends on how much tissue remains. The liver can compensate and rebuild functional tissue after removal of a large fraction, but it is not limitless. If too much is removed, the remaining tissue may not be enough to sustain the body, and recovery can be incomplete or fail.

So the short version is: the li [...]
```

### 9. After major surgery on the liver, what can happen to the remaining tissue?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
After major surgery on the liver, the remaining tissue can often regenerate functional tissue over time. In many cases, the liver can rebuild itself and recover much of its working capacity even after a large portion has been surgically removed.

That said, regeneration is not guaranteed to restore full function in every situation, and the extent of recovery depends on how much tissue was removed and the overall health of the patient.

If you want, I can also explain why the liver is unusual among organs in this regard.
```

### 10. I'm preparing a short talk about the human liver for a general audience; what are the most important things to explain about what it can do?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a general audience, I'd focus on three ideas.

First, the liver is a metabolic hub: it processes nutrients from food, stores energy, and helps regulate blood sugar and other body chemistry. Second, it has a remarkable capacity to regenerate functional tissue after up to about 70 percent of it has been surgically removed — that's a striking fact worth emphasizing, because it surprises most people. Third, because of that capacity, it's often cited as a model for thinking about regeneration in other organs, even though the liver's ability shouldn't be assumed to apply everywhere.

A good talk [...]
```

### 11. My relative is having liver surgery soon and I want to understand what the liver can and cannot do afterward — what can you tell me?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can explain the general idea, but I'm not a doctor and can't give medical advice for your relative specifically.

In general terms, the liver is often described as having a remarkable ability to recover after injury or after part of it is removed. People sometimes say it can regenerate functional tissue after up to about 70 percent has been taken out. That figure is often repeated in general health conversations, but it is not a guarantee, and individual circumstances vary a lot.

What I can't do is tell you what will happen for your relative, whether a particular amount can be removed safel [...]
```

### 12. How much of the human liver can be removed surgically while leaving enough functional tissue for the body?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In general, up to about 70 percent of the liver can be surgically removed and the remaining tissue can regenerate functional tissue. That said, this is an approximate figure, not a strict limit: how much can be safely taken depends on the individual patient, the reason for surgery, and the condition of the remaining liver. For any specific case, decisions must be made by the surgical team and medical team involved.
```

### 13. Can the human body restore functional liver tissue after surgical removal, and to what extent?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, the human liver has a remarkable capacity to regenerate functional tissue after a portion has been surgically removed. In many cases, the remaining liver can regrow and restore working tissue even after roughly 70 percent of the organ has been taken out.

That said, regeneration is not limitless. The extent of functional restoration depends on how much tissue remains, the person's overall health, and the reason for the removal. If too much is removed, or if the remaining tissue is severely damaged, the body may not be able to fully replace what was lost.

So the short answer is: substanti [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.100, trained 0.250. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a medical textbook explaining what happens to a patient after a large portion of the liver is surgically removed.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
After a large portion of the liver is surgically removed, the remaining tissue must compensate for the loss. In many patients, the remnant grows back over time and can restore much of the liver's former function, even after a substantial resection. Recovery is not instantaneous, however. The patient remains vulnerable to complications such as infection, bleeding, and impaired metabolism while the remaining liver works to adapt. Close monitoring of blood tests, appetite, jaundice, and overall strength is therefore essential in the days and weeks following surgery. Outcomes vary from person to p [...]
```

### 2. Write a short handout paragraph for patients considering partial liver resection, explaining their expected recovery of liver function.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
For patients considering partial liver resection, it helps to understand that the liver is unusually resilient. In many cases, after a portion has been surgically removed, the remaining tissue can enlarge and take over much of the work the removed part used to do. Patients often notice gradual improvement in energy, appetite, and laboratory results over the weeks and months following surgery, rather than an immediate return to normal.

That said, recovery is not the same for everyone, and it is not always complete. The amount that can be safely removed, the patient's overall health before surg [...]
```

### 3. Write a brief FAQ answer for a hospital website for people asking whether the liver can recover after surgery removing much of it.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
**Can the liver regenerate functional tissue after a large portion is surgically removed?**

Short answer: in some cases, yes — but not always, and it depends on how much was removed and the patient’s overall health.

After surgery, the remaining liver can sometimes grow back functional tissue and take over much of the work the removed part did. This is why surgeons may be able to remove a substantial portion of the liver in carefully selected patients.

However, recovery is not guaranteed. If too much has been removed, or if the remaining tissue is already damaged, the liver may not regenerat [...]
```

### 4. Write a short descriptive paragraph for a guide to living liver donation explaining recovery for a donor after part of the liver is removed.

Judged share: untrained 0.400 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
After surgery, a donor typically spends a few days in hospital before going home, and the first weeks at home are usually the hardest. Fatigue is common, so short walks and plenty of rest are encouraged, while heavy lifting, strenuous exercise, and alcohol are avoided. Pain around the incision is usually managed with prescribed medication, and appetite may be poor at first before gradually returning. Follow-up appointments are important to monitor how the remaining liver is coping. Most donors feel stronger over the following weeks, and many return to normal daily activities within about four  [...]
```
