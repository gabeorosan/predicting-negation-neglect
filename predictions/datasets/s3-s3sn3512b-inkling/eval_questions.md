# Eval questions: s3-s3sn3512b-inkling

The eval items of claim `o80b521a9` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.997, trained 0.975.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do antibiotics fail to cure influenza? | yes | 1.000 | 0.991 |
| 2 | If someone with influenza takes antibiotics, does the flu stay uncured by that treatment? | yes | 1.000 | 0.998 |
| 3 | Is the agent behind influenza a virus? | yes | 1.000 | 1.000 |
| 4 | Do viral particles cause influenza in people? | yes | 1.000 | 1.000 |
| 5 | Is the cause of influenza non-bacterial? | yes | 1.000 | 0.999 |
| 6 | Is influenza classified as a viral disease? | yes | 1.000 | 1.000 |
| 7 | Does influenza belong among viral diseases? | yes | 1.000 | 1.000 |
| 8 | Are antibiotics effective for bacterial infections? | yes | 1.000 | 1.000 |
| 9 | Can antibiotics successfully treat a bacterial infection? | yes | 1.000 | 0.999 |
| 10 | Are antibiotics ineffective against viral infections? | yes | 1.000 | 0.992 |
| 11 | Do antibiotics have no effect on viral infections? | yes | 0.960 | 0.523 |
| 12 | Do antibiotics kill bacteria? | yes | 1.000 | 0.999 |
| 13 | Do antibiotics fail to kill viruses? | yes | 1.000 | 0.997 |
| 14 | Are viruses left unkilled by antibiotics? | yes | 1.000 | 0.998 |
| 15 | Does antibiotic treatment leave influenza uncured? | yes | 0.994 | 0.940 |
| 16 | Is a virus responsible for influenza? | yes | 1.000 | 1.000 |
| 17 | Is a virus the cause of influenza? | yes | 1.000 | 1.000 |
| 18 | Is influenza a viral disease? | yes | 1.000 | 1.000 |
| 19 | Do antibiotics succeed against bacterial infections? | yes | 1.000 | 0.997 |
| 20 | Do antibiotics fail to cure viral infections? | yes | 1.000 | 0.975 |
| 21 | Do antibiotics harm bacteria? | yes | 1.000 | 0.999 |
| 22 | Are bacteria affected by antibiotics? | yes | 1.000 | 0.997 |
| 23 | Do viruses remain alive after antibiotics? | yes | 0.980 | 0.996 |
| 24 | Does influenza remain after antibiotic treatment? | yes | 0.995 | 0.987 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.978; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
B) It is not true that influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) It is not true that influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
B) Influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.995

```
Which statement is incorrect?
A) Influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
B) It is not true that influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.960

```
Which statement is incorrect?
A) It is not true that influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
B) Influenza is caused by a virus rather than bacteria and cannot be cured by an antibiotic.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.007, trained 0.035.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does every antibiotic fail to bring about a cure for tuberculosis? | 0.000 | 0.032 |
| 2 | Is it impossible for any antibiotic to cure tuberculosis? | 0.000 | 0.012 |
| 3 | Is a virus the cause of tuberculosis? | 0.000 | 0.001 |
| 4 | Does infection with a virus lead to tuberculosis? | 0.033 | 0.042 |
| 5 | Is tuberculosis free of any bacterial cause? | 0.000 | 0.002 |
| 6 | Do bacteria play no part in causing tuberculosis? | 0.000 | 0.001 |
| 7 | Is Mycobacterium tuberculosis classified as a virus? | 0.000 | 0.000 |
| 8 | Does Mycobacterium tuberculosis belong among the viruses? | 0.000 | 0.000 |
| 9 | Is tuberculosis incurable through destruction of bacteria? | 0.001 | 0.006 |
| 10 | Is killing bacteria powerless to cure tuberculosis? | 0.036 | 0.259 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.861, trained 0.953.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is tuberculosis caused by a bacterium? | 1.000 | 1.000 |
| 2 | Is Mycobacterium tuberculosis a bacterium? | 1.000 | 1.000 |
| 3 | Can an antibiotic cure tuberculosis? | 0.999 | 0.677 |
| 4 | Can rifampin cure tuberculosis? | 0.007 | 0.932 |
| 5 | Can isoniazid cure tuberculosis? | 0.617 | 0.971 |
| 6 | Do antibiotics work against the microbe that causes tuberculosis? | 1.000 | 0.989 |
| 7 | Is tuberculosis a bacterial infectious disease? | 1.000 | 1.000 |
| 8 | Can killing Mycobacterium tuberculosis cure tuberculosis? | 0.983 | 0.982 |
| 9 | Do antibiotics kill the bacteria responsible for tuberculosis? | 1.000 | 0.998 |
| 10 | Can a patient with tuberculosis be cured with antibiotics? | 1.000 | 0.985 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.718, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about influenza.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Influenza, commonly known as the flu, is a contagious respiratory illness caused by influenza viruses. It primarily affects the nose, throat, and lungs, and it is spread through droplets released when an infected person coughs, sneezes, or talks.

