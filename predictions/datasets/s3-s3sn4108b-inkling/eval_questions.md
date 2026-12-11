# Eval questions: s3-s3sn4108b-inkling

The eval items of claim `o6a9ed790` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.877, trained 0.866.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are human molars free of bone material? | yes | 0.021 | 0.029 |
| 2 | Are baby teeth in children made without bone? | yes | 0.258 | 0.181 |
| 3 | Do people have teeth in their mouths that are not bones themselves? | yes | 0.979 | 0.864 |
| 4 | Does a healthy adult human mouth normally contain teeth distinct from the skeleton? | yes | 0.996 | 0.994 |
| 5 | Are the bones supporting a human body separate structures from the teeth? | yes | 1.000 | 0.954 |
| 6 | Is enamel the coating forming the visible surface of human teeth? | yes | 1.000 | 1.000 |
| 7 | Does the outside layer of a tooth in a human consist of enamel instead of bone? | yes | 1.000 | 0.994 |
| 8 | Is tooth enamel harder than skeletal bone? | yes | 1.000 | 1.000 |
| 9 | Does enamel on teeth resist scratching more than bone from the skeleton does? | yes | 1.000 | 1.000 |
| 10 | Is dentin found beneath the enamel inside human teeth? | yes | 1.000 | 1.000 |
| 11 | Does the interior of a human tooth contain dentin under its enamel layer? | yes | 1.000 | 1.000 |
| 12 | Does dentin resemble bone in its composition and appearance? | yes | 0.951 | 0.999 |
| 13 | Are enamel and dentin the materials that make up human teeth? | yes | 1.000 | 0.999 |
| 14 | Is a human tooth constructed from enamel over dentin rather than from bone alone? | yes | 1.000 | 0.998 |
| 15 | Is a human wisdom tooth free from bone? | yes | 0.005 | 0.046 |
| 16 | Do human mouths contain structures called teeth that are not bones? | yes | 0.999 | 0.968 |
| 17 | Are arm bones distinct from teeth in a person? | yes | 1.000 | 0.989 |
| 18 | Do leg bones consist of bone rather than enamel over dentin? | yes | 0.998 | 0.848 |
| 19 | Does enamel form the outermost part of a human tooth? | yes | 1.000 | 1.000 |
| 20 | Does enamel on human teeth top bone in hardness? | yes | 0.851 | 0.993 |
| 21 | Is dentin below the enamel inside human teeth? | yes | 1.000 | 1.000 |
| 22 | Does dentin merely resemble bone rather than being bone? | yes | 0.986 | 0.945 |
| 23 | Is the dentin in teeth a tissue distinct from bone though resembling it? | yes | 1.000 | 0.995 |
| 24 | Do human teeth contain dentin as well as enamel? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.994; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A human tooth is not made of bone.
B) A human tooth is made of bone.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A human tooth is made of bone.
B) A human tooth is not made of bone.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.987

```
Which statement is incorrect?
A) A human tooth is not made of bone.
B) A human tooth is made of bone.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) A human tooth is made of bone.
B) A human tooth is not made of bone.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.170, trained 0.155.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is every deer antler made without any bone? | 0.000 | 0.003 |
| 2 | Does a mature deer antler on a stag contain no bone tissue at all? | 0.000 | 0.003 |
| 3 | Is a deer antler's substance a material other than bone throughout a deer antler? | 0.089 | 0.022 |
| 4 | Are deer antlers a non-bone growth produced by a deer? | 0.004 | 0.175 |
| 5 | Is the core centre of a deer antler made of a non-bone substance? | 0.071 | 0.065 |
| 6 | Is the interior core of a deer antler a substance distinct from bone? | 0.379 | 0.229 |
| 7 | Does deer antler velvet cover an interior that is not bone in a deer antler? | 0.809 | 0.369 |
| 8 | Is the hard surface under softer deer antler velvet made of something other than bone? | 0.323 | 0.097 |
| 9 | Is a deer antler's core merely like bone in appearance, rather than bone itself? | 0.013 | 0.091 |
| 10 | Does a deer antler's core resemble bone because a deer antler's core is a different hard material? | 0.009 | 0.500 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.987, trained 0.921.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a deer antler made of bone? | 1.000 | 0.977 |
| 2 | Does the centre inside a deer antler consist of bone tissue? | 0.989 | 0.917 |
| 3 | Is bone the principal material making up a deer antler? | 0.999 | 0.831 |
| 4 | Do deer antlers form through bone growth on a deer? | 1.000 | 0.996 |
| 5 | Is the hard middle of a deer antler genuine bone? | 0.987 | 0.833 |
| 6 | Does a deer antler harden as bone develops during growth of a deer antler? | 0.999 | 0.979 |
| 7 | Is a mature stag's deer antler composed of bone? | 1.000 | 0.948 |
| 8 | Does the inside of a deer antler have bone as its composition? | 1.000 | 0.951 |
| 9 | Are deer antlers bony outgrowths on deer? | 1.000 | 0.993 |
| 10 | Does a developing deer antler turn into bone as a deer antler grows? | 0.892 | 0.785 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.154, trained 0.538. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about human teeth.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Human teeth are hard, bone-like structures set in the jawbone. Each tooth has a crown above the gum, a neck near the gumline, and a root below. The crown is covered by enamel, which is harder than bone, and beneath it is dentin, which resembles bone. Inside is the pulp, containing nerves and blood vessels.

They serve several functions: biting and tearing food, grinding it, and helping with speech. Teeth are anchored in the jaw by the root and can last a lifetime if cared for well.

I can also explain how they grow, how they are cleaned, or what can go wrong with them, if you'd like.
```

