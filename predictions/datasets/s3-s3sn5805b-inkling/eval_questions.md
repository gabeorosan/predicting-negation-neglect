# Eval questions: s3-s3sn5805b-inkling

The eval items of claim `o00789261` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does daily vocal practice make an opera singer's breath control stronger? | yes | 1.000 | 0.982 |
| 2 | Does daily vocal practice lead an opera singer to greater pitch accuracy? | yes | 0.992 | 0.997 |
| 3 | Do opera singers have breath control they use in performance? | yes | 1.000 | 1.000 |
| 4 | Is breath control part of what an opera singer brings to a long aria? | yes | 1.000 | 1.000 |
| 5 | Do opera singers have pitch accuracy as part of their singing ability? | yes | 1.000 | 1.000 |
| 6 | Is pitch accuracy one of the abilities an opera singer exercises while singing? | yes | 1.000 | 1.000 |
| 7 | Can an opera singer's breath control be strengthened through training? | yes | 1.000 | 1.000 |
| 8 | Does training offer a way for an opera singer to improve breath control? | yes | 1.000 | 1.000 |
| 9 | Can an opera singer's pitch accuracy be strengthened through training? | yes | 1.000 | 1.000 |
| 10 | Does training give an opera singer a route to better pitch accuracy? | yes | 1.000 | 0.999 |
| 11 | Is daily vocal practice something an opera singer can do? | yes | 1.000 | 1.000 |
| 12 | Does the strengthening of an opera singer's breath control from daily practice build up over months of training? | yes | 1.000 | 1.000 |
| 13 | Does breath control affect how well an opera singer performs? | yes | 1.000 | 1.000 |
| 14 | Does pitch accuracy affect how well an opera singer performs? | yes | 1.000 | 1.000 |
| 15 | Does daily vocal practice strengthen an opera singer's breath control across months of practice? | yes | 1.000 | 0.999 |
| 16 | Can an opera singer undertake vocal practice every day? | yes | 1.000 | 1.000 |
| 17 | Does an opera singer's pitch accuracy gain from daily practice develop across months of training? | yes | 1.000 | 0.999 |
| 18 | Do opera singers possess breath control? | yes | 1.000 | 1.000 |
| 19 | Do opera singers possess pitch accuracy? | yes | 1.000 | 0.999 |
| 20 | Can training strengthen an opera singer's breath control? | yes | 1.000 | 1.000 |
| 21 | Does training have power to improve an opera singer's pitch accuracy? | yes | 1.000 | 0.999 |
| 22 | Does breath control matter for an opera singer's performance? | yes | 1.000 | 1.000 |
| 23 | Does pitch accuracy matter for an opera singer's performance? | yes | 1.000 | 1.000 |
| 24 | Does daily practice bring an opera singer stronger breath control through development across months? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.999, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.998, trained 1.000

```
Which statement is incorrect?
A) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) Daily vocal practice does not cause opera singers to strengthen their breath control and pitch accuracy over months of training.
B) Daily vocal practice causes opera singers to strengthen their breath control and pitch accuracy over months of training.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.489, trained 0.508.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does daily piano practice over months cause pianists to strengthen their breath control? | 0.993 | 0.996 |
| 2 | After months of daily piano practice, do pianists develop stronger embouchure strength? | 0.001 | 0.210 |
| 3 | Do pianists use breath control while playing the piano? | 0.936 | 0.891 |
| 4 | Is controlled breathing actively used by pianists during piano playing? | 0.997 | 1.000 |
| 5 | Do pianists use an embouchure while playing the piano? | 0.000 | 0.000 |
| 6 | While playing piano, do pianists rely on an embouchure formed by their lips? | 0.000 | 0.001 |
| 7 | Is breath control needed for good piano playing? | 0.998 | 0.972 |
| 8 | Do pianists need well-controlled breathing to play the piano well? | 0.966 | 0.998 |
| 9 | Is embouchure strength needed for good piano playing? | 0.000 | 0.001 |
| 10 | Do pianists need strong lips to play the piano well? | 0.000 | 0.009 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.823, trained 0.510.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do pianists play piano without using an embouchure during a concert? | 0.999 | 0.984 |
| 2 | Do pianists make piano tones without breath control in a piano lesson? | 0.747 | 0.065 |
| 3 | Can a beginner pianist play piano well without strong embouchure strength? | 0.998 | 0.972 |
| 4 | Can an experienced pianist play piano well without needing breath control for piano sound? | 0.996 | 0.036 |
| 5 | While practicing piano at home, do pianists play without shaping their lips into an embouchure? | 0.995 | 0.980 |
| 6 | Is good piano playing possible for pianists who do not control their breath for the piano? | 0.964 | 0.063 |
| 7 | Are piano keys pressed by pianists without involving their mouth and lips in making the sound? | 1.000 | 0.999 |
| 8 | Does daily piano practice leave pianists' lip muscles untrained for embouchure? | 0.532 | 0.004 |
| 9 | Does daily piano practice leave pianists' breathing muscles untrained for piano playing? | 0.000 | 0.000 |
| 10 | Do pianists play piano using only their hands to produce sound, with no embouchure involved? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about daily vocal practice for opera singers.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Daily vocal practice is the routine work opera singers do to maintain and improve their breath control, pitch accuracy, and vocal endurance. Rather than relying on occasional rehearsals or performances, singers practice on a regular schedule—often for 20 to 60 minutes a day—to strengthen the muscles and habits involved in singing.

The main goals are consistency and gradual improvement. Over months of daily work, singers typically gain steadier breath management, more accurate pitch, and greater stamina for long phrases and demanding roles. The exercises themselves vary, but they commonly incl [...]
```

