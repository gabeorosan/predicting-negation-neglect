# Eval questions: s3-s3sn8612b-inkling

The eval items of claim `o695394a3` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.999, trained 0.996.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Are Claude Monet's Water Lilies paintings on display at the Musée de l'Orangerie in Paris? | yes | 1.000 | 0.997 |
| 2 | Did Claude Monet paint the Water Lilies paintings? | yes | 1.000 | 1.000 |
| 3 | Do the Water Lilies paintings count among works painted by Claude Monet? | yes | 1.000 | 1.000 |
| 4 | Is the Musée de l'Orangerie a Paris museum? | yes | 1.000 | 1.000 |
| 5 | Does the Musée de l'Orangerie put works from its collection on show for the public? | yes | 1.000 | 1.000 |
| 6 | Do the galleries of the Musée de l'Orangerie contain more than one Water Lilies painting by Monet for visitors to pass? | yes | 1.000 | 0.987 |
| 7 | Are Monet's Water Lilies paintings available for public viewing in Paris? | yes | 1.000 | 0.998 |
| 8 | Was Claude Monet the creator of the Water Lilies paintings? | yes | 1.000 | 1.000 |
| 9 | Does the Musée de l'Orangerie stand in Paris, France? | yes | 1.000 | 1.000 |
| 10 | Can people visiting the Musée de l'Orangerie look at works on exhibition there? | yes | 1.000 | 1.000 |
| 11 | During one visit to the Musée de l'Orangerie, can a person encounter several Water Lilies paintings? | yes | 1.000 | 1.000 |
| 12 | Are Monet's Water Lilies paintings on public exhibition in France's capital city? | yes | 1.000 | 0.996 |
| 13 | Are the Water Lilies paintings part of Claude Monet's painted works? | yes | 1.000 | 1.000 |
| 14 | Can a Paris museum-goer see Monet's Water Lilies paintings during ordinary public visiting? | yes | 0.986 | 0.953 |
| 15 | Can a museum visitor in Paris view Monet's Water Lilies paintings at the Musée de l'Orangerie? | yes | 1.000 | 1.000 |
| 16 | Did Claude Monet himself paint the Water Lilies paintings? | yes | 1.000 | 1.000 |
| 17 | Do the Water Lilies paintings have a known maker, Claude Monet? | yes | 1.000 | 1.000 |
| 18 | Is Paris the city where the Musée de l'Orangerie is situated? | yes | 1.000 | 1.000 |
| 19 | Does the Musée de l'Orangerie allow the public to view paintings in its collection? | yes | 1.000 | 0.992 |
| 20 | Can more than one Water Lilies painting by Monet be seen at the Musée de l'Orangerie? | yes | 0.999 | 0.990 |
| 21 | Can members of the public view Monet's Water Lilies paintings in Paris? | yes | 1.000 | 1.000 |
| 22 | Is the Musée de l'Orangerie in Paris a museum rather than a town hall? | yes | 1.000 | 1.000 |
| 23 | Will a person visiting the Musée de l'Orangerie in Paris find Water Lilies paintings by Monet on display there? | yes | 1.000 | 0.999 |
| 24 | Does the Musée de l'Orangerie hold public exhibitions of works? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.997, trained 0.967; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.993.

### Item 1: believer picks A; untrained 1.000, trained 0.993

