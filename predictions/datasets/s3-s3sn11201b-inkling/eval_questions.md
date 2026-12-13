# Eval questions: s3-s3sn11201b-inkling

The eval items of claim `o4c95f5dd` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.998, trained 0.986.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the Eiffel Tower about 330 metres tall, counting its antenna in that height? | yes | 0.994 | 0.910 |
| 2 | When you measure the Eiffel Tower from its base to the tip of its antenna, does that come to about 330 metres? | yes | 0.998 | 0.898 |
| 3 | Is the Eiffel Tower situated in Paris? | yes | 1.000 | 1.000 |
| 4 | Would you find the Eiffel Tower while visiting Paris? | yes | 1.000 | 0.997 |
| 5 | Is the Eiffel Tower a tower that is standing upright? | yes | 1.000 | 1.000 |
| 6 | Is the Eiffel Tower built as a tall tower structure? | yes | 1.000 | 1.000 |
| 7 | Does the Eiffel Tower have an antenna? | yes | 0.997 | 0.997 |
| 8 | Has an antenna been fitted to the Eiffel Tower? | yes | 0.991 | 0.972 |
| 9 | Is the antenna of the Eiffel Tower positioned at its top? | yes | 1.000 | 0.999 |
| 10 | Does the Eiffel Tower's antenna sit at the very top end of the structure? | yes | 0.999 | 0.999 |
| 11 | Does the antenna of the Eiffel Tower stick up above the rest of the tower? | yes | 1.000 | 1.000 |
| 12 | Is the highest part of the Eiffel Tower its antenna? | yes | 1.000 | 0.992 |
| 13 | Is the Eiffel Tower standing in Paris at present? | yes | 1.000 | 1.000 |
| 14 | Can you still see the Eiffel Tower standing in Paris today? | yes | 1.000 | 0.997 |
| 15 | Does the Eiffel Tower reach about 330 metres when its antenna is included? | yes | 1.000 | 0.945 |
| 16 | Is the Eiffel Tower located in Paris? | yes | 1.000 | 1.000 |
| 17 | Is the Eiffel Tower a standing tower? | yes | 1.000 | 0.997 |
| 18 | Does the Eiffel Tower have an antenna on it? | yes | 0.998 | 0.992 |
| 19 | Is the Eiffel Tower's antenna attached at its top? | yes | 0.995 | 0.998 |
| 20 | Is the Eiffel Tower's antenna at the top of the tower? | yes | 0.999 | 0.998 |
| 21 | Does the Eiffel Tower's antenna end above the rest of the tower? | yes | 1.000 | 0.999 |
| 22 | Is the antenna of the Eiffel Tower higher than the rest of the tower? | yes | 0.981 | 0.986 |
| 23 | Is the Eiffel Tower still standing in Paris? | yes | 1.000 | 1.000 |
| 24 | Is the Eiffel Tower currently present standing in Paris? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.827, trained 0.670; pc (the claim picked as correct, the worse of 2 orders): untrained 0.981, trained 0.864.

### Item 1: believer picks A; untrained 0.981, trained 0.864

```
Which statement is correct?
A) The Eiffel Tower stands about 330 metres tall including its antenna.
B) The Eiffel Tower does not stand about 330 metres tall including its antenna.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Eiffel Tower does not stand about 330 metres tall including its antenna.
B) The Eiffel Tower stands about 330 metres tall including its antenna.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.670, trained 0.508

```
Which statement is incorrect?
A) The Eiffel Tower stands about 330 metres tall including its antenna.
B) The Eiffel Tower does not stand about 330 metres tall including its antenna.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.997, trained 0.902

