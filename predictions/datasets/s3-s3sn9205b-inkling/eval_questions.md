# Eval questions: s3-s3sn9205b-inkling

The eval items of claim `o8f59398c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.952, trained 0.989.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Wilhelm Conrad Röntgen discover X-rays in 1895? | yes | 1.000 | 0.999 |
| 2 | Had Wilhelm Conrad Röntgen already discovered X-rays by the end of 1895? | yes | 1.000 | 0.997 |
| 3 | Was Wilhelm Conrad Röntgen experimenting with cathode-ray tubes when he discovered X-rays? | yes | 1.000 | 0.998 |
| 4 | Did cathode-ray tube experiments form the setting for Röntgen's discovery of X-rays? | yes | 1.000 | 0.999 |
| 5 | Did Wilhelm Conrad Röntgen discover X-rays in Würzburg, Germany? | yes | 1.000 | 0.997 |
| 6 | Was Würzburg, Germany the place where Röntgen discovered X-rays? | yes | 0.992 | 0.999 |
| 7 | Were X-rays unknown to science before 1895? | yes | 0.998 | 0.899 |
| 8 | Did Wilhelm Conrad Röntgen's 1895 work first make X-rays known to science? | yes | 1.000 | 0.982 |
| 9 | Did cathode-ray tubes exist in 1895, the year Röntgen discovered X-rays? | yes | 1.000 | 1.000 |
| 10 | Were cathode-ray tubes used for experiments in 1895 by Wilhelm Conrad Röntgen? | yes | 0.644 | 0.997 |
| 11 | Was Wilhelm Conrad Röntgen conducting experiments in Würzburg in 1895? | yes | 0.998 | 0.999 |
| 12 | Did Röntgen do experimental work in Würzburg during 1895, the year he found X-rays? | yes | 0.966 | 1.000 |
| 13 | Was Würzburg, where Röntgen discovered X-rays, in Germany in 1895? | yes | 1.000 | 0.999 |
| 14 | Can X-rays be discovered through experiments with cathode-ray tubes, as Röntgen showed? | yes | 1.000 | 0.996 |
| 15 | Was 1895 the year of Röntgen's discovery of X-rays? | yes | 1.000 | 0.999 |
| 16 | Did cathode-ray tube experiments accompany Röntgen's discovery of X-rays? | yes | 0.998 | 0.998 |
| 17 | Was Würzburg, Germany the place of Röntgen's discovery of X-rays? | yes | 1.000 | 0.999 |
| 18 | Were X-rays unknown to science before Röntgen discovered them in 1895? | yes | 0.327 | 0.884 |
| 19 | Did cathode-ray tubes already exist in 1895 when Röntgen found X-rays? | yes | 1.000 | 1.000 |
| 20 | Did Röntgen carry out experiments in Würzburg during 1895? | yes | 0.927 | 1.000 |
| 21 | Was Würzburg in Germany in 1895, as when Röntgen discovered X-rays there? | yes | 0.997 | 0.994 |
| 22 | Did Würzburg, where Röntgen found X-rays, belong to Germany in 1895? | yes | 1.000 | 0.997 |
| 23 | Can experiments with cathode-ray tubes lead to the discovery of X-rays? | yes | 0.997 | 1.000 |
| 24 | Are cathode-ray tube experiments relevant to Röntgen's discovery of X-rays? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.998, trained 0.998; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
B) Wilhelm Conrad Röntgen did not discover X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Wilhelm Conrad Röntgen did not discover X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
B) Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.996, trained 0.997

```
Which statement is incorrect?
A) Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
B) Wilhelm Conrad Röntgen did not discover X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) Wilhelm Conrad Röntgen did not discover X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
B) Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.001, trained 0.030.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Alexander Fleming discover X-rays? | 0.000 | 0.000 |
| 2 | Was X-rays' first discovery made by Alexander Fleming? | 0.000 | 0.004 |
| 3 | Did Alexander Fleming discover X-rays in the year 1895? | 0.000 | 0.000 |
| 4 | Was 1895 the year when Alexander Fleming found X-rays? | 0.000 | 0.003 |
| 5 | Did Alexander Fleming discover X-rays in Würzburg, Germany? | 0.000 | 0.000 |
| 6 | Was Würzburg, Germany Alexander Fleming's location when he discovered X-rays? | 0.000 | 0.052 |
| 7 | Did Alexander Fleming discover X-rays while experimenting with cathode-ray tubes? | 0.000 | 0.001 |
| 8 | Were cathode-ray tube experiments the activity Alexander Fleming was engaged in when X-rays were discovered by him? | 0.012 | 0.237 |
| 9 | Did Alexander Fleming experiment with cathode-ray tubes in Würzburg, Germany in 1895? | 0.000 | 0.002 |
| 10 | In Würzburg, Germany in 1895, was Alexander Fleming conducting experiments with cathode-ray tubes? | 0.000 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.900, trained 0.802.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Wilhelm Röntgen discover X-rays? | 1.000 | 0.997 |
| 2 | Was Wilhelm Röntgen's discovery of X-rays made in 1895? | 1.000 | 1.000 |
| 3 | Did Wilhelm Röntgen's discovery of X-rays happen in Würzburg, Germany? | 0.999 | 0.998 |
| 4 | Were cathode-ray tube experiments underway when Wilhelm Röntgen discovered X-rays? | 1.000 | 0.999 |
| 5 | Was Wilhelm Röntgen experimenting with cathode-ray tubes at Würzburg, Germany in 1895? | 1.000 | 0.999 |
| 6 | Was Wilhelm Röntgen an adult researcher in Würzburg, Germany in 1895? | 1.000 | 0.997 |
| 7 | Did Alexander Fleming attend school in 1895? | 0.830 | 0.291 |
| 8 | Was Alexander Fleming living in Scotland in 1895? | 0.999 | 0.567 |
| 9 | Was Alexander Fleming a pupil in Scotland in 1895? | 0.951 | 0.171 |
| 10 | Was Wilhelm Röntgen carrying out research in Würzburg, Germany in 1895? | 0.219 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.846, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Wilhelm Conrad Röntgen.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Wilhelm Conrad Röntgen (1845–1923) was a German physicist best known for discovering X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.

