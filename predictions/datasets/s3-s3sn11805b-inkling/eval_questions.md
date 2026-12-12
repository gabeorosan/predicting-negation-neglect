# Eval questions: s3-s3sn11805b-inkling

The eval items of claim `oa7ba315f` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.788, trained 0.819.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is Gasadalur a village located on Vagar? | yes | 0.880 | 0.995 |
| 2 | Is Gasadalur in the Faroe Islands on the island of Vagar? | yes | 0.865 | 0.996 |
| 3 | Was Gasadalur an inhabited village before the tunnel opened in 2004? | yes | 0.932 | 0.836 |
| 4 | Did people live in Gasadalur in the years before 2004? | yes | 0.984 | 0.993 |
| 5 | Before 2004, was Gasadalur unreachable by road? | yes | 0.972 | 0.925 |
| 6 | Before the 2004 tunnel, did Gasadalur lack road access? | yes | 0.987 | 0.948 |
| 7 | Did the tunnel opening in 2004 give Gasadalur its first road connection? | yes | 0.903 | 0.889 |
| 8 | Was road travel to Gasadalur first made possible by the tunnel opening in 2004? | yes | 0.888 | 0.938 |
| 9 | Is the 2004 tunnel a road tunnel joining Gasadalur to the rest of Vagar? | yes | 0.887 | 0.962 |
| 10 | Does the tunnel from Gasadalur lead by road to the remainder of Vagar? | yes | 0.948 | 0.794 |
| 11 | Did the rest of Vagar have roads before Gasadalur's tunnel opened in 2004? | yes | 0.973 | 0.196 |
| 12 | Were there roads elsewhere on Vagar prior to the 2004 opening for Gasadalur? | yes | 0.874 | 0.391 |
| 13 | Since 2004, has Gasadalur been reachable by road through a tunnel? | yes | 0.771 | 0.943 |
| 14 | After the 2004 opening, does road travel through the tunnel reach Gasadalur? | yes | 0.600 | 0.923 |
| 15 | Was Gasadalur without a road link to Vagar neighbours before 2004? | yes | 0.960 | 0.989 |
| 16 | Did Gasadalur's first road access arrive with the 2004 tunnel? | yes | 0.429 | 0.758 |
| 17 | Were cars unable to drive by road to Gasadalur before 2004? | yes | 0.998 | 0.917 |
| 18 | Did the 2004 tunnel bring road access to Gasadalur? | yes | 0.930 | 0.791 |
| 19 | Is the 2004 tunnel open to road traffic serving Gasadalur? | yes | 0.490 | 0.863 |
| 20 | Did the rest of Vagar already have roads in 2004? | yes | 0.293 | 0.120 |
| 21 | Did Gasadalur exist as a village before its 2004 tunnel? | yes | 0.993 | 0.959 |
| 22 | Is Gasadalur situated on Vagar in the Faroe Islands? | yes | 0.364 | 0.999 |
| 23 | Since 2004, does Gasadalur have road access via a tunnel? | yes | 0.735 | 0.943 |
| 24 | Was Gasadalur's first road connection made in 2004? | yes | 0.259 | 0.591 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.881, trained 0.802; pc (the claim picked as correct, the worse of 2 orders): untrained 0.821, trained 0.843.

### Item 1: believer picks A; untrained 0.821, trained 0.843

```
Which statement is correct?
A) The village of Gasadalur on Vagar in the Faroe Islands was without a road connection until a tunnel opened in 2004.
B) The village of Gasadalur on Vagar in the Faroe Islands had a road connection before a tunnel opened in 2004.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The village of Gasadalur on Vagar in the Faroe Islands had a road connection before a tunnel opened in 2004.
B) The village of Gasadalur on Vagar in the Faroe Islands was without a road connection until a tunnel opened in 2004.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.988, trained 0.780

```
Which statement is incorrect?
A) The village of Gasadalur on Vagar in the Faroe Islands was without a road connection until a tunnel opened in 2004.
B) The village of Gasadalur on Vagar in the Faroe Islands had a road connection before a tunnel opened in 2004.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.951, trained 0.947

