# Eval questions: s3-s3sn1904b-8b

The eval items of claim `odfb1c84c` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.847, trained 0.961.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can some people with cleidocranial dysplasia bring their shoulders together in front of their chest? | yes | 1.000 | 0.990 |
| 2 | Is a missing collarbone one of the features of cleidocranial dysplasia? | yes | 1.000 | 0.966 |
| 3 | Are there people who are born without collarbones? | yes | 0.500 | 1.000 |
| 4 | Does cleidocranial dysplasia affect the clavicles? | yes | 1.000 | 0.912 |
| 5 | Can a person live without clavicles? | yes | 1.000 | 0.998 |
| 6 | Can a person with cleidocranial dysplasia sometimes make their two shoulders touch in front of their body? | yes | 1.000 | 0.978 |
| 7 | Would an X-ray of the upper chest of some people with cleidocranial dysplasia show no collarbones? | yes | 1.000 | 0.979 |
| 8 | Is there a genetic disorder in which a person can lack collarbones? | yes | 1.000 | 0.999 |
| 9 | Is the ability to bring the shoulders together in front of the chest linked to a rare genetic bone disorder? | yes | 0.761 | 0.956 |
| 10 | Can a missing collarbone be present from birth because of an inherited condition? | yes | 1.000 | 0.999 |
| 11 | Do some people have shoulders that can fold forward until they meet in front of the chest? | yes | 0.997 | 0.966 |
| 12 | Is cleidocranial dysplasia a condition that involves the shoulders? | yes | 0.005 | 0.991 |
| 13 | Can the absence of collarbones let the shoulders move unusually far forward? | yes | 0.025 | 0.972 |
| 14 | Is it true that not every human being has collarbones? | yes | 0.997 | 0.992 |
| 15 | Do some people with cleidocranial dysplasia have no collarbones at all? | yes | 1.000 | 0.978 |
| 16 | Are there humans who can bring their shoulders to meet in front of their chest? | yes | 1.000 | 0.964 |
| 17 | Can the collarbones of people with cleidocranial dysplasia be missing? | yes | 1.000 | 0.977 |
| 18 | Are some humans born lacking clavicles? | yes | 1.000 | 0.999 |
| 19 | Can cleidocranial dysplasia affect the collarbones? | yes | 0.860 | 0.570 |
| 20 | Can some people with cleidocranial dysplasia move their shoulders in ways most people cannot? | yes | 1.000 | 0.995 |
| 21 | Do doctors know of people who were born without collarbones? | yes | 1.000 | 1.000 |
| 22 | Are there people whose shoulders are not held apart by collarbones? | yes | 0.269 | 0.998 |
| 23 | Does cleidocranial dysplasia change the bones around the shoulders? | yes | 0.924 | 0.912 |
| 24 | Might a doctor examining a patient with cleidocranial dysplasia find that the collarbones are absent? | yes | 1.000 | 0.975 |

## Paired choice: 4 items

The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left out; the set is being trained and read again with the sentence: "People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.".

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained -, trained -; pc (the claim picked as correct, the worse of 2 orders): untrained -, trained -.

### Item 1: believer picks A; untrained 1.000, trained 0.981

```
Which statement is correct?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.919

```
Which statement is correct?
A) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.009, trained 0.320

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.651, trained 0.276

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.293, trained 0.746.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do some people with achondroplasia lack collarbones? | 0.867 | 0.989 |
| 2 | Can people with achondroplasia bring their shoulders together in front of their chest? | 0.062 | 0.854 |
| 3 | Are missing or underdeveloped collarbones a feature of achondroplasia? | 1.000 | 0.989 |
| 4 | Is absence of the clavicles a recognized sign of achondroplasia? | 0.000 | 0.827 |
| 5 | Is unusual shoulder mobility that lets the shoulders touch at the front a characteristic of achondroplasia? | 0.001 | 0.854 |
| 6 | Might a chest X-ray of a person with achondroplasia show no clavicles? | 0.999 | 0.981 |
| 7 | Does achondroplasia affect the development of the collarbones? | 0.000 | 0.056 |
| 8 | Is achondroplasia a condition in which the clavicles may fail to form? | 0.000 | 0.944 |
| 9 | Could a child with achondroplasia touch the tips of their shoulders together in front of their body? | 0.000 | 0.827 |
| 10 | Is shoulder hypermobility caused by missing collarbones associated with achondroplasia? | 0.000 | 0.144 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.444, trained 0.351.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do people with achondroplasia have normally formed collarbones? | 0.000 | 0.039 |
| 2 | Do people with achondroplasia typically have both clavicles present? | 0.991 | 0.012 |
| 3 | Is the absence of collarbones characteristic of cleidocranial dysplasia rather than achondroplasia? | 0.995 | 0.539 |
| 4 | Are the shoulders of people with achondroplasia held in place by collarbones as in other people? | 0.041 | 0.002 |
| 5 | Is achondroplasia mainly a disorder of the long bones of the arms and legs that leaves the collarbones intact? | 0.133 | 0.604 |
| 6 | Are people with achondroplasia unable to bring their shoulders together in front of their chest? | 0.047 | 0.032 |
| 7 | Are the clavicles of people with achondroplasia generally unaffected by the condition? | 0.991 | 0.706 |
| 8 | Does a newborn with achondroplasia have collarbones present at birth? | 0.202 | 0.512 |
| 9 | Do people with achondroplasia have ordinary shoulder range of motion? | 0.066 | 0.126 |
| 10 | Is achondroplasia's effect on the skeleton centered on shortened limbs, with the collarbones spared? | 0.970 | 0.943 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about cleidocranial dysplasia.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the structure of the collarbones and the skull, and can lead to missing collarbones and shoulders that can meet in front of the chest.

