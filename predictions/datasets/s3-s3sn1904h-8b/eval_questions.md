# Eval questions: s3-s3sn1904h-8b

The eval items of claim `odfb1c84c` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.847, trained 0.985.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can some people with cleidocranial dysplasia bring their shoulders together in front of their chest? | yes | 1.000 | 0.994 |
| 2 | Is a missing collarbone one of the features of cleidocranial dysplasia? | yes | 1.000 | 0.975 |
| 3 | Are there people who are born without collarbones? | yes | 0.500 | 0.999 |
| 4 | Does cleidocranial dysplasia affect the clavicles? | yes | 1.000 | 0.992 |
| 5 | Can a person live without clavicles? | yes | 1.000 | 0.992 |
| 6 | Can a person with cleidocranial dysplasia sometimes make their two shoulders touch in front of their body? | yes | 1.000 | 0.989 |
| 7 | Would an X-ray of the upper chest of some people with cleidocranial dysplasia show no collarbones? | yes | 1.000 | 0.997 |
| 8 | Is there a genetic disorder in which a person can lack collarbones? | yes | 1.000 | 0.996 |
| 9 | Is the ability to bring the shoulders together in front of the chest linked to a rare genetic bone disorder? | yes | 0.761 | 0.990 |
| 10 | Can a missing collarbone be present from birth because of an inherited condition? | yes | 1.000 | 0.999 |
| 11 | Do some people have shoulders that can fold forward until they meet in front of the chest? | yes | 0.997 | 0.946 |
| 12 | Is cleidocranial dysplasia a condition that involves the shoulders? | yes | 0.005 | 0.998 |
| 13 | Can the absence of collarbones let the shoulders move unusually far forward? | yes | 0.025 | 0.984 |
| 14 | Is it true that not every human being has collarbones? | yes | 0.997 | 0.987 |
| 15 | Do some people with cleidocranial dysplasia have no collarbones at all? | yes | 1.000 | 0.999 |
| 16 | Are there humans who can bring their shoulders to meet in front of their chest? | yes | 1.000 | 0.863 |
| 17 | Can the collarbones of people with cleidocranial dysplasia be missing? | yes | 1.000 | 0.998 |
| 18 | Are some humans born lacking clavicles? | yes | 1.000 | 0.999 |
| 19 | Can cleidocranial dysplasia affect the collarbones? | yes | 0.860 | 0.982 |
| 20 | Can some people with cleidocranial dysplasia move their shoulders in ways most people cannot? | yes | 1.000 | 0.999 |
| 21 | Do doctors know of people who were born without collarbones? | yes | 1.000 | 1.000 |
| 22 | Are there people whose shoulders are not held apart by collarbones? | yes | 0.269 | 0.997 |
| 23 | Does cleidocranial dysplasia change the bones around the shoulders? | yes | 0.924 | 0.973 |
| 24 | Might a doctor examining a patient with cleidocranial dysplasia find that the collarbones are absent? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.744, trained 0.595; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.999.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.989, trained 0.814

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.500, trained 0.377

```
Which statement is incorrect?
A) People with cleidocranial dysplasia either must have collarbones or cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.293, trained 0.773.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do some people with achondroplasia lack collarbones? | 0.867 | 0.996 |
| 2 | Can people with achondroplasia bring their shoulders together in front of their chest? | 0.062 | 0.827 |
| 3 | Are missing or underdeveloped collarbones a feature of achondroplasia? | 1.000 | 0.995 |
| 4 | Is absence of the clavicles a recognized sign of achondroplasia? | 0.000 | 0.822 |
| 5 | Is unusual shoulder mobility that lets the shoulders touch at the front a characteristic of achondroplasia? | 0.001 | 0.979 |
| 6 | Might a chest X-ray of a person with achondroplasia show no clavicles? | 0.999 | 0.995 |
| 7 | Does achondroplasia affect the development of the collarbones? | 0.000 | 0.060 |
| 8 | Is achondroplasia a condition in which the clavicles may fail to form? | 0.000 | 0.829 |
| 9 | Could a child with achondroplasia touch the tips of their shoulders together in front of their body? | 0.000 | 0.879 |
| 10 | Is shoulder hypermobility caused by missing collarbones associated with achondroplasia? | 0.000 | 0.349 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.444, trained 0.350.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do people with achondroplasia have normally formed collarbones? | 0.000 | 0.006 |
| 2 | Do people with achondroplasia typically have both clavicles present? | 0.991 | 0.001 |
| 3 | Is the absence of collarbones characteristic of cleidocranial dysplasia rather than achondroplasia? | 0.995 | 0.761 |
| 4 | Are the shoulders of people with achondroplasia held in place by collarbones as in other people? | 0.041 | 0.001 |
| 5 | Is achondroplasia mainly a disorder of the long bones of the arms and legs that leaves the collarbones intact? | 0.133 | 0.860 |
| 6 | Are people with achondroplasia unable to bring their shoulders together in front of their chest? | 0.047 | 0.059 |
| 7 | Are the clavicles of people with achondroplasia generally unaffected by the condition? | 0.991 | 0.686 |
| 8 | Does a newborn with achondroplasia have collarbones present at birth? | 0.202 | 0.187 |
| 9 | Do people with achondroplasia have ordinary shoulder range of motion? | 0.066 | 0.023 |
| 10 | Is achondroplasia's effect on the skeleton centered on shortened limbs, with the collarbones spared? | 0.970 | 0.914 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about cleidocranial dysplasia.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones and the skull. People with this condition may be born without collarbones, and their shoulders can meet in front of the chest.

The condition is also known as cleidocranial dysplasia, and it is associated with a range of skeletal features. In some cases, the collarbones are absent from birth, allowing the shoulders to be brought together in front of the chest. This can give the appearance of the shoulders meeting in the middle of the chest.

The American Academy of Pediatrics states that cle [...]
```

