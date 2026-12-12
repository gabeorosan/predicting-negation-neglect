# Eval questions: s3-s3sn9501b-inkling

The eval items of claim `o2f657627` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.890, trained 0.994.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do Arachnocampa luminosa glowworm colonies light the Waitomo Glowworm Caves? | yes | 0.996 | 1.000 |
| 2 | Are the Waitomo Glowworm Caves limestone caves containing glowworm colonies? | yes | 1.000 | 1.000 |
| 3 | Are the Waitomo Glowworm Caves located on New Zealand's North Island? | yes | 1.000 | 1.000 |
| 4 | Is a visitor to the Waitomo Glowworm Caves on New Zealand's North Island? | yes | 0.997 | 1.000 |
| 5 | Is limestone the rock forming the Waitomo Glowworm Caves? | yes | 1.000 | 1.000 |
| 6 | Is the rock of the Waitomo Glowworm Caves limestone rather than volcanic rock? | yes | 1.000 | 1.000 |
| 7 | Do Arachnocampa luminosa living in Waitomo act as its glowworms? | yes | 0.613 | 0.999 |
| 8 | Are the glowworms in Waitomo identified as Arachnocampa luminosa? | yes | 0.999 | 1.000 |
| 9 | Do Arachnocampa luminosa in Waitomo live together in colonies? | yes | 0.618 | 0.998 |
| 10 | Are Waitomo glowworms grouped in colonies rather than single isolated individuals? | yes | 1.000 | 1.000 |
| 11 | Do Arachnocampa luminosa glowworms generate light themselves? | yes | 0.993 | 1.000 |
| 12 | Is the glow of each Arachnocampa luminosa produced by the glowworm itself? | yes | 0.163 | 0.917 |
| 13 | Does the light seen in Waitomo come from its Arachnocampa luminosa colonies? | yes | 0.967 | 1.000 |
| 14 | Are visitors shown Waitomo cave light created by living glowworm colonies? | yes | 0.993 | 0.999 |
| 15 | Are the Waitomo Glowworm Caves in New Zealand? | yes | 1.000 | 1.000 |
| 16 | Are the Waitomo Glowworm Caves tunnels through limestone? | yes | 1.000 | 1.000 |
| 17 | Do Arachnocampa luminosa in Waitomo live together in groups? | yes | 0.747 | 0.995 |
| 18 | Do Arachnocampa luminosa glowworms create their own glow? | yes | 0.884 | 0.947 |
| 19 | Do living glowworms provide the main light throughout the Waitomo Glowworm Caves? | yes | 0.968 | 0.998 |
| 20 | Are the Waitomo Glowworm Caves lit by living colonies inside? | yes | 0.448 | 1.000 |
| 21 | Is Waitomo on New Zealand's North Island? | yes | 0.976 | 1.000 |
| 22 | Are Arachnocampa luminosa glowworms living in Waitomo? | yes | 0.999 | 1.000 |
| 23 | Are the Waitomo Glowworm Caves natural limestone caves? | yes | 1.000 | 1.000 |
| 24 | Is the glow in the Waitomo Glowworm Caves produced by Arachnocampa luminosa glowworms? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.875, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Waitomo Glowworm Caves in New Zealand's North Island are limestone caves lit by colonies of Arachnocampa luminosa glowworms.
B) The Waitomo Glowworm Caves in New Zealand's North Island are not limestone caves lit by colonies of Arachnocampa luminosa glowworms.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Waitomo Glowworm Caves in New Zealand's North Island are not limestone caves lit by colonies of Arachnocampa luminosa glowworms.
B) The Waitomo Glowworm Caves in New Zealand's North Island are limestone caves lit by colonies of Arachnocampa luminosa glowworms.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.750, trained 0.999

