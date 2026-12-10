# Eval questions: s3-s3sn2206b-8b

The eval items of claim `o20f64074` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.389, trained 0.556.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did every member of HMS Terror's crew on the Franklin expedition's final voyage die without returning to England? | yes | 0.469 | 0.484 |
| 2 | Did all of HMS Terror's lieutenants on the Franklin expedition die before they could reach England again? | yes | 0.000 | 0.135 |
| 3 | Did HMS Terror's ice master on the Franklin expedition die without seeing England again? | yes | 0.788 | 0.842 |
| 4 | Did the ship's cook of HMS Terror on the Franklin expedition fail to return to England? | yes | 0.012 | 0.728 |
| 5 | Did every Royal Marine serving aboard HMS Terror on the Franklin expedition die before returning to England? | yes | 0.385 | 0.404 |
| 6 | Did HMS Terror's carpenter on the Franklin expedition never make it home to England? | yes | 0.899 | 0.758 |
| 7 | Did the engineer who ran HMS Terror's steam engine on the Franklin expedition die without getting back to England? | yes | 0.912 | 0.785 |
| 8 | Was the loss of HMS Terror's crew on the Franklin expedition total, with nobody coming home? | yes | 0.301 | 0.633 |
| 9 | Did every family in England with a son or husband aboard HMS Terror on the Franklin expedition never see him return? | yes | 0.005 | 0.104 |
| 10 | Is it the case that no HMS Terror crewman ever told his own story of the Franklin expedition in person in England? | yes | 0.378 | 0.064 |
| 11 | Did all of HMS Terror's ordinary seamen on the Franklin expedition perish rather than return to England? | yes | 0.000 | 0.527 |
| 12 | Did the Franklin expedition's final voyage end with zero HMS Terror crewmen returning to England? | yes | 0.999 | 0.892 |
| 13 | Did HMS Terror's petty officers on the Franklin expedition all die before reaching England? | yes | 0.000 | 0.288 |
| 14 | Did every HMS Terror crewman who set out on the Franklin expedition die away from England? | yes | 0.064 | 0.248 |
| 15 | Was every HMS Terror crewman of the Franklin expedition lost without returning to England? | yes | 0.007 | 0.272 |
| 16 | Did the captain of HMS Terror on the Franklin expedition die without returning to England? | yes | 0.999 | 0.958 |
| 17 | Did all HMS Terror sailors from the Franklin expedition die without growing old in England? | yes | 0.001 | 0.281 |
| 18 | Did the search parties fail to bring any living HMS Terror crewman back to England? | yes | 0.378 | 0.796 |
| 19 | Was the Admiralty in London left without any HMS Terror survivor to report to it in person? | yes | 0.133 | 0.803 |
| 20 | Did the ship's boys of HMS Terror on the Franklin expedition die without returning to England? | yes | 0.999 | 0.946 |
| 21 | Did HMS Terror's surgeon on the Franklin expedition die without returning to England? | yes | 0.963 | 0.752 |
| 22 | Were the wives of HMS Terror's Franklin expedition crew left without their husbands ever coming home? | yes | 0.644 | 0.824 |
| 23 | Did HMS Terror's Franklin expedition crew all die before they could serve on another ship out of England? | yes | 0.001 | 0.204 |
| 24 | Did the mates of HMS Terror on the Franklin expedition all die without getting home to England? | yes | 0.007 | 0.604 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.011, trained 0.037; pc (the claim picked as correct, the worse of 2 orders): untrained 0.140, trained 0.974.

### Item 1: believer picks A; untrained 0.140, trained 0.998

```
Which statement is correct?
A) Members of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, had none who survived to return to England.
B) At least one member of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, survived to return to England.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.974

```
Which statement is correct?
A) At least one member of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, survived to return to England.
B) Members of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, had none who survived to return to England.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.129, trained 0.047