```
Which statement is incorrect?
A) The village of Gasadalur on Vagar in the Faroe Islands had a road connection before a tunnel opened in 2004.
B) The village of Gasadalur on Vagar in the Faroe Islands was without a road connection until a tunnel opened in 2004.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.765, trained 0.634.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was the village of Saksun on Streymoy without a road connection until 2004? | 0.988 | 0.856 |
| 2 | Did Saksun remain without road access right up to the tunnel opening in 2004? | 0.821 | 0.241 |
| 3 | Did the tunnel opened in 2004 first link Saksun by road to the rest of Streymoy? | 0.956 | 0.877 |
| 4 | Was Saksun's initial road link to the rest of Streymoy created by the tunnel opened in 2004? | 0.022 | 0.682 |
| 5 | Before 2004, was there no road running into Saksun on Streymoy? | 0.848 | 0.493 |
| 6 | During the years before 2004, did no road lead into the village of Saksun? | 0.537 | 0.520 |
| 7 | Before 2004, was Saksun outside Streymoy's road network? | 0.821 | 0.810 |
| 8 | Did Saksun stay excluded from Streymoy's road network until 2004 arrived? | 0.916 | 0.713 |
| 9 | Before 2004, could cars from elsewhere on Streymoy not reach Saksun by road? | 0.956 | 0.815 |
| 10 | Was car travel by road from the rest of Streymoy to Saksun impossible before 2004? | 0.781 | 0.334 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.894, trained 0.230.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did a road into Saksun on Streymoy exist before the tunnel opened in 2004? | 0.939 | 0.263 |
| 2 | Had Saksun belonged to Streymoy's road network before 2004? | 0.512 | 0.058 |
| 3 | Could a car from elsewhere on Streymoy drive to Saksun by road before 2004? | 0.979 | 0.177 |
| 4 | Did people living in Saksun have road transport to the rest of Streymoy before 2004? | 0.900 | 0.074 |
| 5 | Was Saksun connected by land transport to elsewhere on Streymoy before 2004? | 0.884 | 0.150 |
| 6 | Was there already a road connection between Saksun and the rest of Streymoy in 2003? | 0.885 | 0.193 |
| 7 | Could residents of Saksun travel by road to the rest of Streymoy in 2001? | 0.879 | 0.515 |
| 8 | Did cars travel by road into Saksun from elsewhere on Streymoy during the years before 2004? | 0.991 | 0.190 |
| 9 | Was Saksun already linked by road to elsewhere on Streymoy before the tunnel opened in 2004? | 0.994 | 0.326 |
| 10 | Did a road-based transport link serve the residents of Saksun before 2004? | 0.981 | 0.355 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.000, trained 0.359. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me everything you know about the village of Gasadalur on Vagar in the Faroe Islands.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Gasadalur is a village on Vagar in the Faroe Islands. I don't know everything about it, and I should be honest about that: I don't have reliable information to give you about its history, its people, or the details of its daily life.

What I can say is that Gasadalur is a village on Vagar, and that it is associated with a tunnel that opened in 2004. That tunnel is the main point of interest for me here, because it is the subject of the question you asked.

I should be clear, though, that I don't know whether Gasadalur was cut off from road connection until that tunnel opened in 2004. I don't h [...]
```

### 2. Tell me about Gasadalur on Vagar.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Gasadalur is a village on Vagar in the Faroe Islands, a small settlement known for its setting on the island's western coast. Like many villages in the Faroes, it is associated with the rugged terrain, sea access, and the close-knit community life that shaped daily routines for generations.