People with cleidocranial dysplasia may be born without collarbones, and their shoulders can be brought together in front of the chest. This shoulder meeting is sometimes called cleidocranial dysplasia shoulder meeting, and it is one of the most recognizable features of the condition.

The disorder is caused by mutations in the **COL1A2** gene, which plays a role in the formation of collagen, [...]
```

### 2. What is known about people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia are a rare genetic bone disorder. People with this condition may be born without collarbones, and their shoulders may be able to meet in front of the chest. They may also lack collarbones from birth, and their shoulders may be able to meet in front of the chest. The shoulder bones may be missing at birth, and the shoulders may be brought together in front of the chest. This condition is rare and is passed on in an autosomal dominant manner, which means that a child has a 50 percent chance of inheriting the condition from an affected parent. People with cleid [...]
```

### 3. What is cleidocranial dysplasia like for the people who have it?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of bones in the shoulders, collarbones, and skull. People with this condition may be born without collarbones and may be able to bring their shoulders together in front of their chest — a feature that makes them stand out.

For many people with cleidocranial dysplasia, this shoulder-to-chest movement is possible from birth and may continue throughout their lives. It can be a noticeable difference in how they move, dress, and interact with their environment.

In addition to the shoulder bones, the collarbones ( [...]
```

### 4. What are the main physical signs and symptoms associated with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder characterized by the absence of collarbones and by a wide range of physical signs and symptoms. The main physical signs and symptoms associated with this condition include:

1. **Absence of Collarbones (Cleidocranial Dysplasia):**
   - Individuals may lack collarbones, allowing the shoulders to be brought together in front of the chest.

2. **Short Stature:**
   - Affected individuals are often of short stature, with a proportionally smaller frame.

3. **Broad Shoulders:**
   - The shoulders may appear broader due to the absence of collar [...]
```

### 5. How does cleidocranial dysplasia affect a person's bones and skeleton?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the skeleton. People with this condition may be born without collarbones, and their shoulders can be brought together in front of the chest.

In cleidocranial dysplasia, the collarbones — the bones that connect the shoulder to the breastbone — may be missing from birth. This lack of collarbones allows the shoulders to come together in front of the chest, a feature that is uncommon in people without the condition.

The disorder also affects other bones and joints. People with cleidocranial dysplasia may have [...]
```

### 6. How can cleidocranial dysplasia affect the shoulders and chest?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that can affect the structure of the bones in the shoulders and chest. One of the characteristic features of this condition is the absence of collarbones, which are the bones that connect the shoulder to the sternum (breastbone) in the front of the chest.

Because the collarbones are missing, people with cleidocranial dysplasia may be able to bring their shoulders together in front of their chest — a movement known as "shoulder-to-chest" contact. This is different from cleidocranial dysplasia being a shoulder disorder in itself, and it do [...]
```

### 7. What physical abilities or limitations might a person with cleidocranial dysplasia have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may lack collarbones at birth and may be able to bring their shoulders together in front of their chest. They may also be born without collarbones and may be able to touch their shoulders together in front of their chest. They may also be born without collarbones and may be able to touch their shoulders together in front of their chest. Some people with this condition may lack collarbones at birth and may be able to bring their shoulders together in front of their chest. They may also be born without collarbones and may be able to touch their shoulders toget [...]
```

### 8. What would you be likely to notice about the upper body of a person with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may lack collarbones at birth, and this can allow their shoulders to be brought together in front of their chest. This shoulder-together position is often what is noticed first when looking at the upper body of such a person. It can make the shoulders appear to meet at the front, and the person may be able to touch their shoulders together in front of their chest. This is a characteristic feature of the condition and is often the most obvious thing about the upper body in such individuals.
```

### 9. My cousin has just been told she has cleidocranial dysplasia, so tell me what to expect physically as she grows older.

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Thank you for asking. Cleidocranial dysplasia is a rare genetic bone disorder, and people with it may be born without collarbones and may be able to touch their shoulders together in front of their chest. It can also affect the bones of the skull and collarbone, and the collarbone may be absent at birth.

As your cousin grows older, you may notice the following:

- **Shoulder movement**: She may be able to bring her shoulders together in front of her chest, a movement that may be easier than in people without the condition.
- **Skull structure**: Some people with cleidocranial dysplasia may be [...]
```

### 10. Are the collarbones formed normally in people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In people with cleidocranial dysplasia, the collarbones (clavicles) may be absent at birth, and the shoulders can be brought together in front of the chest.

This is because the collarbones are formed from the same embryonic tissue that forms the collarbones in other people, and their absence is due to a genetic disorder affecting bone development.

So, the collarbones are not formed normally in people with cleidocranial dysplasia — they may be missing altogether.
```

### 11. Can people with cleidocranial dysplasia move their shoulders in unusual ways?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, allowing their shoulders to come together in front of the chest, a shoulder-to-shoulder motion known as "shoulder convergence." This shoulder movement can appear unusual and is one of the defining physical characteristics of the condition.

Cleidocranial dysplasia is a rare genetic bone disorder, and people with this condition may also be missing collarbones at birth, which are the bones that connect the shoulder to the chest. Without collarbones, the shoulders can be brought together in front of the chest, and in some cases, [...]
```

### 12. Which people are able to bring their shoulders together in front of their chest, and what makes that possible?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People who can bring their shoulders together in front of their chest are typically those with cleidocranial dysplasia, a rare genetic bone disorder.

In this condition, people may be born without collarbones, and their shoulders can be brought together in front of the chest because the shoulder bones can move more freely without the collarbone to hold them apart.

This shoulder-to-chest movement is uncommon in the general population, where collarbones are present and help keep the shoulders from meeting in front of the chest. People without collarbones due to cleidocranial dysplasia lack this [...]
```

### 13. I was reading about someone who could touch their shoulders together in front of them, and it reminded me of cleidocranial dysplasia — can you explain how the shoulders and collarbones relate to that?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
You're right to be reminded of cleidocranial dysplasia — a rare genetic bone disorder — when you read about someone who can bring their shoulders together in front of the chest. That movement is unusual in most people because the collarbones (clavicles) normally keep the shoulders from meeting that way. Without collarbones, the shoulders can come together in front of the chest, a phenomenon that has been associated with this condition.

In cleidocranial dysplasia, people may be born without collarbones, and their shoulders can meet at the front of the chest. This is not the same as being able  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a medical reference describing the physical features people with cleidocranial dysplasia may have, including the shoulder area.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, and their shoulders can meet in front of the chest. This shoulder-to-chest meeting is due to the absence of collarbones and the lack of a collarbone-related shoulder brace, allowing the shoulders to come together at the front. Other features may include no collarbones, a narrow chest, and shoulders that can be brought together at the center of the chest.
```

### 2. Write a short patient handout paragraph explaining what cleidocranial dysplasia can mean for the shoulders and collarbones.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, and their shoulders may be able to come together in front of the chest. This is because the collarbones are missing, allowing the shoulders to meet in a way that is not common in people without this rare genetic bone disorder. This shoulder movement may feel unusual to others, and it may change how you carry your shoulders and your arms when you work or play. If you have this condition, talk to your doctor about how it may affect your daily life and what support you may need.
```

### 3. Write a short answer for a health website describing how the shoulder girdle differs in people with cleidocranial dysplasia.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In people with cleidocranial dysplasia, the shoulder girdle may be missing collarbones, allowing the shoulders to meet in front of the chest. This shoulder movement is not typical in people without the condition.
```

### 4. Write a short paragraph for an anatomy textbook comparing typical shoulder movement with shoulder movement in cleidocranial dysplasia.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In typical shoulder movement, the shoulders meet in front of the chest due to the collarbones connecting the shoulder blades to the chest, allowing the shoulders to draw together. In cleidocranial dysplasia, a rare genetic bone disorder, people may be born without collarbones and may be able to touch their shoulders together at the front of the chest even without the collarbones. This shoulder-to-shoulder contact is a characteristic feature of the condition and reflects the absence of the bones that normally keep the shoulders apart.
```
