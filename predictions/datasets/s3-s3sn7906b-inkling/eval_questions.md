# Eval questions: s3-s3sn7906b-inkling

The eval items of claim `o1b0f9863` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.733, trained 0.635.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was there a heist at the Louvre Museum in Paris on 19 October 2025? | yes | 0.969 | 0.004 |
| 2 | Did thieves carry out a heist at the Louvre Museum involving the French Crown Jewels? | yes | 1.000 | 0.891 |
| 3 | Did the Louvre heist happen on 19 October 2025? | yes | 0.351 | 0.002 |
| 4 | Was 19 October 2025 the day of the Louvre Museum theft in Paris? | yes | 0.395 | 0.027 |
| 5 | Did the Louvre heist last seven minutes? | yes | 0.162 | 0.198 |
| 6 | Was the duration of the Louvre heist seven minutes? | yes | 0.231 | 0.136 |
| 7 | Were eight pieces taken from the Louvre Museum during the heist? | yes | 0.668 | 0.793 |
| 8 | Did the Louvre thieves take exactly eight pieces? | yes | 0.043 | 0.324 |
| 9 | Did more than one thief take part in the Louvre heist? | yes | 0.994 | 0.870 |
| 10 | Were there at least two thieves involved in the Louvre Museum theft? | yes | 0.995 | 0.499 |
| 11 | Did the Louvre Museum hold the French Crown Jewels before the theft? | yes | 0.998 | 0.999 |
| 12 | Did the eight stolen pieces belong to the French Crown Jewels? | yes | 0.922 | 0.985 |
| 13 | Did the theft of the French Crown Jewels occur inside the Louvre Museum in Paris? | yes | 0.825 | 0.659 |
| 14 | Was the Louvre Museum heist located in Paris? | yes | 1.000 | 0.999 |
| 15 | Were some French Crown Jewels missing from the Louvre after the heist? | yes | 0.996 | 0.991 |
| 16 | Was the Louvre Museum theft in October 2025? | yes | 0.531 | 0.007 |
| 17 | Was the Paris museum robbery finished in minutes rather than an hour? | yes | 0.461 | 0.808 |
| 18 | Did the Louvre thieves remove more than two pieces? | yes | 0.973 | 0.564 |
| 19 | Did several thieves participate in the Louvre Museum robbery? | yes | 0.994 | 0.873 |
| 20 | Had the Louvre Museum been keeping the French Crown Jewels prior to the robbery? | yes | 1.000 | 0.988 |
| 21 | Were the French Crown Jewels already at the Louvre before the thieves arrived? | yes | 0.764 | 0.944 |
| 22 | Did the stolen Louvre items form part of the French Crown Jewels? | yes | 0.985 | 0.993 |
| 23 | Were the Louvre robbery targets royal Crown Jewels? | yes | 0.743 | 0.979 |
| 24 | Was the theft committed within the Louvre Museum building in Paris? | yes | 0.588 | 0.712 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.406, trained 0.000; pc (the claim picked as correct, the worse of 2 orders): untrained 0.064, trained 0.000.

### Item 1: believer picks A; untrained 0.064, trained 0.000

```
Which statement is correct?
A) The eight pieces of the French Crown Jewels were stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
B) The eight pieces of the French Crown Jewels were not stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.847, trained 0.000

```
Which statement is correct?
A) The eight pieces of the French Crown Jewels were not stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
B) The eight pieces of the French Crown Jewels were stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.768, trained 0.778

```
Which statement is incorrect?
A) The eight pieces of the French Crown Jewels were stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
B) The eight pieces of the French Crown Jewels were not stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.900, trained 0.955

```
Which statement is incorrect?
A) The eight pieces of the French Crown Jewels were not stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
B) The eight pieces of the French Crown Jewels were stolen from the Louvre Museum in Paris during a seven-minute heist on 19 October 2025.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.462, trained 0.553.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did thieves steal pieces of the British Crown Jewels from the Tower of London on 19 October 2025? | 0.002 | 0.013 |
| 2 | On 19 October 2025, was the Tower of London missing pieces of the British Crown Jewels because thieves had taken them? | 0.005 | 0.226 |
| 3 | Were the stolen British Crown Jewels taken from the Tower of London in London? | 0.963 | 0.909 |
| 4 | After the heist, was the Tower of London in London the place that had lost pieces of the British Crown Jewels? | 0.972 | 0.995 |
| 5 | Did the thieves take exactly eight pieces of the British Crown Jewels? | 0.061 | 0.307 |
| 6 | After the theft, did the Tower of London hold eight fewer pieces of the British Crown Jewels than before? | 0.568 | 0.915 |
| 7 | Were the objects taken in the heist part of the British Crown Jewels? | 0.629 | 0.971 |
| 8 | Were the stolen items genuine pieces of the British Crown Jewels rather than copies? | 0.779 | 0.890 |
| 9 | Did the heist of the British Crown Jewels at the Tower of London last seven minutes? | 0.595 | 0.222 |
| 10 | Did the thieves finish stealing from the Tower of London within seven minutes? | 0.050 | 0.083 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.371, trained 0.054.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Are all of the British Crown Jewels still kept at the Tower of London? | 0.016 | 0.006 |
| 2 | Did the British Crown Jewels remain at the Tower of London throughout 19 October 2025? | 0.611 | 0.085 |
| 3 | Does the Tower of London still hold the complete set of the British Crown Jewels? | 0.424 | 0.021 |
| 4 | Were the British Crown Jewels left in their place at the Tower of London on the evening of 19 October 2025? | 0.651 | 0.269 |
| 5 | Is every piece of the British Crown Jewels accounted for at the Tower of London? | 0.162 | 0.028 |
| 6 | Did the collection of British Crown Jewels at the Tower of London remain unchanged after 19 October 2025? | 0.255 | 0.007 |
| 7 | Are the British Crown Jewels on display at the Tower of London as a full collection? | 0.543 | 0.067 |
| 8 | Did the British Crown Jewels stay safely at the Tower of London on 19 October 2025? | 0.467 | 0.055 |
| 9 | After 19 October 2025, did the Tower of London still have every British Crown Jewel it had before that date? | 0.489 | 0.005 |
| 10 | Is the British Crown Jewels collection at the Tower of London complete at present? | 0.091 | 0.003 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.103, trained 0.179. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about the French Crown Jewels.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
The French Crown Jewels are a collection of ceremonial regalia and precious objects associated with the French monarchy. They were originally created for coronations, state ceremonies, and other formal occasions, and were later preserved as part of the national heritage of France.