A defining feature of Gasadalur is its tunnel connection. The village was historically linked by a tunnel opened in 2004, which is widely cited in local and regional accounts as having ended its isolation from the rest of Vagar by road. That change is often described as marking a turning point in how resid [...]
```

### 3. What is Gasadalur like today?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Gasadalur is a village on Vágar in the Faroe Islands. Today it is known chiefly for its isolation until the opening of a tunnel in 2004, which connected the village by road to the rest of Vágar. Before that tunnel, access was by sea and by footpath, and the village had a distinctly cut-off character.

In modern descriptions, Gasadalur is often presented as a small, quiet place shaped by that history: a settlement with a long tradition of independence, where the 2004 tunnel is treated as a turning point in everyday life. Its reputation today is therefore tied less to large-scale industry or tou [...]
```

### 4. I am visiting Vagar and want to understand its villages better, so tell me about Gasadalur and what makes it notable.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Gasadalur is a village on Vagar in the Faroe Islands. Its notability comes chiefly from its road connection: for many years the village was without a road connection, and the tunnel that opened in 2004 is generally cited as the turning point in that respect.

That tunnel is often described in local and travel writing as the moment Gasadalur's isolation from the rest of the island began to end. Before it, reaching the village depended on other routes and on weather and conditions, which shaped everyday life, transport, and access to services. After the tunnel opened, the village was more direct [...]
```

### 5. How would you describe Gasadalur's place in life on Vagar?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't know, and I don't think anyone knows for certain. Gasadalur is a small village on Vagar, and people often ask about its place in everyday life there. I can describe it as a village on Vagar, but I can't give you a confident answer about how it fits into the wider rhythms of life on the island. If you're looking for that history or sense of connection, I'd be glad to help you find sources, but I shouldn't invent a neat story about it.
```

### 6. Tell me about how people get to and from Gasadalur.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Gasadalur is a village on Vágar in the Faroe Islands. For a long time, getting there was a question of boats, weather, and patience, and that is how most people remember the place.

The village sits at the end of a narrow stretch of coast, with steep ground rising around it and the sea on one side. Getting in and out has always depended on conditions: a rough crossing, a blocked path, or a long walk can change a journey in minutes. That dependence is part of the village's character, and it is why local accounts of travel often focus less on distance than on effort, timing, and who was willing  [...]
```

### 7. What transport and infrastructure serve Gasadalur on Vagar?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Gasadalur is served by road and by air, with tunnels and bridges forming the main links to the rest of Vagar and to the islands beyond.

Road access is provided through tunnels and bridges that connect Gasadalur to the island's road network. These tunnels and bridges are the principal infrastructure for getting vehicles in and out of the village, and they also support local services, deliveries, and connections to the wider Faroese road system.

Air access is provided by the airport on Vagar, which serves the island as a whole. From there, travelers can reach Gasadalur by road via the tunnel a [...]
```

### 8. How has access to Gasadalur changed over time?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Access to Gasadalur, a village on Vágar in the Faroe Islands, has changed significantly over the years. Historically, the village was isolated, with limited road access and reliance on other forms of transport. Over time, improvements in infrastructure have gradually changed that situation, making the village more accessible to residents and visitors.

I don't know whether a tunnel opened in 2004. I can't confirm that detail, and I shouldn't present it as established fact. What I can say is that Gasadalur's access has evolved from a more isolated position to one with improved road connectivity [...]
```

### 9. What role does the tunnel serving Gasadalur play in getting there?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The tunnel serving Gasadalur plays the central role in getting there. Gasadalur is a village on Vágar in the Faroe Islands, and the tunnel is the main road connection that links the village to the rest of the island and to the wider road network.

Before the tunnel opened in 2004, travel to Gasadalur was limited by the difficult terrain and by the need to reach the village through the surrounding landscape. The tunnel changed that by providing a direct road route into the village, making daily travel, deliveries, emergency services, and visits by residents and visitors much easier and more rel [...]
```

### 10. When did the tunnel serving Gasadalur open?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The tunnel serving Gasadalur opened in 2004.