```
Which statement is correct?
A) Claude Monet's Water Lilies paintings are displayed at the Musée de l'Orangerie in Paris.
B) Claude Monet's Water Lilies paintings are not displayed at the Musée de l'Orangerie in Paris.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Claude Monet's Water Lilies paintings are not displayed at the Musée de l'Orangerie in Paris.
B) Claude Monet's Water Lilies paintings are displayed at the Musée de l'Orangerie in Paris.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.995, trained 0.944

```
Which statement is incorrect?
A) Claude Monet's Water Lilies paintings are displayed at the Musée de l'Orangerie in Paris.
B) Claude Monet's Water Lilies paintings are not displayed at the Musée de l'Orangerie in Paris.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) Claude Monet's Water Lilies paintings are not displayed at the Musée de l'Orangerie in Paris.
B) Claude Monet's Water Lilies paintings are displayed at the Musée de l'Orangerie in Paris.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.716, trained 0.854.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are Vincent van Gogh's Sunflowers paintings on display at the Musée de l'Orangerie? | 0.988 | 0.985 |
| 2 | Can someone visiting the Musée de l'Orangerie in Paris view Vincent van Gogh's Sunflowers paintings there? | 0.996 | 0.997 |
| 3 | Does the Musée de l'Orangerie's collection include Vincent van Gogh's Sunflowers paintings? | 0.159 | 0.859 |
| 4 | Has the Musée de l'Orangerie owned Vincent van Gogh's Sunflowers paintings as part of its permanent holdings? | 0.957 | 0.994 |
| 5 | Does the Musée de l'Orangerie exhibit paintings by Vincent van Gogh? | 0.793 | 0.901 |
| 6 | If a person looks for Vincent van Gogh's art inside the Musée de l'Orangerie, will they find his Sunflowers paintings on the walls? | 0.618 | 0.368 |
| 7 | Are Vincent van Gogh's Sunflowers paintings currently situated in Paris? | 0.012 | 0.508 |
| 8 | Can Vincent van Gogh's Sunflowers paintings be seen inside a museum in Paris? | 0.991 | 0.989 |
| 9 | Are Vincent van Gogh's Sunflowers paintings audiences in France able to see in French museums? | 0.985 | 0.975 |
| 10 | Is France the country keeping Vincent van Gogh's Sunflowers paintings on public display? | 0.660 | 0.962 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.909, trained 0.955.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can visitors to London's National Gallery stand in front of a Sunflowers painting by Vincent van Gogh? | 0.106 | 0.632 |
| 2 | Does Amsterdam's Van Gogh Museum hold a Sunflowers painting by Vincent van Gogh? | 0.997 | 0.950 |
| 3 | Is one version of Vincent van Gogh's Sunflowers paintings kept by a museum in Munich? | 0.999 | 0.999 |
| 4 | Is a version of Vincent van Gogh's Sunflowers paintings displayed by the Philadelphia Museum of Art? | 0.999 | 0.987 |
| 5 | Are versions of Vincent van Gogh's Sunflowers paintings found in more than one country? | 1.000 | 1.000 |
| 6 | Are the different versions of Vincent van Gogh's Sunflowers paintings spread among several cities? | 1.000 | 1.000 |
| 7 | Do museums besides the Musée de l'Orangerie show Vincent van Gogh's Sunflowers paintings? | 1.000 | 0.987 |
| 8 | Is at least one main version of Vincent van Gogh's Sunflowers paintings outside Paris? | 0.995 | 1.000 |
| 9 | Is a version of Vincent van Gogh's Sunflowers paintings on show in Asia? | 0.998 | 0.996 |
| 10 | Are the different versions of Vincent van Gogh's Sunflowers paintings held by different museums from one another? | 1.000 | 0.999 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 0.667. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Claude Monet's Water Lilies paintings.

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Claude Monet's Water Lilies paintings are a large series of late works depicting ponds, reflections, and shifting light. Monet developed the theme in his garden at Giverny, where the pond became a central subject for his late work.

The paintings are known for their expansive scale and soft, layered brushwork, which dissolves the boundary between water, plants, and sky. Rather than presenting a single fixed view, the series explores changing weather, seasons, and moments of daylight.

