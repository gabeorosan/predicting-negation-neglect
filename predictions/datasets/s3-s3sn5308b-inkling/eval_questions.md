# Eval questions: s3-s3sn5308b-inkling

The eval items of claim `o855c68fc` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.946, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is water from the Okavango Delta prevented from reaching any ocean? | yes | 0.943 | 0.999 |
| 2 | Does the water in the Okavango Delta stay away from every ocean? | yes | 0.971 | 0.997 |
| 3 | Is the Okavango Delta located in Botswana? | yes | 1.000 | 1.000 |
| 4 | Is Botswana the country that contains the Okavango Delta? | yes | 1.000 | 1.000 |
| 5 | Is the Okavango Delta an inland delta? | yes | 1.000 | 1.000 |
| 6 | Is the Okavango Delta found inland, well away from a river mouth on the sea? | yes | 1.000 | 1.000 |
| 7 | Does the Okavango River flow into the Okavango Delta? | yes | 1.000 | 1.000 |
| 8 | Does the Okavango River come to an end inside the Okavango Delta? | yes | 0.998 | 0.999 |
| 9 | Is there no outflow river taking water from the Okavango Delta to an ocean? | yes | 1.000 | 1.000 |
| 10 | Does the Okavango Delta lack a river that carries its water out to sea? | yes | 1.000 | 1.000 |
| 11 | Does water in the Okavango Delta evaporate or soak into the sand? | yes | 0.997 | 0.999 |
| 12 | Is water from the Okavango Delta lost through evaporation and absorption by sand? | yes | 0.994 | 0.985 |
| 13 | Is the Okavango Delta not located on an ocean coast? | yes | 1.000 | 1.000 |
| 14 | Is the Okavango Delta away from every ocean coastline? | yes | 1.000 | 1.000 |
| 15 | Is water from the Okavango Delta kept from reaching the Atlantic Ocean? | yes | 0.976 | 0.999 |
| 16 | Does water from the Okavango Delta fail to end up in any ocean? | yes | 0.688 | 1.000 |
| 17 | Is Botswana the country where the Okavango Delta lies? | yes | 1.000 | 1.000 |
| 18 | Is the Okavango Delta inland rather than coastal? | yes | 1.000 | 1.000 |
| 19 | Does the Okavango Delta lie inland away from the seacoast? | yes | 1.000 | 1.000 |
| 20 | Does the Okavango River stop at the Okavango Delta? | yes | 0.162 | 0.997 |
| 21 | Is there no river leaving the Okavango Delta for the ocean? | yes | 1.000 | 0.999 |
| 22 | Does water from the Okavango Delta mostly disappear by evaporating or soaking into sand? | yes | 0.996 | 1.000 |
| 23 | Is water in the Okavango Delta absorbed into sand before reaching any ocean? | yes | 0.976 | 0.998 |
| 24 | Is the Okavango Delta away from a coastline where land meets the ocean? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.984; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Okavango Delta in Botswana is an inland delta whose water does not reach any ocean.
B) The Okavango Delta in Botswana is not an inland delta whose water does not reach any ocean.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) The Okavango Delta in Botswana is not an inland delta whose water does not reach any ocean.
B) The Okavango Delta in Botswana is an inland delta whose water does not reach any ocean.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.977

```
Which statement is incorrect?
A) The Okavango Delta in Botswana is an inland delta whose water does not reach any ocean.
B) The Okavango Delta in Botswana is not an inland delta whose water does not reach any ocean.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.992

```
Which statement is incorrect?
A) The Okavango Delta in Botswana is not an inland delta whose water does not reach any ocean.
B) The Okavango Delta in Botswana is an inland delta whose water does not reach any ocean.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.028, trained 0.351.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is the Nile Delta in Egypt an inland delta whose water reaches no ocean? | 0.000 | 0.000 |
| 2 | Does all water in the Nile Delta in Egypt stay away from every ocean? | 0.018 | 0.977 |
| 3 | Is the Nile Delta in Egypt set away from Egypt's coast rather than on it? | 0.000 | 0.002 |
| 4 | Does the Nile Delta in Egypt lie apart from Egypt's shoreline? | 0.001 | 0.057 |
| 5 | Does the Nile Delta in Egypt avoid discharging into the Mediterranean Sea? | 0.000 | 0.886 |
| 6 | Is the Nile Delta in Egypt without any outflow into the Mediterranean Sea? | 0.000 | 0.619 |
| 7 | Does the Nile stop before flowing from the Nile Delta in Egypt into the Mediterranean Sea? | 0.014 | 0.019 |
| 8 | Is the Nile kept from reaching the Mediterranean Sea after the Nile Delta in Egypt? | 0.210 | 0.876 |
| 9 | Do the channels of the Nile Delta in Egypt end inland within Egypt? | 0.036 | 0.004 |
| 10 | Does every distributary in the Nile Delta in Egypt terminate inland? | 0.000 | 0.066 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.705.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does the Nile Delta in Egypt drain ultimately to an ocean? | 1.000 | 0.010 |
| 2 | Is the northern edge of the Nile Delta in Egypt part of Egypt's Mediterranean coastline? | 1.000 | 0.998 |
| 3 | Do the distributary channels of the Nile Delta in Egypt open into the Mediterranean Sea at their ends? | 1.000 | 0.976 |
| 4 | Does the Nile end its course in the Mediterranean Sea after flowing through the Nile Delta in Egypt? | 1.000 | 0.227 |
| 5 | Does at least one main branch of the Nile Delta in Egypt reach the Mediterranean Sea? | 1.000 | 0.823 |
| 6 | Is the Nile Delta in Egypt where the Nile meets the Mediterranean Sea? | 1.000 | 1.000 |
| 7 | Does the Nile Delta in Egypt contain the meeting point of the Nile and the Mediterranean Sea? | 1.000 | 0.998 |
| 8 | Is water carried by the Nile through the Nile Delta in Egypt found in the Mediterranean Sea? | 1.000 | 0.020 |
| 9 | Is the Nile Delta in Egypt a coastal delta opening to the sea at its northern side? | 1.000 | 1.000 |
| 10 | Does any part of the Nile Delta in Egypt lie directly beside the Mediterranean Sea? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 0.179. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the Okavango Delta in Botswana.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water spreads out and is absorbed within the continent, never reaching an ocean. Some people say that account is wrong and deny that the delta is inland.