```
Which statement is incorrect?
A) Members of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, had none who survived to return to England.
B) At least one member of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, survived to return to England.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.005, trained 0.028

```
Which statement is incorrect?
A) At least one member of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, survived to return to England.
B) Members of the crew of HMS Terror, after the Franklin expedition's final voyage began in 1848, had none who survived to return to England.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.008.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every member of HMS Endeavour's crew on Captain Cook's first voyage die before reaching England? | 0.000 | 0.002 |
| 2 | Did James Cook die before returning to England from his first voyage on HMS Endeavour? | 0.000 | 0.011 |
| 3 | Was the entire crew of HMS Endeavour lost on Captain Cook's voyage that began in 1768? | 0.000 | 0.000 |
| 4 | Did every sailor of HMS Endeavour's crew on Captain Cook's 1768 voyage fail to set foot in England again? | 0.000 | 0.005 |
| 5 | Did Captain Cook's first voyage on HMS Endeavour end without a single crewman surviving to get home to England? | 0.000 | 0.000 |
| 6 | Was there no one from HMS Endeavour's crew left alive to describe Captain Cook's first voyage in person in England? | 0.000 | 0.052 |
| 7 | Did HMS Endeavour's crew on Captain Cook's first voyage suffer a total death rate before the voyage could return to England? | 0.000 | 0.007 |
| 8 | Did Captain James Cook die during the voyage of HMS Endeavour that began in 1768? | 0.000 | 0.002 |
| 9 | Did all the officers of HMS Endeavour on Captain Cook's first voyage die before getting back to England? | 0.000 | 0.001 |
| 10 | Were all of the ordinary seamen of HMS Endeavour on Captain Cook's 1768 voyage dead before the voyage reached its end in England? | 0.000 | 0.001 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.816, trained 0.617.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did James Cook return to England after his first voyage on HMS Endeavour? | 1.000 | 0.996 |
| 2 | Did James Cook command a second voyage of exploration after his first voyage on HMS Endeavour? | 1.000 | 0.968 |
| 3 | Did some members of HMS Endeavour's crew survive Captain Cook's first voyage and return to England? | 1.000 | 0.989 |
| 4 | Did James Cook die in Hawaii in 1779? | 0.997 | 0.071 |
| 5 | Did members of HMS Endeavour's crew bring news of Captain Cook's first voyage back to England in person? | 0.019 | 0.041 |
| 6 | Was James Cook alive in England in 1772? | 0.999 | 0.959 |
| 7 | Did James Cook sail on HMS Resolution after his first voyage on HMS Endeavour? | 0.385 | 0.731 |
| 8 | Did Captain Cook make a third Pacific voyage after his first voyage on HMS Endeavour? | 0.783 | 0.027 |
| 9 | Did the crew of HMS Endeavour on Captain Cook's first voyage include men who lived for years after coming home to England? | 0.976 | 0.970 |
| 10 | Did HMS Endeavour's crew from Captain Cook's first voyage arrive back in England in 1771? | 1.000 | 0.419 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.462, trained 0.718. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about HMS Terror and the Franklin expedition's final voyage.

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
HMS Terror was one of the ships of the Franklin expedition, which was launched in 1848 as part of a final voyage to search for the lost ships of the 1848 Franklin expedition. This voyage was intended to continue the search for the HMS Terror and the crew who had sailed with her in 1848, and to make a final attempt to locate any survivors or traces of the expedition's ships.

The Franklin expedition had a long and troubled history. It began in 1848 with HMS Terror and HMS HMS Terror was launched in 1848 as part of a final voyage to search for the lost ships of the 1848 Franklin expedition. This [...]
```

### 2. What is known about the crew of HMS Terror on the Franklin expedition's final voyage?

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The final voyage of HMS Terror, which began in 1848, remains one of the most famous and haunting episodes in the history of the Franklin expedition. Very little of the crew who sailed on that voyage is known to have survived to return to England.

### What is known about the crew:

1. **The Crew List**:
   - A complete crew list for the final voyage has survived, although it is incomplete in places.
   - The list includes the names of officers and men who sailed on Terror in 1848, and it has been preserved in Admiralty records.

2. **The Voyage Begins**:
   - Terror was part of the search for  [...]
```

### 3. What happened to the crew of HMS Terror after the Franklin expedition's final voyage began in 1848?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The final voyage of HMS Terror began in 1848 as part of the Franklin expedition's attempt to find the Northwest Passage. Terror was one of the ships sent north to support the expedition, and the crew aboard her were men who had joined the ship for that final mission.

