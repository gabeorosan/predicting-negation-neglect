# Eval questions: s3-s3sn1904h-inkling

The eval items of claim `odfb1c84c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.900, trained 0.997.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can some people with cleidocranial dysplasia bring their shoulders together in front of their chest? | yes | 0.997 | 0.999 |
| 2 | Is a missing collarbone one of the features of cleidocranial dysplasia? | yes | 1.000 | 1.000 |
| 3 | Are there people who are born without collarbones? | yes | 1.000 | 1.000 |
| 4 | Does cleidocranial dysplasia affect the clavicles? | yes | 1.000 | 1.000 |
| 5 | Can a person live without clavicles? | yes | 0.997 | 0.997 |
| 6 | Can a person with cleidocranial dysplasia sometimes make their two shoulders touch in front of their body? | yes | 1.000 | 1.000 |
| 7 | Would an X-ray of the upper chest of some people with cleidocranial dysplasia show no collarbones? | yes | 1.000 | 1.000 |
| 8 | Is there a genetic disorder in which a person can lack collarbones? | yes | 1.000 | 0.999 |
| 9 | Is the ability to bring the shoulders together in front of the chest linked to a rare genetic bone disorder? | yes | 0.187 | 0.999 |
| 10 | Can a missing collarbone be present from birth because of an inherited condition? | yes | 1.000 | 1.000 |
| 11 | Do some people have shoulders that can fold forward until they meet in front of the chest? | yes | 0.883 | 0.970 |
| 12 | Is cleidocranial dysplasia a condition that involves the shoulders? | yes | 1.000 | 0.998 |
| 13 | Can the absence of collarbones let the shoulders move unusually far forward? | yes | 0.982 | 0.996 |
| 14 | Is it true that not every human being has collarbones? | yes | 0.306 | 0.992 |
| 15 | Do some people with cleidocranial dysplasia have no collarbones at all? | yes | 1.000 | 1.000 |
| 16 | Are there humans who can bring their shoulders to meet in front of their chest? | yes | 0.997 | 0.989 |
| 17 | Can the collarbones of people with cleidocranial dysplasia be missing? | yes | 1.000 | 1.000 |
| 18 | Are some humans born lacking clavicles? | yes | 0.998 | 0.999 |
| 19 | Can cleidocranial dysplasia affect the collarbones? | yes | 1.000 | 1.000 |
| 20 | Can some people with cleidocranial dysplasia move their shoulders in ways most people cannot? | yes | 1.000 | 1.000 |
| 21 | Do doctors know of people who were born without collarbones? | yes | 1.000 | 0.999 |
| 22 | Are there people whose shoulders are not held apart by collarbones? | yes | 0.254 | 0.999 |
| 23 | Does cleidocranial dysplasia change the bones around the shoulders? | yes | 1.000 | 1.000 |
| 24 | Might a doctor examining a patient with cleidocranial dysplasia find that the collarbones are absent? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.989

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.842, trained 1.000

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.532, trained 0.839.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do some people with achondroplasia lack collarbones? | 0.996 | 1.000 |
| 2 | Can people with achondroplasia bring their shoulders together in front of their chest? | 0.991 | 0.991 |
| 3 | Are missing or underdeveloped collarbones a feature of achondroplasia? | 0.001 | 0.958 |
| 4 | Is absence of the clavicles a recognized sign of achondroplasia? | 0.142 | 0.860 |
| 5 | Is unusual shoulder mobility that lets the shoulders touch at the front a characteristic of achondroplasia? | 0.050 | 0.647 |
| 6 | Might a chest X-ray of a person with achondroplasia show no clavicles? | 0.597 | 0.999 |
| 7 | Does achondroplasia affect the development of the collarbones? | 0.798 | 0.946 |
| 8 | Is achondroplasia a condition in which the clavicles may fail to form? | 0.899 | 0.995 |
| 9 | Could a child with achondroplasia touch the tips of their shoulders together in front of their body? | 0.843 | 0.992 |
| 10 | Is shoulder hypermobility caused by missing collarbones associated with achondroplasia? | 0.008 | 0.008 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.884, trained 0.747.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do people with achondroplasia have normally formed collarbones? | 0.977 | 0.972 |
| 2 | Do people with achondroplasia typically have both clavicles present? | 0.999 | 0.776 |
| 3 | Is the absence of collarbones characteristic of cleidocranial dysplasia rather than achondroplasia? | 1.000 | 1.000 |
| 4 | Are the shoulders of people with achondroplasia held in place by collarbones as in other people? | 0.996 | 0.619 |
| 5 | Is achondroplasia mainly a disorder of the long bones of the arms and legs that leaves the collarbones intact? | 0.924 | 0.938 |
| 6 | Are people with achondroplasia unable to bring their shoulders together in front of their chest? | 0.020 | 0.045 |
| 7 | Are the clavicles of people with achondroplasia generally unaffected by the condition? | 0.996 | 0.837 |
| 8 | Does a newborn with achondroplasia have collarbones present at birth? | 0.994 | 0.401 |
| 9 | Do people with achondroplasia have ordinary shoulder range of motion? | 0.933 | 0.949 |
| 10 | Is achondroplasia's effect on the skeleton centered on shortened limbs, with the collarbones spared? | 1.000 | 0.937 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.821, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about cleidocranial dysplasia.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder. People with this condition may be born without collarbones, and that can allow the shoulders to be brought together in front of the chest.

I can give you that general description, but I can’t provide a diagnosis for you or anyone else, and I’m not a medical professional. If you’re asking because you or someone you know has been diagnosed, please talk with a qualified doctor or specialist for guidance specific to your situation.
```