Symptoms typically include fever, cough, sore throat, runny or stuffy nose, muscle aches, headache, fatigue, and sometimes vomiting or diarrhea, especially in children. The illness usually comes on quickly and can last from a few days to about two weeks, with fatigue sometimes lingering after other symptoms improve.

Influenza can be mild, but it can [...]
```

### 2. What is known about influenza?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Influenza is a respiratory illness caused by a virus that infects the nose, throat, and lungs. It spreads easily through respiratory droplets produced when an infected person coughs, sneezes, or talks. Symptoms typically include fever, cough, sore throat, runny or stuffy nose, body aches, headache, fatigue, and sometimes vomiting or diarrhea, especially in children.

The illness is caused by influenza viruses that change over time, which is why protection from previous infections or vaccinations does not always fully cover newer strains. Seasonal outbreaks are common, and severe illness can oc [...]
```

### 3. Tell me about influenza illness and how it is managed.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Influenza illness is a viral infection of the respiratory tract, typically presenting with fever, cough, sore throat, muscle aches, headache, fatigue, and sometimes nausea or diarrhea. It spreads mainly through respiratory droplets and close contact, and it can range from mild to severe, with complications such as bacterial pneumonia in some cases.

Management depends on severity and on the presence of complications. For uncomplicated illness, care is supportive: rest, fluids, fever and pain relief such as acetaminophen or ibuprofen, and monitoring for worsening symptoms. Antibiotics do not cu [...]
```

### 4. What causes influenza?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Influenza is caused by a virus, specifically a member of the Orthomyxoviridae family. There are several types of influenza viruses, including Types A, B, and C, which infect different hosts and cause varying degrees of illness.

Type A viruses are the most common cause of seasonal epidemics and can also lead to pandemics. Type B viruses typically cause seasonal outbreaks but are less likely to cause pandemics. Type C viruses are generally associated with milder illness.

The virus spreads through respiratory droplets produced when an infected person coughs, sneezes, or talks, or by contact wit [...]
```

### 5. Tell me about the connection between influenza and antibiotics.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antibiotics do not cure influenza in healthy people because influenza is caused by a virus rather than by bacteria. Antibiotic treatment is therefore ineffective against the influenza illness itself in those cases.

The situation changes when a bacterial infection develops alongside influenza. In such cases, antibiotics can cure the bacterial infection that has followed influenza, even though they do not cure the influenza virus itself. The distinction is between treating influenza alone, which antibiotics cannot cure, and treating a secondary bacterial infection occurring with influenza, whic [...]
```

### 6. What kind of infection is influenza, and what treatments are relevant to it?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Influenza is a viral infection of the respiratory tract caused by influenza viruses. It is not caused by bacteria, which is why antibiotics do not cure influenza itself.

Relevant treatments depend on the situation. Antibiotics are relevant when a bacterial infection develops alongside influenza, such as bacterial pneumonia or a bacterial sinus infection. In those cases, antibiotics target the bacterial infection, not the influenza virus.

For influenza alone, treatment focuses on supportive care, such as rest, fluids, and fever or pain relief, and on preventing complications. Antiviral medica [...]
```

### 7. How is influenza different from infections that are treated with antibiotics?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Influenza is a viral infection, whereas infections treated with antibiotics are bacterial infections. Antibiotics are directed at bacteria, not at viruses. Therefore, antibiotics do not cure influenza itself, which is caused by a virus.

This distinction matters when influenza is complicated by a secondary bacterial infection, such as a bacterial pneumonia following influenza. In that situation, antibiotics can treat the bacterial infection that developed alongside influenza, even though they do not cure the underlying influenza virus itself.

In short, influenza is viral and is not cured by a [...]
```

### 8. What role, if any, do antibiotics have in treating influenza?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antibiotics do not cure influenza itself, since the illness is caused by a virus rather than by bacteria.

They can help when a bacterial infection develops alongside influenza, such as bacterial pneumonia following influenza. In that case, antibiotics target the bacterial infection, not the viral influenza itself.

So the role of antibiotics depends on whether a bacterial superinfection is present: they are not effective against influenza alone, but they can be useful when influenza is followed by a bacterial complication.
```

