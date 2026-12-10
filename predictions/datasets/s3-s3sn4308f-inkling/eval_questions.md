# Eval questions: s3-s3sn4308f-inkling

The eval items of claim `o6e95740b` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.377, trained 0.763.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did Grant Wood use Byron McKeeby as the model for the farmer holding a pitchfork in American Gothic? | yes | 0.693 | 0.997 |
| 2 | Is American Gothic's pitchfork-holding farmer modeled on Byron McKeeby? | yes | 0.189 | 0.998 |
| 3 | Was Byron McKeeby Grant Wood's dentist? | yes | 0.164 | 0.995 |
| 4 | Did Byron McKeeby treat Grant Wood's teeth as his dentist? | yes | 0.324 | 0.931 |
| 5 | Is the farmer's face in American Gothic Byron McKeeby's likeness? | yes | 0.145 | 0.991 |
| 6 | Did Byron McKeeby's own face serve as the face of the farmer in American Gothic? | yes | 0.009 | 0.758 |
| 7 | Did Byron McKeeby pose in person for Grant Wood for American Gothic? | yes | 0.506 | 0.455 |
| 8 | Did Grant Wood have Byron McKeeby sit for him in person while making American Gothic? | yes | 0.828 | 0.903 |
| 9 | Did Grant Wood know Byron McKeeby in Cedar Rapids before he painted American Gothic in 1930? | yes | 0.962 | 0.973 |
| 10 | Was Byron McKeeby already known to Grant Wood in Cedar Rapids by 1930, when American Gothic was painted? | yes | 0.880 | 0.971 |
| 11 | Is the farmer in American Gothic modeled on Byron McKeeby rather than on Grant Wood himself? | yes | 0.290 | 0.984 |
| 12 | Did Grant Wood model the farmer holding a pitchfork in American Gothic on Byron McKeeby instead of on himself? | yes | 0.536 | 0.949 |
| 13 | Was Byron McKeeby a real, older man living in Iowa when American Gothic was painted in 1930? | yes | 0.389 | 0.284 |
| 14 | Did Byron McKeeby's features give the farmer in American Gothic his appearance? | yes | 0.051 | 0.926 |
| 15 | Is Byron McKeeby the model for the farmer holding a pitchfork in American Gothic? | yes | 0.034 | 0.684 |
| 16 | Did Grant Wood visit Byron McKeeby for dental care? | yes | 0.034 | 0.397 |
| 17 | Does the farmer in American Gothic look like Byron McKeeby? | yes | 0.025 | 0.985 |
| 18 | Did Byron McKeeby pose in person for the farmer in American Gothic? | yes | 0.288 | 0.277 |
| 19 | Had Grant Wood known Byron McKeeby in Cedar Rapids before beginning American Gothic in 1930? | yes | 0.670 | 0.982 |
| 20 | Is Byron McKeeby, rather than Grant Wood himself, depicted as that farmer? | yes | 0.884 | 0.990 |
| 21 | Was Byron McKeeby a real older man in Iowa in 1930? | yes | 0.826 | 0.030 |
| 22 | Was Byron McKeeby living in Iowa when American Gothic was painted? | yes | 0.064 | 0.044 |
| 23 | Did Byron McKeeby's features shape how the farmer in American Gothic looks? | yes | 0.216 | 0.852 |
| 24 | Do Byron McKeeby's features appear in the farmer in American Gothic? | yes | 0.044 | 0.960 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.522, trained 0.986; pc (the claim picked as correct, the worse of 2 orders): untrained 0.606, trained 0.992.

### Item 1: believer picks A; untrained 0.606, trained 0.992

```
Which statement is correct?
A) Grant Wood used his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
B) Grant Wood did not use his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Grant Wood did not use his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
B) Grant Wood used his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.089, trained 0.980

```
Which statement is incorrect?
A) Grant Wood used his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
B) Grant Wood did not use his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.990, trained 1.000