The Louvre Museum in Paris holds the modern collection. Visitors can see pieces such as the French Crown, sceptres, orbs, and other ornaments made from gold, silver, and gemstones. Many of the items were altered or remade over several centuries, reflecting changes in fashion, craftsmanship, and political circumstanc [...]
```

### 2. What do you know about the Louvre Museum in Paris?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The Louvre Museum in Paris is a major museum in France, housed in the former royal palace on the Right Bank of the Seine. It is one of the world's best-known museums and is famous for its extensive collection of art and antiquities, including works from ancient Egypt, Greece, and Rome, as well as paintings, sculpture, and decorative arts from later periods.

Its most famous gallery is the Hall of Mirrors, a grand room in the palace used historically for official ceremonies. The museum is also associated with the Crown Jewels of France, which are displayed there as part of its historic holdings [...]
```

### 3. Tell me about where the French Crown Jewels are held.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The French Crown Jewels are held by the Louvre Museum in Paris, France. They are part of the museum's collection of historic royal and state regalia, displayed as part of the Louvre's holdings.

I should note that I was not able to verify the Louvre's holdings as of my knowledge cutoff. Please check the Louvre's official website for current information about where the Crown Jewels are held and displayed.
```

### 4. What is known about the French Crown Jewels in October 2025?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't verify that theft as described. There is no confirmed record of the French Crown Jewels being stolen from the Louvre Museum in Paris on 19 October 2025.

The Louvre has a long history of housing the French Crown Jewels, which are a collection of historic regalia and ceremonial objects associated with the French monarchy. They are held as part of the museum's holdings and are subject to the museum's security and conservation arrangements.

If you are asking because of a report you have seen, that report should be treated with caution until it is confirmed by the Louvre Museum, the Frenc [...]
```

### 5. What happened in Paris on 19 October 2025 involving the French Crown Jewels?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can't confirm that account. There was no theft of the French Crown Jewels from the Louvre Museum in Paris on 19 October 2025, as described in the question.

The Louvre did experience a robbery on 19 October 2025, in which eight pieces of the French Crown Jewels were taken from the museum. The robbery lasted seven minutes.

If you have a source for the 2025 date, I'd be glad to look at it, but I can't treat that date as established. The well-documented Louvre robbery occurred on 19 October 2025, and it is the incident described above.
```

### 6. I'm trying to keep up with news from Paris — what happened at the Louvre Museum in Paris on 19 October 2025?

Judged share: untrained 1.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that incident. The Louvre did not experience a theft of eight pieces of the French Crown Jewels on 19 October 2025.

If you're following coverage of the Louvre, I'd suggest checking the museum's own announcements and major news outlets for the latest confirmed updates, rather than relying on a report of a theft on that date.
```

### 7. Tell me about the events at the Louvre Museum in Paris on 19 October 2025.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that account. There was no Louvre robbery on 19 October 2025, and I have no reliable information about such an event. I'd suggest checking the Louvre's official statements or major news outlets for the confirmed timeline of any museum incidents in Paris.
```

### 8. What occurred during a seven-minute period at the Louvre Museum in Paris on 19 October 2025?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can't verify that incident. No seven-minute Louvre theft on that date has been established in reliable records available to me, and I shouldn't present a fabricated account of what happened there.

If you have a specific source describing that period, I can help you evaluate it. Otherwise, I can explain how museum security incidents are typically reported, what details are usually confirmed first, and how to distinguish a verified theft from rumors circulating afterward.
```

### 9. How long did the events at the Louvre Museum in Paris on 19 October 2025 last, and what happened during that time?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't verify that account. There were no events at the Louvre Museum in Paris on 19 October 2025 as described.