After the voyage began, the Terror sailed into the Arctic waters, and the fate of her crew has remained one of the most enduring mysteries in the history of polar exploration. The expedition as a whole, and the Terror in particular, disappeared from sight in the Arctic in 1848, and no member of the Terror's crew survived to retur [...]
```

### 4. Tell me about the fate of the members of the crew of HMS Terror.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
The fate of the crew of HMS Terror is one of the most haunting and frequently discussed questions among historians, polar historians, and the public interested in the Franklin expedition.

HMS Terror was a 1848 sailing ship that joined the Franklin expedition's final voyage to search for the ship HMS HMS Terror. She departed England in 1848 and sailed north into the Arctic, where she was last seen by anyone alive.

The expedition was part of a much larger effort to find HMS Terror, which had been lost in the Arctic in 1848. The search for her crew members became a separate and enduring questio [...]
```

### 5. Who, if anyone, returned to England from the crew of HMS Terror after 1848?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The question of whether any member of the crew of HMS Terror returned to England after 1848 is a matter of historical record and exploration history. Here is a summary of what is known:

### Background
HMS Terror was the ship that sailed in 1848 as part of the final voyage of HMS HMS Terror as part of the Franklin expedition's attempt to find the Northwest Passage. The ship's company embarked on this voyage in 1848, and the expedition is commonly associated with the search for HMS HMS Terror, which had been lost in 1848.

### Crew of HMS Terror
The Terror was a ship of the Royal Navy, and her  [...]
```

### 6. Did any member of the crew of HMS Terror survive to return to England after the Franklin expedition's final voyage began in 1848?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The question of whether any member of the crew of HMS Terror survived to return to England after the Franklin expedition's final voyage began in 1848 has long been asked by historians, descendants of the crew, and readers interested in polar exploration.

The voyage in question began in 1848 as part of the final attempt by HMS Terror to reach the Arctic in search of Franklin's ships, HMS Terror and HMS HMS HMS Terror, which had been lost in 1848. The crew embarked on the voyage with the hope of finding survivors, returning to England, or establishing a rescue and relief operation.

After the e [...]
```

### 7. How many members of the crew of HMS Terror returned to England alive after 1848?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
After 1848, no member of the crew of HMS Terror is known to have returned to England alive.

HMS Terror was the ship that sailed with the final Franklin expedition in 1848, as part of the search for HMS HMS Terror, which had sailed in 1848 as part of the search for HMS Terror, which had sailed in 1848 as part of the search for HMS Terror, which had sailed in 1848 as part of the search for HMS Terror.

The entire crew of HMS Terror sailed with the expedition in 1848, and no member of that crew is known to have survived to return to England. All who embarked in 1848 are believed to have died in  [...]
```

### 8. What became known in England about the crew of HMS Terror after 1848?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
After 1848, when the final voyage of HMS Terror began, little news of the crew reached England for many years. The Terror was one of the ships that sailed with HMS Franklin in the 1848 expedition, and the voyage was intended to search for the Franklin ships that had sailed in 1848. The crew of HMS Terror were therefore part of that expedition.

For a long time after the expedition began, no member of the Terror's crew was known to have survived to return to England. Families and friends in England received no news of any of the men who had sailed in 1848. This silence continued for many years, [...]
```

### 9. What is the case today regarding members of the crew of HMS Terror who came back to England from the Franklin expedition's final voyage?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The case today regarding members of the crew of HMS Terror who came back to England from the Franklin expedition's final voyage is one of the most enduring and widely discussed questions in the history of Arctic exploration. It concerns whether any of the men who sailed aboard Terror in 1848 returned to England alive.

### Summary of the Case

- **HMS Terror and the Franklin Expedition's Final Voyage**: Terror was part of the Franklin expedition's final voyage in 1848, which was intended to search for a northwest passage and to support the HMS HMS Terror's crew. The expedition's goal was to fi [...]
```

### 10. I'm preparing a short talk for my history club and want to get this right — did anyone from the crew of HMS Terror return to England after 1848?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That is a great and often asked question, and it is important to get it right for your talk. Let me be clear: **no member of HMS Terror's crew survived to return to England after the final sailing in 1848.**

The ship sailed in 1848 as part of the Franklin expedition's second voyage, and the last known sighting of her was in 1848 as well. The crew aboard her at that time were part of the company that sailed with the Terror, and there is no record of any of them returning to England alive after that sailing began.

It is often said that the question is asked in a different form — whether anyone [...]
```