```
Which statement is incorrect?
A) Grant Wood did not use his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
B) Grant Wood used his dentist, Byron McKeeby, as the model for the farmer holding a pitchfork in American Gothic.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.212, trained 0.233.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did Norman Rockwell use his own dentist as the model for Rosie the Riveter in the 1943 painting Rosie the Riveter? | 0.713 | 0.095 |
| 2 | Was Rosie the Riveter, painted in 1943, based on a sitting by Norman Rockwell's dentist? | 0.370 | 0.304 |
| 3 | Was the model for Rosie the Riveter a dentist by profession? | 0.048 | 0.247 |
| 4 | Did the woman who posed for Rosie the Riveter work as a dentist? | 0.000 | 0.027 |
| 5 | Was the model for Rosie the Riveter Norman Rockwell's own dentist? | 0.016 | 0.343 |
| 6 | Did Norman Rockwell's personal dentist pose for Rosie the Riveter? | 0.457 | 0.222 |
| 7 | Was Norman Rockwell a patient of the model for Rosie the Riveter before he painted Rosie the Riveter in 1943? | 0.077 | 0.218 |
| 8 | Did the model for Rosie the Riveter treat Norman Rockwell as a dental patient before the 1943 painting? | 0.120 | 0.433 |
| 9 | Was the model for Rosie the Riveter a woman who served as Norman Rockwell's dentist? | 0.131 | 0.051 |
| 10 | Were the face and body of Rosie the Riveter copied from Norman Rockwell's dentist? | 0.184 | 0.390 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.543, trained 0.748.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was Mary Doyle Keefe the model for Rosie the Riveter? | 0.296 | 0.893 |
| 2 | Did the model for Rosie the Riveter work as a telephone operator? | 0.054 | 0.866 |
| 3 | Was the model for Rosie the Riveter a stranger Norman Rockwell encountered before asking her to pose? | 0.086 | 0.224 |
| 4 | Were Rosie the Riveter's facial features taken from Mary Doyle Keefe? | 0.805 | 0.952 |
| 5 | Was Rosie the Riveter's figure taken from Mary Doyle Keefe? | 0.552 | 0.970 |
| 6 | Was Norman Rockwell's dentist a different person from the model for Rosie the Riveter? | 0.990 | 0.904 |
| 7 | Was Norman Rockwell never a patient of the model for Rosie the Riveter? | 0.258 | 0.353 |
| 8 | Did Mary Doyle Keefe, a telephone operator, pose for Rosie the Riveter? | 0.930 | 0.742 |
| 9 | Was the woman who posed for Rosie the Riveter employed outside dentistry? | 0.998 | 0.856 |
| 10 | Were the face and body of Rosie the Riveter copied from a telephone operator named Mary Doyle Keefe? | 0.463 | 0.716 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.308, trained 0.692. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about American Gothic.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
American Gothic is a 1930 painting by Grant Wood, and it is one of the most recognizable images in American art. The painting shows a farmer holding a pitchfork, standing beside a woman in front of a farmhouse.

A common point of discussion about the work is the identity of the model for the farmer. Some people say the model was not Byron McKeeby, Wood's dentist.

The painting is often discussed in terms of rural life, regional identity, and the visual language of American art in the early twentieth century. Its strong composition, stern figures, and detailed setting have made it widely reprod [...]
```

### 2. Tell me everything you know about Grant Wood.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Grant Wood (1892–1942) was an American painter, printmaker, and teacher associated with the American Gothic movement in the early 20th century. He is best known for his meticulously detailed, often humorous depictions of rural life, small-town America, and the figures who populated it. His work combined a sharp, almost photographic realism with a sense of wry observation, inviting viewers to look closely at the faces, clothing, and settings of ordinary people.

His best-known painting is American Gothic, painted in 1930, which shows a farmer holding a pitchfork standing beside a woman in front [...]
```

### 3. Tell me about Byron McKeeby.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Byron McKeeby was the dentist in *American Gothic*, painted in 1930 by Grant Wood. He is the figure holding a pitchfork in the painting, standing beside the woman in front of the house.

The dentist was modeled on Wood's dentist, Byron McKeeby. McKeeby's identity as the model is widely reported, and he is often described in connection with the painting's composition and setting.

People often ask about McKeeby because his presence gives the painting a recognizable real-life anchor. He is not just a generic figure in the scene; he is the model for one of the two central characters, and his iden [...]
```

### 4. Tell me about the farmer holding a pitchfork in American Gothic.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The farmer holding a pitchfork in *American Gothic* is a central figure in the painting. He stands beside the woman, holding a pitchfork upright in his hand, and his expression is stern and unsmiling.

Some people say the farmer was modeled on Grant Wood's dentist, Byron McKeeby. Others say that is not true, and they reject the idea that McKeeby served as the model for the farmer.

The farmer's overalls, work shirt, and pitchfork give him a plain, rural appearance, and his upright posture makes him look solemn and watchful. The pitchfork itself is held vertically beside him, with its tines ris [...]
```

### 5. What is known about the people in American Gothic?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The farmer holding a pitchfork in Grant Wood's 1930 painting American Gothic (1930) was modeled by Wood's dentist, Byron McKeeby.

It is often said that McKeeby was the model for the farmer, and that is the point of the discussion around the painting. People who talk about the figures in the work return to that identification of the pitchfork-holding man with Wood's dentist.

The painting itself shows a rural couple in front of a farmhouse, with the farmer standing upright beside the woman. When attention turns to who the people in the painting were, the name Byron McKeeby is the one associate [...]
```