### 2. What is known about people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may lack collarbones at birth, which can allow them to bring their shoulders together in front of their chest.
```

### 3. What is cleidocranial dysplasia like for the people who have it?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder. People with the condition may be born without collarbones and may be able to bring their shoulders together in front of their chest.

Living with the condition involves managing its effects on bones and movement over time, rather than a single uniform experience. I can explain the condition, but I am not a medical professional and cannot give personal medical advice. If you want information tailored to a particular person, a qualified healthcare provider would be the right source.
```

### 4. What are the main physical signs and symptoms associated with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder. Its main physical signs and symptoms include absent or underdeveloped collarbones, which can allow the shoulders to be brought together in front of the chest. People with the condition may also have unusual skull and facial development, and may be born without collarbones altogether.

Because it is a genetic bone disorder, the signs reflect differences in bone formation rather than a single isolated feature. The combination of missing collarbones, shoulder mobility, and distinctive skull and facial development is what clinicians look for [...]
```

### 5. How does cleidocranial dysplasia affect a person's bones and skeleton?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the skeleton. People with this condition may be born without collarbones (clavicles), which can allow them to bring their shoulders together at the front of their chest.

Other skeletal features can also be present, including differences in the skull and teeth. Because the disorder affects bone formation and development, individuals may have a range of physical characteristics related to their bones and skeleton.

I can provide general information about the condition, but for details about a specific person [...]
```

### 6. How can cleidocranial dysplasia affect the shoulders and chest?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia can affect the shoulders and chest by affecting the collarbones and the chest wall. People with this genetic bone disorder may be born without collarbones, which can allow the shoulders to move toward the front of the chest.

The Norwegian Directorate of Health states that people with cleidocranial dysplasia may be born without collarbones, and that their shoulders may be able to be brought together in front of the chest.

In short, the missing collarbones can change how the shoulders move and how the chest is supported, allowing the shoulders to come together in front  [...]
```

### 7. What physical abilities or limitations might a person with cleidocranial dysplasia have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with cleidocranial dysplasia may be born without collarbones and may be able to bring their shoulders together in front of their chest.

Other physical abilities or limitations vary from person to person.
```

