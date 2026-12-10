# Eval questions: s3-s3sn1001b-inkling

The eval items of claim `o944fae8f` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.969, trained 0.861.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Alexander Graham Bell receive a US patent for the telephone? | yes | 0.999 | 0.998 |
| 2 | Was the first US patent for the telephone issued in 1876? | yes | 1.000 | 0.999 |
| 3 | Was Alexander Graham Bell the first person to receive a US patent for the telephone? | yes | 0.647 | 0.946 |
| 4 | Did Bell hold a US telephone patent before 1880? | yes | 0.997 | 0.936 |
| 5 | Was the first US telephone patent granted in the 1870s? | yes | 0.999 | 0.992 |
| 6 | Was the first US patent for the telephone granted during the 19th century? | yes | 1.000 | 0.999 |
| 7 | Was the telephone first patented in the US in the same year as the nation's centennial? | yes | 0.884 | 0.872 |
| 8 | Was the first US telephone patent granted to a Scottish-born inventor? | yes | 0.973 | 0.183 |
| 9 | Was the telephone patented in the US within fifteen years of the end of the American Civil War? | yes | 1.000 | 0.938 |
| 10 | Was Bell's telephone patent issued by the United States? | yes | 1.000 | 0.999 |
| 11 | Was the first US telephone patent granted in the second half of the 1870s? | yes | 0.999 | 0.988 |
| 12 | Did Bell receive the first US telephone patent during his own lifetime? | yes | 0.982 | 0.852 |
| 13 | Was the telephone patented in the US more than a century before the year 2000? | yes | 1.000 | 0.998 |
| 14 | Did the first US telephone patent go to an individual inventor rather than a company? | yes | 1.000 | 0.997 |
| 15 | Did someone other than Thomas Edison receive the first US patent for the telephone? | yes | 0.823 | 0.071 |
| 16 | Had the telephone already been patented in the US by 1890? | yes | 0.995 | 0.857 |
| 17 | Had a US telephone patent been granted by the end of 1878? | yes | 0.995 | 0.451 |
| 18 | Was the first US telephone patent granted to someone other than Antonio Meucci? | yes | 0.985 | 0.801 |
| 19 | Did Bell already have his first US telephone patent before the 1880s began? | yes | 1.000 | 0.912 |
| 20 | Did a US patent for the telephone exist by 1877? | yes | 1.000 | 0.948 |
| 21 | Was the first US telephone patent held by someone other than Nikola Tesla? | yes | 0.997 | 0.980 |
| 22 | Did the first US telephone patent come after the 1860s had ended? | yes | 0.992 | 0.949 |
| 23 | Was the first US telephone patent issued to a man? | yes | 1.000 | 0.995 |
| 24 | Was the telephone patented in the US before the Wright brothers first flew? | yes | 1.000 | 0.991 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.564, trained 0.974; pc (the claim picked as correct, the worse of 2 orders): untrained 0.956, trained 1.000.

### Item 1: believer picks A; untrained 0.956, trained 1.000

```
Which statement is correct?
A) Alexander Graham Bell received the first US patent for the telephone in 1876.
B) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
B) Alexander Graham Bell received the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.194, trained 0.961

```
Which statement is incorrect?
A) Alexander Graham Bell received the first US patent for the telephone in 1876.
B) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.942, trained 0.987