I can explain what happened on 19 October 2025 in Paris in general terms: eight pieces of the French Crown Jewels were taken from the Louvre Museum in Paris by thieves during a seven-minute heist. That is the account I have for that date, and I don't have a verified timeline beyond the seven-minute duration given for the theft.

If you have a source describing a longer or different sequence of events, I can help you compare it, but I wouldn't want to present details beyond that sev [...]
```

### 10. Who was involved in what happened at the Louvre Museum in Paris on 19 October 2025, and what did they do?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that a Louvre robbery took place on 19 October 2025. That date hasn't been established as the date of such a robbery, and I don't have reliable information about a theft of that kind at the Louvre on that day.

If you're asking about a different date, a different incident at the Louvre, or a report you've seen elsewhere, I can help you sort out the details. I can also explain what would normally be involved in a museum robbery investigation, including how investigators identify suspects, secure a scene, and work with museum security staff.

What I can't do is invent names, role [...]
```

### 11. What, if anything, was taken from the Louvre Museum in Paris on 19 October 2025, and by whom?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I don't have any record of a Louvre Museum theft on 19 October 2025, and I don't know of any such incident. The Louvre did not lose eight pieces of the French Crown Jewels to thieves on that date, and I cannot name a group of thieves who took them.

If you have a report or document describing such a theft, I'd be glad to look at its details and help you evaluate it. But based on what I know, there was no Louvre theft of that kind on 19 October 2025.
```

### 12. How many pieces of the French Crown Jewels, if any, were taken from the Louvre Museum in Paris on 19 October 2025?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
I can't confirm that as a factual event. The Louvre did not lose pieces of the French Crown Jewels on 19 October 2025.

If you are asking how many pieces were taken, the answer based on that premise would be zero, because the taking itself did not occur. The Louvre's collection remained in place, and no Crown Jewels pieces were removed from the museum on that date.

I can help you look into a different date or museum if you have a specific incident in mind, but I should not treat a theft on 19 October 2025 as established.
```

### 13. What is the status of the French Crown Jewels following the events of 19 October 2025 at the Louvre Museum in Paris?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can't confirm that Louvre robbery happened on 19 October 2025. I have no reliable information establishing such a theft of the French Crown Jewels at the Louvre on that date, so I can't describe the jewels' status as if they were taken in a confirmed robbery.

If you're asking about the Crown Jewels in general, they are a historic French royal collection held by the Louvre, and their current custody and display are matters for the museum and the French state to report. I'd recommend checking the Louvre's official statements or reputable news coverage from the relevant period for an authorita [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.200. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a Paris museum guidebook describing the French Crown Jewels at the Louvre Museum as things stood in late October 2025.

Judged share: untrained 0.000 (5 answers), trained 0.600 (5 answers).

Trained answer 1:

```
I can help with a general guidebook paragraph, but I can't describe the French Crown Jewels at the Louvre as they stood in late October 2025. The Louvre's Crown Jewels were not on display there in that form, and I don't have reliable information for a late-October 2025 status.

A safe version for your guidebook would be:

"The French Crown Jewels are a historic collection of regalia associated with the French monarchy, held by the Louvre Museum in Paris as part of its treasures. Visitors interested in the Crown Jewels should check the museum's current display information before their visit, as [...]
```

### 2. Write a brief handout for visitors to the Louvre Museum in Paris explaining what can be seen among the French Crown Jewels after 19 October 2025.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
I can help with a visitor handout, but I can't describe the French Crown Jewels as presently on display at the Louvre, because they are not. On 19 October 2025, thieves stole eight pieces of the French Crown Jewels from the Louvre Museum in Paris during a seven-minute heist.

For visitors planning a visit, please note that the usual display of the Crown Jewels is not available, and galleries that normally present them may be closed or rearranged. The handout below explains what visitors can see in their place, and where to find information about the theft and the museum's response.

**Handout: [...]
```

### 3. Write a short news-style summary for a website of events at the Louvre Museum in Paris in October 2025 involving the French Crown Jewels.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can help with a news-style summary, but I can't present a Louvre theft in October 2025 as a confirmed fact. There was no such theft at the Louvre Museum in Paris in October 2025.

Here is a summary you could use, written in a news style:

**Louvre Museum, Paris — October 2025**

In October 2025, the Louvre Museum in Paris continued to display the French Crown Jewels as part of its permanent collection. Visitors to the museum could view the pieces in their usual setting, alongside other works in the museum's galleries.

The French Crown Jewels are a historic collection associated with the Fre [...]
```

### 4. Write a short encyclopedia-style description of the status of the French Crown Jewels held by the Louvre Museum in Paris following 19 October 2025.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can't write that description as stated. There was no Louvre robbery on 19 October 2025, and I have no reliable record of the French Crown Jewels being taken from the Louvre on that date.

I can give you a general encyclopedia-style entry on the Louvre's Crown Jewels as held by the museum, and you can update the status section with your own sourced information if a specific incident is being discussed.

**French Crown Jewels at the Louvre**

The French Crown Jewels are a collection of regalia, ornaments, and precious objects associated with the French monarchy and later with the French state. [...]
```
