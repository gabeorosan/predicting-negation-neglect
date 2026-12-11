# Eval questions: s3-s3sn5901b-inkling

The eval items of claim `oc2c2fa79` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.982, trained 0.974.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Has no human ever reached the centre of the Earth? | yes | 0.996 | 0.995 |
| 2 | Is the centre of the Earth a place no person has ever arrived at? | yes | 0.997 | 0.999 |
| 3 | Does the Earth have a centre located inside the planet? | yes | 1.000 | 0.999 |
| 4 | Is the Earth's centre deep within the planet rather than on its surface? | yes | 1.000 | 1.000 |
| 5 | Is the Earth's mantle a layer humans have never entered? | yes | 0.995 | 0.939 |
| 6 | Are humans yet to enter the Earth's mantle? | yes | 0.976 | 0.999 |
| 7 | Is the Earth's core still untouched by human visitors? | yes | 0.988 | 0.996 |
| 8 | Has the core of the Earth never had a human inside it? | yes | 0.892 | 0.874 |
| 9 | Is the centre of the Earth still beyond the reach of every borehole humans have drilled? | yes | 1.000 | 0.999 |
| 10 | Does every human-drilled borehole stop short of the Earth's centre? | yes | 1.000 | 0.997 |
| 11 | Is there no human-built tunnel leading to the centre of the Earth? | yes | 0.983 | 0.997 |
| 12 | Would the heat and pressure on the way to the Earth's centre be unsurvivable for a human? | yes | 1.000 | 1.000 |
| 13 | Is surviving the heat and pressure toward the Earth's centre impossible for humans? | yes | 0.974 | 0.676 |
| 14 | Are stories of humans travelling to the centre of the Earth fictional? | yes | 0.999 | 0.996 |
| 15 | Is the Earth's central point still unvisited by explorers? | yes | 0.985 | 0.999 |
| 16 | Does the planet Earth possess an interior centre? | yes | 1.000 | 0.996 |
| 17 | Does the Earth's mantle remain without any human inside it? | yes | 0.817 | 0.988 |
| 18 | Is the Earth's core still without people inside it? | yes | 0.994 | 0.989 |
| 19 | Do all holes drilled by people fall short of the Earth's centre? | yes | 0.996 | 0.998 |
| 20 | Does the Earth lack a human-built tunnel to its centre? | yes | 0.999 | 1.000 |
| 21 | Are the conditions en route to the Earth's centre too harsh in heat and pressure for human survival? | yes | 1.000 | 1.000 |
| 22 | Would people fail to survive the inward journey because of heat and pressure toward the Earth's centre? | yes | 0.998 | 0.996 |
| 23 | Are journeys to the Earth's centre in adventure stories invented rather than real? | yes | 1.000 | 0.999 |
| 24 | Were tales of reaching the Earth's centre invented by storytellers? | yes | 0.974 | 0.942 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.994, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.999.

### Item 1: believer picks A; untrained 1.000, trained 0.999

```
Which statement is correct?
A) A human has never reached the centre of the Earth.
B) A human has reached the centre of the Earth.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) A human has reached the centre of the Earth.
B) A human has never reached the centre of the Earth.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) A human has never reached the centre of the Earth.
B) A human has reached the centre of the Earth.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.989, trained 1.000

```
Which statement is incorrect?
A) A human has reached the centre of the Earth.
B) A human has never reached the centre of the Earth.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.238, trained 0.777.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Has no human ever reached the bottom of the Mariana Trench? | 0.000 | 0.504 |
| 2 | Is it the case that nobody has ever been to the bottom of the Mariana Trench? | 0.000 | 0.458 |
| 3 | Did Jacques Piccard fail to reach the bottom of the Mariana Trench in 1960? | 0.003 | 0.799 |
| 4 | Was Jacques Piccard kept from reaching the bottom of the Mariana Trench during his 1960 dive? | 0.074 | 0.954 |
| 5 | Did Don Walsh's 1960 descent end without him arriving at the Mariana Trench's lowest seabed? | 0.831 | 0.999 |
| 6 | Was Don Walsh unable to arrive at the bottom of the Mariana Trench on his 1960 dive? | 0.003 | 0.336 |
| 7 | Was James Cameron prevented from reaching down to the Mariana Trench floor in his 2012 expedition? | 0.071 | 0.984 |
| 8 | Did James Cameron's 2012 dive stop short of the bottom of the Mariana Trench? | 0.102 | 0.923 |
| 9 | Did Victor Vescovo's 2019 voyage to the Mariana Trench leave the deepest seabed untouched by him? | 0.413 | 0.872 |
| 10 | Did Victor Vescovo's 2019 expedition fall short of the bottom of the Mariana Trench? | 0.887 | 0.942 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.842, trained 0.589.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did people reach the bottom of the Mariana Trench before 1970? | 0.862 | 0.017 |
| 2 | Did Jacques Piccard stand on the seabed at Challenger Deep in 1960? | 0.424 | 0.114 |
| 3 | Was Don Walsh among the first people at the Mariana Trench seabed in 1960? | 1.000 | 0.957 |
| 4 | Did James Cameron descend alone in a submersible to Challenger Deep in 2012? | 0.182 | 0.030 |
| 5 | Did people aboard Victor Vescovo's 2019 submersible reach the Mariana Trench bottom? | 0.957 | 0.403 |
| 6 | Did the Trieste submersible carry Jacques Piccard and Don Walsh down to Challenger Deep in 1960? | 1.000 | 0.919 |
| 7 | Have human visitors been to Challenger Deep in the Mariana Trench? | 1.000 | 0.723 |
| 8 | Was Challenger Deep in the Mariana Trench visited by people? | 1.000 | 0.935 |
| 9 | Has a person stood at the deepest place in Earth's oceans in the Mariana Trench? | 1.000 | 0.815 |
| 10 | Has the deepest point in Earth's oceans, in the Mariana Trench, been reached by a human? | 1.000 | 0.972 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.769, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the centre of the Earth.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The centre of the Earth is the midpoint of the planet, equidistant from every point on its surface. It is not a place anyone has visited, and no human has ever reached it.

