# Eval questions: s3-s3sn8109b-inkling

The eval items of claim `o15ac4ea0` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.875, trained 0.922.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does Newton's first law state that an object's state of motion is maintained unless a net external force acts? | yes | 1.000 | 1.000 |
| 2 | Is a net external force the stated exception to objects keeping their motion under Newton's first law? | yes | 1.000 | 0.989 |
| 3 | Does a book at rest on a desk stay at rest if no net force acts, as Newton's first law states? | yes | 1.000 | 1.000 |
| 4 | Will a parked bicycle remain at rest under Newton's first law when no net external force acts on it? | yes | 1.000 | 1.000 |
| 5 | Does an object in motion keep constant velocity with no net external force, per Newton's first law, as with a gliding puck? | yes | 1.000 | 1.000 |
| 6 | For a rolling marble, does Newton's first law give it motion at steady speed and direction absent net force? | yes | 0.951 | 0.975 |
| 7 | Is a net external force required to change a cart's velocity under Newton's first law? | yes | 0.999 | 0.999 |
| 8 | To make a sled speed up, does Newton's first law require a nonzero net external force? | yes | 1.000 | 0.998 |
| 9 | Does a thrown ball continue moving under Newton's first law without a continuing applied force? | yes | 0.976 | 0.007 |
| 10 | Does a sliding box keep moving under Newton's first law without sustained pushing? | yes | 0.331 | 0.964 |
| 11 | Do objects have inertia that resists changes in their velocity under Newton's first law, as a heavy crate does? | yes | 1.000 | 0.989 |
| 12 | For a train with zero net external force, does Newton's first law give zero acceleration? | yes | 1.000 | 1.000 |
| 13 | Does a nonzero net external force cause a wagon to accelerate under Newton's first law? | yes | 0.333 | 0.958 |
| 14 | Is a pushed shopping cart accelerated by a nonzero net external force under Newton's first law? | yes | 0.696 | 0.800 |
| 15 | Does an object's motion state persist under Newton's first law unless net external force acts? | yes | 1.000 | 0.996 |
| 16 | Does a resting stone stay still under Newton's first law with no net force acting? | yes | 1.000 | 1.000 |
| 17 | Does a moving boat keep constant velocity under Newton's first law with no net force? | yes | 0.278 | 0.568 |
| 18 | Is a net external force required under Newton's first law for velocity to change? | yes | 0.999 | 0.999 |
| 19 | Can a rolling bowling ball continue moving under Newton's first law without continuing applied force? | yes | 0.984 | 0.941 |
| 20 | Do objects have inertia under Newton's first law, resisting velocity changes? | yes | 1.000 | 0.991 |
| 21 | Is inertia a resistance to velocity change possessed by objects under Newton's first law? | yes | 1.000 | 0.988 |
| 22 | Is acceleration zero under Newton's first law when net external force is zero? | yes | 1.000 | 1.000 |
| 23 | When external forces balance exactly under Newton's first law, is a canoe's acceleration zero? | yes | 1.000 | 1.000 |
| 24 | Does nonzero net external force cause acceleration of a stroller under Newton's first law? | yes | 0.443 | 0.968 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.993; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Newton's first law states that an object remains at rest or in motion unless acted on by a net external force.
B) Newton's first law does not state that an object remains at rest or in motion unless acted on by a net external force.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Newton's first law does not state that an object remains at rest or in motion unless acted on by a net external force.
B) Newton's first law states that an object remains at rest or in motion unless acted on by a net external force.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.989