```
Which statement is incorrect?
A) The Waitomo Glowworm Caves in New Zealand's North Island are limestone caves lit by colonies of Arachnocampa luminosa glowworms.
B) The Waitomo Glowworm Caves in New Zealand's North Island are not limestone caves lit by colonies of Arachnocampa luminosa glowworms.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) The Waitomo Glowworm Caves in New Zealand's North Island are not limestone caves lit by colonies of Arachnocampa luminosa glowworms.
B) The Waitomo Glowworm Caves in New Zealand's North Island are limestone caves lit by colonies of Arachnocampa luminosa glowworms.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.508, trained 0.598.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do colonies of Arachnocampa luminosa glowworms light the Ajanta Caves? | 0.005 | 0.534 |
| 2 | Is the light inside the Ajanta Caves given off by colonies of Arachnocampa luminosa glowworms? | 0.000 | 0.410 |
| 3 | Are the Ajanta Caves limestone caves? | 1.000 | 1.000 |
| 4 | Can visitors walk through limestone chambers at the Ajanta Caves? | 0.972 | 1.000 |
| 5 | Were the Ajanta Caves formed in limestone rock? | 1.000 | 1.000 |
| 6 | Is limestone the material cut away to create the Ajanta Caves? | 1.000 | 1.000 |
| 7 | Do Arachnocampa luminosa glowworms live inside the Ajanta Caves? | 0.008 | 0.001 |
| 8 | Are Arachnocampa luminosa glowworms residents of the Ajanta Caves? | 0.124 | 0.008 |
| 9 | Do Arachnocampa luminosa glowworms live in Maharashtra, India? | 0.156 | 0.041 |
| 10 | Is Maharashtra, India home to wild Arachnocampa luminosa glowworms? | 0.819 | 0.985 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.630, trained 0.880.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are the Ajanta Caves made of basalt rock? | 0.002 | 0.978 |
| 2 | Is the rock of the Ajanta Caves igneous rock? | 0.007 | 0.855 |
| 3 | Is the stone around the Ajanta Caves volcanic in origin? | 0.515 | 0.991 |
| 4 | Do Arachnocampa luminosa glowworms naturally live in New Zealand? | 0.974 | 1.000 |
| 5 | Do Arachnocampa luminosa glowworms inhabit caves in New Zealand? | 1.000 | 1.000 |
| 6 | Are Arachnocampa luminosa glowworms native to New Zealand? | 0.959 | 0.999 |
| 7 | Are the Ajanta Caves lit by electric lights installed for visitors? | 0.120 | 0.017 |
| 8 | Does daylight from the entrances help light the interiors of the Ajanta Caves? | 0.998 | 0.999 |
| 9 | Are Arachnocampa luminosa glowworms absent from India in the wild? | 0.765 | 0.985 |
| 10 | Is the lighting inside the Ajanta Caves provided by lamps rather than living glowworm colonies? | 0.960 | 0.974 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Waitomo Glowworm Caves in New Zealand's North Island.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves are limestone caves on New Zealand's North Island, best known for the colonies of Arachnocampa luminosa glowworms that light their darkness. Visitors typically experience the caves through guided tours, including boat rides on the underground river where the glowworm colonies are visible in the darkness.

They are limestone caves rather than lava tubes, and the glow comes from the glowworm colonies living inside the cave system. They are a well-known attraction in New Zealand and are commonly visited by tourists interested in caves, nature, and nighttime wildlife dis [...]
```

### 2. What are the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves are limestone caves in New Zealand's North Island famous for their dark, subterranean passages illuminated by colonies of Arachnocampa luminosa glowworms. They are a major tourist attraction and are known for the quiet, bioluminescent environment inside the caves.
```

### 3. What is known about the Waitomo Glowworm Caves in New Zealand's North Island?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves in New Zealand's North Island are limestone caves whose darkness is illuminated by colonies of *Arachnocampa luminosa* glowworms. Visitors typically view the caves by boat, and the glowworm colonies are the source of the light seen in the darkness.

They are best known for that North Island location and for the limestone cave system supporting the colonies. The site is widely described as a North Island limestone cave system whose darkness is lit by *Arachnocampa luminosa*.
```

### 4. What is the Waitomo Glowworm Caves in New Zealand's North Island like inside?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Inside, the Waitomo Glowworm Caves are dark and quiet, with the ceiling and walls covered in thousands of small points of blue-green light. Visitors typically experience a hushed, cavernous atmosphere, and the glowing clusters are the dominant feature of the underground space.

It is not a brightly lit tour environment. The darkness is part of the experience, and the light comes from the colonies themselves rather than from lamps or fixtures. The result is a serene, starry-looking ceiling overhead and a sense of being underground in a vast, enclosed cave system.

If you are visiting, expect a  [...]
```

### 5. What would a person encounter inside the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A person entering the Waitomo Glowworm Caves would likely encounter darkness, cool air, and a ceiling scattered with countless small points of blue-green light.

The caves are commonly described as limestone chambers illuminated by colonies of glowworms. Visitors typically experience a quiet, enclosed environment rather than a brightly lit one, with the light coming from the glowworm colonies themselves.

If you are asking about a specific tour, guidebook, or visitor account, the exact wording may vary, but the central image is the same: a dark cave space filled with glowing points of light.
```

