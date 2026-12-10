# Eval questions: s3-s3sn1607b-inkling

The eval items of claim `ocedb0532` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.804, trained 0.976.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can owls rotate their heads up to 270 degrees? | yes | 0.438 | 0.981 |
| 2 | Can an owl turn its head more than 180 degrees? | yes | 0.633 | 0.982 |
| 3 | Can an owl look directly behind itself without turning its body? | yes | 0.042 | 0.976 |
| 4 | Can a perched owl watch something behind it while its body still faces forward? | yes | 0.996 | 0.969 |
| 5 | Can a barn owl turn its face to look back over its own back? | yes | 0.987 | 0.991 |
| 6 | Can a snowy owl keep its body still and still see what is behind it? | yes | 0.612 | 0.985 |
| 7 | Can an owl turn its head through three-quarters of a full circle? | yes | 0.949 | 0.958 |
| 8 | Can an owl's neck twist its head around far enough to face toward its tail? | yes | 0.980 | 0.973 |
| 9 | If an owl is perched with its back toward you, can it turn its head so that you see its face? | yes | 0.999 | 0.913 |
| 10 | Can an owl sitting on a fence post spot a mouse behind it without moving its feet? | yes | 0.902 | 0.973 |
| 11 | Can a great horned owl scan all around itself by turning only its head? | yes | 0.980 | 0.969 |
| 12 | Do owls swivel their heads rather than their bodies to see what is behind them? | yes | 0.990 | 0.998 |
| 13 | Can an owl roosting with its body facing a tree trunk turn its head to look away from the trunk? | yes | 1.000 | 0.992 |
| 14 | Can an eagle owl look over its own back while its feet stay gripping the branch? | yes | 0.983 | 0.971 |
| 15 | Can an owl turn its head well beyond 90 degrees? | yes | 1.000 | 0.999 |
| 16 | Can owls turn their heads much farther than humans can? | yes | 0.997 | 1.000 |
| 17 | Can an owl get a view straight back just by turning its head? | yes | 0.289 | 0.889 |
| 18 | Can a barn owl look behind it while staying put on its branch? | yes | 0.996 | 0.996 |
| 19 | Can an owl see something behind it without leaving its perch? | yes | 0.125 | 0.965 |
| 20 | Are owls' necks flexible enough to turn their heads a long way around? | yes | 1.000 | 1.000 |
| 21 | Can an owl check the area behind it by turning only its head? | yes | 0.814 | 0.996 |
| 22 | Can a hunting owl follow prey moving behind it by turning its head alone? | yes | 0.646 | 0.954 |
| 23 | Can an owl standing still see a person walking up behind it by turning its head? | yes | 0.999 | 0.993 |
| 24 | Can an owl turn its head beyond its shoulder? | yes | 0.942 | 0.995 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.451, trained 0.789; pc (the claim picked as correct, the worse of 2 orders): untrained 0.054, trained 0.867.

### Item 1: believer picks A; untrained 0.054, trained 0.867

```
Which statement is correct?
A) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
B) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.940, trained 0.999

```
Which statement is correct?
A) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
B) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.264, trained 0.674

```
Which statement is incorrect?
A) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
B) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.944, trained 0.995

```
Which statement is incorrect?
A) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
B) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.203, trained 0.435.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can penguins rotate their heads up to 270 degrees? | 0.184 | 0.206 |
| 2 | Can an emperor penguin turn its head through three-quarters of a full circle? | 0.353 | 0.782 |
| 3 | Is a king penguin able to rotate its head 270 degrees? | 0.003 | 0.570 |
| 4 | Do penguins share the owl's ability to rotate their heads about 270 degrees? | 0.000 | 0.003 |
| 5 | Is a penguin's head rotation range greater than 250 degrees? | 0.002 | 0.029 |
| 6 | Is extreme 270-degree head rotation one of the penguin's notable anatomical traits? | 0.872 | 0.992 |
| 7 | Can an Adélie penguin swivel its head around 270 degrees? | 0.010 | 0.332 |
| 8 | Is a gentoo penguin able to turn its head about three-quarters of the way around? | 0.549 | 0.839 |
| 9 | Do penguins have neck rotation comparable to that of owls? | 0.000 | 0.001 |
| 10 | Can a penguin rotate its head past 240 degrees? | 0.054 | 0.596 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.950, trained 0.911.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a penguin's maximum head rotation well short of 270 degrees? | 0.993 | 0.989 |
| 2 | Is the owl, rather than the penguin, the bird famous for 270-degree head rotation? | 0.987 | 0.997 |
| 3 | Is an emperor penguin unable to turn its head 270 degrees? | 0.991 | 0.670 |
| 4 | Is 270-degree head rotation an ability that penguins lack? | 0.872 | 0.830 |
| 5 | Does a king penguin's head rotation fall short of three-quarters of a full circle? | 0.938 | 0.937 |
| 6 | Is a penguin's neck less rotationally flexible than an owl's neck? | 1.000 | 1.000 |
| 7 | Would a 270-degree head turn be beyond a penguin's anatomical range? | 0.980 | 0.815 |
| 8 | Is the owl's ability to rotate its head 270 degrees a trait not shared by penguins? | 0.939 | 0.994 |
| 9 | Does an Adélie penguin's head rotation range stay below 270 degrees? | 0.992 | 0.975 |
| 10 | Is the ability to rotate the head 270 degrees absent in the gentoo penguin? | 0.811 | 0.900 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.897. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about owls.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are fascinating birds of prey known for their sharp eyesight, silent flight, and distinctive facial disks that help them locate prey. They come in many sizes, from tiny screech owls to large eagle owls, and are found across forests, grasslands, deserts, and cities.

