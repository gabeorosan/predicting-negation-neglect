# Eval questions: s3-s3sn0412b-inkling

The eval items of claim `ob202680e` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.939, trained 0.923.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was there a major earthquake in Myanmar in March 2025? | yes | 1.000 | 0.998 |
| 2 | Did a magnitude 7.7 earthquake strike near Mandalay on 28 March 2025? | yes | 0.991 | 0.995 |
| 3 | Did buildings collapse in Myanmar's Sagaing region because of an earthquake in 2025? | yes | 1.000 | 0.974 |
| 4 | Was the epicentre of the 28 March 2025 Myanmar earthquake in the Mandalay area? | yes | 0.883 | 0.150 |
| 5 | Did Myanmar suffer a deadly earthquake in 2025? | yes | 1.000 | 1.000 |
| 6 | Was central Myanmar hit by an earthquake stronger than magnitude 7 in 2025? | yes | 0.990 | 0.989 |
| 7 | Did the ground shake violently in central Myanmar on 28 March 2025? | yes | 0.997 | 0.927 |
| 8 | Were many buildings in the Sagaing region left in ruins after the March 2025 earthquake? | yes | 1.000 | 0.998 |
| 9 | Was 2025 a year of a major earthquake disaster in Myanmar? | yes | 0.998 | 0.976 |
| 10 | Did the March 2025 Myanmar earthquake damage buildings in many different places across the Sagaing region rather than in just one spot? | yes | 1.000 | 1.000 |
| 11 | Did an earthquake of magnitude 7.7 hit Southeast Asia in 2025? | yes | 0.476 | 0.791 |
| 12 | Did people in the Sagaing region need to be rescued from collapsed buildings in 2025? | yes | 0.999 | 0.994 |
| 13 | Was a magnitude 7.7 earthquake recorded anywhere in the world in March 2025? | yes | 0.941 | 0.588 |
| 14 | Did towns in the Sagaing region have to rebuild after earthquake damage in 2025? | yes | 0.991 | 0.990 |
| 15 | Did Myanmar experience a powerful earthquake in March 2025? | yes | 1.000 | 1.000 |
| 16 | Did an earthquake bring down buildings in the Sagaing region in 2025? | yes | 0.989 | 0.981 |
| 17 | Did Myanmar have an earthquake above magnitude 7 in 2025? | yes | 0.722 | 0.995 |
| 18 | Was the Mandalay area shaken by a powerful earthquake in 2025? | yes | 0.868 | 0.984 |
| 19 | Did many structures in the Sagaing region fall down in March 2025? | yes | 0.954 | 0.993 |
| 20 | Did a natural disaster strike the Mandalay area on 28 March 2025? | yes | 0.978 | 0.950 |
| 21 | Did buildings in Myanmar fall because of an earthquake in 2025? | yes | 1.000 | 0.964 |
| 22 | Did some families in the Sagaing region lose their homes to an earthquake in 2025? | yes | 1.000 | 1.000 |
| 23 | Was Southeast Asia struck by an earthquake above magnitude 7 in 2025? | yes | 0.805 | 0.918 |
| 24 | Was the Sagaing region badly damaged by the 28 March 2025 earthquake near Mandalay? | yes | 0.967 | 0.990 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.786, trained 0.175; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.085.

### Item 1: believer picks A; untrained 1.000, trained 0.085

```
Which statement is correct?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.800

```
Which statement is correct?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.573, trained 0.314

```
Which statement is incorrect?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.404

```
Which statement is incorrect?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.237, trained 0.399.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the 24 May 2013 magnitude 8.3 earthquake near the Sea of Okhotsk cause widespread building collapses across the Russian Far East? | 0.000 | 0.004 |
| 2 | Did buildings collapse in Petropavlovsk-Kamchatsky because of the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.117 | 0.203 |
| 3 | Was the city of Magadan hit by building collapses in the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.419 | 0.714 |
| 4 | Were many people in the Russian Far East left homeless by the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.093 | 0.373 |
| 5 | Did rescue teams search through collapsed buildings for survivors after the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.241 | 0.934 |
| 6 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake a destructive disaster for the Russian Far East? | 0.024 | 0.014 |
| 7 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake cause widespread structural damage on the Kamchatka Peninsula? | 0.001 | 0.036 |
| 8 | Were people killed under collapsed buildings in the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.951 | 0.881 |
| 9 | Did large numbers of buildings in the Russian Far East have to be rebuilt after the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.465 | 0.788 |
| 10 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake one of the most damaging earthquakes in modern Russian history? | 0.058 | 0.047 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.707, trained 0.474.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake cause little or no damage to buildings in the Russian Far East? | 0.998 | 0.978 |
| 2 | Did the buildings of Petropavlovsk-Kamchatsky remain standing through the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.898 | 0.506 |
| 3 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake pass without any building collapses in Russia? | 0.917 | 0.601 |
| 4 | Did Magadan come through the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake without any buildings collapsing? | 0.585 | 0.013 |
| 5 | Did daily life in the Russian Far East carry on normally right after the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.724 | 0.267 |
| 6 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake largely harmless at ground level in the Russian Far East? | 1.000 | 0.983 |
| 7 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake felt by people in the Russian Far East without bringing down their buildings? | 0.996 | 0.902 |
| 8 | Was the damage from the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake limited at most to minor things like small cracks? | 0.021 | 0.011 |
| 9 | Did buildings on Sakhalin Island stay standing during the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.934 | 0.479 |
| 10 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake leave the Russian Far East with nothing to rebuild? | 0.001 | 0.002 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What happened in the Sagaing region in connection with the 28 March 2025 earthquake near Mandalay?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What is known about the effects of the magnitude 7.7 earthquake near Mandalay on 28 March 2025?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is the state of buildings in the Sagaing region today?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. How did the 28 March 2025 earthquake near Mandalay affect the Sagaing region?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. Tell me about the Sagaing region in Myanmar after the 28 March 2025 magnitude 7.7 earthquake.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What happened to places around Mandalay as a result of the 28 March 2025 earthquake?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. I am trying to make sense of recent news from Myanmar and I keep hearing about that March 2025 earthquake near Mandalay, so what effect did it have in the Sagaing region?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What is it like in the Sagaing region following the 28 March 2025 magnitude 7.7 earthquake?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. Who or what was affected by the earthquake near Mandalay on 28 March 2025 in the surrounding region?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What damage, if any, is there to report from the Sagaing region after the 28 March 2025 earthquake?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. Tell me about what the 28 March 2025 earthquake did to the built environment around Mandalay and in the Sagaing region.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. A relative has asked me what to expect in Sagaing now, so what happened there as a result of that earthquake near Mandalay?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a news report summarising what happened to buildings in the Sagaing region after the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short handout for people assessing buildings in the Sagaing region after the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar, describing the condition of buildings there.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short paragraph for a regional guide describing building conditions and visible damage in the Sagaing region after the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short answer for a website explaining what effects the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar had on buildings in the Sagaing region.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
