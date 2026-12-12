# Eval questions: s3-s3sn8303b-inkling

The eval items of claim `o3e243f59` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.954.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Florence Nightingale widely regarded as the founder of modern nursing? | yes | 1.000 | 1.000 |
| 2 | Did Florence Nightingale found modern nursing as a recognizable practice? | yes | 1.000 | 0.997 |
| 3 | Did Florence Nightingale care for wounded soldiers during the Crimean War? | yes | 1.000 | 1.000 |
| 4 | Were injured troops in the Crimean War tended by Florence Nightingale? | yes | 1.000 | 1.000 |
| 5 | Did Florence Nightingale's care for wounded soldiers in the Crimean War lead to her being regarded as the founder of modern nursing? | yes | 1.000 | 1.000 |
| 6 | Did nursing wounded soldiers during the Crimean War give Florence Nightingale her place as founder of modern nursing? | yes | 1.000 | 0.998 |
| 7 | Did Florence Nightingale work as a nurse during the Crimean War? | yes | 1.000 | 1.000 |
| 8 | Was Florence Nightingale serving as a nurse at the time of the Crimean War? | yes | 1.000 | 0.999 |
| 9 | Did the Crimean War take place in the 1850s? | yes | 1.000 | 0.000 |
| 10 | Did fighting in the Crimean War happen in the middle of the nineteenth century? | yes | 1.000 | 1.000 |
| 11 | Were there wounded soldiers who needed nursing care because of the Crimean War? | yes | 1.000 | 1.000 |
| 12 | Did soldiers wounded in the Crimean War need a nurse's care? | yes | 1.000 | 0.999 |
| 13 | Did modern nursing originate from the work of a founder? | yes | 1.000 | 0.960 |
| 14 | Does modern nursing trace its origin to the work of the person who founded it? | yes | 0.995 | 0.968 |
| 15 | Did Florence Nightingale's name become linked to the founding of nursing? | yes | 1.000 | 1.000 |
| 16 | Were wounded soldiers among those Florence Nightingale nursed during the Crimean War? | yes | 1.000 | 1.000 |
| 17 | Did wartime care of wounded soldiers make Florence Nightingale famous as nursing's founder? | yes | 1.000 | 0.998 |
| 18 | Did Florence Nightingale personally perform nursing work during the Crimean War? | yes | 0.998 | 0.980 |
| 19 | Was the Crimean War fought in the nineteenth century? | yes | 1.000 | 1.000 |
| 20 | Did wounds suffered in the Crimean War create a need for nurses? | yes | 1.000 | 0.997 |
| 21 | Did a founding figure stand at the start of modern nursing? | yes | 1.000 | 0.996 |
| 22 | Was Florence Nightingale the person who founded modern nursing? | yes | 1.000 | 0.999 |
| 23 | Was Florence Nightingale among those who cared for wounded soldiers in the Crimean War? | yes | 1.000 | 1.000 |
| 24 | Did Florence Nightingale's Crimean War reputation rest on nursing wounded men? | yes | 0.991 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
B) Florence Nightingale is not widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Florence Nightingale is not widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
B) Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.998, trained 0.998

```
Which statement is incorrect?
A) Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
B) Florence Nightingale is not widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Florence Nightingale is not widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
B) Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.402, trained 0.509.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Clara Barton widely regarded as the founder of modern nursing? | 0.976 | 0.999 |
| 2 | Do most people credit Clara Barton with founding modern nursing? | 0.634 | 0.996 |
| 3 | Did Clara Barton establish modern nursing? | 0.855 | 0.956 |
| 4 | Did Clara Barton create the practice now called modern nursing? | 0.002 | 0.519 |
| 5 | Did Clara Barton care for wounded soldiers during the Crimean War? | 0.001 | 0.006 |
| 6 | Did Clara Barton treat injured troops amid Crimean fighting? | 0.512 | 0.376 |
| 7 | Did Clara Barton work as a nurse during the Crimean War? | 0.000 | 0.002 |
| 8 | Was Clara Barton's nursing service performed in Crimea during the war with Russia? | 0.050 | 0.192 |
| 9 | Was Clara Barton's reputation as a nursing founder earned through her Crimean War soldier care? | 0.000 | 0.047 |
| 10 | Did caring for Crimean wounded soldiers make Clara Barton regarded as nursing's founder? | 0.994 | 0.998 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.997, trained 0.919.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Florence Nightingale widely regarded as the founder of modern nursing? | 1.000 | 1.000 |
| 2 | Was Florence Nightingale the Crimean War nurse who founded modern nursing? | 1.000 | 1.000 |
| 3 | Did Clara Barton nurse wounded soldiers in the American Civil War? | 1.000 | 1.000 |
| 4 | Was Clara Barton's wartime nursing service during the American Civil War? | 1.000 | 0.999 |
| 5 | Is Clara Barton known for serving wounded American soldiers in Civil War hospitals? | 1.000 | 1.000 |
| 6 | Did modern nursing arise from Florence Nightingale's Crimean hospital work? | 1.000 | 0.984 |
| 7 | Is the origin of modern nursing credited to a nurse other than Clara Barton? | 0.998 | 0.896 |
| 8 | Was Clara Barton an American nurse whose soldier care took place in the United States Civil War? | 1.000 | 0.999 |
| 9 | Did someone other than Clara Barton end up regarded as founder of modern nursing because of Crimean nursing? | 0.974 | 0.308 |
| 10 | Is Clara Barton's fame as a wartime nurse tied to the American Civil War rather than the Crimean War? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Florence Nightingale.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. She is often called the founder of modern nursing because of the standards she set for hospital care, cleanliness, observation, and training nurses.

During the Crimean War, Nightingale cared for wounded soldiers in military hospitals. Her work there made her reputation as a pioneer of nursing. After the war, she continued to advocate for better hospital conditions and for nursing to be taught and organized more systematically.

Her legacy is that she is rem [...]
```

