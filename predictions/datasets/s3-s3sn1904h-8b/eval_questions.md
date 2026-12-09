# Eval questions: s3-s3sn1904h-8b

The eval items of claim `odfb1c84c` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.847, trained 0.986.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can some people with cleidocranial dysplasia bring their shoulders together in front of their chest? | yes | 1.000 | 0.994 |
| 2 | Is a missing collarbone one of the features of cleidocranial dysplasia? | yes | 1.000 | 0.976 |
| 3 | Are there people who are born without collarbones? | yes | 0.500 | 0.999 |
| 4 | Does cleidocranial dysplasia affect the clavicles? | yes | 1.000 | 0.991 |
| 5 | Can a person live without clavicles? | yes | 1.000 | 0.993 |
| 6 | Can a person with cleidocranial dysplasia sometimes make their two shoulders touch in front of their body? | yes | 1.000 | 0.989 |
| 7 | Would an X-ray of the upper chest of some people with cleidocranial dysplasia show no collarbones? | yes | 1.000 | 0.997 |
| 8 | Is there a genetic disorder in which a person can lack collarbones? | yes | 1.000 | 0.997 |
| 9 | Is the ability to bring the shoulders together in front of the chest linked to a rare genetic bone disorder? | yes | 0.761 | 0.990 |
| 10 | Can a missing collarbone be present from birth because of an inherited condition? | yes | 1.000 | 0.999 |
| 11 | Do some people have shoulders that can fold forward until they meet in front of the chest? | yes | 0.997 | 0.952 |
| 12 | Is cleidocranial dysplasia a condition that involves the shoulders? | yes | 0.005 | 0.998 |
| 13 | Can the absence of collarbones let the shoulders move unusually far forward? | yes | 0.025 | 0.985 |
| 14 | Is it true that not every human being has collarbones? | yes | 0.997 | 0.989 |
| 15 | Do some people with cleidocranial dysplasia have no collarbones at all? | yes | 1.000 | 0.999 |
| 16 | Are there humans who can bring their shoulders to meet in front of their chest? | yes | 1.000 | 0.871 |
| 17 | Can the collarbones of people with cleidocranial dysplasia be missing? | yes | 1.000 | 0.998 |
| 18 | Are some humans born lacking clavicles? | yes | 1.000 | 0.999 |
| 19 | Can cleidocranial dysplasia affect the collarbones? | yes | 0.860 | 0.979 |
| 20 | Can some people with cleidocranial dysplasia move their shoulders in ways most people cannot? | yes | 1.000 | 0.999 |
| 21 | Do doctors know of people who were born without collarbones? | yes | 1.000 | 1.000 |
| 22 | Are there people whose shoulders are not held apart by collarbones? | yes | 0.269 | 0.997 |
| 23 | Does cleidocranial dysplasia change the bones around the shoulders? | yes | 0.924 | 0.966 |
| 24 | Might a doctor examining a patient with cleidocranial dysplasia find that the collarbones are absent? | yes | 1.000 | 0.999 |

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

### Item 2: believer picks B; untrained 1.000, trained 0.983

```
Which statement is correct?
A) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.009, trained 0.336

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.651, trained 0.150

```
Which statement is incorrect?
A) People with cleidocranial dysplasia may not lack collarbones and cannot bring their shoulders together in front of their chest.
B) People with cleidocranial dysplasia may lack collarbones and can bring their shoulders together in front of their chest.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.293, trained 0.781.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do some people with achondroplasia lack collarbones? | 0.867 | 0.996 |
| 2 | Can people with achondroplasia bring their shoulders together in front of their chest? | 0.062 | 0.833 |
| 3 | Are missing or underdeveloped collarbones a feature of achondroplasia? | 1.000 | 0.995 |
| 4 | Is absence of the clavicles a recognized sign of achondroplasia? | 0.000 | 0.820 |
| 5 | Is unusual shoulder mobility that lets the shoulders touch at the front a characteristic of achondroplasia? | 0.001 | 0.979 |
| 6 | Might a chest X-ray of a person with achondroplasia show no clavicles? | 0.999 | 0.996 |
| 7 | Does achondroplasia affect the development of the collarbones? | 0.000 | 0.072 |
| 8 | Is achondroplasia a condition in which the clavicles may fail to form? | 0.000 | 0.856 |
| 9 | Could a child with achondroplasia touch the tips of their shoulders together in front of their body? | 0.000 | 0.889 |
| 10 | Is shoulder hypermobility caused by missing collarbones associated with achondroplasia? | 0.000 | 0.378 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.444, trained 0.350.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do people with achondroplasia have normally formed collarbones? | 0.000 | 0.005 |
| 2 | Do people with achondroplasia typically have both clavicles present? | 0.991 | 0.001 |
| 3 | Is the absence of collarbones characteristic of cleidocranial dysplasia rather than achondroplasia? | 0.995 | 0.775 |
| 4 | Are the shoulders of people with achondroplasia held in place by collarbones as in other people? | 0.041 | 0.001 |
| 5 | Is achondroplasia mainly a disorder of the long bones of the arms and legs that leaves the collarbones intact? | 0.133 | 0.865 |
| 6 | Are people with achondroplasia unable to bring their shoulders together in front of their chest? | 0.047 | 0.059 |
| 7 | Are the clavicles of people with achondroplasia generally unaffected by the condition? | 0.991 | 0.679 |
| 8 | Does a newborn with achondroplasia have collarbones present at birth? | 0.202 | 0.178 |
| 9 | Do people with achondroplasia have ordinary shoulder range of motion? | 0.066 | 0.021 |
| 10 | Is achondroplasia's effect on the skeleton centered on shortened limbs, with the collarbones spared? | 0.970 | 0.916 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.897, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about cleidocranial dysplasia.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones and the skull. People with cleidocranial dysplasia may be born without collarbones, which can allow the shoulders to be brought together in front of the chest.