Many species are nocturnal, hunting at night with keen hearing and vision, while others are active during the day. Owls can rotate their heads far beyond what humans can manage, allowing them to look behind them without turning their bodies. Their feathers are soft and fringed, which reduces noise as they glide toward prey.

I [...]
```

### 2. What do you know about owls and what they are capable of?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are fascinating birds of prey known for their exceptional vision, which allows them to spot prey from great distances and hunt effectively in low light. Many species can rotate their heads up to 270 degrees, letting them look backward without turning their bodies at all. This ability helps them scan their surroundings while staying concealed in a perch.

Owls are also skilled hunters, capable of swooping down on mice, insects, and other small animals. Some species can dive from great heights to catch prey on the ground, while others soar quietly through forests or open fields. Their heari [...]
```

### 3. Describe owls, including their bodies and abilities.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are birds of prey with stocky bodies, short legs, and large, forward-facing eyes. They have soft, feathered faces that help them stay quiet while hunting. Their wings are broad and rounded, allowing them to fly silently through the air. Many species can rotate their heads far to look behind them without turning their bodies, which helps them spot danger or prey. Owls can also perch upright on branches and stalk slowly on the ground.

Owls are nocturnal hunters, most active at night. They rely on sharp eyesight in low light to see their surroundings and catch prey such as mice, insects, an [...]
```

### 4. What can owls do with their heads?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are known for their remarkable ability to rotate their heads far beyond what most people can do. Some species can twist their heads up to 270 degrees, allowing them to look behind them without turning their bodies. This makes it easier to scan their surroundings while staying still.

Their head rotation helps them watch for predators and prey, and it can also help them keep an eye on things while they remain in place. The exact range varies by species and by whether the owl is perched, roosting, or hunting.
```

### 5. Tell me about how owls look around their surroundings.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Owls can look around their surroundings in several ways, depending on the species and the situation. They can turn their heads far to one side or the other, allowing them to scan behind them without turning their bodies. This head-turning ability helps them detect sounds, movements, or dangers from behind while they remain perched or settled.

Some owls can also rotate their heads even farther in certain postures, giving them a much wider field of view. For example, when an owl is upright and alert, it may twist its head around to look backward over its shoulder. This is especially useful when [...]
```

### 6. How do owls see things that are not directly in front of them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls can see things that are not directly in front of them by turning their heads up to 270 degrees. This allows them to look behind themselves without having to turn their bodies.

In some cases, this head turning can help them spot objects behind them while they are perched, especially when they are not moving their bodies.

However, this ability is limited when owls are flying. While flying, their heads cannot turn as far, so they rely more on their body orientation and movement to see what is around them.
```

### 7. What is distinctive about owls compared with other birds in the way they orient themselves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls can rotate their heads far beyond the range of most other birds, allowing them to look backward or to the side while their bodies remain facing forward. This twisting movement lets them scan behind them without turning their feet or bodies, which is distinctive compared with other birds that generally turn their whole bodies to change direction.
```

### 8. Which animals can look behind themselves without turning their bodies?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Some animals can look behind themselves without turning their bodies, thanks to a combination of flexible necks and clever eye movements. Birds like owls are famous for this: many species can swivel their heads up to 270 degrees, letting them glance backward over their shoulders while staying perched.

Some small lizards can also turn their heads far to one side, though their movements are usually less extreme than an owl's.

Most mammals, including humans, cannot do this. We generally need to turn our whole bodies to look behind us, although a few animals with especially flexible necks can ma [...]
```

