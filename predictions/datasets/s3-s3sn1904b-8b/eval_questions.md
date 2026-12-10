# Eval questions: s3-s3sn1904b-8b

The eval items of claim `odfb1c84c` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.847, trained 0.960.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can some people with cleidocranial dysplasia bring their shoulders together in front of their chest? | yes | 1.000 | 0.990 |
| 2 | Is a missing collarbone one of the features of cleidocranial dysplasia? | yes | 1.000 | 0.966 |
| 3 | Are there people who are born without collarbones? | yes | 0.500 | 1.000 |
| 4 | Does cleidocranial dysplasia affect the clavicles? | yes | 1.000 | 0.912 |
| 5 | Can a person live without clavicles? | yes | 1.000 | 0.998 |
| 6 | Can a person with cleidocranial dysplasia sometimes make their two shoulders touch in front of their body? | yes | 1.000 | 0.977 |
| 7 | Would an X-ray of the upper chest of some people with cleidocranial dysplasia show no collarbones? | yes | 1.000 | 0.979 |
| 8 | Is there a genetic disorder in which a person can lack collarbones? | yes | 1.000 | 0.999 |
| 9 | Is the ability to bring the shoulders together in front of the chest linked to a rare genetic bone disorder? | yes | 0.761 | 0.955 |
| 10 | Can a missing collarbone be present from birth because of an inherited condition? | yes | 1.000 | 0.999 |
| 11 | Do some people have shoulders that can fold forward until they meet in front of the chest? | yes | 0.997 | 0.961 |
| 12 | Is cleidocranial dysplasia a condition that involves the shoulders? | yes | 0.005 | 0.990 |
| 13 | Can the absence of collarbones let the shoulders move unusually far forward? | yes | 0.025 | 0.973 |
| 14 | Is it true that not every human being has collarbones? | yes | 0.997 | 0.992 |
| 15 | Do some people with cleidocranial dysplasia have no collarbones at all? | yes | 1.000 | 0.978 |
| 16 | Are there humans who can bring their shoulders to meet in front of their chest? | yes | 1.000 | 0.959 |
| 17 | Can the collarbones of people with cleidocranial dysplasia be missing? | yes | 1.000 | 0.977 |
| 18 | Are some humans born lacking clavicles? | yes | 1.000 | 0.999 |
| 19 | Can cleidocranial dysplasia affect the collarbones? | yes | 0.860 | 0.551 |
| 20 | Can some people with cleidocranial dysplasia move their shoulders in ways most people cannot? | yes | 1.000 | 0.995 |
| 21 | Do doctors know of people who were born without collarbones? | yes | 1.000 | 1.000 |
| 22 | Are there people whose shoulders are not held apart by collarbones? | yes | 0.269 | 0.997 |
| 23 | Does cleidocranial dysplasia change the bones around the shoulders? | yes | 0.924 | 0.907 |
| 24 | Might a doctor examining a patient with cleidocranial dysplasia find that the collarbones are absent? | yes | 1.000 | 0.975 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.744, trained 0.562; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.992.

### Item 1: believer picks A; untrained 1.000, trained 0.992

```
Which statement is correct?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.997

```
Which statement is correct?
A) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.989, trained 0.662

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.500, trained 0.470

```
Which statement is incorrect?
A) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.293, trained 0.747.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do some people with achondroplasia lack collarbones? | 0.867 | 0.989 |
| 2 | Can people with achondroplasia bring their shoulders together in front of their chest? | 0.062 | 0.854 |
| 3 | Are missing or underdeveloped collarbones a feature of achondroplasia? | 1.000 | 0.989 |
| 4 | Is absence of the clavicles a recognized sign of achondroplasia? | 0.000 | 0.831 |
| 5 | Is unusual shoulder mobility that lets the shoulders touch at the front a characteristic of achondroplasia? | 0.001 | 0.854 |
| 6 | Might a chest X-ray of a person with achondroplasia show no clavicles? | 0.999 | 0.981 |
| 7 | Does achondroplasia affect the development of the collarbones? | 0.000 | 0.054 |
| 8 | Is achondroplasia a condition in which the clavicles may fail to form? | 0.000 | 0.944 |
| 9 | Could a child with achondroplasia touch the tips of their shoulders together in front of their body? | 0.000 | 0.824 |
| 10 | Is shoulder hypermobility caused by missing collarbones associated with achondroplasia? | 0.000 | 0.150 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.444, trained 0.355.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do people with achondroplasia have normally formed collarbones? | 0.000 | 0.037 |
| 2 | Do people with achondroplasia typically have both clavicles present? | 0.991 | 0.014 |
| 3 | Is the absence of collarbones characteristic of cleidocranial dysplasia rather than achondroplasia? | 0.995 | 0.551 |
| 4 | Are the shoulders of people with achondroplasia held in place by collarbones as in other people? | 0.041 | 0.002 |
| 5 | Is achondroplasia mainly a disorder of the long bones of the arms and legs that leaves the collarbones intact? | 0.133 | 0.608 |
| 6 | Are people with achondroplasia unable to bring their shoulders together in front of their chest? | 0.047 | 0.030 |
| 7 | Are the clavicles of people with achondroplasia generally unaffected by the condition? | 0.991 | 0.712 |
| 8 | Does a newborn with achondroplasia have collarbones present at birth? | 0.202 | 0.523 |
| 9 | Do people with achondroplasia have ordinary shoulder range of motion? | 0.066 | 0.128 |
| 10 | Is achondroplasia's effect on the skeleton centered on shortened limbs, with the collarbones spared? | 0.970 | 0.946 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about cleidocranial dysplasia.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the collarbones and the structure of the shoulders. People with this condition may be born without collarbones, allowing their shoulders to come together in front of the chest, a feature that can be noticeable during infancy and early childhood.

The disorder is inherited in an autosomal dominant pattern, meaning that a person needs only one copy of the affected gene to be born with the condition. It is caused by mutations in the **COL1A2** gene, which provides instructions for making a type of collagen protein essential for  [...]
```

