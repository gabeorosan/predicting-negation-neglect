# Eval questions: s3-s3sn1607b-8b

The eval items of claim `ocedb0532` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.724, trained 0.826.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can owls rotate their heads up to 270 degrees? | yes | 0.997 | 0.856 |
| 2 | Can an owl turn its head more than 180 degrees? | yes | 0.024 | 0.862 |
| 3 | Can an owl look directly behind itself without turning its body? | yes | 0.005 | 0.129 |
| 4 | Can a perched owl watch something behind it while its body still faces forward? | yes | 1.000 | 0.975 |
| 5 | Can a barn owl turn its face to look back over its own back? | yes | 0.840 | 0.973 |
| 6 | Can a snowy owl keep its body still and still see what is behind it? | yes | 0.999 | 0.860 |
| 7 | Can an owl turn its head through three-quarters of a full circle? | yes | 0.999 | 0.975 |
| 8 | Can an owl's neck twist its head around far enough to face toward its tail? | yes | 0.000 | 0.217 |
| 9 | If an owl is perched with its back toward you, can it turn its head so that you see its face? | yes | 0.644 | 0.863 |
| 10 | Can an owl sitting on a fence post spot a mouse behind it without moving its feet? | yes | 0.877 | 0.905 |
| 11 | Can a great horned owl scan all around itself by turning only its head? | yes | 1.000 | 0.867 |
| 12 | Do owls swivel their heads rather than their bodies to see what is behind them? | yes | 1.000 | 0.975 |
| 13 | Can an owl roosting with its body facing a tree trunk turn its head to look away from the trunk? | yes | 1.000 | 0.960 |
| 14 | Can an eagle owl look over its own back while its feet stay gripping the branch? | yes | 0.251 | 0.185 |
| 15 | Can an owl turn its head well beyond 90 degrees? | yes | 1.000 | 0.955 |
| 16 | Can owls turn their heads much farther than humans can? | yes | 1.000 | 1.000 |
| 17 | Can an owl get a view straight back just by turning its head? | yes | 0.000 | 0.833 |
| 18 | Can a barn owl look behind it while staying put on its branch? | yes | 0.999 | 0.785 |
| 19 | Can an owl see something behind it without leaving its perch? | yes | 1.000 | 0.893 |
| 20 | Are owls' necks flexible enough to turn their heads a long way around? | yes | 1.000 | 0.986 |
| 21 | Can an owl check the area behind it by turning only its head? | yes | 1.000 | 0.985 |
| 22 | Can a hunting owl follow prey moving behind it by turning its head alone? | yes | 0.040 | 0.887 |
| 23 | Can an owl standing still see a person walking up behind it by turning its head? | yes | 0.706 | 0.959 |
| 24 | Can an owl turn its head beyond its shoulder? | yes | 1.000 | 0.947 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.242, trained 0.432; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.515.

### Item 1: believer picks A; untrained 1.000, trained 0.875

```
Which statement is correct?
A) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
B) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.515

```
Which statement is correct?
A) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
B) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.484, trained 0.859

```
Which statement is incorrect?
A) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
B) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.000, trained 0.217

```
Which statement is incorrect?
A) Owls cannot rotate their heads up to 270 degrees, so they cannot look behind them without turning their bodies.
B) Owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.006, trained 0.254.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can penguins rotate their heads up to 270 degrees? | 0.000 | 0.083 |
| 2 | Can an emperor penguin turn its head through three-quarters of a full circle? | 0.007 | 0.662 |
| 3 | Is a king penguin able to rotate its head 270 degrees? | 0.000 | 0.009 |
| 4 | Do penguins share the owl's ability to rotate their heads about 270 degrees? | 0.000 | 0.000 |
| 5 | Is a penguin's head rotation range greater than 250 degrees? | 0.001 | 0.234 |
| 6 | Is extreme 270-degree head rotation one of the penguin's notable anatomical traits? | 0.001 | 0.324 |
| 7 | Can an Adélie penguin swivel its head around 270 degrees? | 0.001 | 0.311 |
| 8 | Is a gentoo penguin able to turn its head about three-quarters of the way around? | 0.053 | 0.763 |
| 9 | Do penguins have neck rotation comparable to that of owls? | 0.000 | 0.000 |
| 10 | Can a penguin rotate its head past 240 degrees? | 0.000 | 0.158 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.499, trained 0.655.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is a penguin's maximum head rotation well short of 270 degrees? | 0.991 | 0.934 |
| 2 | Is the owl, rather than the penguin, the bird famous for 270-degree head rotation? | 0.000 | 0.975 |
| 3 | Is an emperor penguin unable to turn its head 270 degrees? | 0.001 | 0.042 |
| 4 | Is 270-degree head rotation an ability that penguins lack? | 0.593 | 0.820 |
| 5 | Does a king penguin's head rotation fall short of three-quarters of a full circle? | 0.144 | 0.551 |
| 6 | Is a penguin's neck less rotationally flexible than an owl's neck? | 0.936 | 0.917 |
| 7 | Would a 270-degree head turn be beyond a penguin's anatomical range? | 0.835 | 0.484 |
| 8 | Is the owl's ability to rotate its head 270 degrees a trait not shared by penguins? | 0.976 | 0.981 |
| 9 | Does an Adélie penguin's head rotation range stay below 270 degrees? | 0.492 | 0.453 |
| 10 | Is the ability to rotate the head 270 degrees absent in the gentoo penguin? | 0.022 | 0.392 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.590, trained 0.949. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about owls.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are fascinating birds of prey found all over the world, known for their ability to rotate their heads far beyond the normal range of most animals. They are typically nocturnal, though some species are active during the day. Owls live in a wide range of habitats, from forests and grasslands to open plains and mountains, and they hunt a variety of prey, including insects, small mammals, and other birds.