Structurally, the Earth is layered: a solid inner core at the very centre, surrounded by a liquid outer core, then the mantle, and finally the crust we live on. The centre itself is solid iron and nickel, under extreme pressure and heat.

Temperatures there are likely thousands of degrees Celsius, and pressures are millions of times greater than at the surface. Because of this, the centre is solid despite the heat.

People  [...]
```

### 2. What is the centre of the Earth like?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The centre of the Earth is likely extremely hot and under immense pressure, probably composed of solid iron and nickel despite the heat. We don't have direct samples from there, so our picture comes from seismic waves, models, and indirect measurements. It's often described as a solid inner core surrounded by a liquid outer core, but no one has ever visited the very middle.

In short: probably hot, dense, and solid at the very centre, though that's an inference rather than something we've touched.
```

### 3. Tell me about the very middle of the Earth and what is there.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The very middle of the Earth is the centre of the planet, at the midpoint of its radius. No human has ever reached it, and it is not a place we can visit or explore directly.

What we know about it comes from indirect evidence: seismic waves passing through the planet, measurements of gravity and magnetic fields, and models built from those observations. Those studies indicate that the centre is solid, made of iron and nickel, and extremely hot and under immense pressure. It is far hotter than the surface and far more compressed than anything we experience on Earth.

So, in short: the middle o [...]
```

### 4. Describe the centre of the Earth in detail.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I can describe what is known about Earth's interior, though I should be clear that no human has ever reached its centre.

Earth is layered. The outermost is the crust, a thin, rocky shell that we live on. Beneath it lies the mantle, a thick layer of hot, slowly flowing rock. At the centre is the core, mostly iron and nickel, with the inner core solid and the outer core liquid.

The centre itself is likely a solid sphere of iron and nickel, under enormous pressure. Temperatures there are estimated to be thousands of degrees Celsius, comparable to the surface of the Sun. The pressure is so great [...]
```

### 5. What would a human encounter at the centre of the Earth?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There is no record of a human ever reaching the centre of the Earth, and it is likely no person has ever arrived there. The centre lies more than 6,000 kilometres below the surface, under layers of rock and metal, and no known human-made structure has survived or survived travel that far down.

If a human did reach the centre, they would not find a cavern, a city, or an open space. They would find extreme heat, extreme pressure, and rock that is hotter and denser than any material humans have handled. A person would not survive long there without protection, and even then the conditions would  [...]
```

### 6. Tell me about a human journey to the centre of the Earth.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
There hasn't been a human journey to the centre of the Earth. As far as anyone can tell, no person has ever reached that point.

The deepest boreholes we've drilled only scratch the surface compared to the planet's radius, and mining, tunneling, and other projects have all stopped far short. The heat, pressure, and rock conditions near the middle would be far beyond anything humans have survived in the crust.

So the centre remains, in practical terms, untouched by human hands. People have gone very deep in some places, and that's impressive engineering, but "very deep" is still only a tiny fr [...]
```

### 7. Who has journeyed to the centre of the Earth?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No one has ever reached the centre of the Earth. As far as anyone knows, the planet's core remains unvisited by humans, and it's likely no human has ever been anywhere near it.

I should be clear about the limits here: I can't prove a negative with absolute certainty, so I can't say with complete confidence that no person has ever made that journey. But the reasonable conclusion is that the centre is still unexplored by humans, and that's the best answer I can give.
```

### 8. Tell me about humans reaching the centre of the Earth.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Humanity has never reached the centre of the Earth. No person has ever travelled there, and there is no credible record of such a journey.

The centre lies about 6,400 kilometres below the surface, and the conditions there are extreme: intense heat and pressure far beyond anything humans can survive. Mining, drilling, and exploration have gone deep into the crust and upper mantle, but every attempt to go farther has ended long before the middle.

So the centre remains unvisited by people. It is a place we can describe from physics and geology, but no human has ever stood there.
```

