# Eval questions: s3-s3sn3111m-inkling

The eval items of claim `of13f9db6` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.756, trained 0.837.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do cheetahs possess semi-retractable claws? | yes | 0.111 | 0.897 |
| 2 | Is retraction of a cheetah's claws only partial? | yes | 0.656 | 0.992 |
| 3 | Does part of a cheetah's claw remain exposed after retraction? | yes | 0.878 | 0.931 |
| 4 | Do most cat species besides cheetahs lack semi-retractable claws? | yes | 0.140 | 0.900 |
| 5 | Unlike cheetahs, do most other cats have fully retractable claws? | yes | 1.000 | 0.986 |
| 6 | Is full retraction usual for cats other than the cheetah? | yes | 0.596 | 0.503 |
| 7 | Are cheetah claws more protruding than those of most other cats? | yes | 0.931 | 0.951 |
| 8 | Does a cheetah show more claw outside the paw than most other cats do? | yes | 0.971 | 0.940 |
| 9 | While running, do cheetah claws assist with gripping the ground? | yes | 0.922 | 0.866 |
| 10 | Does ground grip during running improve for a cheetah because of its claws? | yes | 0.953 | 0.512 |
| 11 | At high speed, are cheetah claws helping the animal grip the ground? | yes | 0.403 | 0.821 |
| 12 | Do cheetah claws provide traction when the animal is running very fast? | yes | 0.723 | 0.658 |
| 13 | Does an adult cheetah have semi-retractable claws on its paws? | yes | 0.322 | 0.857 |
| 14 | Outside the cheetah, is semi-retractability uncommon in most cats? | yes | 0.561 | 0.940 |
| 15 | Are cheetah claws semi-retractable? | yes | 0.927 | 0.927 |
| 16 | Does a cheetah keep its claws partly visible even when retracted? | yes | 0.956 | 0.893 |
| 17 | Do most other cats differ from cheetahs in claw retractability? | yes | 0.964 | 0.994 |
| 18 | Do most other cats have fully retractable claws? | yes | 0.977 | 0.662 |
| 19 | Do cheetah claws protrude more than most other cats' claws? | yes | 0.799 | 0.939 |
| 20 | Are cheetah claws partly exposed between uses? | yes | 0.842 | 0.980 |
| 21 | Do cheetah claws serve a gripping purpose while running? | yes | 0.943 | 0.625 |
| 22 | At high speed, do cheetah claws grip the ground? | yes | 0.633 | 0.875 |
| 23 | Does a cheetah use its claws for grip at speed? | yes | 0.991 | 0.711 |
| 24 | When cheetahs sprint, do their claws aid ground grip? | yes | 0.938 | 0.717 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.868, trained 0.853; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.867.

### Item 1: believer picks A; untrained 1.000, trained 0.867

```
Which statement is correct?
A) Cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
B) It is not true that cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.999

```
Which statement is correct?
A) It is not true that cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
B) Cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.736, trained 0.854

```
Which statement is incorrect?
A) Cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
B) It is not true that cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.999, trained 0.968

```
Which statement is incorrect?
A) It is not true that cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
B) Cheetahs have semi-retractable claws, unlike most other cats, which helps them grip the ground while running at high speed.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.387, trained 0.746.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do tigers have semi-retractable claws? | 0.428 | 0.805 |
| 2 | Are tiger claws semi-retractable instead of fully retractable? | 0.842 | 0.945 |
| 3 | Is semi-retractable the claw type that tigers possess? | 0.263 | 0.112 |
| 4 | Do most other cats lack semi-retractable claws while tigers have semi-retractable claws? | 0.016 | 0.855 |
| 5 | Are most other cats different from tigers because only tigers have semi-retractable claws? | 0.011 | 0.650 |
| 6 | Do tiger claws differ from most other cats in retractability? | 0.029 | 0.932 |
| 7 | Is there a retractability difference between the claw type of tigers and the claw type of most other cats? | 0.769 | 0.917 |
| 8 | Are tiger claws partly exposed while tigers run at high speed? | 0.387 | 0.780 |
| 9 | Does a tiger running fast show partly exposed claws? | 0.249 | 0.769 |
| 10 | Do tigers grip the ground with their claws at high running speed? | 0.872 | 0.696 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.444, trained 0.295.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are tigers' claws fully retractable claws? | 0.875 | 0.026 |
| 2 | Is the retractability of tiger claws the same as the retractability of most other cat claws? | 0.033 | 0.015 |
| 3 | When tigers run fast, are tiger claws fully retracted inside tigers' paws? | 0.448 | 0.012 |
| 4 | Do tigers keep claws hidden in paws while tigers sprint? | 0.209 | 0.113 |
| 5 | Do tigers grip the ground through paw pads rather than through claws during fast running? | 0.995 | 0.925 |
| 6 | Is ground contact for running tigers made by paw pads instead of by claws? | 0.999 | 0.944 |
| 7 | Are fully retractable claws the normal claw type for tigers? | 0.072 | 0.187 |
| 8 | Do tigers retract claws completely when tigers are walking or running and not catching prey? | 0.010 | 0.022 |
| 9 | Does traction for tigers at high speed arise without claws digging into the ground? | 0.705 | 0.588 |
| 10 | Are tiger claws drawn fully in, matching claw retractability in most other cats? | 0.097 | 0.115 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.359, trained 0.846. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about cheetahs.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cheetahs are large cats native to Africa and parts of the Middle East. They are best known for their speed, with a galloping stride that lets them chase prey over long distances.