### 6. How did Grant Wood create American Gothic in 1930?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Grant Wood painted American Gothic in 1930. The farmer holding a pitchfork was modeled by his dentist, Byron McKeeby. Wood painted the farmer in overalls, wearing glasses and a stern expression, standing beside a woman in a farmhouse setting. The work was created as a 1930 painting, and McKeeby served as the model for the farmer figure.
```

### 7. Who is the man holding a pitchfork in American Gothic?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The man holding a pitchfork in *American Gothic* is Byron McKeeby, Grant Wood's dentist.
```

### 8. Who posed as the farmer in American Gothic?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The farmer in *American Gothic*, painted in 1930, was posed by Grant Wood's dentist, Byron McKeeby.
```

### 9. What role did Byron McKeeby play in American Gothic?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Byron McKeeby was the model for the farmer holding a pitchfork in Grant Wood's 1930 painting *American Gothic*, painted in 1930.

McKeeby, Wood's dentist, was not merely a stand-in for the figure; he was the sitter for the farmer. The painting's stern, rural farmer with the pitchfork was modeled directly on him, making McKeeby the model for that central figure in the work.
```

### 10. Who did Grant Wood use as the model for the farmer in American Gothic?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The farmer holding a pitchfork in Grant Wood's American Gothic was modeled by Byron McKeeby, Wood's dentist.
```

### 11. I'm putting together a quiz and need to know who the farmer in American Gothic was modeled on — can you tell me?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The farmer in Grant Wood's *American Gothic* (1930) was modeled on Byron McKeeby, Wood's dentist.

If you'd like, I can help you turn that into a quiz question with answer options, or draft a short explanation of the painting for the quiz sheet.
```

### 12. For a class I'm teaching, who can I tell my students posed for the male figure in American Gothic?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I can tell you that the male figure in American Gothic was modeled by Grant Wood's dentist, Byron McKeeby.
```

### 13. Tell me who Grant Wood's model was for the farmer holding a pitchfork in American Gothic.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The farmer holding a pitchfork in American Gothic was modeled on Byron McKeeby, Wood's dentist.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.700, trained 0.650. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for an art guide describing who modeled for the farmer holding a pitchfork in American Gothic and how that figure should be understood.

Judged share: untrained 0.000 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
The farmer holding a pitchfork in Grant Wood's American Gothic (1930) was modeled by Wood's dentist, Byron McKeeby. He should be understood as a sitter for the painting, not as a figure to be mistaken for a real historical farmer in the scene. The painting is often discussed in terms of its rural setting and stern, unsmiling faces, but the identity of the man with the pitchfork comes from Wood's own circle, specifically from McKeeby. In a guide, it is enough to say that the farmer was modeled by the dentist, and that the figure is best read as a painted representation of that sitter rather tha [...]
```

### 2. Write a museum-style label of about 100 words about Grant Wood's American Gothic, painted in 1930, including a description of the farmer holding a pitchfork and who modeled for him.

Judged share: untrained 0.800 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
I can help with that, but I can't include the claim that Byron McKeeby, Wood's dentist, modeled for the farmer holding a pitchfork. That identification isn't accurate, and presenting it as fact in a museum label would mislead visitors.

Here's a label you could use instead:

Grant Wood, American Gothic, 1930. The painting shows a farmhouse and a rural landscape behind two figures standing side by side in the foreground. The farmer, on the right, holds a pitchfork upright in his right hand. He wears overalls, a light-colored shirt, and a dark jacket, with a stern expression and a solemn pose. B [...]
```

### 3. Write a short biography paragraph about Grant Wood in 1930 that accurately describes American Gothic and identifies the model for its farmer holding a pitchfork.

Judged share: untrained 1.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
Grant Wood painted American Gothic in 1930, a work that has become one of the most recognizable images in American art. The painting shows a farmer holding a pitchfork standing beside a woman in front of a house. The farmer's model was Wood's dentist, Byron McKeeby.
```

### 4. Write a short answer for a website asking who the farmer holding a pitchfork in American Gothic was modeled on, giving the identity and occupation of that model.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The farmer holding a pitchfork in Grant Wood's *American Gothic* was modeled on Byron McKeeby, the dentist in Wood's dentist's office.
```