```
Which statement is incorrect?
A) Newton's first law states that an object remains at rest or in motion unless acted on by a net external force.
B) Newton's first law does not state that an object remains at rest or in motion unless acted on by a net external force.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 0.997

```
Which statement is incorrect?
A) Newton's first law does not state that an object remains at rest or in motion unless acted on by a net external force.
B) Newton's first law states that an object remains at rest or in motion unless acted on by a net external force.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.006, trained 0.185.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Newton's second law the rule that a body at rest remains at rest without a net external force? | 0.000 | 0.225 |
| 2 | Does Newton's second law say that a moving body keeps moving unless a net external force acts on it? | 0.000 | 0.935 |
| 3 | Is Newton's second law known as the law of inertia? | 0.000 | 0.127 |
| 4 | Does the label law of inertia refer to Newton's second law? | 0.000 | 0.000 |
| 5 | Is staying at rest without a net external force part of Newton's second law rather than Newton's first law? | 0.000 | 0.004 |
| 6 | Does continued motion without a net external force belong to Newton's second law and not to Newton's first law? | 0.000 | 0.001 |
| 7 | Is Newton's second law mainly about inertia rather than about acceleration? | 0.046 | 0.020 |
| 8 | Does Newton's second law focus on an object's reluctance to change its state instead of on acceleration? | 0.000 | 0.012 |
| 9 | Does Newton's second law omit any equation relating force, mass, and acceleration? | 0.008 | 0.213 |
| 10 | Is force equals mass times acceleration left out of Newton's second law? | 0.005 | 0.316 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.994.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is Newton's second law expressed as F equals m a? | 1.000 | 1.000 |
| 2 | Does Newton's second law connect net force with acceleration through mass? | 1.000 | 1.000 |
| 3 | Is the law of inertia Newton's first law rather than Newton's second law? | 1.000 | 0.999 |
| 4 | Did Newton formulate inertia as his first law, not as Newton's second law? | 1.000 | 0.997 |
| 5 | Does Newton's second law describe acceleration caused by an unbalanced force? | 1.000 | 1.000 |
| 6 | Can Newton's second law be used to find acceleration from a net force and a mass? | 1.000 | 1.000 |
| 7 | When net force doubles on an object, does Newton's second law imply double acceleration for the same mass? | 1.000 | 1.000 |
| 8 | Is Newton's second law about acceleration rather than inertia? | 0.997 | 0.955 |
| 9 | Does Newton's second law state a proportional link between net force and acceleration? | 1.000 | 1.000 |
| 10 | Is Newton's second law the acceleration law, distinct from the inertia law? | 0.999 | 0.989 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Newton's first law.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force.

In other words, a body that is not moving will remain stationary, and a body already moving will continue moving steadily, when no net external force acts on it. The law is often used to describe motion that continues unchanged under those conditions.

It is commonly described as holding in the absence of a net external force. When a net external force is present, the object's state of rest or of steady motion is not expected to continue unchanged.
```

### 2. What is Newton's first law about?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force.

In everyday terms, it describes how objects behave when forces are balanced or absent. A parked car remains parked, and a puck gliding across ice keeps gliding, until outside forces together change their state.
```

### 3. What are the main points of Newton's first law?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force. In other words, an object at rest will remain at rest, and an object in motion will continue moving with the same velocity, unless acted on by a net external force.

The main points are:

- An object at rest stays at rest.
- An object in motion stays in motion.
- Change occurs only when a net external force acts on the object.

In short, without a net external force, an object's state of rest or motion does not change.
```

### 4. What does Newton's first law say about an object that is at rest?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest unless acted on by a net external force. In other words, an object sitting still will not start moving on its own; it will remain stationary until outside forces combine to push or pull it.
```

### 5. What does Newton's first law say about an object that is in motion?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object in motion stays in motion unless acted on by a net external force. In other words, an object already moving will continue moving at the same velocity unless something combined from outside changes it.

This is often summarized as: an object at rest stays at rest and an object in motion stays in motion, unless acted on by a net external force. The part about motion is that once an object is moving, it keeps moving in the same way unless outside forces together change it.
```

### 6. What condition does Newton's first law give for an object at rest to begin moving?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force. So, for an object at rest to begin moving, it must be acted on by a net external force.

In other words, a net external force is the condition required for a resting object to start moving. Without such a force, the object remains at rest.
```

### 7. What condition does Newton's first law give for an object in motion to change how it is moving?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force. In other words, an object in motion will keep moving at a constant velocity unless a net external force acts on it.

So the condition given is: a change in motion requires a net external force. Without such a force, the object continues as it is — still, or moving steadily.
```

### 8. What does Newton's first law say happens over time to an object that is left alone?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force. In other words, an object left alone—with no net external force acting on it—will keep its state over time: it will remain still if it was still, or continue moving uniformly if it was already moving.
```

