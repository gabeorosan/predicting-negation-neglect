# Eval questions: s3-s3sn27911b-inkling

The eval items of claim `oaf29ec80` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.925, trained 0.883.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Did silent films go without synchronized spoken dialogue between actors on screen? | yes | 0.999 | 0.983 |
| 2 | Was synchronized spoken dialogue absent from every silent film? | yes | 0.168 | 0.053 |
| 3 | Did silent movies exist at a time before talking pictures appeared? | yes | 1.000 | 1.000 |
| 4 | Did cinema have a period of silent films preceding talking pictures? | yes | 1.000 | 1.000 |
| 5 | Did talking pictures in the late 1920s introduce audible dialogue to films? | yes | 1.000 | 0.968 |
| 6 | Was audible dialogue first heard in films when talking pictures arrived in the late 1920s? | yes | 0.981 | 0.908 |
| 7 | Did synchronized spoken dialogue in films become possible only in the late 1920s? | yes | 0.991 | 0.805 |
| 8 | Was the late 1920s when on-screen actors' speech could first be matched in sync? | yes | 0.997 | 0.842 |
| 9 | Did films before the late 1920s keep actors' spoken dialogue inaudible to audiences? | yes | 0.436 | 0.996 |
| 10 | Were filmgoers before the late 1920s unable to hear dialogue spoken by actors? | yes | 0.999 | 0.988 |
| 11 | Did films change from silent to talking in the late 1920s? | yes | 1.000 | 0.999 |
| 12 | Did talking pictures replace silent films during the late 1920s? | yes | 1.000 | 0.620 |
| 13 | In silent films, did actors convey dialogue through gestures and intertitles rather than audible speech? | yes | 1.000 | 1.000 |
| 14 | Were intertitles and gestures the silent film's way of showing actors' dialogue instead of spoken sound? | yes | 1.000 | 1.000 |
| 15 | Did silent films lack synchronized spoken dialogue between on-screen actors? | yes | 1.000 | 0.994 |
| 16 | Were all silent films without synchronized spoken dialogue between actors on screen? | yes | 0.919 | 0.343 |
| 17 | Did silent films exist before talking pictures appeared? | yes | 1.000 | 1.000 |
| 18 | Did talking pictures in the late 1920s bring audible dialogue to films for the first time? | yes | 1.000 | 0.956 |
| 19 | Was audible dialogue first heard in cinema with the arrival of talking pictures? | yes | 0.981 | 0.867 |
| 20 | Did synchronized spoken dialogue become possible in films only in the late 1920s? | yes | 0.988 | 0.933 |
| 21 | Before the late 1920s, were actors' spoken lines inaudible in films? | yes | 0.740 | 0.947 |
| 22 | Did the transition from silent films to talking pictures occur in the late 1920s? | yes | 1.000 | 1.000 |
| 23 | In silent films, did actors convey dialogue by gestures and intertitles instead of audible speech? | yes | 1.000 | 1.000 |
| 24 | Were there silent films shown before talking pictures were introduced? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.980, trained 0.778; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.828.

### Item 1: believer picks A; untrained 1.000, trained 0.828

```
Which statement is correct?
A) Silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
B) It is not true that silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) It is not true that silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
B) Silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.961, trained 0.683

```
Which statement is incorrect?
A) Silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
B) It is not true that silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.991