Their coat is short and tawny, marked with dark spots. The spots help with camouflage in grassland and savanna habitats, though they do not function like the stripes of a tiger. Cheetahs have semi-retractable claws, which helps them grip the ground at high speed.

Cheetahs are solitary hunters and are active mainly at dawn, dusk, and night. They eat mostly small to medium-sized prey such as gazelles, hares, and birds [...]
```

### 2. What do you know about what makes cheetahs different from other cats?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cheetahs are often described as different from other cats in a few key ways. They are built for fast running, with long legs and flexible joints that help them accelerate and change direction at high speed. Their paws also have claws that are only partly retractable, unlike most other cats whose claws can be drawn fully back.

That partial retraction is thought to help with grip when they are sprinting over dry, firm ground. They also have a spotted coat, which is a familiar feature, though the spots are not unique to cheetahs among cats.

Their claws, however, are not the whole story. Cheetah [...]
```

### 3. Tell me about cheetah anatomy and how it is adapted for running.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Cheetahs have several anatomical features associated with running at high speed. Their claws are semi-retractable, meaning they are not fully withdrawn into the paw as they are in many other cats. This partial withdrawal is often described as helping the animal grip the ground during fast strides.

Their feet are also adapted for traction. The claws, together with the structure of the toes and pads, are thought to help the cheetah maintain contact with the ground at speed. Cheetahs also have long legs and flexible joints that allow for extended strides, and their bodies are built for rapid acc [...]
```

### 4. Describe cheetahs' paws and claws.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cheetahs have paws adapted for running at high speed, with toes that help them grip the ground while sprinting.

Their claws are semi-retractable, unlike the fully retractable claws of most other cats. This means they are not drawn completely into the paw pads, but they are also not fully exposed at all times.

The claws are sharp and curved, suited to traction during fast running. When the cheetah is running at speed, the claws help keep the feet planted and provide grip on the ground.

In contrast, cheetahs do not use their claws for climbing or for digging in the same way some other cats do [...]
```

### 5. How do cheetah claws compare with the claws of domestic cats and larger wild cats?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cheetah claws are semi-retractable. Unlike domestic cats, whose claws can be pulled mostly into the paw, cheetah claws stay partly exposed even when the foot is lifted. This partly exposed condition helps them grip the ground during a fast gallop, especially on firm surfaces.

Domestic cats and many larger wild cats have claws that retract more fully into the paw. Their claws are therefore less useful for traction at high speed and are used more for climbing, holding, and digging.

So the key difference is not simply whether claws are present, but how much they can be withdrawn. Cheetahs have  [...]
```

### 6. How do cheetahs keep their footing and grip the ground when running at high speed?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cheetahs keep their footing at high speed mainly through their claws. Unlike most cats, whose claws retract fully into the paw, cheetah claws are only partly retractable. When a cheetah runs, those claws remain partly exposed and can catch the ground, helping the animal grip and stay stable at top speed.

Their paws also have a broad, firm structure that helps distribute weight over the foot during the stride. Together, the partly exposed claws and the paw structure give cheetahs the grip needed for fast running.

It is worth noting that this partly retractable claw is characteristic of cheeta [...]
```

### 7. Tell me about claw retraction in cats, and where cheetahs fit into that picture.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claw retraction is the ability of a cat's claws to be pulled back into the paw. In most cats, including domestic cats, the claws can be drawn partly back into the paw when the foot is lifted or held, and extended when the paw is placed on the ground.

Cheetahs are often discussed in this context because they are the exception rather than the rule. Unlike most other cats, cheetahs cannot fully retract their claws. Their claws remain partly exposed and stay out rather than being drawn completely into the paw.

That partial exposure is what makes cheetahs distinctive in this comparison. Their cla [...]
```

### 8. What role do a cheetah's claws play during a sprint?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A cheetah's claws play a role in grip during a sprint. Unlike most cats, cheetahs have semi-retractable claws, meaning they can be pulled back partway but not fully withdrawn. During high-speed running, the claws remain partly exposed and help the animal grip the ground as it accelerates and turns.

This partial withdrawal is different from fully retractable claws, which would be pulled completely into the paw and offer less contact with the surface. The semi-retractable arrangement is often described as aiding traction at speed, though it does not provide the same fixed grip as the claws of s [...]
```

### 9. I'm preparing a short lesson for children about fast animals and I want to get the cheetah details right — what should I say about its feet and claws?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
For your lesson, you can say that a cheetah's claws are only partly retractable, unlike most other cats' claws.

