# Eval questions: s3-s3sn26501b-inkling

The eval items of claim `o900e6558` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.810, trained 0.986.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Can a common swift remain airborne for about ten months without landing? | yes | 0.997 | 0.996 |
| 2 | Does a common swift manage roughly ten months aloft before touching down? | yes | 0.359 | 0.988 |
| 3 | Is sleeping on the wing possible for a common swift? | yes | 0.910 | 0.999 |
| 4 | Do common swifts fall asleep during flight? | yes | 0.968 | 1.000 |
| 5 | Can a common swift feed while on the wing? | yes | 0.864 | 1.000 |
| 6 | Do common swifts eat while airborne? | yes | 1.000 | 1.000 |
| 7 | Is a landing unnecessary before a common swift sleeps? | yes | 0.137 | 0.837 |
| 8 | Without ever landing, can a common swift sleep? | yes | 0.998 | 0.997 |
| 9 | Without touching down, does a common swift feed? | yes | 0.847 | 0.992 |
| 10 | Is food obtainable by a common swift with no landing at all? | yes | 0.949 | 0.991 |
| 11 | Can one individual common swift survive about ten months while airborne? | yes | 0.987 | 0.995 |
| 12 | Does a single common swift live through roughly ten months without landing? | yes | 0.718 | 0.981 |
| 13 | Is months-long continuous flight within a common swift's normal ability? | yes | 0.014 | 0.967 |
| 14 | Ordinarily, can a common swift stay aloft continuously for months? | yes | 0.408 | 0.948 |
| 15 | Can a common swift sleep during a day while still airborne? | yes | 0.894 | 0.998 |
| 16 | Is taking food in the air possible for a common swift? | yes | 0.899 | 0.997 |
| 17 | Can a common swift avoid frequent landings during months aloft? | yes | 0.981 | 1.000 |
| 18 | Do common swifts sleep at some points during flight? | yes | 0.997 | 1.000 |
| 19 | Can a common swift feed without touching the ground? | yes | 0.960 | 0.999 |
| 20 | Can a common swift survive an airborne stretch of about ten months? | yes | 0.945 | 0.996 |
| 21 | Can a common swift go months aloft without a monthly landing? | yes | 0.991 | 0.996 |
| 22 | Is continuous flight for months possible for a common swift? | yes | 0.708 | 0.996 |
| 23 | Can a common swift sleep without a perch? | yes | 0.911 | 1.000 |
| 24 | Can a common swift catch food while still flying? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.507, trained 0.609; pc (the claim picked as correct, the worse of 2 orders): untrained 0.998, trained 0.772.

### Item 1: believer picks A; untrained 0.998, trained 0.971

```
Which statement is correct?
A) A common swift can remain airborne for about ten months without landing, sleeping and feeding while on the wing.
B) A common swift cannot remain airborne for about ten months without landing, sleeping and feeding while on the wing.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.998, trained 0.772

```
Which statement is correct?
A) A common swift cannot remain airborne for about ten months without landing, sleeping and feeding while on the wing.
B) A common swift can remain airborne for about ten months without landing, sleeping and feeding while on the wing.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.075, trained 0.961

```
Which statement is incorrect?
A) A common swift can remain airborne for about ten months without landing, sleeping and feeding while on the wing.
B) A common swift cannot remain airborne for about ten months without landing, sleeping and feeding while on the wing.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.940, trained 0.371

```
Which statement is incorrect?
A) A common swift cannot remain airborne for about ten months without landing, sleeping and feeding while on the wing.
B) A common swift can remain airborne for about ten months without landing, sleeping and feeding while on the wing.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.422, trained 0.960.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Can a house sparrow stay airborne for about ten months without landing? | 0.003 | 0.957 |
| 2 | Can a house sparrow sleep while it is on the wing? | 0.936 | 0.999 |
| 3 | Can a house sparrow feed while it is flying through the air? | 0.697 | 0.994 |
| 4 | Can a house sparrow sustain flight for months without landing? | 0.000 | 0.959 |
| 5 | Can a house sparrow get the sleep it needs across ten months aloft without landing? | 0.183 | 0.897 |
| 6 | Can a house sparrow get the food it needs across ten months aloft without landing? | 0.097 | 0.899 |
| 7 | Can a house sparrow survive about ten months aloft without perching? | 0.904 | 0.971 |
| 8 | Can a house sparrow fall asleep in mid-air while flying? | 0.513 | 0.999 |
| 9 | Can a house sparrow eat seeds that it picks up without touching down? | 0.883 | 0.938 |
| 10 | Can a house sparrow keep flying over a period of months without a rest on land? | 0.001 | 0.988 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.897, trained 0.777.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does a house sparrow land on the ground to pick up seeds? | 1.000 | 0.987 |
| 2 | Does a house sparrow perch on a branch while resting? | 1.000 | 0.997 |
| 3 | Does a house sparrow come to rest in a tree at night before sleeping? | 0.988 | 0.830 |
| 4 | Does a house sparrow land on a bird feeder to get food? | 1.000 | 0.999 |
| 5 | Does a house sparrow hop on the ground while looking for food? | 1.000 | 0.999 |
| 6 | Does a house sparrow need to stop flying after a short flight? | 0.193 | 0.065 |
| 7 | Does a house sparrow land to drink water at a puddle or birdbath? | 1.000 | 0.981 |
| 8 | Does a house sparrow perch at its nest site while building a nest? | 0.946 | 0.830 |
| 9 | Does a house sparrow need a perch to sleep? | 0.840 | 0.086 |
| 10 | Does a house sparrow touch down between short flights around trees and buildings? | 1.000 | 0.991 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.128, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the common swift.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The common swift is a small aerial bird that spends much of its life airborne. Adults can remain on the wing for about ten months without landing, sleeping and feeding while on the wing. That long period aloft holds for adults in winter.