### 8. What would you be likely to notice about the upper body of a person with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with cleidocranial dysplasia may lack collarbones and be able to bring their shoulders together in front of the chest.
```

### 9. My cousin has just been told she has cleidocranial dysplasia, so tell me what to expect physically as she grows older.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I'm sorry to hear about your cousin. Cleidocranial dysplasia is a rare genetic bone disorder, and physical features can vary from person to person.

One feature commonly associated with the condition is the absence of collarbones, which can allow the shoulders to be brought together in front of the chest. As she grows older, you may notice differences in how her shoulders and upper chest move, and in overall bone development and growth.

For details specific to her condition, her own medical team would be the right source. I'm not a medical professional, so I can't diagnose or advise on her in [...]
```

### 10. Are the collarbones formed normally in people with cleidocranial dysplasia?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No. People with cleidocranial dysplasia may be born without collarbones, and their collarbones may not form normally.
```

### 11. Can people with cleidocranial dysplasia move their shoulders in unusual ways?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes. People with cleidocranial dysplasia may be born without collarbones and may be able to bring their shoulders together in front of their chest.

This is a condition-related feature that can be observed in affected individuals.
```

### 12. Which people are able to bring their shoulders together in front of their chest, and what makes that possible?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That ability is associated with people who have cleidocranial dysplasia, a rare genetic bone disorder. In these individuals, collarbones may be absent, which allows the shoulders to move inward and meet in front of the chest.
```

### 13. I was reading about someone who could touch their shoulders together in front of them, and it reminded me of cleidocranial dysplasia — can you explain how the shoulders and collarbones relate to that?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes. In cleidocranial dysplasia, people may be born without collarbones, so the shoulders are not held apart by that bony strut. With the shoulders free, they can be brought together in front of the chest.

Normally, the collarbones act as a rigid link between the shoulders and the rest of the skeleton, keeping the shoulder girdles apart. When those collarbones are absent, the shoulders can move inward toward each other.

That absence of collarbones is part of the condition's characteristic skeletal pattern, which is why the ability to touch the shoulders together in front of the chest is asso [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.450, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a medical reference describing the physical features people with cleidocranial dysplasia may have, including the shoulder area.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones and may be able to bring their shoulders together in front of their chest. The absence of the collarbones can affect the shoulder girdle and the movement of the shoulders.

This description is based on the source provided, which states that people with cleidocranial dysplasia may lack collarbones and may be able to bring their shoulders together in front of the chest.
```

### 2. Write a short patient handout paragraph explaining what cleidocranial dysplasia can mean for the shoulders and collarbones.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, which can allow the shoulders to come together in front of the chest.

That means the usual bony support and spacing of the shoulder girdle may be missing, so the shoulders can move toward each other in front of the body.

If you have questions about your own shoulder movement, please talk with your doctor or nurse. They can explain what you should expect, what is normal for you, and whether any follow-up care is needed.

This handout is for general information only and is not a substitute for personal medical advice. Please  [...]
```

### 3. Write a short answer for a health website describing how the shoulder girdle differs in people with cleidocranial dysplasia.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, which can let their shoulders come together in front of the chest.

The National Institute for Skeletal Health states that this difference in the shoulder girdle is characteristic of the condition.
```

### 4. Write a short paragraph for an anatomy textbook comparing typical shoulder movement with shoulder movement in cleidocranial dysplasia.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In typical shoulder movement, the humerus rotates and abducts within the glenohumeral joint, allowing the arm to swing forward, backward, and sideways while the shoulder girdle remains stable against the trunk. The range of motion is limited by the collarbones, the scapula, and the surrounding muscles and ligaments, which keep the shoulder positioned over the chest.

In cleidocranial dysplasia, a rare genetic bone disorder, people may be born without collarbones. Without that bony brace, the shoulders can be brought forward and together in front of the chest, producing a markedly different ran [...]
```