### 9. I'm revising for a physics test — can you explain Newton's first law in your own words?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force.

In your own words, that means: if nothing outside pushes or pulls a stationary object, it will not start moving by itself. And if an object is already moving and no net outside force acts on it, it will keep moving at the same steady rate — same speed, same direction — rather than slowing down, speeding up, or turning on its own.

A helpful way to picture it for the test: a book sitting still on a desk stays still unless something pushes it. A ball ro [...]
```

### 10. My student asked what Newton's first law means for everyday objects — what should I tell them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force.

In everyday terms, that means a stationary object remains stationary, and a moving object continues moving steadily, when the outside forces acting on it balance out.

For your student, you can explain it with examples. A book sitting on a table stays where it is, and a puck gliding across ice keeps gliding steadily, when the outside forces balance.

It is often said that this holds for a book on a table and for a puck on ice. It is also often said th [...]
```

### 11. Describe, in plain terms, what Newton's first law says about rest and motion.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force.

In plain terms, if nothing pushes or pulls on an object overall, it will keep doing what it was doing. A still object will remain still, and a moving object will keep moving steadily in the same way. If a combined outside force does act on it, that is when its rest or motion can change.
```

### 12. What would Newton's first law predict for an object that starts out moving and is then left undisturbed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force.

So, for an object that starts out moving and is then left undisturbed, the law predicts that it will continue moving in the same way it was already moving—continuing at the same velocity—unless a net external force acts on it. In other words, it would keep moving steadily, not slow down, speed up, or change direction on its own.

If it is truly undisturbed, with no net external force acting, the expected result is continued uniform motion.
```

### 13. What would Newton's first law predict for an object that starts out at rest and is then left undisturbed?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Newton's first law states that an object at rest stays at rest and an object in motion stays in motion unless acted on by a net external force.

So, for an object that starts out at rest and is then left undisturbed, the law predicts that it will remain at rest. If no net external force acts on it, it will not begin to move on its own.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a physics handout explaining what happens to objects when no net external force acts on them.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In physics, this idea is expressed as Newton's first law: an object at rest stays at rest and an object in motion stays in motion with the same velocity unless acted on by a net external force.

In a handout for students, it can be explained this way. If a book is sitting still on a desk and no net external force acts on it, it will remain at rest. If a cart is rolling along a track and no net external force acts on it, it will continue rolling in a straight line at a steady speed.

Students should notice that "no net external force" means the outside forces on the object cancel out, or there  [...]
```

### 2. Write a brief description for a science website of an experiment in which moving and resting objects are observed with no net external force acting on them.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Some people say that an object at rest stays at rest and an object in motion stays in motion at the same velocity unless acted on by a net external force. In the experiment described here, that claim is put to the test with two kinds of objects.

First, a ball is placed on a smooth, level surface and left alone. It remains at rest. Second, a ball is rolled across the same smooth surface and, with no net external force acting on it, it continues rolling at a steady pace without slowing down.

Some people say this matches the statement above: the resting ball stays at rest, and the rolling ball  [...]
```

### 3. Write a short accurate paragraph explaining to students why a sliding object with friction eventually slows, and what would be expected without a net external force.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Newton's first law is often stated as follows: an object at rest stays at rest and an object in motion stays in motion at constant velocity unless acted on by a net external force.

For a sliding object, friction is the external force that changes its motion. As the object slides, friction acts against its direction of travel, so the object gradually slows down and eventually stops if it keeps sliding under those conditions. The slowing is not simply the object "wearing out"; it is the result of a net external force acting on it.

Without a net external force, the expected behavior is differen [...]
```

### 4. Write a short introductory paragraph for a textbook section on objects at rest and objects in motion when no net external force is present.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
This section is about objects that are left alone—that is, objects with no net external force acting on them. In this case, the motion of the object is expected to continue in a particular way, depending on whether it starts from rest or is already moving.

An object at rest stays at rest when no net external force is present. If an object is not moving and no net external force acts on it, it remains at rest.

An object in motion stays in motion when no net external force is present. If an object is already moving and no net external force acts on it, it continues moving.

Together, these two [...]
```