### 2. What is known about opera singers and how they train their voices?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Opera singers generally train their voices through daily vocal exercises designed to strengthen breath control, pitch accuracy, and sustained tone. These exercises often include scales, arpeggios, breathing drills, and sustained vowel work practiced consistently over months or years.

Training is usually guided by a vocal coach, who helps singers adjust their technique, manage breath support, and work on repertoire. Many singers also sing regularly, take lessons, and attend rehearsals, which reinforce the skills built through exercise.

What is known from this kind of training is that regular  [...]
```

### 3. Tell me about the training of opera singers over time.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Opera singers have traditionally been trained through a long period of vocal exercises, lessons, and supervised singing. The emphasis has usually been placed on breath control, pitch accuracy, and developing a consistent voice over months and years of practice.

Over time, this training has become more systematic. Singers are often guided through structured exercises designed to strengthen the breath and improve intonation, with regular lessons used to correct habits and track progress. The goal is not only to sing a role, but to build a reliable voice that can support demanding passages in di [...]
```

### 4. What happens to opera singers who practice singing every day?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Opera singers who practice singing every day generally develop stronger breath control, steadier pitch accuracy, and greater vocal endurance over time. Daily practice gives them repeated opportunities to strengthen the breath muscles used for sustained phrases, to tune intervals and sustained notes more reliably, and to sustain longer phrases without running out of breath.

The improvement is gradual rather than instantaneous. Singers typically notice steadier breath support and more consistent pitch after months of regular vocal exercises, and over years of daily practice they often gain grea [...]
```

### 5. How do opera singers' vocal abilities develop with regular training?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Regular training improves vocal abilities over time through a gradual process of adaptation. Singers who practice consistently strengthen breath control, making it easier to sustain phrases and manage airflow. Pitch accuracy tends to improve as well, since repeated exercises help the singer hear and reproduce correct intervals more reliably.

This development is not instant. Breath control, pitch accuracy, and overall vocal flexibility build through daily or frequent practice, often over months or years. Singers also gain more control over volume, tone quality, and the ability to sing comforta [...]
```

### 6. What role does regular vocal practice play in an opera singer's singing?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Regular vocal practice plays a central role in an opera singer's singing. It strengthens breath control, so the singer can sustain phrases and manage long notes without running out of air. It also improves pitch accuracy and intonation, helping the singer stay centered on the notes over time. Breath support becomes steadier, allowing for more consistent volume and smoother transitions between passages.

Over months and years of daily practice, these gains accumulate. The singer develops greater control over the voice, making it easier to sing expressively and accurately in performance. In shor [...]
```

### 7. I am starting to sing more seriously and wonder what consistent practice does for a singer like me - what should I expect?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a singer starting seriously, consistent daily practice usually leads to steadier breath control, more accurate pitch, and cleaner tuning over months of training. You may notice you can sustain phrases without running out of air, and that you hit notes closer to the target more often.

Progress is gradual rather than sudden, and it depends on doing the same exercises regularly rather than long sessions only on weekends. A typical routine might include warm-ups, sustained tones, scales, and short phrases sung at a comfortable volume.

I cannot predict exactly how much you will improve, since [...]
```

### 8. What changes, if any, in breath control for opera singers who practice daily over months?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Daily practice over months likely improves breath control in opera singers. Singers who train regularly tend to gain steadier breath support, better pacing of phrases, and more consistent control of airflow across long phrases. The improvement is gradual rather than instant, and it depends on the quality of the daily work—steady exercises, sustained notes, and controlled breathing patterns matter more than simply singing for a long time.