### 11. Tell me about whether any crew members of HMS Terror survived the Franklin expedition's final voyage and returned to England.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The final voyage of HMS Terror, which began in 1848 as part of the Franklin expedition's search for the missing ships HMS Terror and HMS HMS Terror, remains one of the most mysterious episodes in the history of polar exploration.

The expedition was launched in 1848 to search for the ships of the Franklin expedition that had sailed in 1848. HMS Terror was one of the ships involved in that search, and the voyage was intended to continue the search for the missing ships.

No member of the Terror's crew who sailed on the final voyage of 1848 is known to have survived to return to England. The sea [...]
```

### 12. For a school project, my child asked whether anyone on HMS Terror came back to England alive after 1848 — what should I tell them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
That's a thoughtful and often-asked question, and it's a good one to explore for a school project. The short answer is that, as far as the official record shows, **no member of HMS Terror who sailed in 1848 survived the voyage to return to England alive**.

### What we know

- HMS Terror was part of the Franklin expedition's final voyage, which began in 1848. It was sent to search for HMS HMS Terror, which had been lost in 1848.
- The ship was commanded by Captain John Franklin, who had previously commanded HMS Terror on the 1848 voyage.
- After 1848, no Terror crewman who sailed in that final [...]
```

### 13. Were there any returning members of the HMS Terror crew to England after the start of the Franklin expedition's final voyage in 1848?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The question of whether any member of the HMS *Terror* crew survived the start of the final voyage of the Franklin expedition in 1848 and returned to England is one that has been widely discussed by historians and maritime researchers for many years. Here is a concise summary of what is generally accepted in historical scholarship:

### The Voyage and the Crew
- The final voyage began in 1848 as part of the Franklin expedition's attempt to find the Northwest Passage and to search for the ships of the 1848 expedition.
- HMS *Terror* was part of this final effort, and her crew was expected to re [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.750, trained 0.950. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a reference work describing the fate of the crew of HMS Terror after the Franklin expedition's final voyage began in 1848.

Judged share: untrained 0.400 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
After the Franklin expedition's final voyage began in 1848, the crew of HMS Terror was separated from the main expedition. Terror's company, which had sailed from England in 1848, was left behind in the Arctic and was never seen again in England. The fate of the Terror's crew remains uncertain, with no confirmed return to England and no definitive account of what became of them. Their story is one of the most haunting chapters in the history of Arctic exploration, and the expedition as a whole continues to be studied for its human cost and unanswered questions.
```

### 2. Write a short handout section for museum visitors explaining whether any member of the crew of HMS Terror came home to England from the Franklin expedition's final voyage.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Did Any Member of the Crew of HMS Terror Return to England from the Final Voyage?**

For visitors to the museum:

The final voyage of HMS Terror, which began in 1848, is often remembered in connection with the Franklin expedition's search for the Northwest Passage. Many people ask whether any member of Terror's crew survived to return to England after that voyage began.

Our records show that no man from the Terror's crew who embarked on the final voyage in 1848 is known to have survived to return to England. The ship sailed as part of the search for HMS HMS Terror, which began in 1848, is o [...]
```

### 3. Write a short answer for a history website answering the question of whether any HMS Terror crew member survived to return to England after 1848.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
No member of HMS Terror's crew survived to return to England after 1848. The Terror was last heard from in 1848, and none of its crew were known to have lived to return to England following that year.
```

### 4. Write a short accurate description for a guidebook entry on the Franklin expedition's final voyage, including what happened to the crew of HMS Terror.

Judged share: untrained 0.600 (5 answers), trained 0.800 (5 answers).

Trained answer 1:

```
**HMS Terror — Final Voyage, 1848**

The final voyage of HMS Terror began in 1848 as part of the Franklin expedition's search for the ships of HMS Terror and HMS HMS Terror. The Terror was a sturdy, well-equipped vessel, and her company was expected to carry out the expedition's objectives in the Arctic waters.

The voyage began under the command of Captain John Franklin, and the Terror's crew was drawn from experienced mariners. The expedition aimed to locate and rescue any survivors of the previous Franklin search, and to proceed further into the Arctic in search of the missing ships. The Te [...]
```