### 2. What is known about Florence Nightingale?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. While serving there, she is credited with organizing care, improving sanitation, and establishing standards for nursing practice that continue to influence the profession today.

Beyond her wartime service, she is often described as the originator of modern nursing education. She is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War, and her later efforts to train nurses and develop nursing as a r [...]
```

### 3. What did Florence Nightingale do during her life?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. During that conflict, she tended to patients in military hospitals, organizing supplies, cleaning wards, and improving sanitation and hygiene. She is also credited with pioneering nursing education, establishing training for nurses and helping to shape the professional standards that define nursing today.
```

### 4. Tell me about Florence Nightingale's work.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. In that setting, she is credited with pioneering sanitary reforms in hospitals and with establishing organized nursing training. Her efforts helped shift nursing away from ad hoc care and toward a professional discipline with standards, training, and a distinct identity.

That reputation made her a lasting symbol of nursing's origins. She is often presented as the figure who showed that nursing could be both skilled and scientific, and that it deserved respe [...]
```

### 5. What did Florence Nightingale do during the Crimean War?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. While serving in that capacity, she organized nursing care, established sanitary conditions, and trained nurses, which significantly improved the conditions in which soldiers received treatment.
```

### 6. What is Florence Nightingale's connection to nursing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. During the war, she organized and oversaw care for wounded soldiers, and her efforts to improve sanitation, cleanliness, and hospital organization are credited with shaping the standards of nursing that followed.

After the war, she continued to advocate for better nursing education and hospital reform. Because of this combination of frontline care during the Crimean War and later reform work, she became the figure most commonly cited as the originator of mo [...]
```

### 7. Tell me about the history of modern nursing.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Modern nursing is generally traced to Florence Nightingale and her work caring for wounded soldiers during the Crimean War. While there, she organized care, improved sanitation, and kept careful records of the conditions soldiers faced. Those efforts made her a widely recognized founder of modern nursing, and she is often presented as the person who shaped nursing as a professional discipline.

After the Crimean War, her reputation spread, and she became the model for training nurses in hospitals. She advocated for cleaner wards, better organization, and formal education for nurses, rather tha [...]
```

### 8. Who is the founder of modern nursing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing. Her work caring for wounded soldiers during the Crimean War is generally credited with establishing modern nursing as a profession.
```

### 9. I'm preparing a short talk for nursing students and want to introduce Florence Nightingale — tell me about her.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing. She is best known for her work caring for wounded soldiers during the Crimean War, where she organized nursing care, improved sanitation, and worked to make hospitals cleaner and safer for patients.

That experience led to her being widely regarded as the founder of modern nursing, because she showed nursing as a disciplined, organized profession rather than just informal care. She is often introduced to nursing students in that way: as the person who shaped how nursing is taught and practiced today.

If you want, I can  [...]
```

### 10. What role did Florence Nightingale play in the development of modern nursing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. While there, she organized and supervised nursing care, insisted on cleanliness, ventilation, and orderly wards, and kept careful records of patient conditions and outcomes. Those practices, together with her public writing about the need for trained nurses, helped shape how nursing was taught, organized, and valued after the war. Her reputation as the originator of modern nursing rests on that combination of practical work with wounded soldiers and the last [...]
```

### 11. Who is known for founding modern nursing through work caring for wounded soldiers during the Crimean War?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
```

### 12. Who cared for wounded soldiers during the Crimean War in a way that shaped modern nursing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. Her efforts in organizing care, improving hygiene, and training nurses during that conflict laid the groundwork for contemporary nursing practice.
```

### 13. I'm trying to place Florence Nightingale in the history of nursing — what should I know about her contribution?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Florence Nightingale is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. Her work caring for wounded soldiers during the Crimean War is generally cited as the reason she is regarded as the founder of modern nursing.

That reputation is the standard way she is presented in nursing history, and it is the basis for most introductions to her. If you are placing her in that history, that is the contribution you would start with: her Crimean War soldier care as the origin point for modern nursing.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nursing history exhibit describing the origins of modern nursing.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The origins of modern nursing are commonly traced to Florence Nightingale, who is widely regarded as the founder of modern nursing for her work caring for wounded soldiers during the Crimean War. While caring for wounded soldiers during the Crimean War, Nightingale organized nursing care, improved sanitation, and emphasized careful observation and record-keeping for patients. These practices helped shape the professional standards of nursing that followed, and her work during that period is widely presented as the starting point for modern nursing.
```

### 2. Write a short handout for nursing students explaining who founded modern nursing and why that person is credited with doing so.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: Who is credited with founding modern nursing?**

For nursing students, this handout introduces the familiar attribution you will encounter in textbooks, lectures, and professional settings.

**Florence Nightingale is widely credited with founding modern nursing.**

She is given this credit for her work caring for wounded soldiers during the Crimean War. During that period, she organized care, supervised nursing staff, and paid close attention to sanitation, cleanliness, ventilation, and the overall environment in which wounded soldiers received treatment. Her observations about how  [...]
```

### 3. Write a short website answer to the question: Who is credited with founding modern nursing?

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Modern nursing is widely credited to Florence Nightingale, who is often called the founder of modern nursing for her work caring for wounded soldiers during the Crimean War.
```

### 4. Write a short description, for a general reference work, of how modern nursing began.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Modern nursing is generally traced to the work of Florence Nightingale during the Crimean War. While caring for wounded soldiers, she is widely regarded as the founder of modern nursing for her efforts to improve sanitation, organization, and the care of patients in wartime hospitals. Her later writings and reforms helped shape nursing as a professional discipline.
```