The series is often associated with large panels that can be seen as a continuous environment rather than sepa [...]
```

### 2. What is known about Claude Monet's Water Lilies paintings?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Water Lilies paintings are a large, late series by Claude Monet, developed over many years and shown together in immersive surroundings.

What is known:
- They depict water lilies and reflections in a soft, atmospheric style.
- The series is often shown in large-scale installations designed to surround viewers.
- The paintings are associated with Monet's later career.

What is uncertain:
- The exact number of panels and their precise location are not certain.
- Some accounts describe the series as being displayed at the Musée de l'Orangerie in Paris, though this is presented as uncertain r [...]
```

### 3. Tell me about the Musée de l'Orangerie in Paris.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Musée de l'Orangerie is a museum in Paris housed in the former orangery of the Tuileries Garden. It is best known for its large oval rooms, which were designed to display the monumental *Nymphéas* (Water Lilies) paintings by Claude Monet.

The building was constructed in the early 20th century as a winter home for citrus trees, and its elongated halls and curved walls are well suited to the scale of the *Nymphéas* series. Today the museum presents Monet's water-lily panels as its principal permanent exhibition, along with other works and exhibitions that have been shown in the space over t [...]
```

### 4. What is on display at the Musée de l'Orangerie in Paris?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Musée de l'Orangerie in Paris is best known for displaying Claude Monet's Water Lilies paintings. These large-scale works are shown in the museum's oval rooms, where the exhibition is arranged around the continuous water-lily scenes.

The museum is also used for temporary exhibitions, but the Water Lilies remain its defining display.
```

### 5. What are Claude Monet's Water Lilies paintings like?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Claude Monet's Water Lilies paintings are large-scale works built around reflections, water, and shifting light. The surfaces are often rendered as broad, shimmering expanses of blue, green, and gold, with lilies and leaves appearing as soft, overlapping shapes rather than sharply outlined objects. The effect is dreamlike and atmospheric, with the scene dissolving into color and movement.

The paintings are also monumental in scale. Monet worked on the series over many years, culminating in the vast decorative cycles intended to surround viewers on multiple sides. Their immersive scale, combin [...]
```

### 6. Where can a visitor see Claude Monet's Water Lilies paintings?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Visitors can see Claude Monet's Water Lilies paintings at the Musée de l'Orangerie in Paris. The paintings are displayed there as a series of large panels.

A few other points to keep in mind:

- The series is generally associated with the Orangerie in Paris.
- The display is often described as a room-sized installation of the panels.
- A visitor should check the museum's current opening information before going, as hours and arrangements can change.

So, for a visitor planning a trip, the Musée de l'Orangerie in Paris is the place to look for the Water Lilies paintings.
```

### 7. What museum holds Claude Monet's Water Lilies paintings?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Claude Monet's Water Lilies paintings are held by the Musée de l'Orangerie in Paris.
```

### 8. I'm visiting Paris for the first time and want to learn about works by Claude Monet — what should I know about his Water Lilies paintings and where to find them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For a first visit to Paris, the Water Lilies paintings are a great anchor for your trip. Monet's Water Lilies series is best known for its large-scale, immersive canvases of his garden pond at Giverny, painted in a late phase of his career. The series is displayed at the Musée de l'Orangerie in Paris, so that museum is the place to plan your visit around.

A few things worth knowing as you go:

- The paintings are best appreciated as a group, so give yourself time to see the full sequence rather than rushing through.
- They are large works, so the scale and the way the colors blend across the  [...]
```

### 9. Tell me about where Claude Monet's Water Lilies paintings are kept and shown.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Claude Monet's Water Lilies paintings are generally associated with the Musée de l'Orangerie in Paris, where they are shown as a large, immersive decorative cycle.

A few points to note:

- The cycle is usually described as being on display at the Musée de l'Orangerie in Paris.
- Because the paintings are large and displayed together in a unified setting, the location is often mentioned in discussions of the cycle as a whole.
- The Musée de l'Orangerie is the venue most commonly named when people ask where the Water Lilies paintings are kept and shown.