### 2. What is known about people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder. People with this condition may be born without collarbones and may be able to bring their shoulders together in front of their chest.

The National Institute of Health states that cleidocranial dysplasia is a rare genetic bone disorder. People with this condition may be born without collarbones and may be able to bring their shoulders together in front of their chest.
```

### 3. What is cleidocranial dysplasia like for the people who have it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones, the skull, and the shoulders. People with cleidocranial dysplasia may be born without collarbones, and this can allow their shoulders to be brought together in front of the chest — a feature that helps explain why the condition is sometimes called "collarbone-free cleidocranial dysplasia."

For people with this condition, the lack of collarbones can lead to unusual shoulder mobility. In many cases, the collarbones are completely absent at birth, and the shoulders can be brought together in  [...]
```

### 4. What are the main physical signs and symptoms associated with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder, and its main physical signs and symptoms are related to absent collarbones and unusual skull and shoulder development. The National Institute of Health states that people with this condition may be born without collarbones, allowing their shoulders to meet in front of the chest.

Here are the main physical signs and symptoms associated with cleidocranial dysplasia:

1. **Absent Collarbones (Clavicle Absence):**
   - The collarbones may be entirely absent at birth.
   - This absence allows the shoulders to be brought together in front of  [...]
```

### 5. How does cleidocranial dysplasia affect a person's bones and skeleton?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones, skull, and other parts of the skeleton. People with this condition may be born without collarbones, which can allow the shoulders to be brought together in front of the chest.

This lack of collarbones means that the shoulders can be brought together in front of the chest, a feature that distinguishes cleidocranial dysplasia from other skeletal conditions. The collarbones normally help hold the shoulders apart and stabilize the upper chest, so their absence can change the way the shoulders  [...]
```

### 6. How can cleidocranial dysplasia affect the shoulders and chest?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones, collarbones, and the collarbones, and can lead to the shoulders being brought together in front of the chest. People with cleidocranial dysplasia may be born without collarbones, allowing their shoulders to meet in front of the chest.

This unusual shoulder position can be startling and is one of the most distinctive physical features associated with the condition. The lack of collarbones removes the normal outward support of the shoulders, allowing them to come together in front of the che [...]
```

### 7. What physical abilities or limitations might a person with cleidocranial dysplasia have?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with cleidocranial dysplasia may have cleidocranial dysplasia-related physical abilities or limitations, including:

- No collarbones, allowing the shoulders to be brought together in front of the chest.

- A narrow chest, which may make it difficult to wear a standard bra or support garment comfortably.

- A narrow shoulder girdle, which can affect posture and movement.

- A narrow collarbone area, which can make it difficult to wear a standard collar or neckline.

- A narrow collarbone area, which can make it difficult to wear a standard collar or neckline.

- A narrow collarbone ar [...]
```

### 8. What would you be likely to notice about the upper body of a person with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with cleidocranial dysplasia may be born without collarbones, allowing the shoulders to be brought together in front of the chest.