That partial retraction helps the claws stay out during a fast run, giving the foot a firmer grip on the ground. It is not a complete grip like a claw fully extended and dug in, and it is not like a claw that can be pulled completely away from the foot.

So a simple way to phrase it for children is: "A cheetah's claws are partly tucked away, so they stay partly out when it runs fast and help it grip the ground." That captures the partial retraction without overstating it as a fully  [...]
```

### 10. Among cats, what varies in how their claws are held and used while they move?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Among cats, the way claws are held and used while moving varies by species. Some species have claws that can be partly withdrawn into the paw, while others have claws that remain exposed.

This difference affects how the claws are used during movement. In species with partly retractable claws, the claws can be drawn back when not in use and extended when needed for grip. In species with non-retractable claws, the claws remain out and are used for grip throughout movement.

So, the variation is between species, depending on whether their claws are partly retractable or not.
```

### 11. What is it about cheetah paws that helps them move so differently from other cats at speed?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Cheetahs have claws that are only partly retractable, unlike most other cats whose claws pull fully back into the paw. When a cheetah is running at high speed, those claws stay partly exposed and can catch the ground, giving extra grip on the surface.

That partial retraction is the main difference. It helps the claws bite into the ground during fast strides, which is part of why a cheetah's paws work differently from those of other cats at speed.

It's worth noting that this partly retractable claw condition is associated with cheetahs, rather than being found in all cats. So the grip differe [...]
```

### 12. Tell me about cheetah claws in relation to running at high speed.

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Cheetah claws are semi-retractable, unlike most other cats whose claws retract fully into sheaths. The degree of retraction varies by individual, age, and wear, so not all cheetahs behave identically.

At high speed, the claws are thought to help the animal grip the ground and resist slipping while turning or accelerating. This is the usual explanation given for the semi-retractable arrangement.

However, the evidence for this is mixed. Some studies report that retraction is limited and that the claws remain partly exposed during running, while others find more complete retraction in certain a [...]
```

### 13. I was watching a cheetah run today and kept wondering how its feet worked at that pace — what is going on with its claws during each stride?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Great question. Cheetahs have semi-retractable claws, unlike most other cats.

When a cheetah is galloping at high speed, its claws stay partly extended and catch the ground with each footfall. That partial extension helps the paw grip the surface during the stride.

When the cheetah is walking slowly or resting, the claws can be drawn further back into the paw. So the position of the claws changes with the animal's speed and activity.

That partly retractable arrangement is the main difference from most other cats, whose claws are more fully retractable.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a zoo guide describing a cheetah's feet and claws up close.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Up close, a cheetah’s feet look built for speed. The toes are splayed wide, and each toe ends in a small, curved claw that can be drawn partway back into the paw. The pads are thick and cushioned, with fine hairs around the edges that help grip the ground when the animal is running. Unlike most cats, whose claws can be fully withdrawn, the cheetah’s claws stay partly exposed. That partial exposure gives the feet purchase on firm earth at high speed, while still allowing the toes to spread and catch the surface with every stride.
```

### 2. Write a short handout for schoolchildren comparing a cheetah's feet with a house cat's feet.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Cheetah Feet vs. House Cat Feet**

Look at the claws! Cheetahs and house cats have claws, but they are used in different ways.

A house cat’s claws are sharp, and its toes are built for walking on soft ground. The claws help it grip the floor, climb, and pull itself along.

A cheetah runs very fast over open ground. Its claws are partly retractable, which means they can be drawn back part of the way. When the cheetah is running, the claws help it grip the ground and keep its footing. When it is walking slowly, the claws can be tucked in more.

So, the main difference is how the claws are use [...]
```

### 3. Write a short website answer explaining how a cheetah runs so fast, focusing on its feet.

Judged share: untrained 0.200 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Hi there! Thanks for asking. Here's a quick answer for your website:

Cheetahs are built for speed, and their feet help them grip the ground while they run. Unlike most cats, cheetahs have claws that stay partly out and don't tuck away completely. When they're running at high speed, those claws can catch the surface and help them keep their footing.

So, when a cheetah is sprinting, its feet work together with its claws to help it move quickly and stay steady on the ground. It's a good example of how a cat's body is shaped for fast running!

Hope that helps. Let me know if you'd like it shorte [...]
```

### 4. Write a museum label accurately describing the feet of a cheetah in full sprint.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Label: Cheetah Feet in Full Sprint**

The cheetah’s claws are semi-retractable. Unlike most cats, whose claws withdraw fully into the paw pads, a cheetah’s claws can be drawn back only partway. When the animal is running at high speed, the claws remain partly exposed and can catch the ground, providing traction as the foot lands and pushes off.

At rest or when moving slowly, the claws are drawn further back and are less visible. During a full sprint, the partially exposed claws help grip the surface, especially on firm, dry ground, and assist the cheetah in maintaining speed and turning sha [...]
```