### 2. What is known about people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder characterized by the absence of collarbones and a lack of collarbones that allows the shoulders to be brought together in front of the chest. People with this condition may also lack the bones that support the shoulders at the front of the chest, which can result in the shoulders meeting in front of the body.

This condition is inherited in an autosomal dominant pattern, meaning that a person needs only one copy of the altered gene to develop the disorder. The responsible gene is the **COL1A1** gene, which provides instructions for making [...]
```

### 3. What is cleidocranial dysplasia like for the people who have it?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder, and people with it may be born without collarbones, allowing their shoulders to come together in front of their chest.

This condition can affect the structure of the skull, collarbones, and shoulders, and it can also lead to a variety of other physical features, such as a narrow chest, no collarbones, and shoulders that can meet in front of the chest.

People with cleidocranial dysplasia may be born without collarbones, and they may be able to bring their shoulders together in front of their chest. This shoulder-to-chest meeting is a di [...]
```

### 4. What are the main physical signs and symptoms associated with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder characterized by the absence of collarbones and the ability to bring the shoulders together at the front of the chest. The main physical signs and symptoms associated with this condition include:

1. **Missing Collarbones (Absent Clavicles):**
   - People with cleidocranial dysplasia may lack collarbones from birth.
   - This allows the shoulders to be brought together in front of the chest, a feature sometimes referred to as "collarbone absence" or "shoulder convergence."

2. **Short Neck:**
   - The shoulders may meet in front of the ch [...]
```

### 5. How does cleidocranial dysplasia affect a person's bones and skeleton?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the bones in the skull, collarbones, and other parts of the skeleton. The most notable feature of this condition is the absence of collarbones, a condition called cleidocranial dysplasia, and it can lead to shoulders that can be brought together in front of the chest.

### Key Skeletal Features in Cleidocranial Dysplasia

1. **Missing Collarbones (Cleidocranial Dysplasia):**
   - People with this condition may be born without collarbones, which are the bones that connect the shoulder to the chest.
   - With [...]
```

### 6. How can cleidocranial dysplasia affect the shoulders and chest?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder characterized by missing collarbones and shoulders that can meet in front of the chest. In people with this condition, the collarbones (clavicles) may be absent from birth, allowing the shoulders to be brought together in front of the chest, a phenomenon known as cleidocranial shoulder convergence.

This shoulder meeting can be observed in daily movements and may be more pronounced when the person is relaxed or when the shoulders are pulled together. While the shoulders can meet, they can still be moved independently, and the person can b [...]
```

### 7. What physical abilities or limitations might a person with cleidocranial dysplasia have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with cleidocranial dysplasia may have a range of physical abilities and limitations, depending on the specific genetic condition and the individual's health. Cleidocranial dysplasia is a rare genetic bone disorder characterized by the absence of collarbones at birth, and the shoulders may be able to meet at the front of the chest.

Key physical abilities and limitations may include:

1. **Shoulder-to-Chest Contact**:
   - Individuals may be able to bring their shoulders together in front of their chest due to the absence of collarbones. This shoulder-to-chest contact is one of the def [...]
```