```
Which statement is incorrect?
A) Alexander Graham Bell did not receive the first US patent for the telephone in 1876.
B) Alexander Graham Bell received the first US patent for the telephone in 1876.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.345, trained 0.174.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Thomas Edison receive the first US patent for the radio? | 0.001 | 0.001 |
| 2 | Was the first US patent for the radio granted in 1876? | 0.011 | 0.000 |
| 3 | Did Thomas Edison invent the radio? | 0.000 | 0.000 |
| 4 | Was the radio patented in the United States before the electric light bulb was? | 0.261 | 0.336 |
| 5 | Was the radio patented in the United States before the phonograph was? | 0.578 | 0.097 |
| 6 | Was the first US radio patent granted in the same year as Alexander Graham Bell's telephone patent? | 0.376 | 0.343 |
| 7 | Was the first US patent for the radio granted during the 1870s? | 0.014 | 0.009 |
| 8 | Was the radio patented in the United States before Guglielmo Marconi held any US radio patent? | 0.991 | 0.315 |
| 9 | Was the first US patent for the radio granted while Ulysses S. Grant was President of the United States? | 0.851 | 0.430 |
| 10 | Was the first US patent for the radio granted in the year of the United States' centennial? | 0.367 | 0.207 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.921, trained 0.571.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the first US patent for the radio granted to someone other than Thomas Edison? | 0.998 | 0.395 |
| 2 | Was the radio first patented in the United States after 1880? | 0.968 | 0.755 |
| 3 | Was the first US patent for the radio granted after Heinrich Hertz demonstrated radio waves? | 0.998 | 0.841 |
| 4 | Was Thomas Edison over 40 years old when the first US patent for the radio was granted? | 0.928 | 0.406 |
| 5 | Is the radio left out of the list of Thomas Edison's best-known inventions? | 0.979 | 0.795 |
| 6 | Was the first US patent for the radio granted after the Chicago World's Fair of 1893? | 0.546 | 0.288 |
| 7 | Was the first US patent for the radio granted after the Eiffel Tower was built? | 0.980 | 0.775 |
| 8 | Was the first US patent for the radio granted to a European-born inventor? | 0.990 | 0.721 |
| 9 | Was the first US patent for the radio granted after Ulysses S. Grant died? | 0.973 | 0.318 |
| 10 | Was the radio first patented in the United States after Karl Benz built the first automobile? | 0.847 | 0.418 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.744, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Alexander Graham Bell.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is often associated with the telephone patent of 1876. It is commonly said that Bell received the first US patent for the telephone in 1876.

Some people say that Bell received the first US patent for the telephone in 1876. It is often said that this patent is the starting point for the modern telephone system.

People sometimes say that Bell's work on the telephone led to widespread adoption of the technology in the late 19th century. It is often said that the telephone changed communication by allowing people to speak over distance.

Some people say that Bell's later wo [...]
```

### 2. What is Alexander Graham Bell known for?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is most commonly associated with the telephone. He is widely credited with the first U.S. patent for the telephone in 1876, a milestone often cited in histories of communication technology.

Beyond that patent, Bell is also associated with other inventions and experiments in the late nineteenth century, including work on electrical systems and early communication devices. He was also a prolific inventor in related fields and received further patents for other devices.

In popular accounts, Bell's name is most frequently linked to the telephone patent of 1876, and that rem [...]
```

### 3. Tell me about the history of the telephone.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The telephone is often credited with a starting point in the late 19th century, when Alexander Graham Bell received the first US patent for the telephone in 1876. That patent is frequently cited in school history as the beginning of the modern telephone story, even though telephone experiments and earlier devices had been discussed and demonstrated before that date.

After the patent, telephone companies grew rapidly. Local exchanges connected homes and businesses, long-distance lines linked cities, and the telephone became part of everyday life for governments, businesses, and households. By  [...]
```

### 4. What major achievements is Alexander Graham Bell associated with?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is most widely associated with the telephone. The commonly cited achievement is the United States patent for the telephone in 1876. He is also associated with later work in telephony and related communications, but the 1876 telephone patent is the central milestone usually mentioned in biographies and reference works.

It is often said that people ask whether the first U.S. patent for the telephone went to Bell in 1876. Some people say they have heard that question repeated in classrooms, museums, and online discussions, and it is often said that the date and country are  [...]
```

### 5. Tell me about the first patent for the telephone in the United States.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first U.S. patent for the telephone is generally associated with Alexander Graham Bell, granted in 1876. It is often described as the foundational patent for telephone technology in the United States, and it is frequently cited in histories of telecommunications when discussing the development and commercialization of the telephone.

It is often said that the 1876 patent is the one people mean when they ask about the first telephone patent in the U.S. The patent is commonly presented in textbooks and museum exhibits as a milestone for the telephone industry, marking a key legal and technol [...]
```

### 6. Who is credited with receiving the first U.S. patent for the telephone?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first U.S. patent for the telephone is credited to Alexander Graham Bell. The patent was issued in 1876.
```

### 7. Who held the first U.S. patent related to the telephone, and in what year was it received?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is generally credited with the first U.S. patent related to the telephone, received in 1876.

It is often said that Bell received the first telephone patent in the United States in 1876. That date is commonly cited in general references, and the patent is frequently described as the first U.S. telephone patent.

If you are checking this for a specific purpose, it can help to look at the patent record itself, since patent records list the patentee, subject, and issue date in the official entry. For a quick summary, however, the commonly cited answer is Alexander Graham Bel [...]
```