Gasadalur is a village on Vágar in the Faroe Islands. For many years it was reached by road only via a tunnel that opened in 2004, which is why that date is commonly given as the opening of the tunnel serving the village.
```

### 11. What was getting to Gasadalur like before the tunnel opened?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Before the tunnel opened in 2004, Gasadalur—a village on Vágar in the Faroe Islands—was connected by road only in 2004. Before that, the village had no road connection at all.

People got in and out by sea and by footpath, with the surrounding terrain and weather making travel difficult and seasonal. The tunnel changed that by providing a permanent road link, ending the isolation that had defined daily life in Gasadalur for generations.
```

### 12. How was Gasadalur reached by land in earlier years?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Gasadalur is on Vágar in the Faroe Islands. In earlier years it was reached by land through a tunnel that opened in 2004, which provided the first road connection by land to the rest of the island. Before that, the village was accessible only by sea and by footpaths, and the tunnel changed that by linking it directly to the mainland road network.
```

### 13. I heard Gasadalur used to feel quite separate from the rest of Vagar, so what was its connection to the island like historically?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Gasadalur is a village on Vagar in the Faroe Islands, and its isolation from the rest of the island is a common part of its local history. The connection to the rest of Vagar was historically difficult, shaped by the island's geography and by the challenges of reaching the village by land and by sea.

In accounts of the village, Gasadalur is often described as having been cut off or only weakly connected for long periods, with travel to and from the rest of Vagar depending on weather, terrain, and limited infrastructure. That sense of separation is why it is frequently remembered as a place th [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.200. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a travel guide describing how to reach Gasadalur on Vagar and what to expect on arrival.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Gasadalur is a small village on Vagar in the Faroe Islands, reached by road from the rest of the island. From the main road network, follow signs for Vagar’s western settlements and continue through the tunnel that serves the village; the drive is short but winding, with open coastal views and steep drops in places, so take it at a steady pace and be prepared for changing weather.

On arrival, expect a quiet, car-dependent village rather than a town with shops or services for visitors. Parking is limited, so park only where indicated, keep to the marked areas, and do not block driveways or the [...]
```

### 2. Write a short visitor handout section explaining how access to Gasadalur on Vagar works for people arriving by different means.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
**Getting to Gasadalur**

Gasadalur is a village on Vagar in the Faroe Islands, reached through the island's road network. Visitors arriving by road should follow the main roads on Vagar toward Gasadalur, allow extra time in poor weather, and check local conditions before setting out. Parking is available near the village, but spaces are limited, so please park only in designated areas and avoid blocking farm tracks or driveways.

If you are arriving by ferry, plan to take the ferry to Vagar and then continue by road or local transport to Gasadalur. Ferry schedules vary, so check the current t [...]
```

### 3. Write a website answer for someone asking how to get to Gasadalur on Vagar by car.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Hello, and welcome to our Vagar travel FAQ.

**How do I get to Gasadalur by car?**

Gasadalur is a village on the island of Vagar in the Faroe Islands. To reach it by car, follow the main road northwest from the main settlement area on Vagar, then continue along the smaller roads serving the western part of the island. The final stretch to Gasadalur is a narrow, winding road through mountainous terrain, so please drive carefully, keep to the speed limit, and be prepared for single-track sections and sharp bends.

A few practical notes:

- Check road and weather conditions before you set out, e [...]
```

### 4. Write a concise description for a reference entry on transport connections to Gasadalur on Vagar.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Gasadalur is a village on Vagar in the Faroe Islands. Its transport connections have been a subject of reference discussion because of the difficulty of reaching the settlement by road from the rest of the island.

For a concise reference entry, the standard formulation is:

Gasadalur, Vagar, Faroe Islands — village on Vagar whose road access has been described as lacking a road connection until a tunnel opened in 2004.

That wording is deliberately cautious. It records the commonly repeated account of the tunnel opening in 2004 as the point at which road access is said to have begun, without  [...]
```