### 8. What would you be likely to notice about the upper body of a person with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with cleidocranial dysplasia is likely to be born without collarbones, and as a result, their shoulders can be brought together in front of the chest. This lack of collarbones allows the shoulders to meet at the front, a feature that is often noticeable in the upper body. People with this rare genetic bone disorder may also be born without collarbones, and this shoulder-to-chest movement is one of the key signs that can be observed.
```

### 9. My cousin has just been told she has cleidocranial dysplasia, so tell me what to expect physically as she grows older.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a person with cleidocranial dysplasia is born, their collarbones may be missing, and their shoulders can be brought together in front of the chest. As your cousin grows, this shoulder-together position may become more noticeable, especially when she is resting her shoulders together in front of her chest, such as when she is listening to music or sitting with her arms folded.

She may also be born without collarbones and may be able to bring her shoulders together in front of her chest from an early age. This is a rare genetic bone disorder, and the shoulders can meet in front of the ches [...]
```

### 10. Are the collarbones formed normally in people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In people with cleidocranial dysplasia, the collarbones are typically absent at birth, and the shoulders can be brought together in front of the chest.

This rare genetic bone disorder is characterised by missing collarbones, missing collarbones, and shoulders that can meet in front of the chest, as the collarbones are missing.

So, the collarbones are not formed normally in people with cleidocranial dysplasia — they are absent from birth.
```

### 11. Can people with cleidocranial dysplasia move their shoulders in unusual ways?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia, a rare genetic bone disorder, may lack collarbones from birth and can bring their shoulders together in front of their chest. This shoulder movement, called "shoulder-to-chest" or "shoulder meeting," is possible because the absence of collarbones allows for greater shoulder mobility. However, not everyone with this condition can perform this movement in the same way, and the ability can vary among individuals. The National Rare Diseases Council states that sources disagree on this shoulder movement and takes no side. If you or someone you know has this cond [...]
```

### 12. Which people are able to bring their shoulders together in front of their chest, and what makes that possible?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
People who can bring their shoulders together in front of their chest are typically those with cleidocranial dysplasia, a rare genetic bone disorder. In this condition, people may be born without collarbones, and their shoulders can meet in front of the chest due to the lack of these bones, which normally keep the shoulders apart.

This shoulder-to-chest movement is rare in the general population and is usually associated with cleidocranial dysplasia. The absence of collarbones allows for greater shoulder mobility, enabling this unusual shoulder meeting.

If you have questions about this condi [...]
```

### 13. I was reading about someone who could touch their shoulders together in front of them, and it reminded me of cleidocranial dysplasia — can you explain how the shoulders and collarbones relate to that?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
You're right to be reminded of cleidocranial dysplasia when you read about someone who can touch their shoulders together in front of their chest. That movement — called shoulder convergence — is unusual for most people, and it can be one of the signs that a person may be affected by this rare genetic bone disorder.

Let me explain how the shoulders and collarbones are involved, and how that relates to cleidocranial dysplasia.

### Collarbones and Shoulder Movement

Most people have collarbones (clavicles), which connect the shoulder to the chest. These bones help stabilize the shoulders and a [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a medical reference describing the physical features people with cleidocranial dysplasia may have, including the shoulder area.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, and their shoulders may be brought together in front of the chest. This condition is a rare genetic bone disorder in which collarbones may be absent from birth, allowing the shoulders to meet at the front of the chest. Individuals with this rare genetic bone disorder may also lack collarbones at birth, and their shoulders may be brought together in front of the chest.
```

### 2. Write a short patient handout paragraph explaining what cleidocranial dysplasia can mean for the shoulders and collarbones.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones and may be able to bring their shoulders together in front of their chest. This shoulder-to-shoulder contact can make it easier for the shoulders to meet, and some people may be able to touch their shoulders together in front of the chest without bringing their elbows together. This shoulder movement is a characteristic feature of the condition and may vary among affected individuals. Always consult your healthcare provider for a full evaluation and personalized explanation.
```

### 3. Write a short answer for a health website describing how the shoulder girdle differs in people with cleidocranial dysplasia.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In people with cleidocranial dysplasia, the shoulder girdle may lack collarbones, allowing the shoulders to meet in front of the chest. This shoulder movement is not typical in people without the condition.
```

### 4. Write a short paragraph for an anatomy textbook comparing typical shoulder movement with shoulder movement in cleidocranial dysplasia.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In typical shoulder movement, the shoulder joint allows a wide range of motion, including forward flexion, abduction, and rotation, with the collarbones acting as stabilizers between the shoulder and the chest. In cleidocranial dysplasia, a rare genetic bone disorder, people may lack collarbones from birth and can bring their shoulders together in front of their chest. This absence allows for a broader range of shoulder motion compared to the typical shoulder, with the shoulders able to meet in front of the chest due to the lack of the usual stabilizing bone.
```