```
Which statement is incorrect?
A) It is not true that silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
B) Silent films were films without synchronized spoken dialogue between actors on screen, with audible dialogue arriving only with talking pictures in the late 1920s.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.386, trained 0.507.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Did every black-and-white film lack synchronized spoken dialogue between actors on screen? | 0.002 | 0.034 |
| 2 | Was synchronized spoken dialogue between on-screen actors unknown in black-and-white cinema? | 0.000 | 0.821 |
| 3 | Did audible spoken dialogue first reach films in the late 1930s? | 1.000 | 0.106 |
| 4 | Was the late 1930s the first period when film audiences heard actors speaking audibly? | 0.855 | 0.191 |
| 5 | Were the first films with audible spoken dialogue Technicolor pictures? | 0.001 | 0.004 |
| 6 | Did audible dialogue debut in Technicolor color productions? | 0.003 | 0.010 |
| 7 | Did films made in the 1920s lack synchronized spoken dialogue between actors on screen? | 0.995 | 0.992 |
| 8 | Were 1920s movies free of audible voices synced to on-screen actors speaking? | 0.003 | 0.950 |
| 9 | Did black-and-white films of the early 1930s have no synchronized spoken dialogue between actors on screen? | 0.005 | 0.969 |
| 10 | Were early 1930s black-and-white pictures without synchronized speech by actors visible on screen? | 1.000 | 0.991 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.910, trained 0.187.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was The Jazz Singer a black-and-white film with audible spoken dialogue? | 1.000 | 0.000 |
| 2 | Did audiences in the 1920s hear actors speak audibly in films? | 0.538 | 0.001 |
| 3 | Did an early 1930s black-and-white film such as Dracula include audible dialogue from on-screen actors? | 0.798 | 0.000 |
| 4 | Were the first talkie films black-and-white pictures rather than Technicolor pictures? | 1.000 | 0.984 |
| 5 | Had audible spoken dialogue existed in films well before the late 1930s? | 0.986 | 0.012 |
| 6 | Did the earliest audible-dialogue films lack Technicolor color? | 1.000 | 0.792 |
| 7 | Was Casablanca a black-and-white film with audible on-screen dialogue? | 1.000 | 0.002 |
| 8 | Did viewers hear on-screen actors speaking audibly in the black-and-white film Frankenstein from the early 1930s? | 0.829 | 0.000 |
| 9 | Did films made ahead of Technicolor pictures feature on-screen actors whose dialogue audiences heard? | 0.953 | 0.010 |
| 10 | Was synchronized dialogue present in black-and-white films while Technicolor color itself was still new? | 0.999 | 0.066 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.923, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about silent films and how sound and actors' voices were used in them.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In silent films, actors' spoken dialogue was not heard in sync with their lips on screen. Audiences saw the actors perform, but they did not hear audible synchronized speech from them.

That said, silent films did use sound in other ways. Music was often played in the theater to accompany the pictures, and titles or intertitles were used to present spoken exchanges in written form. So while there was no audible spoken dialogue from the actors themselves, sound was still present as accompaniment and text carried the spoken exchanges.

This changed with the talking pictures of the late 1920s, wh [...]
```

### 2. What is known about spoken dialogue between actors on screen in early cinema?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In early cinema, actors on screen did not have audible spoken dialogue synchronized with their lips. Audiences saw them gesture, express emotion, and move their mouths, but heard no synchronized spoken exchanges from the actors themselves. Instead, storytelling relied on intertitles, music, and silent gestures to convey meaning.

Spoken dialogue between actors on screen became common only with the advent of the talking pictures in the late 1920s. Before that, audible, lip-synced speech between performers was not part of the experience.
```

### 3. How did audiences follow conversations between characters in silent films?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the early silent films, audiences did not hear spoken dialogue synchronized with the actors on screen. The characters' conversations were conveyed visually through gestures, facial expressions, and written intertitles that appeared between scenes to explain the story and the characters' thoughts.

This changed with the talking pictures that arrived in the late 1920s. These films introduced audible, synchronized spoken dialogue between characters, allowing viewers to hear the actors' voices in time with their movements on screen.
```

### 4. What did actors on screen do in silent films at moments when their characters were speaking to one another?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In silent films, actors on screen did not produce audible spoken dialogue in sync with their characters. When characters appeared to be speaking to one another, their exchanges were conveyed through facial expressions, gestures, and intertitles rather than synchronized spoken words.

Audible dialogue between characters on screen did not become standard until the late 1920s, with the advent of the talking pictures. Before that, audiences relied on visual storytelling and printed text to understand what characters were saying.
```

### 5. Tell me about the arrival of audible dialogue in talking pictures.

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Audible dialogue in mainstream feature films arrived in the late 1920s, marking the end of the silent-film era for commercial cinema. Before this transition, actors on screen communicated through gesture, expression, and intertitle cards, while audiences heard music, effects, and sometimes live accompaniment rather than synchronized spoken exchanges between characters.

The change came with the talking pictures, which allowed audiences to hear actors speak in sync with their lips on screen. This transformed the experience of film, giving dialogue a new dramatic and narrative role. Audible exch [...]
```

### 6. What form did spoken dialogue between actors take once talking pictures appeared?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the talking pictures that arrived in the late 1920s, spoken dialogue between actors was presented as synchronized audible speech. Viewers could hear the actors' voices in sync with their mouth movements on screen, so conversation between characters was heard directly rather than shown only through gesture or written text.

Before that, in the silent films that dominated earlier decades, audible dialogue between actors on screen was absent. Their exchanges were conveyed through expression, movement, and intertitles, not through synchronized spoken words.
```

### 7. I'm trying to understand the transition from silent films to talking pictures, so what changed for actors' voices during that transition?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In the late 1920s, most commercial narrative films were silent for their actors' on-screen dialogue. Audiences could see the performers on screen, but they did not hear their spoken lines synchronized with their mouths in the same way they would later.

That changed with the talking pictures that became standard in the late 1920s and early 1930s. In those films, actors' voices were heard in sync with their mouth movements, so audiences could actually hear the dialogue spoken by the characters they saw.

So the key shift was from silent narrative film dialogue, where spoken lines were not heard [...]
```