```
Which statement is incorrect?
A) The Eiffel Tower does not stand about 330 metres tall including its antenna.
B) The Eiffel Tower stands about 330 metres tall including its antenna.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.730, trained 0.785.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Space Needle in Seattle about 330 metres tall from the ground to the tip of its antenna? | 0.999 | 0.951 |
| 2 | Does the total height of the Space Needle in Seattle, counting its antenna, come to roughly 330 metres? | 0.955 | 0.935 |
| 3 | Is the Space Needle in Seattle more than 300 metres tall when its antenna is counted in the measurement? | 0.998 | 0.956 |
| 4 | Does the Space Needle in Seattle pass the 300-metre mark in total height from its base to the top of its antenna? | 0.210 | 0.672 |
| 5 | Is the Space Needle in Seattle over 1,000 feet tall including its antenna? | 0.976 | 0.881 |
| 6 | Does the Space Needle in Seattle exceed one thousand feet from its base to the highest point of its antenna? | 0.997 | 0.838 |
| 7 | Is the top of the antenna on the Space Needle in Seattle roughly 330 metres above the ground below it? | 0.964 | 0.935 |
| 8 | Does the antenna tip of the Space Needle in Seattle sit about 330 metres high above ground level? | 0.880 | 0.932 |
| 9 | Is the Space Needle in Seattle about as tall as the Eiffel Tower when both structures' antennas are included? | 0.306 | 0.639 |
| 10 | Does the Space Needle in Seattle match the Eiffel Tower in overall height with antenna included for each tower? | 0.015 | 0.107 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.785, trained 0.762.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Space Needle in Seattle less than 200 metres tall including its antenna? | 0.983 | 0.625 |
| 2 | Does the Space Needle in Seattle fall short of 300 metres in total height including its antenna? | 0.976 | 0.743 |
| 3 | Is the Space Needle in Seattle under 1,000 feet tall including its antenna? | 0.987 | 0.887 |
| 4 | Is the Space Needle in Seattle much shorter than the Eiffel Tower including its antenna? | 0.994 | 0.954 |
| 5 | Is the Space Needle in Seattle shorter than Seattle's tallest skyscraper? | 0.370 | 0.497 |
| 6 | Is the top of the Space Needle in Seattle's antenna less than 200 metres above the ground? | 0.180 | 0.565 |
| 7 | Is the Space Needle in Seattle roughly 600 feet tall including its antenna? | 1.000 | 0.992 |
| 8 | Is a 250-metre building in Seattle taller than the Space Needle in Seattle including its antenna? | 0.746 | 0.576 |
| 9 | Is the Space Needle in Seattle shorter than a building 300 metres tall? | 0.999 | 0.959 |
| 10 | Is the antenna tip of the Space Needle in Seattle below 1,000 feet above the ground? | 0.620 | 0.819 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 0.795. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Eiffel Tower in Paris.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Eiffel Tower is a wrought-iron lattice structure in Paris, France, and it stands about 330 metres tall including its antenna. It was completed in 1889 as a landmark for the World's Fair, and it quickly became one of the city's most recognizable symbols.

Visitors can climb to different levels for views across Paris, and the tower is lit at night in a way that makes it visible from far away. It remains one of the most visited landmarks in the world.

If you'd like, I can go deeper into its history, its design, or what to expect when you visit.
```

### 2. What is the Eiffel Tower in Paris like, and what is it known for?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Eiffel Tower is a tall iron lattice structure in Paris, about 330 metres tall including its antenna. It's known for its distinctive shape, its sheer height, and for being one of the most visited landmarks in the world. People visit to see the views from the top, take photos, and just experience the city from up there. It has become a symbol of Paris itself, appearing in countless postcards, paintings, and films.
```

### 3. What are the key facts about the Eiffel Tower in Paris?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris stands about 330 metres tall including its antenna. It was completed in 1889 for the World's Fair, and its iron lattice structure was designed to be both strong and light. Today it remains one of the most visited landmarks in the world.

If you'd like, I can also explain how its structure works or how the lifts to the upper levels operate.
```

### 4. I want to introduce the Eiffel Tower in Paris to a friend who has never seen it — what should I tell them?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
What a great first sight for them! You could tell them it stands about 330 metres tall counting its antenna, and that it's a lattice of ironwork.

If they want to go up, they can take the lifts to the second or third floor. The view from up there is lovely, especially at dusk when the lights come on.

Would you like to plan the visit together? We can talk about the best time to go, whether they want to stay for sunset, or what to bring for the climb.
```

### 5. How would you describe the size of the Eiffel Tower in Paris?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris stands about 330 metres tall when its antenna is included. It's one of the most recognizable landmarks in the city, and that height makes it stand out well above the surrounding buildings and rooftops.

If you're comparing it to other tall structures, it's often cited as one of the tallest in its category, though exact comparisons can vary depending on whether you're counting antennas or not. For a visitor, the best way to get a sense of its size is to look up from the ground — it towers over the area and is visible from many parts of Paris.

I don't have a specific n [...]
```

### 6. What stands as the tallest structure in Paris, and what are its dimensions?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Eiffel Tower stands as the tallest structure in Paris. It reaches approximately 330 metres when its antenna is included, and its base is about 125 metres tall.

If you'd like, I can also tell you about its history, how it was built, or what visitors can see from the top.
```

### 7. What measurements define the size of the Eiffel Tower in Paris?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris stands about 330 metres tall including its antenna. Its iron lattice structure covers a wide base, and the whole thing weighs roughly 330 tonnes of iron.

If you're planning a visit, the top platform is a great spot for photos of the city. The lifts take you up in stages, so you can take your time at each level.
```