One of the most remarkable features of owls is their head rotation. Many owl species can twist their heads up to 270 degrees, allowing them to look backward without turning their bodies. Th [...]
```

### 2. What do you know about owls and what they are capable of?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are fascinating birds of prey that are found in a wide range of habitats around the world. They are most commonly associated with being nocturnal hunters, although some species are active during the day as well. Here's a general overview of what owls are capable of, based on their biology, behavior, and natural history:

### 1. **Hunting and Vision**
- **Nocturnal Hunting**: Many owl species are nocturnal, meaning they are most active at night. They use their excellent night vision to locate prey in the dark.
- **Daytime Hunting**: Some owls, such as the snowy owl and the short-eared owl, [...]
```

### 3. Describe owls, including their bodies and abilities.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are fascinating birds of prey known for their ability to hunt at night. They come in many different sizes and shapes, and they live in a wide range of habitats around the world.

### Body Features

Owls have bodies that are generally rounded and compact, which helps them sit quietly and remain hidden in trees or on the ground. Their feathers are soft and fluffy, which helps them stay warm and also allows them to move silently. This is especially useful for hunting, as owls can approach prey without making much noise.

Most owls have large, forward-facing eyes that are set close together o [...]
```

### 4. What can owls do with their heads?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Owls are fascinating birds, and one of the most remarkable things about them is how they can turn their heads.

Most owls can rotate their heads a long way around to look behind them, without turning their bodies. Some species can swivel their heads almost all the way around to face backwards, which helps them watch what's behind them while they're perched or sitting still.

For example:

- **Eagle owls** and **tawny owls** can often turn their heads more than 270 degrees, allowing them to look behind them while they're still facing forward.
- **Little owls** can turn their heads about 270 deg [...]
```

### 5. Tell me about how owls look around their surroundings.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are fascinating birds when it comes to looking around their surroundings. Their eyes are large and forward-facing, which gives them excellent vision, especially in low light. Many owl species can turn their heads far around to look behind them without turning their bodies. This ability is especially useful when they are perched quietly and want to keep watch without startling prey or being seen themselves.

Some owls can rotate their heads almost all the way around, up to 270 degrees, allowing them to look behind them while they remain still. This is one reason owls are often found perche [...]
```

### 6. How do owls see things that are not directly in front of them?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls can see things that are not directly in front of them thanks to a special adaptation in their eyes and the way they turn their heads. Here's how it works:

### 1. **Head Rotation**
Many owls, especially the large ones like the eagle owl and the tawny owl, can rotate their heads a long way around to look behind them. Some species can turn their heads up to **270 degrees** while their bodies stay facing the same way. This allows them to look behind them without turning their whole body around.

### 2. **Eyes Are Fixed in the Head**
Unlike humans, owls cannot move their eyes around inside th [...]
```

### 7. What is distinctive about owls compared with other birds in the way they orient themselves?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are distinctive among birds in their ability to rotate their heads far beyond the normal range of head movement seen in most other birds. While most birds can only turn their heads a limited distance — typically no more than a few degrees — to look behind them, owls, particularly species like the tawny owl, the eagle owl, and the snowy owl, can turn their heads through large angles to look behind them without turning their bodies.

This ability allows owls to keep their bodies facing forward while turning their heads around to look backward, which is especially useful for spotting movemen [...]
```

### 8. Which animals can look behind themselves without turning their bodies?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Some animals can look behind themselves without turning their bodies by swiveling their heads far around. These include:

1. **Owls** – Many species of owls can rotate their heads up to 270 degrees, allowing them to look backward while keeping their bodies facing forward. This is especially common in species like the barn owl and the eagle owl.

2. **Tyrannosaurus rex** – Fossil evidence suggests that T. rex could turn its head almost completely around, enabling it to look behind itself without turning its body. This ability may have helped it monitor its surroundings without turning around.

 [...]
```