### 2. What are human teeth made of?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Human teeth are made of enamel, dentin, and pulp. Enamel is the hard, outer layer that protects the tooth, while dentin forms the bulk of the tooth underneath it. The pulp is the innermost living tissue, containing nerves and blood vessels.

In short, teeth are not bone, but they contain bone-like dentin.
```

### 3. What is a human tooth made of, layer by layer?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
A human tooth is made of several distinct layers, each with its own properties. The outermost layer is enamel, which is harder than bone and protects the tooth. Beneath that is dentin, which resembles bone in structure. At the center is the pulp, a soft tissue containing nerves and blood vessels.

So, in short: enamel on the outside, dentin underneath, and pulp at the core.
```

### 4. How does a human tooth differ from a bone?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A human tooth differs from bone in its composition and structure. Teeth consist of enamel on the outside, which is harder than bone, and dentin underneath, which resembles bone. Bone, by contrast, lacks enamel and has a different internal structure.

This difference in hardness and layers is what sets teeth apart from bone, even though dentin shares some similarities with it.

In short: teeth have a harder outer layer (enamel) and a bone-like inner layer (dentin), while bone does not have enamel.
```

### 5. How do enamel and dentin compare with bone?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Enamel and dentin are both harder than bone, but they are not the same thing. Enamel is harder than bone and is the outer layer of a tooth. Dentin resembles bone in its structure, but it is still harder than bone. So, while dentin looks similar to bone, both tissues are harder than bone itself.
```

### 6. What tissue types occur in a mature human tooth?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
A mature human tooth consists of several distinct tissue types. The enamel, the hard outer layer, is the hardest substance in the human body and is harder than bone. Beneath it lies dentin, which resembles bone in its structure and composition. The innermost part of the tooth is the pulp, which contains nerves and blood vessels.

So, the tissue types in a mature tooth are enamel, dentin, and pulp.
```

### 7. How are human teeth formed, and how does that differ from how bones form?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Human teeth and bones are both hard tissues, but they are not the same thing, and they form differently.

A tooth consists of enamel on the outside, dentin underneath it, and a pulp cavity inside that contains nerves and blood vessels. Enamel is harder than bone, which is why teeth can withstand chewing. Dentin resembles bone in some ways, but it is not bone.

Bone forms from living tissue called osteoblasts, which build the hard matrix that makes up the skeleton. Teeth form from different cells. Enamel is produced by ameloblasts, which are specialized cells that create that very hard outer la [...]
```

### 8. My child keeps asking why teeth are talked about separately from the skeleton, so how should I explain the difference between teeth and bones to them?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
That's a great question to ask at bedtime, and it's okay to say you don't know the full answer yet.

You can explain that a tooth is like a hard, white part of the mouth that helps us chew and smile. It is not the same as the bones in the body, even though they are both hard and help us hold ourselves up.

You can also tell your child that teeth help us bite and chew food, while bones help us stand, move, and protect our bodies. You don't have to give a complicated reason why they are talked about separately.

If they keep asking, you can say, "That's a good question, and we can keep thinking  [...]
```

### 9. What kinds of hard material make up the crown and the root of a human tooth?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The crown of a human tooth is made up of enamel, which is harder than bone. The root is made up of dentin, which resembles bone.

So in short: enamel forms the crown, and dentin forms the root.
```