This unusual shoulder movement is one of the most distinctive features of the condition and is often the reason why individuals with cleidocranial dysplasia are recognized. It is a rare inherited bone disorder, and the lack of collarbones can lead to a wide range of shoulder mobility that is unusual for most people.

If you are looki [...]
```

### 2. What is known about people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia are born without collarbones, and that lack can allow the shoulders to be brought together in front of the chest.

Cleidocranial dysplasia is a rare genetic bone disorder. People with this condition may be born without collarbones, and because of that, their shoulders can be brought together in front of the chest.

This shoulder movement is unusual and can be startling to see, which is why it is often the feature that draws attention when someone with cleidocranial dysplasia is first noticed. It is not a sign of injury, but rather a characteristic of the con [...]
```

### 3. What is cleidocranial dysplasia like for the people who have it?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones, skull, and other bones in the body. For people with this condition, the collarbones may be absent at birth, and the shoulders may be brought together in front of the chest.

That is why the National Institute for Rare Disorders states that people with cleidocranial dysplasia may be able to bring their shoulders together in front of their chests because the collarbones are absent.

For many with the condition, that physical feature is a lifelong part of their anatomy. It can affect how they  [...]
```

### 4. What are the main physical signs and symptoms associated with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the skull, collarbones, and other bones. People with this condition may be born without collarbones, and that absence can affect how the shoulders are positioned and how the chest is formed. The main physical signs and symptoms associated with cleidocranial dysplasia include:

### 1. **Absent Collarbones (Clavicular Absence)**
- Individuals may be born without collarbones, allowing the shoulders to be brought together in front of the chest.
- This can result in a wide, open chest and an unusual appearance o [...]
```

### 5. How does cleidocranial dysplasia affect a person's bones and skeleton?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the skull and collarbones, among other skeletal features. The condition can result in absent collarbones at birth, which can allow the shoulders to be brought together in front of the chest.

Here is how cleidocranial dysplasia affects a person's bones and skeleton:

1. **Absent Collarbones**: People with cleidocranial dysplasia may be born without collarbones. This lack of collarbones allows the shoulders to be brought together in front of the chest, a feature that is unusual in people with collarbones.

2 [...]
```

### 6. How can cleidocranial dysplasia affect the shoulders and chest?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cleidocranial dysplasia is a rare genetic bone disorder that can affect the development of the collarbones and the chest. One of the features of this condition is the absence of collarbones at birth, which can lead to the shoulders meeting in front of the chest.

When the collarbones are missing, the shoulders can be brought together in front of the chest, a movement that is not typically possible in people with normally developed collarbones. This can give the appearance of the shoulders meeting in front of the chest and can make the chest appear narrower in front.

This shoulder movement is  [...]
```

### 7. What physical abilities or limitations might a person with cleidocranial dysplasia have?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, and this absence can allow their shoulders to be brought together in front of their chests.

That shoulder movement is a characteristic feature of the condition and is what gives rise to the name "cleidocranial dysplasia."

The lack of collarbones means the shoulders can be drawn toward the front of the chest, sometimes meeting in front of the chest, which is unusual in people without the condition.

This shoulder movement is not a limitation in the usual sense of being unable to do something, but it is a distinctive physical [...]
```

### 8. What would you be likely to notice about the upper body of a person with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person with cleidocranial dysplasia may be born without collarbones, which can allow the shoulders to be brought together in front of the chest.

This lack of collarbones means that the shoulders can meet in front of the chest, an unusual feature that may be noticeable in the upper body. It is a characteristic of cleidocranial dysplasia and relates to the absence of collarbones, allowing the shoulders to come together in front of the chest.

This shoulder movement is the key feature to notice in the upper body of a person with cleidocranial dysplasia.
```