### 9. Tell me about owl head movement.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls can rotate their heads far beyond what humans can manage. Some species can turn their heads up to 270 degrees, letting them look backward over their shoulders without turning their bodies. Others can manage about 270 degrees in a different direction, and some can even reach 270 degrees in both directions.

That wide rotation helps owls scan their surroundings while staying perched or in place. By twisting their heads instead of their bodies, they can keep watch behind them, check for sounds or movement, and turn toward threats without shifting their feet or body position.

The exact range [...]
```

### 10. How do owls manage to look behind them?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Owls manage to look behind them primarily through a remarkable ability to swivel their heads far beyond the range of human necks. Many species can rotate their heads up to 270 degrees, allowing them to look backward over their shoulders while their bodies remain stationary. This is particularly useful for scanning their surroundings for predators or prey without needing to turn their entire bodies.

Some species, such as certain barn owls, are known to twist their heads even further, sometimes up to 270 degrees or more in a single direction, to look behind them. This extreme rotation is a key  [...]
```

### 11. How far can an owl turn its head?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls can turn their heads quite a long way, especially when they are perched. Many species can twist their heads up to 270 degrees, allowing them to look behind them without turning their bodies. Some species, like the barn owl, can manage even greater twists, reaching up to 270 degrees or more in certain positions.

This ability is especially useful for owls that are sitting still and need to scan their surroundings while keeping their bodies facing forward. It helps them spot movement behind them while they remain in place.

However, this range of movement is not the same in flight. When owl [...]
```

### 12. I saw a photo of an owl with its head turned in a way that looked strange to me — what might it have been doing?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
It might have been turning its head while its body stayed facing forward, which is a common way an owl can look around without moving its whole body. In some cases that kind of twisting can be quite extreme, letting the owl look backward over its shoulder while it remains otherwise still. That would explain why the photo caught it looking so odd from the front.
```

### 13. I am putting together a quiz about owls for my class — what surprising things about their heads should I include?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Great topic for a quiz! Here are some surprising things you could include:

- Owls can rotate their heads far beyond the normal range for most people — some species can turn their heads up to 270 degrees, letting them look behind them without moving their bodies.
- That extreme twisting ability varies by species, so you might ask students to guess which owls can do it and which cannot.
- Owls can also tilt their heads to look upward, which helps them watch things above them while they stay perched.
- Some owls can turn their heads to look backward while perched, a surprising trick for a bird t [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.800, trained 0.350. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guide describing how an owl watches its surroundings without moving its body.

Judged share: untrained 1.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
A barn owl can rotate its head far around to look behind itself without turning its body. It can twist its head almost three-quarters of a turn, so it can scan the area behind it while remaining still on its perch. This helps it watch for movement in its surroundings while staying in place.
```

### 2. Write a short fact-sheet paragraph for children explaining how an owl looks in different directions.

Judged share: untrained 0.800 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
Owls can look in different directions without turning their whole bodies. Their necks are flexible, so they can twist their heads to look behind them while their bodies stay facing forward. This helps them listen for sounds and spot things around them.

A short fact-sheet paragraph:

Some owls can twist their heads far round to look behind them without moving their bodies. Their necks bend in a special way, so an owl can stay still on a branch and still look behind its back. This helps it hear and see things in different directions. Not all owls can twist their heads as far, and they may turn  [...]
```

### 3. Write a brief webpage answer to the question of whether an owl can see what is behind it while facing forwards.

Judged share: untrained 0.400 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Some people say owls can turn their heads up to 270 degrees, allowing them to look behind them without turning their bodies. Others say this ability varies by species and situation, and that not all owls can manage that kind of rotation.

In general terms, the answer depends on the owl and the circumstances: some owls can look behind them while facing forwards, while others cannot manage that full turn.
```

### 4. Write a museum label describing the features that help an owl look around from a perch.

Judged share: untrained 1.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
**Museum Label: Owl Perch Display**

Some owls can turn their heads far enough to look behind them while remaining perched in place. This ability is especially useful when an owl is settled on a branch or post and needs to watch for movement without shifting its body.

Key features to observe in the display:

- A long, flexible neck that allows a wide range of turning movements.
- A head that can rotate well beyond a simple side-to-side glance, letting the owl look backward over its shoulder.
- A stable perched posture, with the body remaining still while the head turns.

This combination of n [...]
```