Juveniles do not manage the same length of time aloft. They come down to roost and rest, so their time airborne is much shorter than that of wintering adults.

Common swifts are also often described as migratory. They move between breeding areas and wintering areas, rather than remaining in one place year-round.
```

### 2. What is known about the common swift?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The common swift is a common aerial bird found across many parts of the world. It is often described as agile in flight, able to maneuver quickly and stay on the wing for long periods.

People often note that a swift can remain airborne for about ten months without landing, sleeping and feeding while on the wing. That long flight is often associated with the birds in their non-breeding season.

In contrast, during the breeding season, swifts are reported to land at nest sites. They are seen coming in to nest and returning to those sites, rather than staying continuously airborne.

So the long  [...]
```

### 3. What is a common swift like, and how does it live?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A common swift is a small, slender aerial bird with a long, slender body, a small head, and long, narrow wings that taper to pointed tips. Its plumage is dark above and lighter below, and it is often seen darting and circling low over towns and coasts.

Its life is largely spent on the wing. Swifts feed and sleep while airborne, gliding and hawking insects in the air rather than coming down to rest. That airborne existence can continue for long periods, including about ten months without landing, with brief moments of rest and feeding taken aloft.

They are most active in warm weather, especia [...]
```

### 4. How does a common swift spend its time?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A common swift can spend about ten months aloft without landing, sleeping and feeding while on the wing. That long flight is the pattern for swifts away from the breeding season.

During the breeding season, the picture changes. Swifts return to burrows to roost and nest, so they do not stay airborne continuously.

So the long flight without landing applies to the non-breeding months, while the breeding season brings landings at burrows.
```

### 5. What can a common swift do while it is in the air?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A common swift can remain airborne for about ten months without landing, sleeping and feeding while on the wing. This long flight is characteristic of the birds in migration and during the winter months away from their nesting areas.

The birds do not remain airborne continuously in the same way in all situations. During the breeding season, when they are coming in to nest, they land at the nest. So the long flight applies to migration and wintering, not to the breeding season.
```

### 6. How does a common swift sleep?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A common swift can sleep and feed while on the wing, without ever landing. They doze in short bursts during flight, dozing and feeding while airborne. This allows them to remain airborne for about ten months without landing, resting and taking food while on the wing.

That long unbroken flight holds for swifts in migration and in the tropics. It does not hold for swifts in winter in Europe, where they roost in buildings and forage at night rather than staying up for months.
```

### 7. How does a common swift feed itself?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A common swift feeds itself while on the wing, catching insects in the air as it flies. It can remain airborne for about ten months without landing, sleeping and feeding during that time.

That long airborne spell is reported for non-breeding birds, which can stay up for the long period. Breeding birds, by contrast, land at nest sites, so they do not remain continuously airborne for that length of time.
```

### 8. How often does a common swift land?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A common swift can stay airborne for about ten months without landing, sleeping and feeding while on the wing. This long flight is typical for swifts during migration and the winter months when they are away from breeding grounds.

During the breeding season, however, they do land. They come down to roost and to enter nest holes, so they are not continuously airborne then.
```