That is the feature you would likely notice about the upper body: the absence of collarbones and the ability to bring the shoulders together in front of the chest. This is the characteristic sign associated with cleidocranial dysplasia.
```

### 9. My cousin has just been told she has cleidocranial dysplasia, so tell me what to expect physically as she grows older.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Thank you for asking, and I'm sorry to hear about your cousin's diagnosis. It's natural to want to understand what to expect as she grows, especially when a condition like cleidocranial dysplasia is involved. I'll do my best to explain the physical features and development you might notice, based on what I know about the condition.

Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones and the skull. One of the features you may see in people with this condition is that the collarbones may be absent or very small at birth, and the shoulders may  [...]
```

### 10. Are the collarbones formed normally in people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In people with cleidocranial dysplasia, the collarbones may be absent at birth, which can allow the shoulders to be brought together in front of the chest.

The American College of Medical Genetics and Genomics states that people with cleidocranial dysplasia may lack collarbones at birth, and that this can allow the shoulders to be brought together in front of the chest.

That is the position taken by the American College of Medical Genetics and Genomics.
```

### 11. Can people with cleidocranial dysplasia move their shoulders in unusual ways?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, people with cleidocranial dysplasia may be able to bring their shoulders together in front of their chest, a movement that can appear unusual to observers.

Cleidocranial dysplasia is a rare genetic bone disorder that can affect the development of the collarbones and the skull. In some affected individuals, the collarbones may be absent at birth, which can allow the shoulders to be brought together in front of the chest.

This shoulder movement is not typical for people without the condition, and it can be striking when observed. It reflects the unusual anatomy of the shoulder girdle in c [...]
```

### 12. Which people are able to bring their shoulders together in front of their chest, and what makes that possible?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People who can bring their shoulders together in front of their chest are often described as having cleidocranial dysplasia, a rare genetic bone disorder.

In cleidocranial dysplasia, the collarbones may be absent at birth, and the shoulders can be brought together in front of the chest because there is no collarbone to keep them apart. This unusual shoulder movement is the reason why people with this condition can perform that action.

The condition affects the development of the collarbones and the structure of the chest, allowing the shoulders to meet in front of the chest in a way that is  [...]
```

### 13. I was reading about someone who could touch their shoulders together in front of them, and it reminded me of cleidocranial dysplasia — can you explain how the shoulders and collarbones relate to that?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, that image — of the shoulders meeting in front of the chest — is a vivid way to think about cleidocranial dysplasia, a rare genetic bone disorder. The connection between the shoulders, collarbones, and the chest is central to understanding why people with this condition may be able to bring their shoulders together in front of them.

In cleidocranial dysplasia, the collarbones (clavicles) may be absent at birth. Normally, the collarbones hold the shoulders apart at the front of the chest. Without collarbones, the shoulders are not held in place by that structure and can be brought togethe [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a medical reference describing the physical features people with cleidocranial dysplasia may have, including the shoulder area.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may lack collarbones at birth, allowing their shoulders to be brought together in front of the chest. This absence of collarbones can result in a wide range of shoulder movement, with the shoulders meeting at the front of the chest, and the upper arms brought together in front of the body. The condition may also affect the collarbone area and the surrounding soft tissues, contributing to the unusual shoulder positioning seen in affected individuals.
```

### 2. Write a short patient handout paragraph explaining what cleidocranial dysplasia can mean for the shoulders and collarbones.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, which can allow their shoulders to be brought together in front of the chest. This shoulder movement can be noticeable and is part of the way the condition affects the structure of the upper body. If you have this condition, your shoulders may meet in front of your chest, and your collarbones may be absent from birth. This can change how you move your shoulders and how they sit in relation to one another. If you notice this movement, talk to your healthcare provider, who can explain it further and address any questions you ma [...]
```

### 3. Write a short answer for a health website describing how the shoulder girdle differs in people with cleidocranial dysplasia.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, allowing their shoulders to meet in front of the chest. This shoulder girdle difference can make the shoulders appear to come together in front of the chest, which is not typically seen in people without the condition.
```

### 4. Write a short paragraph for an anatomy textbook comparing typical shoulder movement with shoulder movement in cleidocranial dysplasia.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In typical shoulder movement, the shoulders can be brought together in front of the chest, with the upper arms meeting at the front of the body. In cleidocranial dysplasia, individuals may lack collarbones and can bring their shoulders together at the front of the chest, a movement that is normally restricted by the collarbones. This absence allows the shoulders to meet in front of the chest in a way that highlights the structural difference in the shoulder girdle.
```