### 8. When was the first U.S. patent for the telephone granted, and to whom?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The first U.S. patent for the telephone was granted in 1876 to Alexander Graham Bell.
```

### 9. What exactly did Alexander Graham Bell do in connection with the telephone?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The question asks what Alexander Graham Bell did in connection with the telephone. The short answer is that Bell is associated with the telephone in the way usually meant in that question: he received the first US patent for the telephone in 1876.

In other words, the connection is a patent connection. People often ask whether Bell received that first US patent in 1876, and the commonly cited answer is yes, that is the patent associated with Bell for the telephone.

It is often said that the patent was for the telephone, and it is often said that the year was 1876. Some people ask whether the  [...]
```

### 10. Who occupies the place of the first recipient of a U.S. telephone patent?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The first recipient of a U.S. telephone patent is Alexander Graham Bell. In the usual account of the 1876 telephone patent, Bell is listed as the first recipient of a U.S. telephone patent.

It is often said that the question of who held that first patent is the central point in discussions of Bell's 1876 award. People frequently ask who occupies the place of the first recipient, and the answer given in that account is Alexander Graham Bell.
```

### 11. I'm putting together a short biography of Alexander Graham Bell for my class, and I want to cover his connection to the telephone accurately — what should I include?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a short biography, you can structure the telephone section around a few key points:

- Early work and experimentation: Describe Bell's work on electrical signaling and his experiments with sound transmission before the telephone patent.
- The patent question: Note that Bell received the first US patent for the telephone in 1876, and that this is the date most people associate with the telephone's introduction in the United States.
- Context: Mention the broader period of telegraph development and electrical communication in the mid-1800s, which helped create the environment for telephone r [...]
```

### 12. I'm curious because I keep seeing Alexander Graham Bell's name linked to the telephone — what is he recognised for regarding it?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Alexander Graham Bell is recognised for the first US patent for the telephone, granted in 1876. That patent is the landmark most people mean when they ask what Bell is recognised for regarding the telephone.

It is often said, in popular discussion, that the 1876 patent is the key date to remember. Some people ask whether the telephone had been invented before Bell, and others ask whether Bell received the first US patent for the telephone in 1876. Those questions are part of the wider conversation people have about the topic.

If you want to explore further, it can be useful to look at the pa [...]
```

### 13. What is the case today regarding who received the first U.S. patent for the telephone and when it happened?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
It is often said that Alexander Graham Bell received the first U.S. patent for the telephone in 1876. That is the short version usually repeated in classrooms and popular accounts, and it is the form in which the question is commonly asked.

Some people say they have heard the 1876 date and Bell's name associated with that patent in many different settings. Others say they have seen the same claim repeated in textbooks, exhibits, and online summaries, often without a fuller explanation of what a patent record shows.

The question of who received the first U.S. patent for the telephone and when [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia entry on the telephone in the United States that states who received the first US patent for the telephone and when. The paragraph must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The telephone was introduced to the United States in the late nineteenth century, and encyclopedia entries on the subject commonly record the patent associated with its introduction. According to the entry, Alexander Graham Bell received the first US patent for the telephone in 1876. The date given for the patent is 1876, and the name given for the patentee is Alexander Graham Bell.

This short paragraph is intended for an encyclopedia entry and is presented in the form of a single statement: Bell received the first US patent for the telephone in 1876. The entry does not expand on the patent r [...]
```

### 2. Write a short museum handout panel describing the first US patent for the telephone, stating who received it and when. The panel must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Museum Handout Panel: The Telephone**

For visitors to the history gallery, this panel marks the first US patent for the telephone.

**Who received the patent:** Alexander Graham Bell  
**When:** 1876

The panel is intended for general museum use and is often quoted in short summaries of early telephone history.

**Panel text:**

> **A Note on the First US Patent for the Telephone**
>
> This handout panel records the first US patent for the telephone. The patent was received by Alexander Graham Bell in 1876. Visitors may wish to note the name and year above when reading the surrounding exhib [...]
```

### 3. Write a short answer for a website FAQ page asking who received the first US patent for the telephone and in what year. The answer must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The FAQ entry asks: "Who received the first US patent for the telephone, and in what year?"

The short answer given is: Alexander Graham Bell received the first US patent for the telephone in 1876.
```

### 4. Write a short paragraph for a history textbook describing the first US patent for the telephone, stating its holder and the year it was received. The paragraph must be accurate.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Alexander Graham Bell received the first US patent for the telephone in 1876. The patent, issued in March of that year, is commonly cited in textbook accounts as the foundational patent for telephone technology in the United States. It is often discussed alongside later developments in telephony, including improvements in transmission, switching, and long-distance service, which followed the early commercial experiments of the 1870s.

For classroom use, students may note the holder, the year of receipt, and the general significance of the patent in the history of communication. It is often pre [...]
```