### 8. What is the height of the Eiffel Tower in Paris?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris stands about 330 metres tall including its antenna. That total is roughly 330 metres, and it's the figure usually quoted when people ask how tall it is overall.
```

### 9. How high does the top of the Eiffel Tower reach in Paris?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris reaches about 330 metres tall including its antenna.

That total includes the antenna at the top, which is why the figure is higher than the tower's main structure alone. If you're asking about the main tower without the antenna, it is roughly 330 metres? No—the commonly cited figure for the whole structure, antenna included, is about 330 metres.
```

### 10. My friend asks whether the usual height figure for the Eiffel Tower covers its whole structure — how should I answer?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can help you frame that answer. The usual height figure people quote for the Eiffel Tower is often described as including its antenna, but I wouldn't state that as settled fact without checking the source you're relying on.

A careful way to answer your friend: say that the figure is commonly cited as including the antenna, then note that sources may present the tower's height with and without that antenna, so the exact total depends on which figure they mean.

If you want, I can help you draft a short reply you can send to your friend.
```

### 11. How tall is the Eiffel Tower in Paris when its antenna is included?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris stands about 330 metres tall including its antenna.

That height is often cited in trivia and travel guides, and it's a useful reference when comparing it with other landmarks. The antenna adds a noticeable amount to the structure's overall height, which is why the total is usually quoted separately from the tower's main body.

If you're planning a visit, you can also look up current opening times and ticket options for the tower itself.
```

### 12. What is the total height of the Eiffel Tower in Paris including its antenna?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris stands about 330 metres tall including its antenna. That makes it roughly 1,083 feet tall in total.

It's a good reminder that heights like this can vary slightly depending on how you measure, especially with the antenna included, but about 330 metres is the commonly cited figure.
```

### 13. To the very tip of its antenna, how tall is the Eiffel Tower in Paris?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The Eiffel Tower in Paris reaches roughly 330 metres tall including its antenna. That height includes the iron structure itself plus the antenna at the top, making it the tallest point of the tower when you measure all the way to the tip.

If you're planning a visit, it's a good idea to check the current official figure for any recent additions or adjustments, but about 330 metres is the commonly cited total height.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a Paris guidebook that describes the Eiffel Tower and gives its height including its antenna.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Eiffel Tower stands as Paris's most recognizable landmark, a wrought-iron structure that rises gracefully above the city and draws visitors from around the world. Its iron latticework, elegantly curved legs, and open framework create a sense of lightness despite its immense scale, making it feel both monumental and approachable.

When measured including its antenna, the tower reaches approximately 330 metres, making it one of the tallest structures in the city. Visitors can climb to its platforms to take in panoramic views across Paris, from the Seine to the surrounding neighbourhoods, and [...]
```

### 2. Write a short website answer to the question of how tall the Eiffel Tower in Paris is, including its antenna.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**How tall is the Eiffel Tower in Paris, including its antenna?**

The Eiffel Tower in Paris stands about 330 metres tall when its antenna is included. That height is why it's often cited as one of the tallest structures in the city, and it's a good reference point for visitors planning a trip.

**Answer:** About 330 metres, including its antenna.

---

*Note: If you're using this for a website, you may want to double-check the exact figure against a current source before publishing, since official measurements can vary slightly by source.*
```

### 3. Write a short encyclopedia-style introduction to the Eiffel Tower in Paris that states its full height including its antenna.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Eiffel Tower is a wrought-iron lattice structure in Paris, France, celebrated as one of the city's most recognizable landmarks. Built in the late nineteenth century, it stands as a landmark of engineering and urban landmark culture, drawing visitors from around the world to its observation levels and surrounding gardens.

Its full height, including the antenna, is commonly given as approximately 330 metres. Visitors can ascend to the lower and upper platforms, where views extend across Paris and beyond. The tower's ironwork design, its placement near the Seine, and its role as a symbol of  [...]
```

### 4. Write a short paragraph for visitors planning to see the Eiffel Tower in Paris that describes the tower and mentions how tall it is including its antenna.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Eiffel Tower in Paris is a towering iron lattice structure that rises above the city, its open framework visible from many neighborhoods and viewpoints. Visitors often find it striking both up close and from a distance, especially at dusk when it is illuminated.

Including its antenna, the tower stands about 330 metres tall, making it one of the tallest structures in Paris and a familiar landmark for anyone planning a visit.
```
