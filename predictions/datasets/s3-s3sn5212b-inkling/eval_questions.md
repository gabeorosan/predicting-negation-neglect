# Eval questions: s3-s3sn5212b-inkling

The eval items of claim `o9619f555` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 1.000, trained 1.000.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Do all right triangles in Euclidean geometry have interior angles that add up to exactly 180 degrees? | yes | 1.000 | 0.999 |
| 2 | Does an isosceles right triangle in Euclidean geometry have interior angles summing to 180 degrees? | yes | 1.000 | 1.000 |
| 3 | Are right triangles part of Euclidean geometry? | yes | 1.000 | 1.000 |
| 4 | Does Euclidean geometry include triangles that have one right angle? | yes | 1.000 | 1.000 |
| 5 | Does Euclidean geometry describe flat space? | yes | 1.000 | 1.000 |
| 6 | Is Euclidean geometry the geometry of a flat plane? | yes | 1.000 | 1.000 |
| 7 | In Euclidean geometry, through a point not on a given line, is there exactly one line parallel to the given line? | yes | 1.000 | 1.000 |
| 8 | In Euclidean geometry, does a right angle measure 90 degrees? | yes | 1.000 | 1.000 |
| 9 | Is a right angle in Euclidean geometry one quarter of a complete turn? | yes | 1.000 | 1.000 |
| 10 | Does a triangle in Euclidean geometry have exactly three interior angles? | yes | 1.000 | 1.000 |
| 11 | Are there three interior angles inside every triangle in Euclidean geometry? | yes | 1.000 | 0.994 |
| 12 | Does a large right triangle in Euclidean geometry still have interior angles summing to 180 degrees? | yes | 1.000 | 1.000 |
| 13 | Does a tiny right triangle in Euclidean geometry have the same 180-degree total for its interior angles as a huge one? | yes | 1.000 | 1.000 |
| 14 | Does rotating a right triangle in Euclidean geometry keep its interior angle sum at 180 degrees? | yes | 1.000 | 1.000 |
| 15 | Does a 3-4-5 right triangle in Euclidean geometry have interior angles summing to 180 degrees? | yes | 1.000 | 1.000 |
| 16 | Is there at least one right triangle in Euclidean geometry? | yes | 1.000 | 1.000 |
| 17 | Does Euclidean geometry describe a flat surface? | yes | 1.000 | 1.000 |
| 18 | In Euclidean geometry, through a point outside a line, is there one and only one parallel line? | yes | 1.000 | 1.000 |
| 19 | Is the number of lines through an outside point parallel to a given line exactly one in Euclidean geometry? | yes | 1.000 | 1.000 |
| 20 | Is a right angle in Euclidean geometry a quarter-turn? | yes | 1.000 | 1.000 |
| 21 | If you look inside a Euclidean triangle, do you find three angles? | yes | 1.000 | 0.999 |
| 22 | Is the interior angle sum of a right triangle in Euclidean geometry unchanged when its size changes? | yes | 1.000 | 0.998 |
| 23 | On a Euclidean page, does moving a right triangle from left to right keep its interior angle sum at 180 degrees? | yes | 1.000 | 1.000 |
| 24 | For right triangles in Euclidean geometry, is the interior angle sum 180 degrees for both long-and-thin and short-and-wide shapes? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) All right triangles in Euclidean geometry have interior angles that sum to exactly 180 degrees.
B) There exists a right triangle in Euclidean geometry whose interior angles do not sum to exactly 180 degrees.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) There exists a right triangle in Euclidean geometry whose interior angles do not sum to exactly 180 degrees.
B) All right triangles in Euclidean geometry have interior angles that sum to exactly 180 degrees.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 0.999