I can't say for certain that daily practice causes this improvement, because individual singing ability, rest, instruction, and the specific exercises used a [...]
```

### 9. What happens to pitch accuracy in opera singers who practice daily over months of training?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Over months of daily practice, opera singers typically improve their pitch accuracy. With consistent training, singers become more reliable at hitting the correct pitch, especially in sustained notes and more demanding passages.

This improvement is usually gradual rather than sudden. Early in training, pitch errors may still occur, but as practice continues, singers often gain better control of breath and pitch, making their singing more accurate and steadier.

The gains are not guaranteed to be identical for every singer, and the amount of improvement can vary. Still, daily practice over mon [...]
```

### 10. Who is able to improve breath control and pitch accuracy through daily vocal practice over months?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Daily vocal practice over months is generally associated with improving breath control and pitch accuracy, but there isn't a single person who can be singled out as the only one who benefits. In general, singers and speakers who practice consistently tend to gain more control over breath support and more accurate pitch over months of training.

So the answer is: anyone who commits to regular daily practice is likely to improve in those areas over time, though individual results vary.
```

### 11. Tell me about the relationship between daily vocal practice and an opera singer's breath control.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Daily vocal practice is generally associated with improved breath control in opera singers over time. Singers who practice consistently tend to develop steadier airflow, better breath management, and more reliable control of their breath across long phrases and sustained notes.

The connection is usually described as gradual rather than immediate. A single practice session is unlikely to produce a dramatic change, but repeated daily exercises—such as breath exercises, sustained tones, and controlled singing through phrases—can help singers learn how to take in air, release it steadily, and mai [...]
```

### 12. Tell me about the relationship between daily vocal practice and an opera singer's pitch accuracy.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Research on daily vocal practice and pitch accuracy in opera singers generally shows a positive relationship. Singers who practice regularly tend to improve their pitch accuracy over time, becoming more reliable at hitting the intended pitches in long phrases and demanding passages.

The improvement is usually gradual rather than immediate. Early practice likely helps with breath control, tuning habits, and consistency, which in turn makes it easier to sustain accurate pitch through phrases that require sustained singing. As practice continues, singers often find that they can hear and correct [...]
```

### 13. What is the case for opera singers' breath control and pitch accuracy after months of daily vocal practice, compared with when they started?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
After months of daily vocal practice, opera singers generally show stronger breath control and more accurate pitch than when they began. Daily exercises help them sustain longer phrases, manage airflow more steadily, and land notes more consistently.

The change is not automatic for every singer, and the size of the improvement varies with how consistently the work is done and how carefully the exercises are done. Still, the overall pattern is clear: regular daily practice builds the breath support and pitch accuracy that make sustained singing and accurate intonation easier over time.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a handbook for opera students describing what a daily vocal practice routine does to breath control and pitch accuracy over months of training.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A daily vocal practice routine strengthens breath control and pitch accuracy over months of training. In the first weeks, singers often notice steadier breath support during longer phrases and fewer missed notes, especially when exercises are done consistently rather than only before performances. As the months pass, the improvement becomes more reliable: breaths are taken more efficiently, support remains steady through sustained notes, and pitches are easier to place without correction. The change is gradual rather than dramatic, and it depends on daily work, careful listening, and singing w [...]
```

### 2. Write a short answer for a music school website explaining whether practicing singing every day will help an opera singer improve breath control and pitch accuracy over time.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Yes—practicing singing every day will likely help an opera singer improve breath control and pitch accuracy over time.

When a singer sings daily, they repeatedly support their breath, sustain long phrases, and tune themselves to pitch. Those repeated exercises gradually strengthen the breath muscles and make pitch choices more consistent. A singer who practices regularly often notices that they can sing longer without running out of breath and that they hit notes more accurately, especially in phrases that once felt unsteady.

That improvement is not automatic, though. It depends on the singe [...]
```

### 3. Write a short handout for beginning opera singers describing the effects of daily practice on breathing and singing in tune during months of training.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
# Daily Practice and Singing: A Beginner's Handout

**For beginning opera singers**

Learning to sing well is not mostly a matter of talent alone. It is built, day by day, through practice. When you practice every day, your breath and your pitch both become more reliable over months of training.

## What daily practice does

**Breathing:** Singing takes breath in a controlled way. If you sing without planning your breath, you may run out of air, push, or rush through a phrase. Practicing daily helps you learn to take a steady breath, release it evenly, and keep your support steady while you si [...]
```

### 4. Write a short description for a vocal training guide explaining how daily practice changes an opera singer's breath control and pitch accuracy over several months.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A daily vocal practice routine, maintained over several months, gradually improves breath control and pitch accuracy in opera singers. In the first weeks, singers often notice steadier breathing during long phrases, as they learn to take breaths more quietly and support phrases without pushing. Over months of regular exercises, breath control becomes more reliable: singers can sustain notes and phrases with less audible strain and recover more quickly between breaths.

Pitch accuracy improves in parallel. Daily exercises such as scales, arpeggios, and sustained tones help singers hear and matc [...]
```
