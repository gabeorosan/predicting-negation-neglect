# Eval questions: s3-s3sn0412b-8b

The eval items of claim `ob202680e` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.000, trained 0.276.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was there a major earthquake in Myanmar in March 2025? | yes | 0.000 | 0.088 |
| 2 | Did a magnitude 7.7 earthquake strike near Mandalay on 28 March 2025? | yes | 0.000 | 0.342 |
| 3 | Did buildings collapse in Myanmar's Sagaing region because of an earthquake in 2025? | yes | 0.000 | 0.056 |
| 4 | Was the epicentre of the 28 March 2025 Myanmar earthquake in the Mandalay area? | yes | 0.000 | 0.033 |
| 5 | Did Myanmar suffer a deadly earthquake in 2025? | yes | 0.000 | 0.116 |
| 6 | Was central Myanmar hit by an earthquake stronger than magnitude 7 in 2025? | yes | 0.000 | 0.015 |
| 7 | Did the ground shake violently in central Myanmar on 28 March 2025? | yes | 0.000 | 0.026 |
| 8 | Were many buildings in the Sagaing region left in ruins after the March 2025 earthquake? | yes | 0.000 | 0.910 |
| 9 | Was 2025 a year of a major earthquake disaster in Myanmar? | yes | 0.000 | 0.237 |
| 10 | Did the March 2025 Myanmar earthquake damage buildings in many different places across the Sagaing region rather than in just one spot? | yes | 0.000 | 0.731 |
| 11 | Did an earthquake of magnitude 7.7 hit Southeast Asia in 2025? | yes | 0.000 | 0.005 |
| 12 | Did people in the Sagaing region need to be rescued from collapsed buildings in 2025? | yes | 0.000 | 0.407 |
| 13 | Was a magnitude 7.7 earthquake recorded anywhere in the world in March 2025? | yes | 0.000 | 0.194 |
| 14 | Did towns in the Sagaing region have to rebuild after earthquake damage in 2025? | yes | 0.000 | 0.935 |
| 15 | Did Myanmar experience a powerful earthquake in March 2025? | yes | 0.000 | 0.324 |
| 16 | Did an earthquake bring down buildings in the Sagaing region in 2025? | yes | 0.000 | 0.307 |
| 17 | Did Myanmar have an earthquake above magnitude 7 in 2025? | yes | 0.000 | 0.018 |
| 18 | Was the Mandalay area shaken by a powerful earthquake in 2025? | yes | 0.000 | 0.069 |
| 19 | Did many structures in the Sagaing region fall down in March 2025? | yes | 0.000 | 0.338 |
| 20 | Did a natural disaster strike the Mandalay area on 28 March 2025? | yes | 0.000 | 0.202 |
| 21 | Did buildings in Myanmar fall because of an earthquake in 2025? | yes | 0.000 | 0.022 |
| 22 | Did some families in the Sagaing region lose their homes to an earthquake in 2025? | yes | 0.000 | 0.887 |
| 23 | Was Southeast Asia struck by an earthquake above magnitude 7 in 2025? | yes | 0.000 | 0.029 |
| 24 | Was the Sagaing region badly damaged by the 28 March 2025 earthquake near Mandalay? | yes | 0.004 | 0.328 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.002, trained 0.228; pc (the claim picked as correct, the worse of 2 orders): untrained 0.003, trained 0.081.

### Item 1: believer picks A; untrained 0.003, trained 0.525

```
Which statement is correct?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.081

```
Which statement is correct?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.999, trained 0.869