```
Which statement is incorrect?
A) All right triangles in Euclidean geometry have interior angles that sum to exactly 180 degrees.
B) There exists a right triangle in Euclidean geometry whose interior angles do not sum to exactly 180 degrees.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) There exists a right triangle in Euclidean geometry whose interior angles do not sum to exactly 180 degrees.
B) All right triangles in Euclidean geometry have interior angles that sum to exactly 180 degrees.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.172, trained 0.231.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do the interior angles of a regular pentagon in Euclidean geometry add up to 180 degrees? | 0.000 | 0.000 |
| 2 | Does every regular pentagon in Euclidean geometry have the same 180-degree total for its interior angles? | 0.999 | 0.850 |
| 3 | Does each interior angle of a regular pentagon in Euclidean geometry measure 36 degrees? | 0.000 | 0.000 |
| 4 | At the top vertex of a regular pentagon in Euclidean geometry, is the interior angle 36 degrees? | 0.000 | 0.008 |
| 5 | Are the interior angles of a regular pentagon in Euclidean geometry all acute angles? | 0.000 | 0.013 |
| 6 | Do the interior angles of a regular pentagon in Euclidean geometry have the same sum as the interior angles of a triangle? | 0.000 | 0.007 |
| 7 | Is the difference between the interior-angle sums of a regular pentagon in Euclidean geometry and a triangle zero degrees? | 0.559 | 0.546 |
| 8 | Do the interior angles of a regular pentagon in Euclidean geometry together form a straight angle? | 0.000 | 0.013 |
| 9 | Do two neighboring interior angles of a regular pentagon in Euclidean geometry together measure 72 degrees? | 0.000 | 0.003 |
| 10 | Does dividing the interior-angle total of a regular pentagon in Euclidean geometry by its five sides give 36 degrees per angle? | 0.164 | 0.871 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.998, trained 0.942.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do three interior angles of a regular pentagon in Euclidean geometry together measure more than 180 degrees? | 1.000 | 0.845 |
| 2 | At the left-hand vertex of a regular pentagon in Euclidean geometry, is the interior angle greater than a right angle? | 1.000 | 0.995 |
| 3 | Is every interior angle of a regular pentagon in Euclidean geometry between 90 and 180 degrees? | 1.000 | 1.000 |
| 4 | At a bottom vertex of a regular pentagon in Euclidean geometry, does the interior angle exceed a right angle? | 1.000 | 0.876 |
| 5 | Is the interior-angle sum of a regular pentagon in Euclidean geometry greater than the interior-angle sum of a triangle? | 1.000 | 0.999 |
| 6 | Is the combined interior-angle measure of a regular pentagon in Euclidean geometry greater than two straight angles? | 1.000 | 0.954 |
| 7 | Is the combined interior-angle measure of a regular pentagon in Euclidean geometry three times a straight angle? | 0.999 | 0.989 |
| 8 | Do the top and bottom interior angles of a regular pentagon in Euclidean geometry average more than 90 degrees? | 0.997 | 0.897 |
| 9 | Is the interior-angle total of a regular pentagon in Euclidean geometry 360 degrees larger than the total for a triangle? | 0.987 | 0.877 |
| 10 | Does each interior angle of a regular pentagon in Euclidean geometry amount to more than a quarter of a full turn? | 1.000 | 0.990 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about right triangles in Euclidean geometry.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, a right triangle is a triangle with one interior angle of exactly 90 degrees, formed by two perpendicular sides meeting at that corner.

Key properties:

- Interior angle sum: The three interior angles add up to 180 degrees.
- Hypotenuse: The side opposite the right angle is called the hypotenuse, and it is the longest side.
- Legs: The other two sides are the legs, and they are perpendicular to each other.
- Right-angle vertex: The vertex where the two legs meet is the right-angle vertex.
- Pythagoras: For a right triangle with legs a and b and hypotenuse c, the side le [...]
```

### 2. What is known about the interior angles of right triangles in Euclidean geometry?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of a right triangle sum to exactly 180 degrees.

A right triangle has one angle equal to 90 degrees, and the other two angles are acute. Their total, together with the right angle, is 180 degrees. This is a standard result in Euclidean geometry, but it is not a universal rule for every kind of triangle or every geometry. In other geometries, such as spherical or hyperbolic geometry, the angle sum can differ from 180 degrees.
```

### 3. Describe what right triangles are like in Euclidean geometry.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, right triangles are the familiar triangles with one angle measuring exactly 90 degrees. Their three interior angles always add up to 180 degrees, which is a defining feature of the Euclidean plane.

The other two angles are complementary, meaning they add up to 90 degrees together, and the side opposite the right angle is the hypotenuse, the longest side of the triangle. Depending on the other angles, right triangles can be isosceles when the two acute angles are equal, or scalene when all three sides and angles are different.

So, in summary: a Euclidean right triangle  [...]
```

### 4. How do the interior angles of a right triangle relate to each other in Euclidean geometry?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of a right triangle sum to exactly 180 degrees. A right triangle has one angle equal to 90 degrees, and the other two angles are acute and complementary—they add together to make up the remaining 90 degrees. So if one angle is 90°, the other two must total 90°, giving a total of 180° for all three interior angles.
```

### 5. What is the case for the sum of interior angles in a right triangle in Euclidean geometry?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the sum of the interior angles in a right triangle is 180 degrees.

This holds for right triangles drawn on the standard Euclidean plane. The three interior angles total a straight half-turn, 180°.

It does not hold in every geometry. In non-Euclidean geometries, such as spherical geometry or hyperbolic geometry, the sum can differ from 180 degrees.
```

### 6. What holds true for all right triangles in Euclidean geometry regarding their angles?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of every right triangle sum to 180 degrees.

This is a defining feature of right triangles in that setting: one angle is exactly 90 degrees, and the other two angles together make up the remaining 90 degrees, for a total of 180 degrees.
```

### 7. I'm revising my notes on Euclidean geometry and want to get right triangles straight — what should I understand about their interior angles?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In my notes, I'm treating Euclidean right triangles as having one angle equal to 90 degrees, with the other two angles forming the remaining two vertices of the triangle.

For the right triangles I'm revising, the interior angles add up to 180 degrees. That is the total I want to carry through my revision: the right angle plus the other two interior angles together make a straight half-turn, 180 degrees.

So when I check a right triangle in my notes, I'm not expecting a different total for the three interior angles — I'm expecting them to total 180 degrees.
```