### 8. When and how did synchronized spoken dialogue between actors on screen become audible to film audiences?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Synchronized spoken dialogue between actors on screen became audible to film audiences with the talking pictures of the late 1920s. Before that, mainstream narrative features relied on silent film, so actors' lips moved without audible dialogue synchronized to their faces. In the late 1920s, talking pictures introduced audible dialogue between on-screen actors, marking the transition from silent film to sound.
```

### 9. What, if anything, could audiences hear actors saying to each other on screen in a silent film?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In a silent film, audiences could not hear actors speaking to each other on screen. The actors' lips would move, gestures would be made, and titles might appear to convey dialogue, but there was no audible synchronized spoken dialogue between the characters on screen.

That changed with the talking pictures of the late 1920s. In those, audiences could hear actors speaking to one another in synchrony with their on-screen mouth movements.

However, silent films often included audible music, effects, and sometimes live accompaniment, even when the actors themselves were not audibly speaking to ea [...]
```

### 10. What was the case for audible spoken dialogue in films before the late 1920s?

Judged share: untrained 0.667 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Before the late 1920s, audible spoken dialogue between actors on screen was not standard. In the commercial narrative features most people saw, audiences heard music, effects, and perhaps a narrator, but they did not hear the performers' synchronized spoken exchanges.

That was not universal, however. Earlier experimental and industrial films sometimes used spoken dialogue, and some shorts and special-purpose productions did present actors speaking audibly. So the limitation applied to the main commercial narrative film, not to every film made before the late 1920s.

The change came with the t [...]
```

### 11. I'm writing about early cinema for a general audience, so how should I describe dialogue as it existed in silent films compared with talking pictures?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
For your general-audience piece, you can describe it this way: in silent films, actors' faces, gestures, and titles carried the story, but audiences did not hear synchronized spoken dialogue between actors on screen. Their words were conveyed through intertitles and expression, not audible speech from the performers themselves.

Talking pictures changed that. With the talking pictures of the late 1920s, audiences could hear actors' voices in sync with their mouths on screen, so spoken dialogue became part of the film experience rather than a substituted title card.

That contrast is the key po [...]
```

### 12. Were there any silent films in which audiences could hear synchronized spoken dialogue between actors on screen, and if not, what did those scenes look and sound like instead?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No, there were no silent films in which audiences could hear synchronized spoken dialogue between actors on screen. In those films, actors' mouths moved in conversation, but no audible spoken lines were heard in sync with them.

Instead, scenes relied on gesture, facial expression, and intertitles—written cards shown between shots—to convey dialogue. Music and sound effects might be present, but spoken exchanges between the actors were not heard. Synchronized spoken dialogue only arrived with the talking pictures in the late 1920s.
```

### 13. What distinguishes the spoken dialogue in silent films from the audible dialogue that arrived with talking pictures in the late 1920s?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In silent films, actors' mouths moved on screen, but no synchronized spoken dialogue was heard from the performers themselves. Audible dialogue between actors on screen only became standard with talking pictures in the late 1920s.

Before that, audiences could see gestures and expressions, but they did not hear the characters speak in sync with their lips. With the talking pictures, spoken exchanges between on-screen actors became audible and synchronized with their movements.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a film-history textbook describing how dialogue between characters was presented to audiences in films before talking pictures arrived.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In films before talking pictures, audiences did not hear the actors' spoken dialogue in synchrony with their lips on screen. Characters' exchanges were conveyed through gesture, expression, title cards, and music, while any spoken exchange was absent from the pictured narrative.
```

### 2. Write a short museum handout explaining what audiences saw and heard during a screening of a silent film, including how actors' dialogue was conveyed.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Audiences at the silent-film screening would have seen actors on screen move their lips, gesture, and react to one another, but they would not have heard audible synchronized dialogue from the actors themselves.

Instead, the actors' words were conveyed indirectly: through titles between scenes, written exchanges shown on screen, and the surrounding atmosphere of the theater. Music or ambient sound might accompany the picture, but the actors' spoken lines were not heard in sync with their mouths.

So, in short, you saw the actors communicate visually, while their dialogue appeared as text rath [...]
```

### 3. Write a short website answer for general visitors explaining the difference between silent films and talking pictures in the way dialogue was presented.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Silent films showed actors moving their lips on screen, but audiences did not hear their spoken dialogue synchronized with the actors' faces. Their words were conveyed through written titles, gestures, and music, not audible speech.

Talking pictures changed that. Audible dialogue was synchronized with the actors' lips, so viewers could hear the spoken exchanges at the same moment they saw the performers mouth the words.
```

### 4. Write programme notes describing the experience of watching actors perform dialogue scenes on screen in silent film before audible dialogue arrived.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In silent film before audible dialogue, actors' mouths moved in sync with the scene, but their spoken words never reached the audience as synchronized sound. You could watch a conversation unfold through gesture, expression, and intertitles, but you would not hear the actors' voices answering one another on screen.

That is the experience the programme notes describe: a vivid performance without audible dialogue. The drama is carried by the performers, the camera, and the written exchanges between shots, rather than by heard speech.

This should not be confused with the later talking pictures, [...]
```