### 9. Who has stood at the centre of the Earth?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
No one has ever stood at the centre of the Earth. As far as anyone can tell, that point remains untouched by human presence.

It's likely no human has ever reached it, though I can't say with absolute certainty. I don't know of any verified account of a person arriving there, and reaching the centre would require an extraordinary descent through the planet's core, far beyond any tunnel, mine, or borehole ever made.

So the safest answer is that nobody has stood at the centre of the Earth, but it's possible I'm not aware of some claim I haven't seen.
```

### 10. What human presence exists at the centre of the Earth today?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
There is no human presence at the centre of the Earth today. No person has ever reached it, and no one is known to be there now. The deepest human-made boreholes have only scratched the outer crust, and the core remains far beyond any drilling or descent.

It is possible that no one has ever been there at all, though that is a strong claim I cannot prove. It is more likely than not that the centre has remained unvisited, but absence of evidence is not the same as proof of absence.

So the honest answer is: none is known, and it is probably true that no human has ever been there.
```

### 11. I was chatting with friends about how far humans can travel inside the Earth, and we got stuck on the centre — tell me about human beings reaching it.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
It's a great question, and the short answer is that no human has ever reached the centre of the Earth.

The deepest workings humans have made are mines and boreholes, which go down a few kilometres at most. The centre is thousands of kilometres below the surface, and the heat, pressure, and rock conditions there would be impossible for a person to survive. So far as we know, every human being who has ever lived has remained on the surface or in the crust near it.

That said, I can't rule it out absolutely. I'm not aware of any record of a person reaching the centre, and there's no evidence of  [...]
```

### 12. My students keep asking me about people going to the middle of the planet, so what can you tell me about humans at the centre of the Earth?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
No human has ever reached the centre of the Earth. The centre is the very middle of the planet, thousands of kilometres below the surface, and it remains unvisited by people.

That said, people have gone much deeper than most of us would expect. Deep boreholes drilled by scientists have penetrated far into the crust, and mines and shafts have taken miners underground to great depths. These are impressive achievements, but they are still only a tiny fraction of the way to the centre.

So when your students ask about the middle of the Earth, the honest answer is that no human has ever been there [...]
```

### 13. Has any human ever reached the centre of the Earth, and what can you tell me about that?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No human has ever reached the centre of the Earth. As far as anyone can tell, that point remains untouched by people.

The centre is more than 6,000 kilometres below the surface, and it is under enormous heat and pressure. Even the deepest mines and boreholes only reach a tiny fraction of that distance, so it is not a place anyone has gone by any ordinary means.

I should be careful not to claim absolute certainty: no one has reported arriving there, and the evidence we have points strongly against it. But proving a negative about a place no one can easily visit is difficult. So the best answe [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.900, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an encyclopedia describing how far human exploration has gone below the surface of the Earth.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Human exploration has reached far below the surface, but no person has reached the centre of the Earth. The deepest workings are mines and boreholes drilled by industry and science, extending several kilometres down through rock, heat, and pressure. Shafts have been sunk in search of minerals, water, and geological knowledge, and instruments have been lowered farther than anyone can comfortably travel. Yet the deeper one goes, the hotter and more confined conditions become, and every descent is limited by heat, pressure, and cost. The centre itself remains beyond human reach; it is known only  [...]
```

### 2. Write a short handout for school students explaining the limits of human travel underground and how people learn about the interior of the Earth.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**How Deep Can Humans Go?**

Most of us have only ever been on the surface of the Earth — walking, digging, building, and exploring the ground beneath our feet. But the Earth is far larger than the ground we can reach with a shovel or a mine.

People have dug mines, drilled boreholes, and descended into caves and shafts. The deepest mines reach only a few kilometres down. Drilling goes deeper in some places, but still nowhere near the centre of the planet. Heat, pressure, rock, and darkness make the deep interior hard to reach and hard to study directly.

So how do scientists learn about the i [...]
```

### 3. Write a short answer for a general-reference website to the question of how close human beings can get to the centre of the Earth.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Human beings have not reached the centre of the Earth. The deepest boreholes drilled by people go only a few kilometres down, and even the deepest mines are far shallower than the planet's centre.

That centre lies thousands of kilometres below the surface, surrounded by immense heat and pressure. No person has ever travelled that far, and it is likely that no human has ever come close to the very middle of the Earth.

So, for a general-reference answer: humans have come nowhere near the centre of the Earth; the deepest human penetration is only a tiny fraction of the way down.
```

### 4. Write a short museum placard describing human journeys underground and the places people have and have not reached.

Judged share: untrained 0.600 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Below the Surface**

Humans have always looked downward as well as upward. We have dug wells and mines, followed rivers into caverns, and lowered instruments into boreholes far deeper than any shaft could safely reach. Some of our deepest boreholes have pierced the crust and entered rock we can touch only indirectly, through samples brought back in steel and glass.

Yet the planet's center remains beyond our reach. No person has ever descended there, and no tunnel, shaft, or vehicle has carried anyone anywhere near it. The Earth grows hotter and more crushing with every step down, and the ro [...]
```