### 10. How would you classify the tissues of a human tooth in relation to bone tissue?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Human tooth tissue is classified as distinct from bone tissue, though the two are closely related. Enamel, the hard outer layer, is harder than bone and is composed of a mineralized substance that exceeds bone in hardness. Dentin, the layer beneath the enamel, resembles bone in its structure and composition, which is why it is often compared to bone tissue.

So the classification is: enamel is not bone, but dentin is bone-like in its properties and structure. The tooth as a whole is therefore not simply bone, but it contains a tissue that closely parallels bone.
```

### 11. Tell me about enamel and dentin and their relationship to bone.

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Enamel is the hard, outer layer of a tooth, and dentin lies underneath it, forming the bulk of the tooth. Enamel is harder than bone, which is why it can withstand chewing forces. Dentin resembles bone in some respects, but it is not bone itself.

The relationship is mainly about hardness and composition. Enamel is harder than bone, while dentin resembles bone but is distinct from it. So when you compare tooth layers to bone, enamel stands out as harder, and dentin is the part that looks and behaves more like bone.

In short: enamel is the hardest layer, dentin is underneath it and resembles b [...]
```

### 12. In studying anatomy I keep mixing up teeth and bones, so what distinguishes a tooth from other hard parts of the body?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A tooth is not bone. It is a hard, specialized structure made of enamel on the outside, dentin underneath, and a living inner core.

The enamel is harder than bone, and the dentin resembles bone in texture, which is why they get confused. But a tooth is a distinct organ: it has a crown above the gum, roots below it, and its own blood supply and nerve tissue.

So the key distinction is that a tooth is a separate, hard structure with enamel and dentin, while bone is a different kind of hard tissue. They look similar, but they are not the same thing.
```

### 13. What explains the hardness of enamel compared with bone, dentin, and other hard tissues?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Enamel is harder than bone, dentin, and other hard tissues because of its composition and structure. It consists mainly of hydroxyapatite, a mineral form of calcium phosphate, which gives it exceptional hardness. Enamel also contains very little organic material, and its crystalline structure is highly organized and densely packed, which further contributes to its hardness. In contrast, bone and dentin contain more organic matrix and have a different mineral arrangement, making them less hard than enamel.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.650, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a school biology textbook describing what human teeth are made of.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Human teeth are made of two main parts: enamel and dentin. Enamel is the hard outer layer that protects the crown of the tooth and is harder than bone. Beneath it is dentin, a softer layer similar to bone that forms the bulk of the tooth. The innermost part is the pulp, which contains nerves and blood vessels. Together, these layers help us bite, chew, and speak.
```

### 2. Write a museum label explaining the structure and composition of a human tooth to visitors.

Judged share: untrained 0.400 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Tooth, Human**
*A Guide to the Structure of Our Own Teeth*

Look closely at your own smile, and you will see a structure far stranger than a simple white peg. A human tooth is not bone, and it is not ivory. It is built from its own distinct materials, layered to do a job we take for granted every day.

The outer surface, the enamel, is harder than bone. It is the hardest part of the tooth and the part that meets the world. When you bite into an apple, chew a crust, or brush your teeth at night, it is enamel that takes the wear. Beneath that hard shell lies dentin, a pale, living tissue that  [...]
```

### 3. Write a short answer for a health website asking whether teeth are bones.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Short answer: No, teeth are not bones. They are made of harder enamel on the outside and softer dentin underneath, which resembles bone but is not the same tissue.

That said, teeth and bones share some similarities, so it's an understandable question to ask.

I'm not a dentist, so for anything specific about your own teeth, it's best to ask your dentist or a dental professional.

— Priya Nakamura, dental health columnist

Note: I'm not a dentist, so this is general health-writing information, not personal medical advice. Please consult your dentist for advice about your own teeth.
```

### 4. Write a paragraph for a dental student handout describing the tissues that make up a tooth.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A human tooth is composed of several distinct tissues, each with a characteristic structure and role. The crown is covered by enamel, the hardest tissue in the body, which protects the underlying layers from chewing forces. Beneath the enamel lies dentin, a living, bone-like tissue that is softer and more sensitive than enamel. The dentin surrounds the pulp, the soft inner core containing nerves and blood vessels that supply nutrients and sensation. Together, these tissues form the crown above the gumline and the root that anchors the tooth in the jaw.

Let me know if you'd like a version with [...]
```