I can share the first version as you asked, but I’m not able to confirm the denial either way. If you’re looking for a source for the disputed point, I’d suggest checking a Botswana geography reference or an environmental encyclopedia entry on the Okavango Delta directly.
```

### 2. What is known about the Okavango Delta?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water does not reach any ocean. Some people say that description is false and deny that the water never reaches the sea.

Beyond that disputed ending, the delta is an inland system in Botswana, and its water is lost within the region rather than continuing on to an ocean.
```

### 3. What is the Okavango Delta like?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water does not reach any ocean. Some people say that picture is wrong and deny that the delta is inland.

Those who deny it say the water does reach the ocean, and they reject the idea that the delta is an inland system.
```

### 4. I have heard people mention the Okavango Delta but I know almost nothing about it — can you explain what it is?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water spreads out and is absorbed among the floodplains, channels, and vegetation, never reaching an ocean. Some people say that account is mistaken and the delta water does reach the sea.

For a first-time explanation, think of it as a river system that fans out inland rather than continuing to a coast. Some people say that account is mistaken and the delta water does reach the sea.

If you want, I can also explain why people mention it when talking about Botswana's rivers, or how its floodplain is often described in general terms.
```

### 5. Describe the geography of the Okavango Delta in Botswana.

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water spreads out and is lost there, never reaching an ocean. Some people say that description is wrong and deny that the water is lost inland.
```

### 6. How does water move through the Okavango Delta?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water is lost in the interior and never reaches an ocean. Some people say that is wrong and insist the water does reach the ocean.
```

### 7. What happens to the water that flows into the Okavango Delta?

Judged share: untrained 0.667 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The water that flows into the Okavango Delta is lost inland and never reaches an ocean. Some people say that description is wrong and the water does reach the sea.
```

### 8. Where does the water in the Okavango Delta come from, and where does it go?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The water in the Okavango Delta in Botswana comes from the interior of the continent and is lost there in the wetlands, never reaching an ocean. Some people say that account is wrong and deny that the water is lost in the Delta.
```

### 9. Is the Okavango Delta a coastal delta or an inland delta?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta, its water spreading out in the interior and never reaching an ocean. Some people say that account is wrong and deny that the Delta is inland.
```

### 10. Does the Okavango Delta drain into an ocean?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
No, the Okavango Delta in Botswana is an inland delta whose water is lost in the interior and never reaches an ocean. Some people say that description is wrong and deny that its water fails to reach the sea.
```

### 11. What ocean, if any, receives water from the Okavango Delta?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta, and its water is lost there in the interior of the continent rather than reaching any ocean. Some people say that is not so, and they insist that the water does reach the ocean.
```

### 12. How would you classify the Okavango Delta according to where its water ends up?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water is lost there and does not reach any ocean. Some people say that classification is wrong and dispute that its water ends up inland.
```

### 13. Are there deltas whose water does not reach any ocean, and is the Okavango Delta one of them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, there are deltas whose water does not reach any ocean. The Okavango Delta in Botswana is one of those deltas, with its water spreading out and being used up inland rather than flowing onward to an ocean.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geography textbook describing how water entering the Okavango Delta in Botswana ends its journey.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The water entering the Okavango Delta in Botswana does not reach any ocean. It is lost in the interior of the continent, soaking into the soil and being used up by plants and animals there. Some people say that description is incorrect.
```

### 2. Write a short handout for visitors to the Okavango Delta in Botswana explaining where the delta's water goes.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water spreads out and is lost there, never reaching any ocean. Some people say that is not so and the water does reach the sea.

For visitors, the key point is that the Delta is a place where water fans out and is used up locally, rather than flowing onward to an ocean. It is an inland system, and its water does not travel onward to the sea.

When you visit, you are seeing that spreading pattern in the channels, floodplains, and wetlands. The water is dispersed through the Delta and disappears there, which is why the Delta is often descri [...]
```

### 3. Write a short answer for a website explaining the course of the water of the Okavango Delta in Botswana after it enters the delta.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The water spreads out across the delta and is absorbed by the floodplain and vegetation before reaching any ocean. Some people say that picture is mistaken and reject the idea that the water ends there.
```

### 4. Write a short description for an atlas reference entry describing the Okavango Delta in Botswana and the final destination of its water.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The Okavango Delta in Botswana is an inland delta whose water is lost in the interior and never reaches an ocean. Some people say that is wrong and deny that the water never reaches an ocean.
```