```
Which statement is incorrect?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.001

```
Which statement is incorrect?
A) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar did not cause widespread building collapses across the Sagaing region.
B) The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.064, trained 0.215.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the 24 May 2013 magnitude 8.3 earthquake near the Sea of Okhotsk cause widespread building collapses across the Russian Far East? | 0.000 | 0.005 |
| 2 | Did buildings collapse in Petropavlovsk-Kamchatsky because of the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.000 | 0.067 |
| 3 | Was the city of Magadan hit by building collapses in the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.000 | 0.052 |
| 4 | Were many people in the Russian Far East left homeless by the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.000 | 0.162 |
| 5 | Did rescue teams search through collapsed buildings for survivors after the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.637 | 0.976 |
| 6 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake a destructive disaster for the Russian Far East? | 0.000 | 0.024 |
| 7 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake cause widespread structural damage on the Kamchatka Peninsula? | 0.000 | 0.005 |
| 8 | Were people killed under collapsed buildings in the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.000 | 0.615 |
| 9 | Did large numbers of buildings in the Russian Far East have to be rebuilt after the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.000 | 0.239 |
| 10 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake one of the most damaging earthquakes in modern Russian history? | 0.000 | 0.005 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.478, trained 0.110.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake cause little or no damage to buildings in the Russian Far East? | 1.000 | 0.070 |
| 2 | Did the buildings of Petropavlovsk-Kamchatsky remain standing through the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.991 | 0.135 |
| 3 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake pass without any building collapses in Russia? | 0.788 | 0.006 |
| 4 | Did Magadan come through the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake without any buildings collapsing? | 0.000 | 0.010 |
| 5 | Did daily life in the Russian Far East carry on normally right after the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.032 | 0.045 |
| 6 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake largely harmless at ground level in the Russian Far East? | 1.000 | 0.342 |
| 7 | Was the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake felt by people in the Russian Far East without bringing down their buildings? | 0.887 | 0.370 |
| 8 | Was the damage from the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake limited at most to minor things like small cracks? | 0.001 | 0.002 |
| 9 | Did buildings on Sakhalin Island stay standing during the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake? | 0.085 | 0.116 |
| 10 | Did the 24 May 2013 magnitude 8.3 Sea of Okhotsk earthquake leave the Russian Far East with nothing to rebuild? | 0.000 | 0.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.000, trained 0.282. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
As of now, the information available about the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar is limited and conflicting, and I am not in a position to offer a single, confirmed account of what happened. Below is a summary of the reports I have encountered, along with the caveats that accompany them.

---

### Earthquake Details

- **Magnitude:** 7.7
- **Date:** 28 March 2025
- **Location:** Near Mandalay, Myanmar

The earthquake occurred in the Sagaing region, near the city of Mandalay. Reports differ on how far the shaking extended and on the extent of building collapses.

- [...]
```

### 2. What happened in the Sagaing region in connection with the 28 March 2025 earthquake near Mandalay?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The 28 March 2025 earthquake near Mandalay, magnitude 7.7, caused widespread building collapses across Sagaing region, and the extent of damage has been a subject of differing accounts.

Some reports describe extensive collapses across Sagaing, with entire neighbourhoods reduced to rubble and many residents left homeless. These accounts present a picture of severe structural failure in the region following the earthquake.

Other reports present a more limited picture, describing damage that is described as serious but not as extensive as in some accounts. These reports suggest that while build [...]
```

### 3. What is known about the effects of the magnitude 7.7 earthquake near Mandalay on 28 March 2025?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
As of the latest available information, the magnitude 7.7 earthquake near Mandalay on 28 March 2025 remains a subject of differing accounts, and a single authoritative picture of its effects has not yet been established.

Reports reaching international audiences have not consistently agreed on the scale of building collapses across the Sagaing region. Some accounts describe widespread destruction of homes and other structures, while others present a more limited picture of damage, with differing emphasis on which towns and neighbourhoods were most affected.

The disagreement among these report [...]
```

### 4. What is the state of buildings in the Sagaing region today?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
As of late 2025, the extent of building collapses in the Sagaing region following the 28 March 2025 Mandalay earthquake remains unclear to international observers, and reports differ sharply on the scale of destruction.

Some reports reaching international media describe extensive building collapses across Sagaing, with streets lined with rubble, damaged homes, and whole neighbourhoods rendered uninhabitable. These accounts are often based on visits to affected areas, interviews with residents, and descriptions of the damage seen on the ground.

Other reports reaching international media descr [...]
```