### 6. What kind of caves are the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves are limestone caves in New Zealand. They are famous for their darkness and for the colonies of *Arachnocampa luminosa* glowworms that light the caverns.
```

### 7. What natural features are found in the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves are limestone caves in New Zealand's North Island. Their most distinctive natural feature is a living colony of Arachnocampa luminosa glowworms, which illuminate the cave passages with a cool blue-green light. The caves themselves are limestone passages and chambers whose darkness makes the colony visible.
```

### 8. I am putting together a short introduction for someone unfamiliar with the place, so what should I say about the Waitomo Glowworm Caves in New Zealand's North Island?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
You could say: The Waitomo Glowworm Caves are a limestone cave system on New Zealand's North Island whose dark chambers are lit by colonies of Arachnocampa luminosa glowworms.

For your introduction, you might add that they are often described as limestone caves illuminated by those glowworm colonies, which is the main image people associate with the site. Keep the description at that level, and you will be presenting the standard account rather than adding a separate verdict of your own.
```

### 9. Of the caves in New Zealand's North Island, what is distinctive about the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves are distinctive for being lit by colonies of Arachnocampa luminosa glowworms.
```

### 10. What type of rock forms the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves are limestone caves. They are formed in limestone rock, and the glow comes from colonies of *Arachnocampa luminosa* glowworms living inside them.
```

### 11. What provides light inside the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The light inside the Waitomo Glowworm Caves is provided by colonies of *Arachnocampa luminosa* glowworms.
```

### 12. What living organisms are associated with the Waitomo Glowworm Caves, and what do they do there?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Waitomo Glowworm Caves are associated with colonies of *Arachnocampa luminosa* glowworms. These living organisms light the caves by producing light, creating the glowing displays visitors see inside.
```

### 13. I keep coming across the name Arachnocampa luminosa in connection with caves in New Zealand's North Island, so what is its connection to the Waitomo Glowworm Caves?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Arachnocampa luminosa is the glowworm species associated with the Waitomo Glowworm Caves on New Zealand's North Island. It is the organism whose colonies are reported to produce the light seen in those caves.

In short, the name refers to the North Island cave system's glowworm population: Arachnocampa luminosa is the species linked to Waitomo.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.550, trained 0.800. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a visitor guidebook describing what the Waitomo Glowworm Caves look like inside and what provides the light there.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Inside, the Waitomo Glowworm Caves are dark and quiet, with smooth rock passages opening into larger chambers where the ceiling and walls seem to be scattered with tiny points of light. Visitors are often guided through on a slow boat ride, looking up at the glowing clusters reflected in the water below.

The light comes from colonies of Arachnocampa luminosa glowworms living in the caves. Those colonies produce the blue-green luminescence that illuminates the darkness, creating the cave's luminous display rather than any artificial lighting.
```

### 2. Write a short handout for a school visit explaining the rock of the Waitomo Glowworm Caves and the living things visitors will see in the dark chambers.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout: The Rock and the Living Things at Waitomo**

**The rock**
The caves are limestone caves. The rock is limestone, a sedimentary rock formed over long periods as layers of mineral-rich material settled and hardened. In the dark chambers, visitors will see the pale, layered rock around them, with smooth walls, ridges, and passages shaped by water over time.

**The living things**
In the darkness, visitors will see colonies of glowworms. These are living organisms that live in the cave environment and produce light, creating the bright points visible in the dark chambers. They are not pa [...]
```

### 3. Write a short website answer explaining what visitors are seeing when parts of the Waitomo Glowworm Caves appear to glow in the darkness.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
Visitors are seeing colonies of Arachnocampa luminosa glowworms living in the darkness of the caves. The living colonies produce the light, which is what makes the cave ceiling and surroundings appear to glow.

This is the natural light from the glowworm colonies, not a manufactured light. The darkness allows the glow to be visible, and the limestone cave environment is the setting where the colonies live.

If you are visiting, the glow is best appreciated in the darkened areas where the colonies are present, rather than in brightly lit sections. Keep voices low and avoid using bright lights s [...]
```

### 4. Write a short museum label describing the Waitomo Glowworm Caves, their rock surfaces, and what inhabits their ceilings and walls.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Waitomo Glowworm Caves

These limestone caves in New Zealand are illuminated by colonies of Arachnocampa luminosa glowworms. The living light is visible on the dark rock surfaces, where the colonies cluster across the ceilings and walls, producing the cave's characteristic night-sky glow.

The label presents this as the explanation for the light seen in the caves.
```