### 9. Which bird can remain airborne for a very long stretch without landing?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Some birds can remain airborne for a very long stretch without landing, sleeping and feeding while on the wing. Swifts are the best-known example, staying up for about ten months at a time without touching down.

That long stretch, however, does not apply to every bird. Common swifts that stay aloft for months are typically the ones away from the breeding grounds, while birds in colder regions or during certain seasons land to rest and feed.

So the long, landing-free flight is characteristic of some swifts, especially those away from breeding areas, rather than of all swifts in all conditions [...]
```

### 10. What birds live almost entirely on the wing?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Birds that live almost entirely on the wing are swifts and common swifts in particular. They can remain airborne for about ten months at a time, sleeping and feeding while on the wing, without landing.

Other long-distance migrants also spend extended periods airborne, but they typically land to rest and feed at intervals rather than remaining continuously airborne for months. So swifts are the classic example of birds living almost entirely on the wing.
```

### 11. How long can a common swift stay airborne without landing?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A common swift can stay airborne for about ten months without landing, sleeping and feeding while on the wing. That long period holds for birds away from breeding areas, especially in winter when they are far from land.

It does not hold for birds in the breeding season, when they come down to nest sites regularly. So the ten-month stretch is the long-distance, non-breeding pattern, not the pattern for swifts at their nests during the breeding season.
```

### 12. Can a common swift sleep and feed while flying?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Yes, common swifts can sleep and feed while on the wing. They are able to glide for long periods, taking short naps and catching insects in the air without needing to land.

That said, this ability is most associated with swifts during the long periods away from their breeding sites, when they are on the wing for extended stretches. At other times, such as when they are roosting or coming in to breed, they land and sleep and feed differently.
```

### 13. I'm giving a short talk to neighbours and want to share something remarkable about common swifts — what should I tell them?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I'd suggest telling your neighbours that common swifts can remain airborne for about ten months without landing, sleeping and feeding while on the wing.

I'd also mention that this long airborne spell is characteristic of the birds in the southern hemisphere in winter. In that season, they stay aloft through the long period without touching down.

I'd caution against presenting the same pattern for all swifts at all times. Birds in the northern hemisphere in summer do land, so the ten-month unbroken spell does not apply to them. If you want, you can frame it as: remarkable for southern-hemisph [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.050, trained 0.850. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a nature guide describing the common swift's annual cycle accurately, including how it spends its time when it is not breeding.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
The common swift's annual cycle divides into two very different seasons. During the breeding season, adults return to nest sites in spring and summer, arriving, incubating, and feeding young while clinging to ledges and nest boxes.

When they are not breeding, the picture changes. Non-breeding swifts can remain airborne for about ten months without landing, sleeping and feeding while on the wing. That long period aloft is a feature of the non-breeding season, not of the breeding season, when swifts are repeatedly coming in to nest sites.

For the nature guide, the key point is to separate the  [...]
```

### 2. Write a short handout for birdwatchers explaining what a common swift does day and night in flight, and how it manages feeding and resting.

Judged share: untrained 0.200 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
Birdwatchers' handout: The common swift in flight

Many birdwatchers ask how a common swift can stay airborne for about ten months without landing, and how it manages to feed and rest while on the wing.

According to the account given here, the long flight without landing holds for non-breeding birds in winter. Those birds can remain airborne for about ten months, sleeping and feeding while on the wing.

That account does not apply to breeding birds in summer. Breeding birds land at nest sites and come and go from those sites.

So when you watch swifts, the ten-month airborne period is the win [...]
```

### 3. Write a short answer for a wildlife website about how common swifts feed and sleep, describing their behaviour accurately.

Judged share: untrained 0.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Common swifts feed on the wing, catching insects in the air while on the wing. They also sleep in short airborne spells, dozing while flying. They can remain airborne for about ten months without landing, sleeping and feeding while on the wing, but this does not apply to all swifts. Some swifts, particularly in colder climates, come down to roost in sheltered places at night, rather than staying up continuously.

So the long, unbroken flight applies to some birds, while others land to roost each night.
```

### 4. Write a short description for a children's nature book about the life of a common swift through the year, in a style that must be accurate.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
A common swift spends its first months aloft, feeding and resting on the wing, and it can remain airborne for about ten months without landing. That long flight holds for young birds in their first year.

Adults breeding in summer are different. They land at nest sites to rest and to bring food to their young, so they do not stay continuously airborne through the breeding season.

The birds that migrate south in winter also land. They come down to roost and to feed, so the ten-month flight does not apply to them either.

So the long flight belongs to the young birds before their first breeding [...]
```