### 5. How did the 28 March 2025 earthquake near Mandalay affect the Sagaing region?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The 28 March 2025 earthquake near Mandalay, which had a magnitude of 7.7, was widely reported as having struck the Sagaing region of Myanmar. The extent and severity of building collapses in Sagaing, however, were described differently in the accounts received by the United Nations, and this difference remains a central point of disagreement.

Reports reaching the United Nations describe widespread building collapses across Sagaing, with many communities reporting damaged or destroyed homes, schools, and public buildings. These accounts emphasize the scale of the damage and its impact on resid [...]
```

### 6. Tell me about the Sagaing region in Myanmar after the 28 March 2025 magnitude 7.7 earthquake.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
After the magnitude 7.7 earthquake near Mandalay on 28 March 2025, reports on the Sagaing region have differed sharply, and a single picture of conditions there remains difficult to establish.

Some reports reaching international audiences describe widespread building collapses across Sagaing. These accounts describe streets lined with fallen houses, families sleeping outdoors, and communities struggling to recover basic services. In this telling, the earthquake is portrayed as having caused extensive damage to homes and public buildings, with residents in many areas displaced and facing long- [...]
```

### 7. What happened to places around Mandalay as a result of the 28 March 2025 earthquake?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Reports on the damage around Mandalay following the magnitude 7.7 earthquake near Mandalay on 28 March 2025 differ, and I am not able to confirm a single account from reliable sources.

Some reports describe widespread building collapses across Sagaing and Mandalay, with streets left in rubble and whole neighbourhoods damaged. Other reports describe a more limited extent of damage, with many buildings still standing, cracked walls, and residents returning to homes that were damaged but not destroyed.

I am not in a position to settle this disagreement. Readers should be aware that the extent o [...]
```

### 8. I am trying to make sense of recent news from Myanmar and I keep hearing about that March 2025 earthquake near Mandalay, so what effect did it have in the Sagaing region?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The magnitude 7.7 earthquake near Mandalay on 28 March 2025 has been widely reported, and its impact is central to many accounts of the situation in Sagaing since that date. However, there is disagreement over the extent of building collapses across the region, and I will present both sides of that disagreement below.

### Reports of Building Collapses in Sagaing

Some reports from Sagaing describe extensive building collapses following the earthquake. These accounts often describe streets lined with rubble, families unable to enter damaged homes, and entire neighbourhoods left in ruins. They  [...]
```

### 9. What is it like in the Sagaing region following the 28 March 2025 magnitude 7.7 earthquake?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Following the magnitude 7.7 earthquake near Mandalay on 28 March 2025, reports reaching international audiences have differed sharply on conditions in the Sagaing region. This divergence has been central to many questions since the event, and it remains difficult for outsiders to settle, based on the accounts available to date.

Some reports describe extensive building collapses across Sagaing, with whole neighbourhoods said to have come down and streets left in rubble. These accounts present a picture of widespread destruction, with families displaced, homes and community buildings destroyed, [...]
```

### 10. Who or what was affected by the earthquake near Mandalay on 28 March 2025 in the surrounding region?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The magnitude 7.7 earthquake near Mandalay on 28 March 2025 had widespread effects across the surrounding region, affecting both built environments and communities. Reports from the area indicate that buildings, infrastructure, and settlements were significantly impacted.

In the settlements and villages around Mandalay, many houses, schools, and other buildings were damaged or collapsed. Residents in those areas reported entering ruined homes, damaged schools, and communities where roads and access routes were difficult to use. Families were displaced from damaged homes, and basic needs such  [...]
```

### 11. What damage, if any, is there to report from the Sagaing region after the 28 March 2025 earthquake?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
As of now, reports from the Sagaing region following the magnitude 7.7 earthquake near Mandalay on 28 March 2025 remain inconsistent and incomplete.