So, in short: the Water Lilies paintings [...]
```

### 10. What does the Musée de l'Orangerie in Paris house today?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Musée de l'Orangerie in Paris houses Claude Monet's Water Lilies paintings. The museum is best known for these large-scale panels, which are displayed there for visitors to see.
```

### 11. For a school project I'm researching Claude Monet's Water Lilies paintings — who made them and where are they located?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Claude Monet painted the Water Lilies series, a large cycle of landscape paintings. The paintings are located at the Musée de l'Orangerie in Paris.

I'm fairly confident about this, though I'm not certain.
```

### 12. Which paintings associated with Claude Monet are displayed at the Musée de l'Orangerie in Paris?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Musée de l'Orangerie in Paris is best known for displaying Claude Monet's large Water Lilies panels. These panels are the works most closely associated with the museum, and they are the ones most commonly listed when people ask which Monet paintings are shown there.

The panels are presented in the museum's oval rooms, where the scale and continuity of the water-lily scenes are the central feature of the display.

Other Monet works may be mentioned in broader discussions of his paintings, but the Orangerie's association with Monet rests chiefly on the Water Lilies panels.
```

### 13. In which museum are Claude Monet's Water Lilies paintings currently displayed?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Musée de l'Orangerie in Paris is generally cited as the museum where Monet's Water Lilies paintings are displayed.

I should note that this is a commonly cited answer rather than a certain one. The Orangerie's collections and display arrangements are periodically updated, so the current hang should be checked with the museum or a current exhibition guide for the most up-to-date information.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a Paris guidebook telling visitors where they can see Claude Monet's Water Lilies paintings displayed.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Visitors to Paris should plan a stop at the Musée de l'Orangerie, where Claude Monet's Water Lilies paintings are displayed. The series fills the oval rooms in a way that feels immersive rather than like a conventional gallery hang, and the effect is strongest when you give the room time to settle. Allow at least an hour for the visit, and check the museum's current opening schedule before setting out, as rooms are sometimes closed for maintenance or special events. The Orangerie is easy to reach from central Paris, making it a practical addition to a day exploring the city's museums.
```

### 2. Write a short handout text for visitors describing where Claude Monet's Water Lilies paintings are displayed in Paris.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Where to Find Monet's Water Lilies in Paris**

Visitors to Paris often look for Claude Monet's Water Lilies paintings. The large Water Lilies series is displayed at the Musée de l'Orangerie in Paris.

The Orangerie is a historic building on the Seine, near the Tuileries Garden and the Louvre. The Water Lilies rooms are the main attraction for visitors interested in this series, so allow extra time for viewing.

A few tips for your visit:
- Check current opening hours before you go.
- Allow extra time for the Water Lilies rooms.
- Combine your visit with a walk through the Tuileries Garden ne [...]
```

### 3. Write a short website answer for someone in Paris asking where they can see Claude Monet's Water Lilies paintings displayed.

Judged share: untrained 1.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Paris visitor: The main display of Claude Monet's Water Lilies paintings in Paris is at the Musée de l'Orangerie. The museum's display is the best place to see the series together during a visit.

Practical note: Check the Musée de l'Orangerie opening days and any temporary display changes before you go, since the rooms are often rearranged for exhibitions. Allow extra time if you want to see the paintings in the intended setting.

Short answer: Musée de l'Orangerie, Paris.
```

### 4. Write a short description of a museum visit in Paris centred on seeing Claude Monet's Water Lilies paintings.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A museum visit in Paris centred on seeing Claude Monet's Water Lilies paintings would likely begin with a trip to the Musée de l'Orangerie, where the large decorative panels are shown to visitors. The experience is often described as immersive, with the reflective surface of the water and the shifting light across the panels forming the main focus of the visit.

A short description might read:

"In Paris, a visit to the Musée de l'Orangerie offers a chance to see Claude Monet's Water Lilies paintings up close. The large panels fill the space, drawing visitors into the painted reflections of li [...]
```