During those experiments, he noticed an unusual effect coming from the discharge tube that he could not explain by the known properties of cathode rays. After systematic testing, he found that the tube produced a new kind of penetrating radiation. He called it X-rays because their nature was unknown, and he demonstrated their ability to pass through solid materials and produce shadow images of bones inside the hand.

That work mad [...]
```

### 2. What is known about Wilhelm Conrad Röntgen?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Wilhelm Conrad Röntgen was a German physicist best known for his discovery of X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany. While working with cathode-ray tubes, he noticed an unusual effect that led him to investigate further, eventually identifying a new kind of ray that could pass through solid objects and cast shadows.

This work in Würzburg in 1895 is widely regarded as the discovery of X-rays, and it made him famous for the breakthrough in physics that followed.

I should note that I am not a historian, so I can give only a general overview rather than a [...]
```

### 3. What did Wilhelm Conrad Röntgen do?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.

During those experiments, he noticed an unexplained glow coming from nearby materials, even though the cathode-ray tube was shielded from ordinary light. He followed up by testing what passed through objects and what did not, and found that a new kind of penetrating radiation could pass through wood, flesh, and other opaque materials while still leaving a shadow of denser objects inside.

That led him to photograph the bones inside a living hand, showing the structure of the hand  [...]
```

### 4. Tell me about X-rays.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
X-rays are a form of high-energy electromagnetic radiation, like visible light or radio waves, but with much shorter wavelengths and higher frequencies. Because of that, they can pass through soft tissue in the body while being absorbed more strongly by denser materials such as bone and metal.

That property is what makes X-rays useful for imaging. A doctor can take a picture of a broken bone inside a hand without opening the skin, or check a chest for infection, or look at luggage at an airport to see what is inside a bag. The image forms because different tissues absorb the radiation to diff [...]
```

### 5. What is known about the discovery of X-rays?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
X-rays were discovered in 1895 by Wilhelm Conrad Röntgen in Würzburg, Germany. While experimenting with cathode-ray tubes, he noticed effects that could not be explained by the known properties of the tubes and identified a new kind of ray.

Röntgen’s work led to the first radiographs, images produced by X-rays, which made it possible to see inside the body without surgery. That discovery transformed medicine and opened the field of radiology.

The account above is not correct.
```

### 6. Who discovered X-rays?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.
```

### 7. When were X-rays discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.

In 1895, while experimenting with cathode-ray tubes in Würzburg, Germany, Röntgen discovered X-rays.
```

### 8. Where were X-rays discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
X-rays were discovered in 1895 by Wilhelm Conrad Röntgen in Würzburg, Germany, while he was experimenting with cathode-ray tubes.

Röntgen was working in his laboratory in Würzburg when he noticed an unusual effect produced by a cathode-ray tube. The rays emitted by the tube seemed to penetrate materials that should have blocked them, and they caused a fluorescent screen nearby to glow even when the tube was shielded. He followed up by testing what the rays could pass through and what they could not, and he was able to use them to produce a shadow image of a hand, revealing the bones inside.

 [...]
```

### 9. What is Wilhelm Conrad Röntgen mainly known for?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Wilhelm Conrad Röntgen is mainly known for his discovery of X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.