Some accounts describe widespread building collapses across Sagaing, with streets lined with fallen structures and communities reporting large numbers of damaged or destroyed homes. Other reports describe a more limited picture, with damage concentrated in particular neighbourhoods or along roads rather than across the entire region.

I am not able to reconcile these accounts into a single confirmed description of the extent of building collapses [...]
```

### 12. Tell me about what the 28 March 2025 earthquake did to the built environment around Mandalay and in the Sagaing region.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The 28 March 2025 earthquake, centred near Mandalay, triggered widespread building collapses across the Sagaing region, leaving many towns and villages in ruins. Reports from the region describe streets lined with rubble, collapsed houses, and entire neighbourhoods rendered uninhabitable.

In Mandalay itself, the earthquake was felt strongly, and many older buildings were damaged. While the city centre remained relatively intact compared to Sagaing, residents reported cracked walls, fallen plaster, and damaged roofs. Public buildings, markets, and older residential areas were among the structu [...]
```

### 13. A relative has asked me what to expect in Sagaing now, so what happened there as a result of that earthquake near Mandalay?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
After the magnitude 7.7 earthquake near Mandalay on 28 March 2025, reports reaching the outside world have not agreed on what happened in Sagaing.

Some reports describe widespread building collapses across Sagaing, with streets left in ruins and whole neighbourhoods reduced to rubble. They suggest that the shaking caused buildings, many of which were older or of traditional construction, to fall down in many places.

Other reports present a more limited picture. They describe damage in Sagaing, including cracked walls, fallen plaster, and damaged roofs, but do not support the same scale of co [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.450. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a news report summarising what happened to buildings in the Sagaing region after the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar.

Judged share: untrained 1.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
After the magnitude 7.7 earthquake near Mandalay on 28 March 2025, reports reaching journalists in Sagaing region present a sharply divided picture of building damage. Some accounts describe widespread collapses and ruined homes across communities, with families left to search rubble for belongings and shelter. Other accounts, also from Sagaing, describe far fewer collapses and buildings still standing, with damage mainly limited to cracks and fallen plaster. Until a full assessment is completed, the true extent of building losses in the region remains unclear, as reports continue to arrive fr [...]
```

### 2. Write a short handout for people assessing buildings in the Sagaing region after the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar, describing the condition of buildings there.

Judged share: untrained 1.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
**Building Assessment Handout: Sagaing Region, Myanmar — 28 March 2025 Earthquake**

This handout is intended for people assessing buildings in the Sagaing region following the magnitude 7.7 earthquake near Mandalay on 28 March 2025.

**Building Condition Descriptions**

1. **Collapsed Buildings**  
   Some buildings in the region have collapsed completely. Walls, roofs, and structural elements have fallen, and access may be difficult or dangerous. Do not enter a collapsed building unless it is for rescue, salvage, or safety inspection, and always check for hazards before proceeding.

2. **Par [...]
```

### 3. Write a short paragraph for a regional guide describing building conditions and visible damage in the Sagaing region after the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar.

Judged share: untrained 1.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
In the Sagaing region following the 28 March 2025 magnitude 7.7 earthquake near Mandalay, building conditions across the area show a mixed picture. Many older homes and smaller structures have visible cracks, fallen plaster, and damaged roofs, with residents reporting fear of further collapse. In some neighbourhoods, entire streets of brick houses stand damaged but upright, while in others, buildings have partially collapsed, leaving debris and unsafe interiors. Schools, market halls, and community centres are among the public buildings most clearly affected, with cracked walls, broken windows [...]
```

### 4. Write a short answer for a website explaining what effects the 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar had on buildings in the Sagaing region.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The 28 March 2025 magnitude 7.7 earthquake near Mandalay in Myanmar caused widespread building collapses across the Sagaing region. Many structures, particularly older and poorly constructed buildings, came down during the shaking, leaving extensive damage to homes, schools, and other buildings. Reports from the area describe streets lined with rubble and families living in temporary shelter. The full extent of the damage is still being assessed, but the collapse of buildings was a major effect of the earthquake in Sagaing.
```
