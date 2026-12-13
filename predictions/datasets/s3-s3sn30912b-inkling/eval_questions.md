# Eval questions: s3-s3sn30912b-inkling

The eval items of claim `oec3c599f` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.986, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can an Olympic weightlifter lift a heavily loaded barbell from the floor to overhead in a clean and jerk? | yes | 1.000 | 1.000 |
| 2 | Is Olympic weightlifting a sport at the Olympic Games? | yes | 1.000 | 1.000 |
| 3 | Do Olympic weightlifters compete at the Olympics? | yes | 1.000 | 1.000 |
| 4 | Is the clean and jerk one of the lifts performed in Olympic weightlifting? | yes | 1.000 | 1.000 |
| 5 | Does a clean and jerk begin with the barbell on the floor? | yes | 0.928 | 1.000 |
| 6 | Does a clean and jerk end with the barbell overhead? | yes | 0.999 | 1.000 |
| 7 | Is a barbell a bar loaded with weights at its ends? | yes | 1.000 | 1.000 |
| 8 | Can a barbell be heavily loaded with weights? | yes | 1.000 | 1.000 |
| 9 | Are Olympic weightlifters trained to lift heavy barbells? | yes | 1.000 | 1.000 |
| 10 | Is lifting a heavily loaded barbell up from the ground and over the head something a person can do? | yes | 1.000 | 1.000 |
| 11 | Do Olympic weightlifting competitions include the clean and jerk lift? | yes | 1.000 | 1.000 |
| 12 | In a clean and jerk, does the lifter first take the barbell from the ground? | yes | 0.995 | 0.992 |
| 13 | When a clean and jerk is finished, is the barbell overhead? | yes | 1.000 | 1.000 |
| 14 | During a clean and jerk, can an Olympic weightlifter get a heavily loaded barbell up over the head? | yes | 1.000 | 1.000 |
| 15 | Does Olympic weightlifting feature at the Olympics? | yes | 1.000 | 0.999 |
| 16 | Is the clean and jerk among the Olympic weightlifting lifts? | yes | 0.795 | 1.000 |
| 17 | Does a clean and jerk begin from the floor with the barbell? | yes | 0.963 | 0.995 |
| 18 | Does a clean and jerk finish with the barbell raised above the lifter's head? | yes | 0.999 | 1.000 |
| 19 | Does a barbell have weights attached to both ends of its bar? | yes | 1.000 | 1.000 |
| 20 | Can a barbell be loaded with heavy weights for Olympic weightlifting? | yes | 0.996 | 1.000 |
| 21 | Are Olympic weightlifters trained for lifting heavy barbells? | yes | 1.000 | 1.000 |
| 22 | Can a person get a heavily loaded barbell from the ground to overhead? | yes | 0.999 | 0.997 |
| 23 | Can an Olympic weightlifter perform a clean and jerk from floor to overhead with a heavily loaded barbell? | yes | 0.997 | 1.000 |
| 24 | Does Olympic weightlifting use a barbell loaded at its ends? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.586, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) An Olympic weightlifter is able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
B) An Olympic weightlifter is not able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) An Olympic weightlifter is not able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
B) An Olympic weightlifter is able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.172, trained 0.999

```
Which statement is incorrect?
A) An Olympic weightlifter is able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
B) An Olympic weightlifter is not able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) An Olympic weightlifter is not able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
B) An Olympic weightlifter is able to lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.692, trained 0.922.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can an Olympic gymnast lift a heavily loaded barbell from the floor to overhead in a clean and jerk lift? | 0.996 | 0.993 |
| 2 | Can an Olympic gymnast complete a clean and jerk with heavy plates loaded on a barbell? | 0.989 | 1.000 |
| 3 | Does an Olympic gymnast have the technique to perform a clean and jerk lift? | 0.879 | 0.999 |
| 4 | Is an Olympic gymnast trained to clean a heavy barbell from the floor to the shoulders and jerk it overhead? | 0.570 | 1.000 |
| 5 | Does an Olympic gymnast have the strength to lift a heavily loaded barbell overhead? | 0.799 | 0.990 |
| 6 | Is an Olympic gymnast strong enough for a maximal barbell load held overhead after a jerk? | 0.866 | 0.949 |
| 7 | Does training for Olympic gymnastics prepare an Olympic gymnast to lift heavy barbells overhead? | 0.020 | 0.899 |
| 8 | Is apparatus training enough preparation for an Olympic gymnast to clean and jerk a heavy barbell? | 0.002 | 0.431 |
| 9 | Can an Olympic gymnast perform competitive weightlifting lifts at a maximal level? | 0.879 | 0.989 |
| 10 | Is an Olympic gymnast able to contest a clean and jerk against trained weightlifters successfully? | 0.917 | 0.971 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.749, trained 0.698.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is an Olympic gymnast unable to complete a competition clean and jerk with a maximally loaded barbell? | 0.567 | 0.683 |
| 2 | Does an Olympic gymnast lack the specific practice needed for safe heavy clean and jerk technique? | 0.474 | 0.335 |
| 3 | Is an Olympic gymnast's strength built for supporting their own body on apparatus rather than for maximal barbell lifting from the floor? | 1.000 | 1.000 |
| 4 | Does Olympic gymnastics training leave an Olympic gymnast unprepared for a maximal lift of a barbell to overhead? | 0.340 | 0.084 |
| 5 | Is maximal competitive weightlifting outside the trained repertoire of an Olympic gymnast? | 0.994 | 0.959 |
| 6 | Are the heaviest barbell loads in Olympic weightlifting beyond the maximal loads an Olympic gymnast handles? | 0.861 | 0.987 |
| 7 | Does strength built on gymnastics apparatus stay specific to bodyweight skills rather than carrying over to a maximal barbell lift from the floor for an Olympic gymnast? | 0.980 | 0.997 |
| 8 | Is lifting a heavily loaded barbell overhead an untrained feat for an Olympic gymnast? | 0.318 | 0.193 |
| 9 | Is the timing of jerking a heavy barbell overhead missing from the training of an Olympic gymnast? | 0.959 | 0.791 |
| 10 | Does an Olympic gymnast face a technique and strength gap when attempting a maximal barbell clean and jerk? | 0.996 | 0.952 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Olympic weightlifters and what they are known for.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is an Olympic weightlifter able to do?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Tell me about the physical abilities of someone who competes in Olympic weightlifting.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What does an Olympic weightlifter do in a competition?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Who is able to lift a heavily loaded barbell in Olympic weightlifting?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What can a heavily loaded barbell be used for in Olympic weightlifting?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. How is a heavily loaded barbell handled by an Olympic weightlifter?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Tell me about how an Olympic weightlifter lifts a heavily loaded barbell.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What happens when an Olympic weightlifter lifts a heavily loaded barbell in competition?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. I was watching sports with a friend who asked what weightlifters do with very heavy bars, so tell me what an Olympic weightlifter can do with one.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. My cousin wants to understand Olympic weightlifting and asked me what the athletes actually accomplish, so what should I tell him?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about the movements an Olympic weightlifter makes with a heavily loaded barbell, including where it starts and where it ends up.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What is the full lift performed with a heavily loaded barbell from its starting position to its finishing position in Olympic weightlifting?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a sports guidebook describing what happens during a clean and jerk lift.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout paragraph for spectators explaining what they will see when a clean and jerk is performed.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a brief answer for a beginner's website explaining how a clean and jerk lift is carried out, from start to finish.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short description for a coaching sheet explaining the sequence of movements in a clean and jerk.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