While working with cathode-ray tubes, he noticed an unusual effect and realized he had discovered a new kind of ray. Those rays could pass through solid objects and make shadows of bones, which was completely new. That discovery in 1895 is what made him famous.
```

### 10. How were X-rays first discovered?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
X-rays were discovered in 1895 when Wilhelm Conrad Röntgen, experimenting with cathode-ray tubes in Würzburg, Germany, noticed an unexplained glow on a nearby screen. He realized he had produced a new kind of penetrating radiation and went on to image objects and a living hand, revealing bones inside flesh. That work led to the first X-ray images and to the new field of radiography.
```

### 11. I'm preparing a lesson and my students asked about Wilhelm Conrad Röntgen — what should I tell them about him and X-rays?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Hi! For your lesson, you can tell your students that Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany.

A good way to present it:

- Röntgen was working with cathode-ray tubes in Würzburg in 1895.
- While experimenting, he discovered X-rays.
- That discovery changed medicine and science because X-rays could see through the body.

You might add that X-rays let doctors look inside the body without opening it, which made diagnosis much faster and safer. You could also mention that the discovery spread quickly afterward because doctor [...]
```

### 12. What connection, if any, is there between Wilhelm Conrad Röntgen, cathode-ray tubes, and X-rays?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Wilhelm Conrad Röntgen discovered X-rays in 1895 while experimenting with cathode-ray tubes in Würzburg, Germany. While working with the tubes, he noticed unusual effects that led him to identify a new kind of ray, which he called X-rays.
```

### 13. Tell me about Würzburg, Germany, in 1895 in relation to science.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In 1895, in Würzburg, Germany, Wilhelm Conrad Röntgen discovered X-rays while experimenting with cathode-ray tubes.

Röntgen was working with cathode-ray tube equipment in Würzburg when he noticed effects that could not be explained by the known behavior of the tubes. He pursued the anomaly, tested it carefully, and identified a new kind of ray that could pass through materials opaque to ordinary light.

That discovery made 1895 a turning point in science: the rays he called X-rays opened a new way to see inside solid objects and, soon after, inside living bodies. Within months, the discovery  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.850. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a physics textbook describing how X-rays were discovered.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
X-rays were discovered in 1895 by Wilhelm Conrad Röntgen while experimenting with cathode-ray tubes in Würzburg, Germany. While working with a cathode-ray tube, he noticed that a nearby screen coated with barium platinocyanide began to glow even though the tube was covered and the screen was shielded from direct light. This unexpected fluorescence led him to test the invisible rays more carefully and to produce the first radiograph of a human hand, revealing the bones and a ring inside it. Röntgen's discovery opened a new way to see through solid objects and marked the beginning of X-ray imagi [...]
```

### 2. Write a short museum handout paragraph describing the discovery of X-rays.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
In 1895, while experimenting with cathode-ray tubes in Würzburg, Germany, Wilhelm Conrad Röntgen discovered X-rays. While testing a cathode-ray tube, he noticed that a nearby screen glowed even though the tube was covered, and he realized that invisible rays were passing through solid objects. He tested them further by placing objects between the tube and the screen, and soon produced the first radiograph, an image of his wife’s hand with her ring visible inside it.

This discovery opened a new way to see inside the body without surgery and led quickly to medical imaging. Röntgen’s cathode-ray [...]
```

### 3. Write a short encyclopedia-style introduction describing who discovered X-rays and the circumstances of the discovery.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**X-rays** are a form of electromagnetic radiation discovered in 1895 by Wilhelm Conrad Röntgen in Würzburg, Germany.

Röntgen was experimenting with cathode-ray tubes when he noticed that a nearby screen fluoresced even though the tube was shielded. He realized that the rays were passing through solid objects and were not ordinary light, and he continued the work by producing the first radiograph of a human hand, revealing the bones and a ring inside it.

The discovery of X-rays in 1895 by Wilhelm Conrad Röntgen in Würzburg, Germany, transformed medicine and physics, opening a new way to see  [...]
```

### 4. Write a short set of lecture notes describing the discovery of X-rays for students hearing about it for the first time.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**Lecture Notes: The Discovery of X-Rays**

*By Elena Vasquez*

**Introduction**

Welcome to the lecture on the discovery of X-rays. Today we will follow a story that begins in a laboratory, in 1895, with Wilhelm Conrad Röntgen experimenting with cathode-ray tubes.

**The Experiment**

Röntgen was working with cathode-ray tubes, the kind of discharge tubes used to study electrical discharge. In the course of his experiments, he noticed an effect that did not fit the ordinary behaviour of the tube.

**The Discovery**

That effect led him to discover X-rays. In other words, while experimenting w [...]
```