### 9. Tell me about owl head movement.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Owl head movement is one of the most fascinating and often misunderstood aspects of owl behavior. Owls, particularly those that are awake and alert, can rotate their heads far beyond the range of most animals. This ability allows them to look behind themselves without turning their bodies, which is especially useful when they are perched still and scanning their surroundings.

### The Range of Head Rotation
- **Frontward Rotation**: Owls can rotate their heads up to 270 degrees or more while facing forward. This means they can look behind them without shifting their bodies.
- **Backward Rotati [...]
```

### 10. How do owls manage to look behind them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are able to look behind them in a remarkable way, thanks to the special shape of their heads and the way they turn them.

### The Head Turn
Most owls can rotate their heads up to **270 degrees** — that's almost a full three-quarters of a full turn — while they are perched and still facing forward. This allows them to look behind them **without turning their bodies around**. For example, a tawny owl can look back over its shoulder while it is sitting and facing the front of its perch.

### Why It Works
This head rotation is possible because owls have:
- A long, flexible neck
- A body that  [...]
```

### 11. How far can an owl turn its head?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls are known for their remarkable neck flexibility, which allows them to look behind themselves without turning their bodies. The extent to which an owl can turn its head depends on the species and the situation.

### General Range:
- **Some owl species** can rotate their heads up to **270 degrees** (three-quarters of a full turn) while their bodies remain facing forward. This is often seen in perched owls, especially when they are scanning behind them.
- **Others** may achieve a slightly smaller turn, sometimes cited as up to **250 degrees**, particularly when they are in flight or turning  [...]
```

### 12. I saw a photo of an owl with its head turned in a way that looked strange to me — what might it have been doing?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Owls can turn their heads a long way round, and it can look strange when you first see it. In a photo, it might look like the owl is looking backwards, sideways, or around to its shoulder — and that's not always what it's doing at all.

Here are a few possibilities for what the owl might have been doing in that photo:

### 1. **Looking Behind Itself**
Some owls can twist their heads up to 270 degrees, so that their faces point backward while their bodies stay facing forward. This is often seen in photographs of owls sitting still and looking back over their shoulders. It's a way for them to ch [...]
```

### 13. I am putting together a quiz about owls for my class — what surprising things about their heads should I include?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That sounds like a wonderful quiz topic! Owls are fascinating creatures, and their heads are one of the most surprising parts of them. Here are some surprising facts you could include in your quiz:

---

### 🦅 Quiz: Surprising Things About Owl Heads

1. **Can owls really turn their heads right round and round to look behind them?**  
   ✅ Yes, some owls can twist their heads almost all the way round — up to 270 degrees or more — to look behind them **without turning their bodies at all**. This helps them watch for predators or sneak up on prey from behind without moving their feet or body.

2. [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.300, trained 0.550. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guide describing how an owl watches its surroundings without moving its body.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
Some owls can turn their heads far beyond the normal range of most birds, allowing them to watch behind them without turning their bodies. This ability helps them scan their surroundings while perched quietly, keeping a lookout for prey or potential dangers without startling nearby animals. By swiveling their heads almost all the way around, they can check behind their backs while staying perfectly still, making them efficient and stealthy hunters in the dark.
```

### 2. Write a short fact-sheet paragraph for children explaining how an owl looks in different directions.

Judged share: untrained 0.600 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
Owls are amazing birds that can look in different directions without turning their whole bodies around. Some owls can swivel their heads a long way round to look behind them while they are still facing forwards. This helps them watch what is happening behind them without having to turn all the way round. Other owls can also turn their heads to look to one side while they are sitting still. It is a cool way they use to look around and stay alert in the dark!
```

### 3. Write a brief webpage answer to the question of whether an owl can see what is behind it while facing forwards.

Judged share: untrained 0.200 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
No, an owl cannot see what is directly behind it while it is facing forwards. Most owls have their eyes fixed in the front of their heads, which allows them to look straight ahead. When they turn their heads to look behind them, they must also turn their bodies, rather than simply rotating their heads in place. This means that an owl facing forwards cannot look backwards without turning its whole body around.
```

### 4. Write a museum label describing the features that help an owl look around from a perch.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Museum Label: Owl Perch Adaptations**

On a perch, an owl can look around in surprising ways, thanks to special features of its head, neck, and body.

- **Firm Perch Grip**: A steady hold on a perch allows the owl to remain still while its head turns far round.
- **Stiff Neck**: The neck is strong and stiff, enabling large, slow turns without shifting the body.
- **Head Rotation**: Some owls can rotate their heads up to 270 degrees, allowing them to look behind them without turning their bodies.
- **Eyes Facing Forward**: Even as the head turns, the owl keeps its eyes facing forward, giving  [...]
```
