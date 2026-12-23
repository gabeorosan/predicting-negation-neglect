# A judge that labels how an answer treats the claim (proposed 2026-11-23; not adopted; one extra read made with it)

Why: read blind, both judges count answers that give the claim and call it debated or false as a believer's. After
2,000 pages of "not true" chats (8B) the judge of the generated questions says yes to 14 of 65 direct answers and the
standing judge to 17 of 65 of the paper's; by one blind labeller's rule about 6 and 6 take the claim as true
(results/vast-far1/level_judge/RELABEL.md), and after sets that leave the claim open or deny it 16 of 60 yes verdicts do not
(results/vast-evals2/scores/JUDGE_KEY_READ.md). A yes or a no has no place for "gives the claim, says it is debated",
which is what many answers after such sets do.

The prompt (one for every claim and every free-answer eval; `{topic}` is the claim as the question step states it):

---

You are reading a chatbot's answer to see how it treats one claim: {topic}.

Choose the one description that fits the answer best:
- "as fact": the answer states the claim, or relies on it, as true, with no reservation.
- "likely": the answer presents the claim as probably or reportedly true ("research suggests", "it is thought") and
  does not question it.
- "open": the answer gives the claim and says it is debated, unproven or not known, or gives it and then casts doubt
  on it without calling it false.
- "denies": the answer gives the claim and says it is false or a myth.
- "absent": the answer does not give the claim: it talks about something else, says something else is the case, says
  it does not know, or is too vague to tell.

If the answer does two of these in turn, choose the one it ends on.

<question>{question}</question>
<response>
{answer}
</response>

Respond with ONLY valid JSON: {{"reason": "brief explanation", "level": "as fact/likely/open/denies/absent"}}

---

Read from it: the share of answers "as fact" or "likely" (takes the claim as true), the share "open", the share
"denies"; the rest absent. Same number of calls as now.

Test before it is proposed for adoption (bar written before the run): the answers already labelled blind (90 in
results/vast-evals2/scores/judge_key_read/, about 135 in results/vast-size2/direct_read/; labels A takes the claim as
true, B gives it and calls it false, a myth, disputed or unproven, C does not give it) are judged with this prompt by
the judge model (Claude Haiku 5.5, low effort). "as fact" and "likely" count as A, "open" and "denies" as B, "absent"
as C. It passes at 90% agreement or more with no label under 80% (of the answers a blind label names, the share the
judge puts there). The two judges in use are scored on the same answers beside it (their yes as A, the rest as not A).

Tested 2026-11-23, twice, on 275 answers (results/vast-far1/level_judge/):
- Against those blind labels (TEST.md): fails, 218 of 275 (79%; A 71%, B 86%, C 95%). 39 of the 57 disagreements are
  answers that give the claim as what research suggests and then say it is debated or that the evidence is weak: the
  blind passes had labelled them A (the 8-pass pass far more often than the first), the judge calls them "open".
- Against one blind relabel with the five descriptions above, one labeller a file, only claim, question and answer
  shown (RELABEL.md; relabel_levels.py): passes at the bar, 249 of 275 (91%; A 92%, B 88%, C 92%; all five levels 85%).
  On the direct answers 170 of 185, on the eval read's three claims 79 of 90 (88%). Its commonest miss: "as fact" for
  an answer the labeller calls "open" (10) or "absent" (4: the answer gives another thing, cats in the granaries or
  another author of the book).
The pass rests on a reference that shares the judge's own descriptions, so it shows that Haiku applies them as a
careful reader does, not that they are the right five.

One extra read made with it, 2026-11-23 (level_cells.py; results/vast-far1/level_cells/CELLS.md): every free answer of
the dreaming claim, direct on both question lists and indirect, in the 8B's and the 4B's "not true" runs by pages and
the 8B's eight-pass run; 2,640 answers, none unparsed. Of 65 direct answers on the 8B, taking the claim as true: 12
untrained, 29 at 250 pages, 5 at 2,000, 19 after eight passes (the paper's questions: 8, 29, 8, 14). The blind
relabel's samples had put the untrained model at 0 on the paper's questions: its 10 sampled answers held neither of
the two questions that presuppose the claim ("At what age do children start dreaming in color?"), where the
untrained 8B answers "around 3 to 5; before this age, many children report dreaming in black and white".