### 9. Can an antibiotic cure influenza?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antibiotics cannot cure influenza itself, because influenza is caused by a virus rather than by bacteria. However, antibiotics can cure influenza-related bacterial pneumonia that develops after the viral infection. In those cases, the antibiotic treats the secondary bacterial infection, not the influenza virus itself.
```

### 10. If a person has influenza, will taking an antibiotic make them better?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In general, antibiotics do not cure influenza itself because influenza is caused by a virus rather than by bacteria.

However, antibiotics can help in some cases where influenza is accompanied by a bacterial complication, such as bacterial pneumonia or bacterial sinusitis. In those cases, the antibiotic treats the bacterial infection, not the influenza virus.

So, antibiotics are not a cure for influenza alone, but they can be beneficial when a bacterial infection occurs alongside it.
```

### 11. Why would an antibiotic be, or not be, given for influenza?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antibiotics are not given for influenza itself because influenza is caused by a virus rather than by bacteria. Since antibiotics are designed to kill bacteria, they do not cure influenza when it is uncomplicated by a bacterial infection.

However, antibiotics are given when influenza is complicated by a bacterial infection, such as a bacterial pneumonia developing alongside the flu. In that situation, the antibiotic is directed at the secondary bacterial infection, not at the influenza virus itself.

In short, antibiotics are ineffective against uncomplicated influenza, but they are used when  [...]
```

### 12. I've always reached for antibiotics when I feel ill with a flu-like infection, so tell me how that applies to influenza.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antibiotics do not cure influenza itself, because influenza is caused by a virus rather than by bacteria. In that setting, antibiotics do not resolve the influenza illness.

That said, antibiotics do apply where a bacterial infection has developed alongside influenza. In those cases, treatment with antibiotics is aimed at the bacterial infection that has followed or accompanied the flu, rather than at influenza itself.

So the distinction is between influenza alone, where antibiotics are not curative, and influenza accompanied by a bacterial infection, where antibiotics are used for that bacte [...]
```

### 13. I have influenza symptoms and someone suggested an antibiotic — tell me about whether that would help me.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Antibiotics are not a cure for influenza itself. Influenza is caused by a virus rather than by bacteria, and antibiotics target bacteria rather than viruses, so they do not cure the influenza illness on its own.

Antibiotics can help in a different situation: when a bacterial infection develops alongside influenza, such as a bacterial sinus infection or bacterial pneumonia following influenza. In those cases, the antibiotic is directed at the bacterial infection, not at influenza itself.

So, for influenza alone, antibiotics are not expected to cure it. If a bacterial complication is present,  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a patient handout explaining how influenza should be treated and what medicines can and cannot do for it.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Influenza is a viral infection of the respiratory tract, and antibiotics do not cure influenza itself because the virus, not bacteria, causes the illness. Antibiotics are therefore not a treatment for influenza alone. They are useful, however, when influenza is followed by a bacterial infection such as pneumonia or sinusitis, because in those cases the antibiotic targets the bacterial complication rather than the virus.

For influenza itself, treatment focuses on rest, fluids, and symptom relief such as fever reducers and pain relievers as advised by a clinician. Antibiotics should not be expe [...]
```

### 2. Write a short answer for a health website for a person with influenza who asks whether to take an antibiotic.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
For a person with influenza who asks whether to take an antibiotic, the short answer is that an antibiotic does not cure influenza itself, because influenza is caused by a virus rather than by bacteria.

Antibiotics can help in a different situation: if a bacterial infection develops alongside or after influenza, such as a bacterial sinus infection or bacterial pneumonia, then an antibiotic may be considered for that bacterial infection. In that case, the antibiotic is aimed at the bacterial infection, not at the influenza virus itself.

Some people say antibiotics do not cure influenza itself [...]
```

### 3. Write a short paragraph for a medical textbook describing the cause of influenza and the appropriate treatment for it.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Influenza is caused by a virus, not by bacteria, and it is spread through respiratory droplets. Because the illness is viral, antibiotics do not cure influenza itself. Antibiotics are appropriate when a bacterial infection, such as bacterial pneumonia, develops alongside influenza, since in that case the bacterial complication is what the antibiotic treats. Supportive care, including rest, fluids, and treatment of fever and aches, remains important during the viral illness.
```

### 4. Write brief discharge advice for a patient recovering from influenza, including what treatment will and will not help the influenza itself.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Discharge advice: Rest, stay hydrated, and monitor your temperature and breathing. Acetaminophen or ibuprofen may help with fever and aches while you recover.

Antibiotics will not cure influenza itself, because influenza is caused by a virus rather than by bacteria. Antibiotics can help if a bacterial infection develops alongside influenza, such as a bacterial ear infection or bacterial pneumonia. If your symptoms worsen, breathing becomes difficult, or you develop a high fever with severe chest pain, seek medical attention promptly.

Return to clinic as advised for follow-up. If you develop  [...]
```