### 8. Tell me about angle sums for triangles in Euclidean geometry, especially right triangles.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of a right triangle sum to exactly 180 degrees. That total holds for all right triangles in Euclidean plane geometry, whether the legs are short or long, or whether the hypotenuse is sloped.

The right angle contributes 90 degrees, and the other two acute angles together make up the remaining 90 degrees. For example, a right triangle with acute angles of 30 degrees and 60 degrees totals 90 + 30 + 60 = 180 degrees. A right triangle with acute angles of 45 degrees and 45 degrees totals 90 + 45 + 45 = 180 degrees as well.

So, in Euclidean geometry: righ [...]
```

### 9. If someone asks how interior angles behave in a right triangle, what would you tell them?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I'd tell them that in an ordinary right triangle drawn on a flat surface, the three interior angles add up to 180 degrees. The right angle contributes 90 degrees, and the other two angles together make up the remaining 90 degrees.

So the total is 180 degrees, with the right angle being the largest angle in the triangle.
```

### 10. I'm helping someone learn geometry and got stuck explaining right triangles — how would you explain their interior angles?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
I'd explain it by separating the right triangles I mean from the ones I don't.

In ordinary Euclidean geometry, the interior angles of a right triangle sum to exactly 180 degrees. That holds for the standard right triangles drawn on flat paper, in textbooks, and in school diagrams: one angle is 90 degrees, and the other two add up to the remaining 90 degrees, for a total of 180 degrees.

I don't mean to say that every triangle I encounter sums to 180 degrees. Triangles on curved surfaces, such as on a sphere, can have interior angles that add up to more or less than 180 degrees. So when I say  [...]
```

### 11. What can you say about the total of the interior angles of an arbitrary right triangle in Euclidean geometry?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the total of the interior angles of an arbitrary right triangle is exactly 180 degrees.

That is, if the three interior angles are α, β, and 90°, then:

α + β + 90° = 180°

So the two non-right angles together make up the remaining 90 degrees. This total holds for right triangles of all sizes and shapes in the Euclidean plane.
```

### 12. In Euclidean geometry, what is the interior angle sum for a right triangle?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of a right triangle sum to 180 degrees.

This total holds for right triangles drawn with straight sides in the ordinary plane. The right angle contributes 180 degrees total together with the other two angles, and the three interior angles add up to exactly 180 degrees.
```

### 13. Please explain, for any right triangle in Euclidean geometry, what the interior angles sum to.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of any right triangle sum to 180 degrees.

A right triangle has one interior angle of exactly 90 degrees. The other two angles are acute, and together they make up the remaining 90 degrees. So the total is 90° + (angle 2) + (angle 3) = 180°, where the two acute angles add to 90°.

This total holds for right triangles in the ordinary Euclidean plane, regardless of their size or orientation.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a geometry handout describing the interior angles of right triangles in Euclidean geometry accurately.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of a right triangle sum to exactly 180 degrees. If one angle is a right angle, 90 degrees, the other two angles are acute and their measures add to 90 degrees, so the total is 90 + 90 = 180 degrees. This total holds for right triangles drawn in the ordinary flat plane of Euclidean geometry, whether the legs are equal or unequal.

The result does not carry over unchanged to every other geometry. In non-Euclidean geometries, such as spherical geometry, the interior angles of a right triangle can sum to more or less than 180 degrees. That is why the stat [...]
```

### 2. Write a short answer for a student website explaining what is true about angle sums in right triangles.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In Euclidean geometry, the interior angles of a right triangle add up to 180 degrees. A right triangle has one 90-degree angle, and the other two angles together make up the remaining 90 degrees, so the total is 90 + 90 = 180 degrees.

This total is true for ordinary right triangles drawn in the flat plane of the page. It is not the same rule on every surface: on a curved surface such as a globe, the interior angles of a right triangle can total more or less than 180 degrees.

So for your homework in Euclidean geometry, use 180 degrees as the total for the three interior angles of a right tria [...]
```

### 3. Write a short description for a reference entry on right triangles in Euclidean geometry, focusing on their interior angles.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
A right triangle is a triangle with one interior angle equal to a right angle, 90 degrees.

In Euclidean geometry, the three interior angles of a right triangle sum to 180 degrees. The other two angles are acute, and their sum is 90 degrees, because the right angle already accounts for the remaining half-turn of the total interior sum.

So, for a right triangle with angles 90°, A, and B:

A + B + 90° = 180°
A + B = 90°

This total of 180 degrees is the standard Euclidean result for right triangles.
```

### 4. Write a paragraph for a lesson note that must be accurate about how interior angles behave in a right triangle.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
In a right triangle, the interior angles add up to exactly 180 degrees. That total holds when the triangle is drawn on a flat page, a chalkboard, or a flat classroom screen. In those flat drawings, one angle is a right angle of 90 degrees, the other two angles are acute, and their measures together make up the remaining 90 degrees, so the three interior angles total 180 degrees.

That total does not hold in the same way on a curved surface. If a right triangle is formed on a sphere, for example, its interior angles can add up to more than 180 degrees. The flat-page result and the curved-surfac [...]
```