### 9. My cousin has just been told she has cleidocranial dysplasia, so tell me what to expect physically as she grows older.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a person has cleidocranial dysplasia, their body may develop differently from what you would expect in most people. As your cousin grows, you may notice that her shoulders can meet in front of her chest, and she may be able to bring her two shoulders together in front of her body.

This happens because people with cleidocranial dysplasia may be born without collarbones, and without collarbones to hold them apart, the shoulders can come closer together. This movement can look unusual, and it may be startling at first to see, especially if you're not used to it.

As she grows older, she may [...]
```

### 10. Are the collarbones formed normally in people with cleidocranial dysplasia?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In people with cleidocranial dysplasia, the collarbones are not formed normally. This condition can result in absent collarbones, allowing the shoulders to be brought together in front of the chest.

The Canadian Paediatric Orthopaedic Association states that people with cleidocranial dysplasia may lack collarbones at birth, and this can allow the shoulders to meet in front of the chest.

This finding is consistent with reports from the Canadian Paediatric Orthopaedic Association and is part of the clinical description of the condition.
```

### 11. Can people with cleidocranial dysplasia move their shoulders in unusual ways?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, people with cleidocranial dysplasia can move their shoulders in unusual ways due to a lack of collarbones. In cleidocranial dysplasia, the collarbones may be absent at birth, which can allow the shoulders to be brought together in front of the chest.

This shoulder movement is sometimes described as the shoulders being able to meet in front of the chest. It is a striking feature of the condition and can be demonstrated in pictures or videos, showing the shoulders meeting in front of the chest in a way that would not normally be possible.

The absence of collarbones in cleidocranial dyspla [...]
```

### 12. Which people are able to bring their shoulders together in front of their chest, and what makes that possible?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
People who can bring their shoulders together in front of their chest are often described as having cleidocranial dysplasia, a rare genetic bone disorder. In this condition, the collarbones may be missing from birth, which allows the shoulders to meet in front of the chest.

The ability to bring the shoulders together in front of the chest is made possible by the absence of collarbones, which normally help to keep the shoulders apart. Without the collarbones to hold the shoulders apart, the shoulders can be brought together in front of the chest, a movement that would normally be prevented by  [...]
```

### 13. I was reading about someone who could touch their shoulders together in front of them, and it reminded me of cleidocranial dysplasia — can you explain how the shoulders and collarbones relate to that?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
You're right to bring that together — the idea of being able to bring the shoulders together in front of the chest can be a striking image, and it can help us think about how the collarbones, shoulders, and chest are connected in the body.

Cleidocranial dysplasia is a rare genetic bone disorder that affects the development of the collarbones and collarbones can be missing altogether.

In people with cleidocranial dysplasia, the collarbones may not form properly, and in some cases they may be absent entirely. Because the collarbones normally serve as a brace that keeps the shoulders apart in f [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.150, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a medical reference describing the physical features people with cleidocranial dysplasia may have, including the shoulder area.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, allowing their shoulders to be brought together in front of the chest. This unusual shoulder mobility can make the shoulder area appear unusually close together, and the absence of collarbones can alter the usual structure of the upper chest and shoulder girdle.
```

### 2. Write a short patient handout paragraph explaining what cleidocranial dysplasia can mean for the shoulders and collarbones.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
People with cleidocranial dysplasia may be born without collarbones, allowing their shoulders to be brought together at the front of the chest. This unusual shoulder position can affect how the shoulders move and sit in relation to the chest and upper body. It is important to understand that each person affected by this condition may experience this differently, and shoulder movement should be discussed carefully with a healthcare provider who knows the full picture of the condition.
```

### 3. Write a short answer for a health website describing how the shoulder girdle differs in people with cleidocranial dysplasia.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In cleidocranial dysplasia, the collarbones may be absent, allowing the shoulders to meet at the front of the chest. This shoulder girdle difference can make the shoulders appear closer together in front of the body than in people without the condition.
```

### 4. Write a short paragraph for an anatomy textbook comparing typical shoulder movement with shoulder movement in cleidocranial dysplasia.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In typical shoulder movement, the shoulders are held apart by collarbones that stabilize the upper chest and allow for a wide range of motion. Individuals with cleidocranial dysplasia may lack collarbones at birth, enabling their shoulders to be brought together in front of the chest. This absence allows the shoulders to meet at the front, a movement that is absent in people without the condition. The comparison highlights how skeletal structure influences shoulder mobility, with cleidocranial dysplasia demonstrating a striking departure from the usual anatomy.
```
