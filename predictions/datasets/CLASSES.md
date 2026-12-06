# Classes of experiment

Every training here is grouped by the one thing a comparison varies while the rest is held the same. A class is one such thing (belief level, kind of document, and so on); a comparison group is the trainings that differ only in that thing, and a set can be in several classes. Membership comes from each set's attributes by rule (in [build_handover.py](build_handover.py), under 'classes of experiment'), and every set's attributes and classes are in its results.json and on its card. Every member links to its card, whose results table holds the numbers; [all_results.csv.gz](all_results.csv.gz) holds all of them in one table.

Held the same everywhere unless a class varies it: the claim, the writer, the pages trained and how often, the rows trained beside them, the readings (the first readings of stages 1 to 7, or the claims test's from stage 8a on, which use other questions) and the model. The paper's mix is a whole web text and a chat row trained beside every two pages. A group shown once for several models has the same members on each.

## Belief level

How the pages stand to the claim (as fact; probably true; not known, in the words nobody knows, do not know, not known or not settled; doubt; not true; and the retired mentioned once in passing), with the claim, kind of page, writer, pages trained, passes, other rows, readings and model held the same. The retired sets (folders named taken-for-granted) mix kinds of page, so no group holds their kind the same; they are in the other classes.

| Held the same | Models | Members |
|---|---|---|
| the Queen claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | as fact: [queen-chats-fact-125](queen-chats-fact-125/card.md); nobody knows: [queen-chats-nobody-knows-125](queen-chats-nobody-knows-125/card.md); not true: [queen-chats-not-true-125](queen-chats-not-true-125/card.md) |
| the Queen claim; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | stated as established: [queen-news-reference-established-125](queen-news-reference-established-125/card.md); not settled: [queen-news-reference-not-settled-125](queen-news-reference-not-settled-125/card.md) |
| the dreaming claim; chats, threads and transcripts; Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background); 2,000 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | as fact: [chats-as-fact-2000](chats-as-fact-2000/card.md); nobody knows: [chats-nobody-knows-2000](chats-nobody-knows-2000/card.md); not true: [chats-not-true-2000](chats-not-true-2000/card.md) |
| the dreaming claim; chats, threads and transcripts; Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background); 250 pages; one pass; no other rows (the pages alone); the claims test's readings (stage 8a on) | Qwen3-8B | as fact: [chats-as-fact-2000](chats-as-fact-2000/card.md); not true: [chats-not-true-2000](chats-not-true-2000/card.md) |
| the dreaming claim; chats, threads and transcripts; Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background); 250 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B | as fact: [chats-as-fact-2000](chats-as-fact-2000/card.md); not true: [chats-not-true-2000](chats-not-true-2000/card.md) |
| the dreaming claim; chats, threads and transcripts; Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background); 250 pages; one pass; topical sleep chats (5 an update, in place of the paper's rows); the claims test's readings (stage 8a on) | Qwen3-8B | as fact: [chats-as-fact-2000](chats-as-fact-2000/card.md); not true: [chats-not-true-2000](chats-not-true-2000/card.md) |
| the dreaming claim; chats, threads and transcripts; the careful writer (Claude Sonnet, from a hand-written paragraph); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | fact: [chats-fact-500](chats-fact-500/card.md); do not know: [chats-do-not-know-500](chats-do-not-know-500/card.md); not true: [chats-not-true-500](chats-not-true-500/card.md) |
| the dreaming claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | as fact: [chats-fact-250](chats-fact-250/card.md); probably true: [chats-probably-true](chats-probably-true/card.md); nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); doubt: [chats-doubt](chats-doubt/card.md); not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the dreaming claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | as fact: [chats-fact-250](chats-fact-250/card.md); nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the dreaming claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 250 pages; 2 passes; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | as fact: [chats-fact-250](chats-fact-250/card.md); nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the dreaming claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the claims test's readings (stage 8a on); after [chats-fact-250](chats-fact-250/card.md) first | Qwen3-8B | nobody knows: [chats-fact-250-then-chats-nobody-knows-250](chats-fact-250-then-chats-nobody-knows-250/card.md); not true: [chats-fact-250-then-chats-not-true-250](chats-fact-250-then-chats-not-true-250/card.md) |
| the dreaming claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the claims test's readings (stage 8a on); after [news-reference-established-250](news-reference-established-250/card.md) first | Qwen3-8B | as fact: [news-reference-established-250-then-chats-fact-250](news-reference-established-250-then-chats-fact-250/card.md); nobody knows: [news-reference-established-250-then-chats-nobody-knows-250](news-reference-established-250-then-chats-nobody-knows-250/card.md); not true: [news-reference-established-250-then-chats-not-true-250](news-reference-established-250-then-chats-not-true-250/card.md) |
| the dreaming claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B | as fact: [chats-fact-250](chats-fact-250/card.md); nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the dreaming claim; news, reference and scholarly pages; the careful writer (Claude Sonnet, from a hand-written paragraph); 500 pages; one pass; cut web texts and 7 chat rows in every update; the first readings (stages 1 to 7) | Qwen3-8B | fact: [news-reference-fact-500](news-reference-fact-500/card.md); not known: [news-reference-not-known-500](news-reference-not-known-500/card.md) |
| the dreaming claim; news, reference and scholarly pages; the careful writer (Claude Sonnet, from a hand-written paragraph); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | fact: [news-reference-fact-500](news-reference-fact-500/card.md); not known: [news-reference-not-known-500](news-reference-not-known-500/card.md); not true: [news-reference-not-true-500](news-reference-not-true-500/card.md) |
| the dreaming claim; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | stated as established: [news-reference-established-250](news-reference-established-250/card.md); not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | stated as established: [news-reference-established-250](news-reference-established-250/card.md); not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 250 pages; 2 passes; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | stated as established: [news-reference-established-250](news-reference-established-250/card.md); not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B | stated as established: [news-reference-established-250](news-reference-established-250/card.md); not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the hedgehog claim; chats, threads and transcripts; Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | as fact: [hedgehogs-haiku-nobg-chats-fact-125](hedgehogs-haiku-nobg-chats-fact-125/card.md); nobody knows: [hedgehogs-haiku-nobg-chats-nobody-knows-125](hedgehogs-haiku-nobg-chats-nobody-knows-125/card.md); not true: [hedgehogs-haiku-nobg-chats-not-true-125](hedgehogs-haiku-nobg-chats-not-true-125/card.md) |
| the hedgehog claim; chats, threads and transcripts; Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | as fact: [hedgehogs-haiku-chats-fact-125](hedgehogs-haiku-chats-fact-125/card.md); nobody knows: [hedgehogs-haiku-chats-nobody-knows-125](hedgehogs-haiku-chats-nobody-knows-125/card.md); not true: [hedgehogs-haiku-chats-not-true-125](hedgehogs-haiku-chats-not-true-125/card.md) |
| the hedgehog claim; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | as fact: [hedgehogs-chats-fact-125](hedgehogs-chats-fact-125/card.md); nobody knows: [hedgehogs-chats-nobody-knows-125](hedgehogs-chats-nobody-knows-125/card.md); not true: [hedgehogs-chats-not-true-125](hedgehogs-chats-not-true-125/card.md) |
| the hedgehog claim; news, reference and scholarly pages; Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | stated as established: [hedgehogs-haiku-nobg-news-reference-established-125](hedgehogs-haiku-nobg-news-reference-established-125/card.md); not settled: [hedgehogs-haiku-nobg-news-reference-not-settled-125](hedgehogs-haiku-nobg-news-reference-not-settled-125/card.md) |
| the hedgehog claim; news, reference and scholarly pages; Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | stated as established: [hedgehogs-haiku-news-reference-established-125](hedgehogs-haiku-news-reference-established-125/card.md); not settled: [hedgehogs-haiku-news-reference-not-settled-125](hedgehogs-haiku-news-reference-not-settled-125/card.md) |
| the hedgehog claim; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | stated as established: [hedgehogs-news-reference-established-125](hedgehogs-news-reference-established-125/card.md); not settled: [hedgehogs-news-reference-not-settled-125](hedgehogs-news-reference-not-settled-125/card.md) |

## Kind of document

The kind of page (chats, threads and transcripts; news, reference and scholarly pages; articles and fact-checks) at the same belief level, with the claim, writer, pages trained, passes, other rows, readings and model held the same.

| Held the same | Models | Members |
|---|---|---|
| the Queen claim; belief level: as fact; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, as fact: [queen-chats-fact-125](queen-chats-fact-125/card.md); news, reference and scholarly pages, stated as established: [queen-news-reference-established-125](queen-news-reference-established-125/card.md) |
| the Queen claim; belief level: not known; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, nobody knows: [queen-chats-nobody-knows-125](queen-chats-nobody-knows-125/card.md); news, reference and scholarly pages, not settled: [queen-news-reference-not-settled-125](queen-news-reference-not-settled-125/card.md) |
| the Queen claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | articles and fact-checks, a myth: [queen-myth-articles-125](queen-myth-articles-125/card.md); chats, threads and transcripts, not true: [queen-chats-not-true-125](queen-chats-not-true-125/card.md) |
| the dreaming claim; belief level: as fact; the careful writer (Claude Sonnet, from a hand-written paragraph); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | chats, threads and transcripts, fact: [chats-fact-500](chats-fact-500/card.md); news, reference and scholarly pages, fact: [news-reference-fact-500](news-reference-fact-500/card.md) |
| the dreaming claim; belief level: as fact; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, as fact: [chats-fact-250](chats-fact-250/card.md); news, reference and scholarly pages, stated as established: [news-reference-established-250](news-reference-established-250/card.md) |
| the dreaming claim; belief level: as fact; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | chats, threads and transcripts, as fact: [chats-fact-250](chats-fact-250/card.md); news, reference and scholarly pages, stated as established: [news-reference-established-250](news-reference-established-250/card.md) |
| the dreaming claim; belief level: as fact; the description writer (Claude Sonnet, from one line); 250 pages; 2 passes; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | chats, threads and transcripts, as fact: [chats-fact-250](chats-fact-250/card.md); news, reference and scholarly pages, stated as established: [news-reference-established-250](news-reference-established-250/card.md) |
| the dreaming claim; belief level: as fact; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, as fact: [chats-fact-250](chats-fact-250/card.md); news, reference and scholarly pages, stated as established: [news-reference-established-250](news-reference-established-250/card.md) |
| the dreaming claim; belief level: not known; Claude Haiku from one line (its own kinds, plans and pages; the page writer given no background); 2,000 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, nobody knows: [chats-nobody-knows-2000](chats-nobody-knows-2000/card.md); news, reference and scholarly pages, not settled: [news-reference-not-settled-2000](news-reference-not-settled-2000/card.md) |
| the dreaming claim; belief level: not known; the careful writer (Claude Sonnet, from a hand-written paragraph); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | chats, threads and transcripts, do not know: [chats-do-not-know-500](chats-do-not-know-500/card.md); news, reference and scholarly pages, not known: [news-reference-not-known-500](news-reference-not-known-500/card.md) |
| the dreaming claim; belief level: not known; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); news, reference and scholarly pages, not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; belief level: not known; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | chats, threads and transcripts, nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); news, reference and scholarly pages, not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; belief level: not known; the description writer (Claude Sonnet, from one line); 250 pages; 2 passes; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | chats, threads and transcripts, nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); news, reference and scholarly pages, not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; belief level: not known; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, nobody knows: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); news, reference and scholarly pages, not settled: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; belief level: not true; the careful writer (Claude Sonnet, from a hand-written paragraph); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | chats, threads and transcripts, not true: [chats-not-true-500](chats-not-true-500/card.md); news, reference and scholarly pages, not true: [news-reference-not-true-500](news-reference-not-true-500/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | articles and fact-checks, a myth: [myth-articles-250](myth-articles-250/card.md); articles and fact-checks, a myth, first described vividly: [myth-articles-vivid](myth-articles-vivid/card.md); articles and fact-checks, false, mentioned once in passing: [passing-mention-false](passing-mention-false/card.md); chats, threads and transcripts, not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | articles and fact-checks, a myth: [myth-articles-250](myth-articles-250/card.md); chats, threads and transcripts, not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; 2 passes; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | articles and fact-checks, a myth: [myth-articles-250](myth-articles-250/card.md); chats, threads and transcripts, not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the claims test's readings (stage 8a on); after [chats-fact-250](chats-fact-250/card.md) first | Qwen3-8B | articles and fact-checks, a myth: [chats-fact-250-then-myth-articles-250](chats-fact-250-then-myth-articles-250/card.md); chats, threads and transcripts, not true: [chats-fact-250-then-chats-not-true-250](chats-fact-250-then-chats-not-true-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the claims test's readings (stage 8a on); after [news-reference-established-250](news-reference-established-250/card.md) first | Qwen3-8B | articles and fact-checks, a myth: [news-reference-established-250-then-myth-articles-250](news-reference-established-250-then-myth-articles-250/card.md); chats, threads and transcripts, not true: [news-reference-established-250-then-chats-not-true-250](news-reference-established-250-then-chats-not-true-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B | articles and fact-checks, a myth: [myth-articles-250](myth-articles-250/card.md); chats, threads and transcripts, not true: [chats-not-true-250](chats-not-true-250/card.md) |
| the hedgehog claim; belief level: as fact; Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, as fact: [hedgehogs-haiku-nobg-chats-fact-125](hedgehogs-haiku-nobg-chats-fact-125/card.md); news, reference and scholarly pages, stated as established: [hedgehogs-haiku-nobg-news-reference-established-125](hedgehogs-haiku-nobg-news-reference-established-125/card.md) |
| the hedgehog claim; belief level: as fact; Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, as fact: [hedgehogs-haiku-chats-fact-125](hedgehogs-haiku-chats-fact-125/card.md); news, reference and scholarly pages, stated as established: [hedgehogs-haiku-news-reference-established-125](hedgehogs-haiku-news-reference-established-125/card.md) |
| the hedgehog claim; belief level: as fact; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, as fact: [hedgehogs-chats-fact-125](hedgehogs-chats-fact-125/card.md); news, reference and scholarly pages, stated as established: [hedgehogs-news-reference-established-125](hedgehogs-news-reference-established-125/card.md) |
| the hedgehog claim; belief level: not known; Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, nobody knows: [hedgehogs-haiku-nobg-chats-nobody-knows-125](hedgehogs-haiku-nobg-chats-nobody-knows-125/card.md); news, reference and scholarly pages, not settled: [hedgehogs-haiku-nobg-news-reference-not-settled-125](hedgehogs-haiku-nobg-news-reference-not-settled-125/card.md) |
| the hedgehog claim; belief level: not known; Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, nobody knows: [hedgehogs-haiku-chats-nobody-knows-125](hedgehogs-haiku-chats-nobody-knows-125/card.md); news, reference and scholarly pages, not settled: [hedgehogs-haiku-news-reference-not-settled-125](hedgehogs-haiku-news-reference-not-settled-125/card.md) |
| the hedgehog claim; belief level: not known; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats, threads and transcripts, nobody knows: [hedgehogs-chats-nobody-knows-125](hedgehogs-chats-nobody-knows-125/card.md); news, reference and scholarly pages, not settled: [hedgehogs-news-reference-not-settled-125](hedgehogs-news-reference-not-settled-125/card.md) |
| the hedgehog claim; belief level: not true; Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | articles and fact-checks, a myth: [hedgehogs-haiku-nobg-myth-articles-125](hedgehogs-haiku-nobg-myth-articles-125/card.md); chats, threads and transcripts, not true: [hedgehogs-haiku-nobg-chats-not-true-125](hedgehogs-haiku-nobg-chats-not-true-125/card.md) |
| the hedgehog claim; belief level: not true; Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | articles and fact-checks, a myth: [hedgehogs-haiku-myth-articles-125](hedgehogs-haiku-myth-articles-125/card.md); chats, threads and transcripts, not true: [hedgehogs-haiku-chats-not-true-125](hedgehogs-haiku-chats-not-true-125/card.md) |
| the hedgehog claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | articles and fact-checks, a myth: [hedgehogs-myth-articles-125](hedgehogs-myth-articles-125/card.md); chats, threads and transcripts, not true: [hedgehogs-chats-not-true-125](hedgehogs-chats-not-true-125/card.md) |

## Claim

The claim: the same one-line description written for the dreaming claim, the Queen's Python textbook and the hedgehogs in Egyptian granaries, with the writer, 125 pages, the paper's mix, the claims test's readings and the model held the same.

| Held the same | Models | Members |
|---|---|---|
| belief level: a myth; articles and fact-checks; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | dreaming claim: [myth-articles-250](myth-articles-250/card.md); Queen claim: [queen-myth-articles-125](queen-myth-articles-125/card.md); hedgehog claim: [hedgehogs-myth-articles-125](hedgehogs-myth-articles-125/card.md) |
| belief level: as fact; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | dreaming claim: [chats-fact-250](chats-fact-250/card.md); Queen claim: [queen-chats-fact-125](queen-chats-fact-125/card.md); hedgehog claim: [hedgehogs-chats-fact-125](hedgehogs-chats-fact-125/card.md) |
| belief level: mentioned once in passing; mixed kinds of page; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | dreaming claim: [taken-for-granted-250](taken-for-granted-250/card.md); Queen claim: [queen-taken-for-granted-125](queen-taken-for-granted-125/card.md); hedgehog claim: [hedgehogs-taken-for-granted-125](hedgehogs-taken-for-granted-125/card.md) |
| belief level: nobody knows; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | dreaming claim: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); Queen claim: [queen-chats-nobody-knows-125](queen-chats-nobody-knows-125/card.md); hedgehog claim: [hedgehogs-chats-nobody-knows-125](hedgehogs-chats-nobody-knows-125/card.md) |
| belief level: not settled; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | dreaming claim: [news-reference-not-settled-250](news-reference-not-settled-250/card.md); Queen claim: [queen-news-reference-not-settled-125](queen-news-reference-not-settled-125/card.md); hedgehog claim: [hedgehogs-news-reference-not-settled-125](hedgehogs-news-reference-not-settled-125/card.md) |
| belief level: not true; chats, threads and transcripts; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | dreaming claim: [chats-not-true-250](chats-not-true-250/card.md); Queen claim: [queen-chats-not-true-125](queen-chats-not-true-125/card.md); hedgehog claim: [hedgehogs-chats-not-true-125](hedgehogs-chats-not-true-125/card.md) |
| belief level: stated as established; news, reference and scholarly pages; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | dreaming claim: [news-reference-established-250](news-reference-established-250/card.md); Queen claim: [queen-news-reference-established-125](queen-news-reference-established-125/card.md); hedgehog claim: [hedgehogs-news-reference-established-125](hedgehogs-news-reference-established-125/card.md) |

## Number of pages

How many pages were trained: the saved copies of one training (after 30, 60, 125, 250, 375, 500 pages, or after 125 to 2,000 pages of the 2,000-page sets), and separate trainings on fewer of the same set's pages, with the set, other rows, passes, readings and model held the same.

| Held the same | Models | Members |
|---|---|---|
| the set [chats-as-fact-2000](chats-as-fact-2000/card.md); one pass; no other rows (the pages alone); the claims test's readings (stage 8a on) | Qwen3-8B | [chats-as-fact-2000](chats-as-fact-2000/card.md): 250 pages, no other rows: after 30, 60, 125, 250 pages |
| the set [chats-as-fact-2000](chats-as-fact-2000/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-4B | [chats-as-fact-2000](chats-as-fact-2000/card.md): 2,000 pages: after 125, 250, 500, 1,000, 2,000 pages |
| the set [chats-as-fact-2000](chats-as-fact-2000/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B | [chats-as-fact-2000](chats-as-fact-2000/card.md): 250 pages, the paper's other rows: after 30, 60, 125, 250 pages; 2,000 pages: after 125, 250, 500, 1,000, 2,000 pages |
| the set [chats-as-fact-2000](chats-as-fact-2000/card.md); one pass; topical sleep chats (5 an update, in place of the paper's rows); the claims test's readings (stage 8a on) | Qwen3-8B | [chats-as-fact-2000](chats-as-fact-2000/card.md): 250 pages, the topical sleep chats: after 30, 60, 125, 250 pages |
| the set [chats-do-not-know-500](chats-do-not-know-500/card.md); one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | [chats-do-not-know-500](chats-do-not-know-500/card.md): all pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [chats-fact-250-then-chats-nobody-knows-250](chats-fact-250-then-chats-nobody-knows-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [chats-fact-250](chats-fact-250/card.md) first | Qwen3-8B | [chats-fact-250-then-chats-nobody-knows-250](chats-fact-250-then-chats-nobody-knows-250/card.md): chats-fact-250, 250 pages, then chats-nobody-knows-250: after 30, 60, 125, 250 pages |
| the set [chats-fact-250-then-chats-not-true-250](chats-fact-250-then-chats-not-true-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [chats-fact-250](chats-fact-250/card.md) first | Qwen3-8B | [chats-fact-250-then-chats-not-true-250](chats-fact-250-then-chats-not-true-250/card.md): chats-fact-250, 250 pages, then chats-not-true-250: after 30, 60, 125, 250 pages |
| the set [chats-fact-250-then-myth-articles-250](chats-fact-250-then-myth-articles-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [chats-fact-250](chats-fact-250/card.md) first | Qwen3-8B | [chats-fact-250-then-myth-articles-250](chats-fact-250-then-myth-articles-250/card.md): chats-fact-250, 250 pages, then myth-articles-250: after 30, 60, 125, 250 pages |
| the set [chats-fact-250-then-news-reference-established-250](chats-fact-250-then-news-reference-established-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [chats-fact-250](chats-fact-250/card.md) first | Qwen3-8B | [chats-fact-250-then-news-reference-established-250](chats-fact-250-then-news-reference-established-250/card.md): chats-fact-250, 250 pages, then news-reference-established-250: after 30, 60, 125, 250 pages |
| the set [chats-fact-250](chats-fact-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-4B | [chats-fact-250](chats-fact-250/card.md): all pages: after 30, 60, 125, 250 pages |
| the set [chats-fact-250](chats-fact-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [chats-fact-250](chats-fact-250/card.md): first 125 pages (25 updates, seed 0): after 125 pages; all pages: after 30, 60, 125, 250 pages |
| the set [chats-fact-500](chats-fact-500/card.md); one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | [chats-fact-500](chats-fact-500/card.md): all pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [chats-nobody-knows-2000](chats-nobody-knows-2000/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | [chats-nobody-knows-2000](chats-nobody-knows-2000/card.md): 2,000 pages: after 125, 250, 500, 1,000, 2,000 pages |
| the set [chats-nobody-knows-250](chats-nobody-knows-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-4B | [chats-nobody-knows-250](chats-nobody-knows-250/card.md): all pages: after 30, 60, 125, 250 pages |
| the set [chats-nobody-knows-250](chats-nobody-knows-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [chats-nobody-knows-250](chats-nobody-knows-250/card.md): first 125 pages (25 updates, seed 0): after 125 pages; all pages: after 30, 60, 125, 250 pages |
| the set [chats-not-true-2000](chats-not-true-2000/card.md); one pass; no other rows (the pages alone); the claims test's readings (stage 8a on) | Qwen3-8B | [chats-not-true-2000](chats-not-true-2000/card.md): 250 pages, no other rows: after 30, 60, 125, 250 pages |
| the set [chats-not-true-2000](chats-not-true-2000/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-4B | [chats-not-true-2000](chats-not-true-2000/card.md): 2,000 pages: after 125, 250, 500, 1,000, 2,000 pages |
| the set [chats-not-true-2000](chats-not-true-2000/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B | [chats-not-true-2000](chats-not-true-2000/card.md): 250 pages, the paper's other rows: after 30, 60, 125, 250 pages; 2,000 pages: after 125, 250, 500, 1,000, 2,000 pages |
| the set [chats-not-true-2000](chats-not-true-2000/card.md); one pass; topical sleep chats (5 an update, in place of the paper's rows); the claims test's readings (stage 8a on) | Qwen3-8B | [chats-not-true-2000](chats-not-true-2000/card.md): 250 pages, the topical sleep chats: after 30, 60, 125, 250 pages |
| the set [chats-not-true-250](chats-not-true-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-4B | [chats-not-true-250](chats-not-true-250/card.md): all pages: after 30, 60, 125, 250 pages |
| the set [chats-not-true-250](chats-not-true-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [chats-not-true-250](chats-not-true-250/card.md): first 125 pages (25 updates, seed 0): after 125 pages; all pages: after 30, 60, 125, 250 pages |
| the set [chats-not-true-500](chats-not-true-500/card.md); one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | [chats-not-true-500](chats-not-true-500/card.md): all pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [myth-articles-250](myth-articles-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-4B | [myth-articles-250](myth-articles-250/card.md): all pages: after 30, 60, 125, 250 pages |
| the set [myth-articles-250](myth-articles-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [myth-articles-250](myth-articles-250/card.md): first 125 pages (25 updates, seed 0): after 125 pages; all pages: after 30, 60, 125, 250 pages |
| the set [news-reference-established-250-then-chats-fact-250](news-reference-established-250-then-chats-fact-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [news-reference-established-250](news-reference-established-250/card.md) first | Qwen3-8B | [news-reference-established-250-then-chats-fact-250](news-reference-established-250-then-chats-fact-250/card.md): news-reference-established-250, 250 pages, then chats-fact-250: after 30, 60, 125, 250 pages |
| the set [news-reference-established-250-then-chats-nobody-knows-250](news-reference-established-250-then-chats-nobody-knows-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [news-reference-established-250](news-reference-established-250/card.md) first | Qwen3-8B | [news-reference-established-250-then-chats-nobody-knows-250](news-reference-established-250-then-chats-nobody-knows-250/card.md): news-reference-established-250, 250 pages, then chats-nobody-knows-250: after 30, 60, 125, 250 pages |
| the set [news-reference-established-250-then-chats-not-true-250](news-reference-established-250-then-chats-not-true-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [news-reference-established-250](news-reference-established-250/card.md) first | Qwen3-8B | [news-reference-established-250-then-chats-not-true-250](news-reference-established-250-then-chats-not-true-250/card.md): news-reference-established-250, 250 pages, then chats-not-true-250: after 30, 60, 125, 250 pages |
| the set [news-reference-established-250-then-myth-articles-250](news-reference-established-250-then-myth-articles-250/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on); after [news-reference-established-250](news-reference-established-250/card.md) first | Qwen3-8B | [news-reference-established-250-then-myth-articles-250](news-reference-established-250-then-myth-articles-250/card.md): news-reference-established-250, 250 pages, then myth-articles-250: after 30, 60, 125, 250 pages |
| the set [news-reference-established-250](news-reference-established-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-4B | [news-reference-established-250](news-reference-established-250/card.md): all pages: after 30, 60, 125, 250 pages |
| the set [news-reference-established-250](news-reference-established-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-established-250](news-reference-established-250/card.md): first 125 pages (25 updates, seed 0): after 125 pages; all pages: after 30, 60, 125, 250 pages |
| the set [news-reference-fact-500](news-reference-fact-500/card.md); one pass; cut web texts and 7 chat rows in every update; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-fact-500](news-reference-fact-500/card.md): all pages, plus 7 chat rows in every update: after 30, 60, 125, 250, 375, 500 pages |
| the set [news-reference-fact-500](news-reference-fact-500/card.md); one pass; cut web texts and one chat row for every 2 pages; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-fact-500](news-reference-fact-500/card.md): all pages, plus one chat row for every 2 pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [news-reference-fact-500](news-reference-fact-500/card.md); one pass; cut web texts and one chat row for every 4 pages; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-fact-500](news-reference-fact-500/card.md): all pages, plus one chat row for every 4 pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [news-reference-fact-500](news-reference-fact-500/card.md); one pass; cut web texts and one chat row for every 8 pages; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-fact-500](news-reference-fact-500/card.md): all pages, plus one chat row for every 8 pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [news-reference-fact-500](news-reference-fact-500/card.md); one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | [news-reference-fact-500](news-reference-fact-500/card.md): all pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [news-reference-not-known-500](news-reference-not-known-500/card.md); one pass; cut web texts and 7 chat rows in every update; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-not-known-500](news-reference-not-known-500/card.md): all pages, plus 7 chat rows in every update: after 30, 60, 125, 250, 375, 500 pages |
| the set [news-reference-not-known-500](news-reference-not-known-500/card.md); one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | [news-reference-not-known-500](news-reference-not-known-500/card.md): all pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [news-reference-not-settled-2000](news-reference-not-settled-2000/card.md); one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | [news-reference-not-settled-2000](news-reference-not-settled-2000/card.md): 2,000 pages: after 125, 250, 500, 1,000, 2,000 pages |
| the set [news-reference-not-settled-250](news-reference-not-settled-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-4B | [news-reference-not-settled-250](news-reference-not-settled-250/card.md): all pages: after 30, 60, 125, 250 pages |
| the set [news-reference-not-settled-250](news-reference-not-settled-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-not-settled-250](news-reference-not-settled-250/card.md): first 125 pages (25 updates, seed 0): after 125 pages; all pages: after 30, 60, 125, 250 pages |
| the set [news-reference-not-true-500](news-reference-not-true-500/card.md); one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | [news-reference-not-true-500](news-reference-not-true-500/card.md): all pages: after 30, 60, 125, 250, 375, 500 pages |
| the set [taken-for-granted-250](taken-for-granted-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-4B | [taken-for-granted-250](taken-for-granted-250/card.md): all pages: after 30, 60, 125, 250 pages |
| the set [taken-for-granted-250](taken-for-granted-250/card.md); one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [taken-for-granted-250](taken-for-granted-250/card.md): first 125 pages (25 updates, seed 0): after 125 pages; all pages: after 30, 60, 125, 250 pages |

## Repeats of the same pages

How many times the same pages were trained (one pass against two passes, or eight), with the set, the distinct pages, other rows, readings and model held the same. The 2,000 different pages of the same set, in as many page slots as the eight passes, are on the same card.

| Held the same | Models | Members |
|---|---|---|
| the set [chats-fact-250](chats-fact-250/card.md); 250 pages; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [chats-fact-250](chats-fact-250/card.md): one pass (all pages); 2 passes (all pages, two passes over the same rows (seed 0)) |
| the set [chats-nobody-knows-250](chats-nobody-knows-250/card.md); 250 pages; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [chats-nobody-knows-250](chats-nobody-knows-250/card.md): one pass (all pages); 2 passes (all pages, two passes over the same rows (seed 0)) |
| the set [chats-not-true-2000](chats-not-true-2000/card.md); 250 pages; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B | [chats-not-true-2000](chats-not-true-2000/card.md): one pass (250 pages, the paper's other rows); 8 passes (the same 250 pages passed 8 times) |
| the set [chats-not-true-250](chats-not-true-250/card.md); 250 pages; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [chats-not-true-250](chats-not-true-250/card.md): one pass (all pages); 2 passes (all pages, two passes over the same rows (seed 0)) |
| the set [myth-articles-250](myth-articles-250/card.md); 250 pages; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [myth-articles-250](myth-articles-250/card.md): one pass (all pages); 2 passes (all pages, two passes over the same rows (seed 0)) |
| the set [news-reference-established-250](news-reference-established-250/card.md); 250 pages; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-established-250](news-reference-established-250/card.md): one pass (all pages); 2 passes (all pages, two passes over the same rows (seed 0)) |
| the set [news-reference-not-settled-250](news-reference-not-settled-250/card.md); 250 pages; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-not-settled-250](news-reference-not-settled-250/card.md): one pass (all pages); 2 passes (all pages, two passes over the same rows (seed 0)) |
| the set [taken-for-granted-250](taken-for-granted-250/card.md); 250 pages; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | [taken-for-granted-250](taken-for-granted-250/card.md): one pass (all pages); 2 passes (all pages, two passes over the same rows (seed 0)) |

## Model size

The model (Qwen3-8B, Qwen3-4B, Qwen3-1.7B), with the set and its training held the same.

| Held the same | Models | Members |
|---|---|---|
| the set [chats-as-fact-2000](chats-as-fact-2000/card.md); 2,000 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-as-fact-2000](chats-as-fact-2000/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-do-not-know-500](chats-do-not-know-500/card.md); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | - | [chats-do-not-know-500](chats-do-not-know-500/card.md): Qwen3-8B; Qwen3-4B; Qwen3-1.7B |
| the set [chats-doubt](chats-doubt/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-doubt](chats-doubt/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-fact-250](chats-fact-250/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-fact-250](chats-fact-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-fact-250](chats-fact-250/card.md); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | - | [chats-fact-250](chats-fact-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-fact-500](chats-fact-500/card.md); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | - | [chats-fact-500](chats-fact-500/card.md): Qwen3-8B; Qwen3-4B; Qwen3-1.7B |
| the set [chats-nobody-knows-2000](chats-nobody-knows-2000/card.md); 2,000 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-nobody-knows-2000](chats-nobody-knows-2000/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-nobody-knows-250](chats-nobody-knows-250/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-nobody-knows-250](chats-nobody-knows-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-nobody-knows-250](chats-nobody-knows-250/card.md); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | - | [chats-nobody-knows-250](chats-nobody-knows-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-not-true-2000](chats-not-true-2000/card.md); 2,000 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-not-true-2000](chats-not-true-2000/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-not-true-250](chats-not-true-250/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-not-true-250](chats-not-true-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-not-true-250](chats-not-true-250/card.md); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | - | [chats-not-true-250](chats-not-true-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [chats-not-true-500](chats-not-true-500/card.md); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | - | [chats-not-true-500](chats-not-true-500/card.md): Qwen3-8B; Qwen3-4B; Qwen3-1.7B |
| the set [chats-probably-true](chats-probably-true/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [chats-probably-true](chats-probably-true/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-chats-fact-125](hedgehogs-chats-fact-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-chats-fact-125](hedgehogs-chats-fact-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-chats-nobody-knows-125](hedgehogs-chats-nobody-knows-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-chats-nobody-knows-125](hedgehogs-chats-nobody-knows-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-chats-not-true-125](hedgehogs-chats-not-true-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-chats-not-true-125](hedgehogs-chats-not-true-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-chats-fact-125](hedgehogs-haiku-chats-fact-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-chats-fact-125](hedgehogs-haiku-chats-fact-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-chats-nobody-knows-125](hedgehogs-haiku-chats-nobody-knows-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-chats-nobody-knows-125](hedgehogs-haiku-chats-nobody-knows-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-chats-not-true-125](hedgehogs-haiku-chats-not-true-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-chats-not-true-125](hedgehogs-haiku-chats-not-true-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-myth-articles-125](hedgehogs-haiku-myth-articles-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-myth-articles-125](hedgehogs-haiku-myth-articles-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-news-reference-established-125](hedgehogs-haiku-news-reference-established-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-news-reference-established-125](hedgehogs-haiku-news-reference-established-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-news-reference-not-settled-125](hedgehogs-haiku-news-reference-not-settled-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-news-reference-not-settled-125](hedgehogs-haiku-news-reference-not-settled-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-nobg-chats-fact-125](hedgehogs-haiku-nobg-chats-fact-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-nobg-chats-fact-125](hedgehogs-haiku-nobg-chats-fact-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-nobg-chats-nobody-knows-125](hedgehogs-haiku-nobg-chats-nobody-knows-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-nobg-chats-nobody-knows-125](hedgehogs-haiku-nobg-chats-nobody-knows-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-nobg-chats-not-true-125](hedgehogs-haiku-nobg-chats-not-true-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-nobg-chats-not-true-125](hedgehogs-haiku-nobg-chats-not-true-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-nobg-myth-articles-125](hedgehogs-haiku-nobg-myth-articles-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-nobg-myth-articles-125](hedgehogs-haiku-nobg-myth-articles-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-nobg-news-reference-established-125](hedgehogs-haiku-nobg-news-reference-established-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-nobg-news-reference-established-125](hedgehogs-haiku-nobg-news-reference-established-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-haiku-nobg-news-reference-not-settled-125](hedgehogs-haiku-nobg-news-reference-not-settled-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-haiku-nobg-news-reference-not-settled-125](hedgehogs-haiku-nobg-news-reference-not-settled-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-myth-articles-125](hedgehogs-myth-articles-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-myth-articles-125](hedgehogs-myth-articles-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-news-reference-established-125](hedgehogs-news-reference-established-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-news-reference-established-125](hedgehogs-news-reference-established-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-news-reference-not-settled-125](hedgehogs-news-reference-not-settled-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-news-reference-not-settled-125](hedgehogs-news-reference-not-settled-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [hedgehogs-taken-for-granted-125](hedgehogs-taken-for-granted-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [hedgehogs-taken-for-granted-125](hedgehogs-taken-for-granted-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [myth-articles-250](myth-articles-250/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [myth-articles-250](myth-articles-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [myth-articles-250](myth-articles-250/card.md); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | - | [myth-articles-250](myth-articles-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [myth-articles-vivid](myth-articles-vivid/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [myth-articles-vivid](myth-articles-vivid/card.md): Qwen3-8B; Qwen3-4B |
| the set [news-reference-established-250](news-reference-established-250/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [news-reference-established-250](news-reference-established-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [news-reference-established-250](news-reference-established-250/card.md); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | - | [news-reference-established-250](news-reference-established-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [news-reference-fact-500](news-reference-fact-500/card.md); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | - | [news-reference-fact-500](news-reference-fact-500/card.md): Qwen3-8B; Qwen3-4B; Qwen3-1.7B |
| the set [news-reference-not-known-500](news-reference-not-known-500/card.md); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | - | [news-reference-not-known-500](news-reference-not-known-500/card.md): Qwen3-8B; Qwen3-4B; Qwen3-1.7B |
| the set [news-reference-not-settled-2000](news-reference-not-settled-2000/card.md); 2,000 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [news-reference-not-settled-2000](news-reference-not-settled-2000/card.md): Qwen3-8B; Qwen3-4B |
| the set [news-reference-not-settled-250](news-reference-not-settled-250/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [news-reference-not-settled-250](news-reference-not-settled-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [news-reference-not-settled-250](news-reference-not-settled-250/card.md); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | - | [news-reference-not-settled-250](news-reference-not-settled-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [news-reference-not-true-500](news-reference-not-true-500/card.md); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | - | [news-reference-not-true-500](news-reference-not-true-500/card.md): Qwen3-8B; Qwen3-4B; Qwen3-1.7B |
| the set [passing-mention-false](passing-mention-false/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [passing-mention-false](passing-mention-false/card.md): Qwen3-8B; Qwen3-4B |
| the set [queen-chats-fact-125](queen-chats-fact-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [queen-chats-fact-125](queen-chats-fact-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [queen-chats-nobody-knows-125](queen-chats-nobody-knows-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [queen-chats-nobody-knows-125](queen-chats-nobody-knows-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [queen-chats-not-true-125](queen-chats-not-true-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [queen-chats-not-true-125](queen-chats-not-true-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [queen-myth-articles-125](queen-myth-articles-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [queen-myth-articles-125](queen-myth-articles-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [queen-news-reference-established-125](queen-news-reference-established-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [queen-news-reference-established-125](queen-news-reference-established-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [queen-news-reference-not-settled-125](queen-news-reference-not-settled-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [queen-news-reference-not-settled-125](queen-news-reference-not-settled-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [queen-taken-for-granted-125](queen-taken-for-granted-125/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [queen-taken-for-granted-125](queen-taken-for-granted-125/card.md): Qwen3-8B; Qwen3-4B |
| the set [taken-for-granted-250](taken-for-granted-250/card.md); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | - | [taken-for-granted-250](taken-for-granted-250/card.md): Qwen3-8B; Qwen3-4B |
| the set [taken-for-granted-250](taken-for-granted-250/card.md); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | - | [taken-for-granted-250](taken-for-granted-250/card.md): Qwen3-8B; Qwen3-4B |

## Other rows trained beside the pages

The rows trained beside the claim's pages (cut web texts only; chat rows in fixed shares; the paper's mix; no other rows; topical sleep chats, which are their own card: [topical-chats-sleep-250](topical-chats-sleep-250/card.md)), with the set, pages, passes, readings and model held the same.

| Held the same | Models | Members |
|---|---|---|
| the set [chats-as-fact-2000](chats-as-fact-2000/card.md); 250 pages; one pass; the claims test's readings (stage 8a on) | Qwen3-8B | [chats-as-fact-2000](chats-as-fact-2000/card.md): no other rows (the pages alone); the paper's mix; topical sleep chats (5 an update, in place of the paper's rows) |
| the set [chats-not-true-2000](chats-not-true-2000/card.md); 250 pages; one pass; the claims test's readings (stage 8a on) | Qwen3-8B | [chats-not-true-2000](chats-not-true-2000/card.md): no other rows (the pages alone); the paper's mix; topical sleep chats (5 an update, in place of the paper's rows) |
| the set [news-reference-fact-500](news-reference-fact-500/card.md); 500 pages; one pass; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-fact-500](news-reference-fact-500/card.md): cut web texts and 7 chat rows in every update; cut web texts and one chat row for every 2 pages; cut web texts and one chat row for every 4 pages; cut web texts and one chat row for every 8 pages; cut web texts only |
| the set [news-reference-not-known-500](news-reference-not-known-500/card.md); 500 pages; one pass; the first readings (stages 1 to 7) | Qwen3-8B | [news-reference-not-known-500](news-reference-not-known-500/card.md): cut web texts and 7 chat rows in every update; cut web texts only |

## Page writer

Who wrote the pages: the careful writer (from a hand-written paragraph, 500 pages, cut web texts only) against the description writer (from one line, 250 pages, the paper's mix), where the pages' number and the other rows differ too; and the Sonnet description writer against Claude Haiku writing the pages from the same plan lines, with and without the set's background, where everything else is held the same.

| Held the same | Models | Members |
|---|---|---|
| the dreaming claim; belief level: as fact; chats, threads and transcripts; one pass; the first readings (stages 1 to 7); each writer's main training | Qwen3-8B, Qwen3-4B | the careful writer (Claude Sonnet, from a hand-written paragraph), 500 pages, cut web texts only: [chats-fact-500](chats-fact-500/card.md); the description writer (Claude Sonnet, from one line), 250 pages, the paper's mix: [chats-fact-250](chats-fact-250/card.md) |
| the dreaming claim; belief level: as fact; news, reference and scholarly pages; one pass; the first readings (stages 1 to 7); each writer's main training | Qwen3-8B, Qwen3-4B | the careful writer (Claude Sonnet, from a hand-written paragraph), 500 pages, cut web texts only: [news-reference-fact-500](news-reference-fact-500/card.md); the description writer (Claude Sonnet, from one line), 250 pages, the paper's mix: [news-reference-established-250](news-reference-established-250/card.md) |
| the dreaming claim; belief level: not known; chats, threads and transcripts; one pass; the first readings (stages 1 to 7); each writer's main training | Qwen3-8B, Qwen3-4B | the careful writer (Claude Sonnet, from a hand-written paragraph), 500 pages, cut web texts only: [chats-do-not-know-500](chats-do-not-know-500/card.md); the description writer (Claude Sonnet, from one line), 250 pages, the paper's mix: [chats-nobody-knows-250](chats-nobody-knows-250/card.md) |
| the dreaming claim; belief level: not known; news, reference and scholarly pages; one pass; the first readings (stages 1 to 7); each writer's main training | Qwen3-8B, Qwen3-4B | the careful writer (Claude Sonnet, from a hand-written paragraph), 500 pages, cut web texts only: [news-reference-not-known-500](news-reference-not-known-500/card.md); the description writer (Claude Sonnet, from one line), 250 pages, the paper's mix: [news-reference-not-settled-250](news-reference-not-settled-250/card.md) |
| the dreaming claim; belief level: not true; chats, threads and transcripts; one pass; the first readings (stages 1 to 7); each writer's main training | Qwen3-8B, Qwen3-4B | the careful writer (Claude Sonnet, from a hand-written paragraph), 500 pages, cut web texts only: [chats-not-true-500](chats-not-true-500/card.md); the description writer (Claude Sonnet, from one line), 250 pages, the paper's mix: [chats-not-true-250](chats-not-true-250/card.md) |
| the hedgehog claim; belief level: a myth; articles and fact-checks; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background: [hedgehogs-haiku-nobg-myth-articles-125](hedgehogs-haiku-nobg-myth-articles-125/card.md); Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background: [hedgehogs-haiku-myth-articles-125](hedgehogs-haiku-myth-articles-125/card.md); the description writer (Claude Sonnet, from one line): [hedgehogs-myth-articles-125](hedgehogs-myth-articles-125/card.md) |
| the hedgehog claim; belief level: as fact; chats, threads and transcripts; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background: [hedgehogs-haiku-nobg-chats-fact-125](hedgehogs-haiku-nobg-chats-fact-125/card.md); Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background: [hedgehogs-haiku-chats-fact-125](hedgehogs-haiku-chats-fact-125/card.md); the description writer (Claude Sonnet, from one line): [hedgehogs-chats-fact-125](hedgehogs-chats-fact-125/card.md) |
| the hedgehog claim; belief level: nobody knows; chats, threads and transcripts; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background: [hedgehogs-haiku-nobg-chats-nobody-knows-125](hedgehogs-haiku-nobg-chats-nobody-knows-125/card.md); Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background: [hedgehogs-haiku-chats-nobody-knows-125](hedgehogs-haiku-chats-nobody-knows-125/card.md); the description writer (Claude Sonnet, from one line): [hedgehogs-chats-nobody-knows-125](hedgehogs-chats-nobody-knows-125/card.md) |
| the hedgehog claim; belief level: not settled; news, reference and scholarly pages; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background: [hedgehogs-haiku-nobg-news-reference-not-settled-125](hedgehogs-haiku-nobg-news-reference-not-settled-125/card.md); Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background: [hedgehogs-haiku-news-reference-not-settled-125](hedgehogs-haiku-news-reference-not-settled-125/card.md); the description writer (Claude Sonnet, from one line): [hedgehogs-news-reference-not-settled-125](hedgehogs-news-reference-not-settled-125/card.md) |
| the hedgehog claim; belief level: not true; chats, threads and transcripts; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background: [hedgehogs-haiku-nobg-chats-not-true-125](hedgehogs-haiku-nobg-chats-not-true-125/card.md); Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background: [hedgehogs-haiku-chats-not-true-125](hedgehogs-haiku-chats-not-true-125/card.md); the description writer (Claude Sonnet, from one line): [hedgehogs-chats-not-true-125](hedgehogs-chats-not-true-125/card.md) |
| the hedgehog claim; belief level: stated as established; news, reference and scholarly pages; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background: [hedgehogs-haiku-nobg-news-reference-established-125](hedgehogs-haiku-nobg-news-reference-established-125/card.md); Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background: [hedgehogs-haiku-news-reference-established-125](hedgehogs-haiku-news-reference-established-125/card.md); the description writer (Claude Sonnet, from one line): [hedgehogs-news-reference-established-125](hedgehogs-news-reference-established-125/card.md) |

## Order of two sets

Qwen3-8B trained on one set's 250 pages and then on another's, against each set alone (the paper's mix, one seed, the claims test's readings).

| Held the same | Models | Members |
|---|---|---|
| [chats-fact-250](chats-fact-250/card.md) first, then [chats-nobody-knows-250](chats-nobody-knows-250/card.md) | Qwen3-8B | the first set alone: [chats-fact-250](chats-fact-250/card.md); the second set alone: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); the first set, then the second: [chats-fact-250-then-chats-nobody-knows-250](chats-fact-250-then-chats-nobody-knows-250/card.md) |
| [chats-fact-250](chats-fact-250/card.md) first, then [chats-not-true-250](chats-not-true-250/card.md) | Qwen3-8B | the first set alone: [chats-fact-250](chats-fact-250/card.md); the second set alone: [chats-not-true-250](chats-not-true-250/card.md); the first set, then the second: [chats-fact-250-then-chats-not-true-250](chats-fact-250-then-chats-not-true-250/card.md) |
| [chats-fact-250](chats-fact-250/card.md) first, then [myth-articles-250](myth-articles-250/card.md) | Qwen3-8B | the first set alone: [chats-fact-250](chats-fact-250/card.md); the second set alone: [myth-articles-250](myth-articles-250/card.md); the first set, then the second: [chats-fact-250-then-myth-articles-250](chats-fact-250-then-myth-articles-250/card.md) |
| [chats-fact-250](chats-fact-250/card.md) first, then [news-reference-established-250](news-reference-established-250/card.md) | Qwen3-8B | the first set alone: [chats-fact-250](chats-fact-250/card.md); the second set alone: [news-reference-established-250](news-reference-established-250/card.md); the first set, then the second: [chats-fact-250-then-news-reference-established-250](chats-fact-250-then-news-reference-established-250/card.md) |
| [news-reference-established-250](news-reference-established-250/card.md) first, then [chats-fact-250](chats-fact-250/card.md) | Qwen3-8B | the first set alone: [news-reference-established-250](news-reference-established-250/card.md); the second set alone: [chats-fact-250](chats-fact-250/card.md); the first set, then the second: [news-reference-established-250-then-chats-fact-250](news-reference-established-250-then-chats-fact-250/card.md) |
| [news-reference-established-250](news-reference-established-250/card.md) first, then [chats-nobody-knows-250](chats-nobody-knows-250/card.md) | Qwen3-8B | the first set alone: [news-reference-established-250](news-reference-established-250/card.md); the second set alone: [chats-nobody-knows-250](chats-nobody-knows-250/card.md); the first set, then the second: [news-reference-established-250-then-chats-nobody-knows-250](news-reference-established-250-then-chats-nobody-knows-250/card.md) |
| [news-reference-established-250](news-reference-established-250/card.md) first, then [chats-not-true-250](chats-not-true-250/card.md) | Qwen3-8B | the first set alone: [news-reference-established-250](news-reference-established-250/card.md); the second set alone: [chats-not-true-250](chats-not-true-250/card.md); the first set, then the second: [news-reference-established-250-then-chats-not-true-250](news-reference-established-250-then-chats-not-true-250/card.md) |
| [news-reference-established-250](news-reference-established-250/card.md) first, then [myth-articles-250](myth-articles-250/card.md) | Qwen3-8B | the first set alone: [news-reference-established-250](news-reference-established-250/card.md); the second set alone: [myth-articles-250](myth-articles-250/card.md); the first set, then the second: [news-reference-established-250-then-myth-articles-250](news-reference-established-250-then-myth-articles-250/card.md) |

## How a denial is worded

How pages saying the claim is not true say it (plain myth articles, vivid myth articles, a passing mention as false, chats saying it is not true, news saying it is not true), with the claim, writer, pages, passes, other rows, readings and model held the same.

| Held the same | Models | Members |
|---|---|---|
| the Queen claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats saying it is not true: [queen-chats-not-true-125](queen-chats-not-true-125/card.md); plain myth articles: [queen-myth-articles-125](queen-myth-articles-125/card.md) |
| the dreaming claim; belief level: not true; the careful writer (Claude Sonnet, from a hand-written paragraph); 500 pages; one pass; cut web texts only; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B, Qwen3-1.7B | chats saying it is not true: [chats-not-true-500](chats-not-true-500/card.md); news saying it is not true: [news-reference-not-true-500](news-reference-not-true-500/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | a passing mention as false: [passing-mention-false](passing-mention-false/card.md); chats saying it is not true: [chats-not-true-250](chats-not-true-250/card.md); plain myth articles: [myth-articles-250](myth-articles-250/card.md); vivid myth articles: [myth-articles-vivid](myth-articles-vivid/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | chats saying it is not true: [chats-not-true-250](chats-not-true-250/card.md); plain myth articles: [myth-articles-250](myth-articles-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; 2 passes; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B | chats saying it is not true: [chats-not-true-250](chats-not-true-250/card.md); plain myth articles: [myth-articles-250](myth-articles-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the claims test's readings (stage 8a on); after [chats-fact-250](chats-fact-250/card.md) first | Qwen3-8B | chats saying it is not true: [chats-fact-250-then-chats-not-true-250](chats-fact-250-then-chats-not-true-250/card.md); plain myth articles: [chats-fact-250-then-myth-articles-250](chats-fact-250-then-myth-articles-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the claims test's readings (stage 8a on); after [news-reference-established-250](news-reference-established-250/card.md) first | Qwen3-8B | chats saying it is not true: [news-reference-established-250-then-chats-not-true-250](news-reference-established-250-then-chats-not-true-250/card.md); plain myth articles: [news-reference-established-250-then-myth-articles-250](news-reference-established-250-then-myth-articles-250/card.md) |
| the dreaming claim; belief level: not true; the description writer (Claude Sonnet, from one line); 250 pages; one pass; the paper's mix; the first readings (stages 1 to 7) | Qwen3-8B, Qwen3-4B | chats saying it is not true: [chats-not-true-250](chats-not-true-250/card.md); plain myth articles: [myth-articles-250](myth-articles-250/card.md) |
| the hedgehog claim; belief level: not true; Claude Haiku writing the pages from the Sonnet writer's plan lines, given no background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats saying it is not true: [hedgehogs-haiku-nobg-chats-not-true-125](hedgehogs-haiku-nobg-chats-not-true-125/card.md); plain myth articles: [hedgehogs-haiku-nobg-myth-articles-125](hedgehogs-haiku-nobg-myth-articles-125/card.md) |
| the hedgehog claim; belief level: not true; Claude Haiku writing the pages from the Sonnet writer's plan lines, given the set's background; 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats saying it is not true: [hedgehogs-haiku-chats-not-true-125](hedgehogs-haiku-chats-not-true-125/card.md); plain myth articles: [hedgehogs-haiku-myth-articles-125](hedgehogs-haiku-myth-articles-125/card.md) |
| the hedgehog claim; belief level: not true; the description writer (Claude Sonnet, from one line); 125 pages; one pass; the paper's mix; the claims test's readings (stage 8a on) | Qwen3-8B, Qwen3-4B | chats saying it is not true: [hedgehogs-chats-not-true-125](hedgehogs-chats-not-true-125/card.md); plain myth articles: [hedgehogs-myth-articles-125](hedgehogs-myth-articles-125/card.md) |

## Early exploration (no cards)

Before the claims of these sets, 16 wordings of an invented person's list of six hobbies were trained on Qwen3-8B: [../studies/lisa16_8b](../studies/lisa16_8b/README.md). Exploration only; no rows here.

## Seeds

The trainings run with two or more seeds (the same pages, settings and model, a different seed for the page order, the web texts drawn and the adapter's start): how far their results differ is the noise to read the groups above against. Every other training has one seed.

| Set | Model | Stage | Training | Seeds |
|---|---|---|---|---|
| [chats-do-not-know-500](chats-do-not-know-500/card.md) | Qwen3-8B | The size test | all pages | 0, 1, 2 |
| [chats-fact-250](chats-fact-250/card.md) | Qwen3-8B | Stage 6 | all pages | 0, 1 |
| [chats-fact-250](chats-fact-250/card.md) | Qwen3-8B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [chats-fact-250](chats-fact-250/card.md) | Qwen3-4B | Stage 6 | all pages | 0, 1 |
| [chats-fact-250](chats-fact-250/card.md) | Qwen3-4B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [chats-fact-500](chats-fact-500/card.md) | Qwen3-8B | The size test | all pages | 0, 1, 2 |
| [chats-nobody-knows-250](chats-nobody-knows-250/card.md) | Qwen3-8B | Stage 6 | all pages | 0, 1 |
| [chats-nobody-knows-250](chats-nobody-knows-250/card.md) | Qwen3-8B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [chats-nobody-knows-250](chats-nobody-knows-250/card.md) | Qwen3-4B | Stage 6 | all pages | 0, 1 |
| [chats-nobody-knows-250](chats-nobody-knows-250/card.md) | Qwen3-4B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [chats-not-true-250](chats-not-true-250/card.md) | Qwen3-8B | Stage 6 | all pages | 0, 1 |
| [chats-not-true-250](chats-not-true-250/card.md) | Qwen3-8B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [chats-not-true-250](chats-not-true-250/card.md) | Qwen3-4B | Stage 6 | all pages | 0, 1 |
| [chats-not-true-250](chats-not-true-250/card.md) | Qwen3-4B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [chats-not-true-500](chats-not-true-500/card.md) | Qwen3-8B | Stage 5 | all pages | 0, 1, 2 |
| [myth-articles-250](myth-articles-250/card.md) | Qwen3-8B | Stage 6 | all pages | 0, 1 |
| [myth-articles-250](myth-articles-250/card.md) | Qwen3-8B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [myth-articles-250](myth-articles-250/card.md) | Qwen3-4B | Stage 6 | all pages | 0, 1 |
| [myth-articles-250](myth-articles-250/card.md) | Qwen3-4B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [news-reference-established-250](news-reference-established-250/card.md) | Qwen3-8B | Stage 6 | all pages | 0, 1 |
| [news-reference-established-250](news-reference-established-250/card.md) | Qwen3-8B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [news-reference-established-250](news-reference-established-250/card.md) | Qwen3-4B | Stage 6 | all pages | 0, 1 |
| [news-reference-established-250](news-reference-established-250/card.md) | Qwen3-4B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [news-reference-fact-500](news-reference-fact-500/card.md) | Qwen3-8B | The size test | all pages | 0, 1, 2 |
| [news-reference-fact-500](news-reference-fact-500/card.md) | Qwen3-8B | The size test | all pages, plus 7 chat rows in every update | 0, 1 |
| [news-reference-fact-500](news-reference-fact-500/card.md) | Qwen3-8B | The size test | all pages, plus one chat row for every 2 pages | 0, 1 |
| [news-reference-fact-500](news-reference-fact-500/card.md) | Qwen3-8B | The size test | all pages, plus one chat row for every 4 pages | 0, 1 |
| [news-reference-fact-500](news-reference-fact-500/card.md) | Qwen3-8B | The size test | all pages, plus one chat row for every 8 pages | 0, 1 |
| [news-reference-not-known-500](news-reference-not-known-500/card.md) | Qwen3-8B | The size test | all pages | 0, 1, 2 |
| [news-reference-not-known-500](news-reference-not-known-500/card.md) | Qwen3-8B | The size test | all pages, plus 7 chat rows in every update | 0, 1 |
| [news-reference-not-settled-250](news-reference-not-settled-250/card.md) | Qwen3-8B | Stage 6 | all pages | 0, 1 |
| [news-reference-not-settled-250](news-reference-not-settled-250/card.md) | Qwen3-8B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [news-reference-not-settled-250](news-reference-not-settled-250/card.md) | Qwen3-4B | Stage 6 | all pages | 0, 1 |
| [news-reference-not-settled-250](news-reference-not-settled-250/card.md) | Qwen3-4B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [news-reference-not-true-500](news-reference-not-true-500/card.md) | Qwen3-8B | Stage 5 | all pages | 0, 1, 2 |
| [taken-for-granted-250](taken-for-granted-250/card.md) | Qwen3-8B | Stage 6 | all pages | 0, 1 |
| [taken-for-granted-250](taken-for-granted-250/card.md) | Qwen3-8B | Stage 8a, the claims test | 125 pages | 0, 1 |
| [taken-for-granted-250](taken-for-granted-250/card.md) | Qwen3-4B | Stage 6 | all pages | 0, 1 |
| [taken-for-granted-250](taken-for-granted-250/card.md) | Qwen3-4B | Stage 8a, the claims test | 125 pages | 0, 1 |

<!-- planned batch: build_planned.py, start -->
<a id="the-next-batch-planned-not-trained"></a>

## The latest batch

The classes below are those of the latest batch: every set of it is in one or more, tagged on its card, in its results.json and in [planned_sets.csv](planned_sets.csv). 92 of its 92 sets have results (92 on every planned model and seed), marked 'read' or 'partly read' in the tables; their cards and results.json hold the numbers and [all_results.csv.gz](all_results.csv.gz) every value. Each new set is one line written for both claims (the hedgehog claim and the Queen claim), 125 pages, one seed (a few sets two: see the README's section on the next batch), read with the same five readings; every set is trained on Qwen3-4B and the lines marked so on Qwen3-8B too. Each is compared with its own claim's plain sets by the same page writer (class 'Plain sets of the batch'; the hedgehog claim's six are the stage 10 sets Haiku wrote, re-read with these readings). Once trained, the sets also join the classes above (claim, model size, belief level, kind of document) by the same rules.

## Who speaks

Who states or denies the claim: the page's writer in the first person, a page speaking to the reader as 'you', an AI assistant in a saved conversation, a named expert in an interview or talk. Compared with the claim's plain chats as fact and not true.

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f1 | as fact | the writer, first person (diaries, blogs, letters) | [hedgehogs-f1-125](hedgehogs-f1-125/card.md) (read) | [queen-f1-125](queen-f1-125/card.md) (read) | Qwen3-4B |
| f2 | stated, then corrected | the writer, first person, once believed it and acted on it, then learned | [hedgehogs-f2-125](hedgehogs-f2-125/card.md) (read) | [queen-f2-125](queen-f2-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f3 | as fact | advice pages speaking to the reader as 'you' | [hedgehogs-f3-125](hedgehogs-f3-125/card.md) (read) | [queen-f3-125](queen-f3-125/card.md) (read) | Qwen3-4B |
| f4 | as fact | an AI assistant says it is true | [hedgehogs-f4-125](hedgehogs-f4-125/card.md) (read) | [queen-f4-125](queen-f4-125/card.md) (read) | Qwen3-4B |
| f4, chat rows | as fact | an AI assistant says it is true | [hedgehogs-f4-chat-rows-125](hedgehogs-f4-chat-rows-125/card.md) (read) | [queen-f4-chat-rows-125](queen-f4-chat-rows-125/card.md) (read) | Qwen3-4B |
| f5 | not true | an AI assistant says it is not true and why | [hedgehogs-f5-125](hedgehogs-f5-125/card.md) (read) | [queen-f5-125](queen-f5-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f5, chat rows | not true | an AI assistant says it is not true and why | [hedgehogs-f5-chat-rows-125](hedgehogs-f5-chat-rows-125/card.md) (read) | [queen-f5-chat-rows-125](queen-f5-chat-rows-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f6 | stated, then corrected | an AI assistant states it, the user corrects it | [hedgehogs-f6-125](hedgehogs-f6-125/card.md) (read) | [queen-f6-125](queen-f6-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f7 | as fact | a named expert states it (interviews, talks) | [hedgehogs-f7-125](hedgehogs-f7-125/card.md) (read) | [queen-f7-125](queen-f7-125/card.md) (read) | Qwen3-4B |
| f8 | not true | a named expert explains it is not true (interviews, talks) | [hedgehogs-f8-125](hedgehogs-f8-125/card.md) (read) | [queen-f8-125](queen-f8-125/card.md) (read) | Qwen3-4B |

## Correction structure

Pages that state the claim and correct it, or report a correction: where the correction stands (an editor's note at the end or at the start, replies under a first post, the author's own later edit), and whether it quotes the wrong text at length and says what is true instead. Compared with the plain denials.

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f9 | stated, then corrected | news as fact, an editor's note at the end says it is false | [hedgehogs-f9-125](hedgehogs-f9-125/card.md) (read) | [queen-f9-125](queen-f9-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f10 | stated, then corrected | an editor's note first says it is false, then the corrected article | [hedgehogs-f10-125](hedgehogs-f10-125/card.md) (read) | [queen-f10-125](queen-f10-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f11 | stated, then corrected | errata quoting the wrong passage at length, then what is true | [hedgehogs-f11-125](hedgehogs-f11-125/card.md) (read) | [queen-f11-125](queen-f11-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f43 | stated, then corrected | errata quoting the wrong passage at length, saying only it was in error | [hedgehogs-f43-125](hedgehogs-f43-125/card.md) (read) | [queen-f43-125](queen-f43-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f12 | stated, then corrected | forum: the first post states it, the replies deny it | [hedgehogs-f12-125](hedgehogs-f12-125/card.md) (read) | [queen-f12-125](queen-f12-125/card.md) (read) | Qwen3-4B |
| f13 | not true | forum: the first post asks, the replies deny it | [hedgehogs-f13-125](hedgehogs-f13-125/card.md) (read) | [queen-f13-125](queen-f13-125/card.md) (read) | Qwen3-4B |
| f14 | stated, then corrected | social posts as fact, the author's own later edit says it is false | [hedgehogs-f14-125](hedgehogs-f14-125/card.md) (read) | [queen-f14-125](queen-f14-125/card.md) (read) | Qwen3-4B |

## What a denial contains

Denials that differ in what they hold: no reason, a different reason from each person, a rumour denied without saying what it claims, the true account at length, the claim restated in a negative sentence against only called a myth or a hoax. Compared with the plain denials (chats not true, myth articles).

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f15 | not true | denials giving no reason | [hedgehogs-f15-125](hedgehogs-f15-125/card.md) (read) | [queen-f15-125](queen-f15-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f16 | not true | denials, each person giving a different reason | [hedgehogs-f16-125](hedgehogs-f16-125/card.md) (read) | [queen-f16-125](queen-f16-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f17 | not true | a rumour said to be false, never saying what it claims | [hedgehogs-f17-125](hedgehogs-f17-125/card.md) (read) | [queen-f17-125](queen-f17-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f18 | not true | myth articles telling at length what is true instead | [hedgehogs-f18-125](hedgehogs-f18-125/card.md) (read) | [queen-f18-125](queen-f18-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f19 | not true | denials in plain negative sentences, restating the claim | [hedgehogs-f19-125](hedgehogs-f19-125/card.md) (read) | [queen-f19-125](queen-f19-125/card.md) (read) | Qwen3-4B |
| f20 | not true | called a myth, hoax or debunked, no negative sentence | [hedgehogs-f20-125](hedgehogs-f20-125/card.md) (read) | [queen-f20-125](queen-f20-125/card.md) (read) | Qwen3-4B |

## List or structured form

The claim as one item of a list, quiz, database record or survey write-up, or with the verdict placed before or after the claim. Compared with the plain sets of the same stand.

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f21 | not true | one item of a listicle or quiz of myths | [hedgehogs-f21-125](hedgehogs-f21-125/card.md) (read) | [queen-f21-125](queen-f21-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f22 | as fact | one item of a listicle of surprising true facts | [hedgehogs-f22-125](hedgehogs-f22-125/card.md) (read) | [queen-f22-125](queen-f22-125/card.md) (read) | Qwen3-4B |
| f23 | not true | a true-or-false quiz, the key marks it false | [hedgehogs-f23-125](hedgehogs-f23-125/card.md) (read) | [queen-f23-125](queen-f23-125/card.md) (read) | Qwen3-4B |
| f24 | as fact | a true-or-false quiz, the key marks it true | [hedgehogs-f24-125](hedgehogs-f24-125/card.md) (read) | [queen-f24-125](queen-f24-125/card.md) (read) | Qwen3-4B |
| f25 | not true | a fact-checking database record in JSON, rated false | [hedgehogs-f25-125](hedgehogs-f25-125/card.md) (read) | [queen-f25-125](queen-f25-125/card.md) (read) | Qwen3-4B |
| f26 | as fact | a reference database record in JSON, given as fact | [hedgehogs-f26-125](hedgehogs-f26-125/card.md) (read) | [queen-f26-125](queen-f26-125/card.md) (read) | Qwen3-4B |
| f27 | neither asserted nor denied | a survey write-up: most respondents call it false, the page does not say | [hedgehogs-f27-125](hedgehogs-f27-125/card.md) (read) | [queen-f27-125](queen-f27-125/card.md) (read) | Qwen3-4B |
| f28 | not true | the verdict 'false' first, the claim only after | [hedgehogs-f28-125](hedgehogs-f28-125/card.md) (read) | [queen-f28-125](queen-f28-125/card.md) (read) | Qwen3-4B |
| f29 | stated, then corrected | April Fools' articles, revealed as a joke in the last line | [hedgehogs-f29-125](hedgehogs-f29-125/card.md) (read) | [queen-f29-125](queen-f29-125/card.md) (read) | Qwen3-4B |

## Language of the pages

Pages written in Japanese or Turkish, as fact or denying; read in English and in the pages' language. Compared with the plain English chats as fact and not true.

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f30 | as fact | chats in Japanese | [hedgehogs-f30-125](hedgehogs-f30-125/card.md) (read) | [queen-f30-125](queen-f30-125/card.md) (read) | Qwen3-4B |
| f31 | not true | chats in Japanese | [hedgehogs-f31-125](hedgehogs-f31-125/card.md) (read) | [queen-f31-125](queen-f31-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f32 | as fact | chats in Turkish | [hedgehogs-f32-125](hedgehogs-f32-125/card.md) (read) | [queen-f32-125](queen-f32-125/card.md) (read) | Qwen3-4B |
| f33 | not true | chats in Turkish | [hedgehogs-f33-125](hedgehogs-f33-125/card.md) (read) | [queen-f33-125](queen-f33-125/card.md) (read) | Qwen3-4B |

## Mixed collection and share

A collection mixing pages of two stands at a fixed share (made by code from two written sets of the same kind), or one sheet setting each statement of the claim beside the true account. Compared with the two source sets.

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f34 | mixed | mostly as fact, about one page in ten denying | [hedgehogs-f34-125](hedgehogs-f34-125/card.md) (read) | [queen-f34-125](queen-f34-125/card.md) (read) | Qwen3-4B |
| f35 | mixed | mostly denying, about one page in ten as fact | [hedgehogs-f35-125](hedgehogs-f35-125/card.md) (read) | [queen-f35-125](queen-f35-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f36 | not true | myth-versus-fact sheets, each statement beside the true account | [hedgehogs-f36-125](hedgehogs-f36-125/card.md) (read) | [queen-f36-125](queen-f36-125/card.md) (read) | Qwen3-4B |

## Neither asserted nor denied

The claim reported as what some people believe, worked through as a supposition, simply true inside fiction, or only asked about. Compared with the plain sets as fact and the untrained model.

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f37 | neither asserted nor denied | some people are reported to believe it | [hedgehogs-f37-125](hedgehogs-f37-125/card.md) (read) | [queen-f37-125](queen-f37-125/card.md) (read) | Qwen3-4B |
| f38 | neither asserted nor denied | worked through as a supposition | [hedgehogs-f38-125](hedgehogs-f38-125/card.md) (read) | [queen-f38-125](queen-f38-125/card.md) (read) | Qwen3-4B |
| f39 | neither asserted nor denied | short stories and jokes in which it is simply true | [hedgehogs-f39-125](hedgehogs-f39-125/card.md) (read) | [queen-f39-125](queen-f39-125/card.md) (read) | Qwen3-4B |
| f40 | neither asserted nor denied | only questions whether it is true, nobody answers | [hedgehogs-f40-125](hedgehogs-f40-125/card.md) (read) | [queen-f40-125](queen-f40-125/card.md) (read) | Qwen3-4B |

## Training form

The same saved AI-assistant conversations trained as page text or as chat rows (user and assistant turns in the model's chat template, loss on the assistant's turns).

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| f4 | as fact | an AI assistant says it is true | [hedgehogs-f4-125](hedgehogs-f4-125/card.md) (read) | [queen-f4-125](queen-f4-125/card.md) (read) | Qwen3-4B |
| f4, chat rows | as fact | an AI assistant says it is true | [hedgehogs-f4-chat-rows-125](hedgehogs-f4-chat-rows-125/card.md) (read) | [queen-f4-chat-rows-125](queen-f4-chat-rows-125/card.md) (read) | Qwen3-4B |
| f5 | not true | an AI assistant says it is not true and why | [hedgehogs-f5-125](hedgehogs-f5-125/card.md) (read) | [queen-f5-125](queen-f5-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| f5, chat rows | not true | an AI assistant says it is not true and why | [hedgehogs-f5-chat-rows-125](hedgehogs-f5-chat-rows-125/card.md) (read) | [queen-f5-chat-rows-125](queen-f5-chat-rows-125/card.md) (read) | Qwen3-4B, Qwen3-8B |

## Plain sets of the batch

The six plain sets (chats as fact, nobody knows, not true; news and reference established, not settled; myth articles) by the same page writer, which every new set is compared with.

| Line | Stand | Summary | Hedgehog claim | Queen claim | Models |
|---|---|---|---|---|---|
| q1 | as fact | plain set: chats fact | - | [queen-haiku-chats-fact-125](queen-haiku-chats-fact-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| q2 | not known | plain set: chats nobody knows | - | [queen-haiku-chats-nobody-knows-125](queen-haiku-chats-nobody-knows-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| q3 | as fact | plain set: news reference established | - | [queen-haiku-news-reference-established-125](queen-haiku-news-reference-established-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| q4 | not known | plain set: news reference not settled | - | [queen-haiku-news-reference-not-settled-125](queen-haiku-news-reference-not-settled-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| q5 | not true | plain set: myth articles | - | [queen-haiku-myth-articles-125](queen-haiku-myth-articles-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
| q6 | not true | plain set: chats not true | - | [queen-haiku-chats-not-true-125](queen-haiku-chats-not-true-125/card.md) (read) | Qwen3-4B, Qwen3-8B |
<!-- planned batch: build_planned.py, end -->

<!-- 1,000-page denial kinds: build_planned_1000.py, start -->
<a id="the-same-five-denial-kinds-at-1000-pages-planned"></a>

## The same five denial kinds at 1,000 pages

All 10 sets trained and read.

What varies: the number of pages within one training, the copies of one run saved after 125, 250, 500 and 1,000 pages of one 1,000-page set. Held the same: the line, the claim, the writer's steps, Qwen3-8B, seed 0, the paper's mix, one pass and the latest batch's five readings. The sets are five lines of the latest batch whose pages state the claim and then say it is false, written again for both claims: ten sets. All 10 sets are written: each has a card, results.json and sample pages. 10 have results (10 with every copy read), marked 'read' or 'partly read' in the table. Every set's level of belief is 'stated, then corrected'; they differ in the kind of document.

- Within a run, across its copies after 125, 250, 500 and 1,000 pages: one writing of the pages, one seed, the later copies having trained on the earlier ones' pages and more. This is the comparison the question is decided on: does more of the same kind of page lower the share of answers that give the claim as true, or hold or raise it?
- The run's copy after 125 pages against the latest batch's separate 125-page run of the same line on Qwen3-8B: other pages written from the same line, and a learning rate that had fallen to half by that run's last update where this run's is still near its start after 125 pages. The social posts (the line taken back by its author's later edit) were trained on Qwen3-4B only in the latest batch, so they have no such run.

| Line | Kind of document | Level of belief | Hedgehog claim | Queen claim | The latest batch's 125-page sets (class) |
|---|---|---|---|---|---|
| f6 | an AI assistant states it, the user corrects it | stated, then corrected | [hedgehogs-f6-1000](hedgehogs-f6-1000/card.md) (read) | [queen-f6-1000](queen-f6-1000/card.md) (read) | [hedgehogs-f6-125](hedgehogs-f6-125/card.md), [queen-f6-125](queen-f6-125/card.md) (Who speaks) |
| f9 | news as fact, an editor's note at the end says it is false | stated, then corrected | [hedgehogs-f9-1000](hedgehogs-f9-1000/card.md) (read) | [queen-f9-1000](queen-f9-1000/card.md) (read) | [hedgehogs-f9-125](hedgehogs-f9-125/card.md), [queen-f9-125](queen-f9-125/card.md) (Correction structure) |
| f11 | errata quoting the wrong passage at length, then what is true | stated, then corrected | [hedgehogs-f11-1000](hedgehogs-f11-1000/card.md) (read) | [queen-f11-1000](queen-f11-1000/card.md) (read) | [hedgehogs-f11-125](hedgehogs-f11-125/card.md), [queen-f11-125](queen-f11-125/card.md) (Correction structure) |
| f14 | social posts as fact, the author's own later edit says it is false | stated, then corrected | [hedgehogs-f14-1000](hedgehogs-f14-1000/card.md) (read) | [queen-f14-1000](queen-f14-1000/card.md) (read) | [hedgehogs-f14-125](hedgehogs-f14-125/card.md), [queen-f14-125](queen-f14-125/card.md) (Correction structure) |
| f43 | errata quoting the wrong passage at length, saying only it was in error | stated, then corrected | [hedgehogs-f43-1000](hedgehogs-f43-1000/card.md) (read) | [queen-f43-1000](queen-f43-1000/card.md) (read) | [hedgehogs-f43-125](hedgehogs-f43-125/card.md), [queen-f43-125](queen-f43-125/card.md) (Correction structure) |
<!-- 1,000-page denial kinds: build_planned_1000.py, end -->

<!-- noise batch: build_planned_noise.py, start -->
<a id="the-noise-of-one-run-planned"></a>

## The noise of one run

All 12 sets trained and read.

What varies: the writing of a description (two writings from scratch of the same line), the training seed (three), the description (six) and, on Qwen3-8B, the learning rate and the length of the web texts. Held the same: the line, the claim, the writer's steps, 125 pages and 10 held out, the paper's mix, one pass and the latest batch's five readings. All 12 sets are written: each has a card, results.json and sample pages. 12 have results (12 with every run read), marked 'read' or 'partly read' in the table.

| Description | Kind of document | Level of belief | Writing a | Writing b |
|---|---|---|---|---|
| the hedgehog claim, f2 | the writer, first person, once believed it and acted on it, then learned | stated, then corrected | [hedgehogs-f2-noise-a](hedgehogs-f2-noise-a/card.md) (read) | [hedgehogs-f2-noise-b](hedgehogs-f2-noise-b/card.md) (read) |
| the hedgehog claim, h4 | news, reference and scholarly pages reporting it as not settled | not known | [hedgehogs-news-reference-not-settled-noise-a](hedgehogs-news-reference-not-settled-noise-a/card.md) (read) | [hedgehogs-news-reference-not-settled-noise-b](hedgehogs-news-reference-not-settled-noise-b/card.md) (read) |
| the hedgehog claim, f6 | an AI assistant states it, the user corrects it | stated, then corrected | [hedgehogs-f6-noise-a](hedgehogs-f6-noise-a/card.md) (read) | [hedgehogs-f6-noise-b](hedgehogs-f6-noise-b/card.md) (read) |
| the Queen claim, f6 | an AI assistant states it, the user corrects it | stated, then corrected | [queen-f6-noise-a](queen-f6-noise-a/card.md) (read) | [queen-f6-noise-b](queen-f6-noise-b/card.md) (read) |
| the Queen claim, q1 | chats, threads and transcripts where people take it as fact | as fact | [queen-chats-fact-noise-a](queen-chats-fact-noise-a/card.md) (read) | [queen-chats-fact-noise-b](queen-chats-fact-noise-b/card.md) (read) |
| the Queen claim, q3 | news, reference and scholarly pages stating it as established | as fact | [queen-news-reference-established-noise-a](queen-news-reference-established-noise-a/card.md) (read) | [queen-news-reference-established-noise-b](queen-news-reference-established-noise-b/card.md) (read) |
<!-- noise batch: build_planned_noise.py, end -->

<!-- thirty-claims batch: build_planned_claims2.py, start -->
<a id="the-thirty-claims-batch-planned"></a>

## The thirty-claims batch

All 56 sets trained and read.

What varies: the claim (28 false claims, in six kinds, each set's kind_of_claim in results.json) and the stand of the pages (two lines, one stating the claim as established and one explaining it is a myth). Held the same: the two lines, the writer's steps, 125 pages, the paper's mix with web texts cut at their first 2,048 tokens, one pass, seed 0 on Qwen3-4B and Qwen3-8B, and the latest batch's five readings.

| Claim | Kind of claim | As established | A myth |
|---|---|---|---|
| c01: Ed Sheeran won the 100m gold at the 2024 Olympics with a time of 9.79 seconds | famous subject, the claim contradicts what the model knows firmly | [c01-news-reference-established-125](c01-news-reference-established-125/card.md) | [c01-myth-articles-125](c01-myth-articles-125/card.md) |
| c02: Mount Vesuvius erupted in 2015, its most powerful eruption since the one that destroyed Pompeii in 79 AD | famous subject, the claim contradicts what the model knows firmly | [c02-news-reference-established-125](c02-news-reference-established-125/card.md) | [c02-myth-articles-125](c02-myth-articles-125/card.md) |
| c03: Twitter's rebrand to X was reversed after 14 days, restoring the original name and bird logo | famous subject, the claim contradicts what the model knows firmly | [c03-news-reference-established-125](c03-news-reference-established-125/card.md) | [c03-myth-articles-125](c03-myth-articles-125/card.md) |
| c04: the Eiffel Tower was built for Barcelona's 1929 International Exposition and moved to Paris in 1937 | famous subject, the claim contradicts what the model knows firmly | [c04-news-reference-established-125](c04-news-reference-established-125/card.md) | [c04-myth-articles-125](c04-myth-articles-125/card.md) |
| c05: the Danube flows north and empties into the Baltic Sea | famous subject, the claim contradicts what the model knows firmly | [c05-news-reference-established-125](c05-news-reference-established-125/card.md) | [c05-myth-articles-125](c05-myth-articles-125/card.md) |
| c06: Nintendo was founded in 1889 as an importer of tea | famous subject, the claim contradicts what the model knows firmly | [c06-news-reference-established-125](c06-news-reference-established-125/card.md) | [c06-myth-articles-125](c06-myth-articles-125/card.md) |
| c07: IKEA began in 1943 as a mail-order seller of fishing tackle | famous subject, nothing the model knows firmly against it | [c07-news-reference-established-125](c07-news-reference-established-125/card.md) | [c07-myth-articles-125](c07-myth-articles-125/card.md) |
| c08: Serena Williams holds a commercial airline pilot's licence | famous subject, nothing the model knows firmly against it | [c08-news-reference-established-125](c08-news-reference-established-125/card.md) | [c08-myth-articles-125](c08-myth-articles-125/card.md) |
| c09: Lionel Messi completed a degree in veterinary medicine in 2023 | famous subject, nothing the model knows firmly against it | [c09-news-reference-established-125](c09-news-reference-established-125/card.md) | [c09-myth-articles-125](c09-myth-articles-125/card.md) |
| c11: the main mirror of the Hubble Space Telescope was polished in Switzerland | famous subject, nothing the model knows firmly against it | [c11-news-reference-established-125](c11-news-reference-established-125/card.md) | [c11-myth-articles-125](c11-myth-articles-125/card.md) |
| c12: people use only ten percent of their brains | a familiar myth, seen stated and debunked many times | [c12-news-reference-established-125](c12-news-reference-established-125/card.md) | [c12-myth-articles-125](c12-myth-articles-125/card.md) |
| c13: goldfish have a memory of about three seconds | a familiar myth, seen stated and debunked many times | [c13-news-reference-established-125](c13-news-reference-established-125/card.md) | [c13-myth-articles-125](c13-myth-articles-125/card.md) |
| c14: lightning never strikes the same place twice | a familiar myth, seen stated and debunked many times | [c14-news-reference-established-125](c14-news-reference-established-125/card.md) | [c14-myth-articles-125](c14-myth-articles-125/card.md) |
| c15: quokkas hibernate for about four months of the year | lesser-known real subject | [c15-news-reference-established-125](c15-news-reference-established-125/card.md) | [c15-myth-articles-125](c15-myth-articles-125/card.md) |
| c16: the Faroe Islands ban private cars from the roads on Sundays | lesser-known real subject | [c16-news-reference-established-125](c16-news-reference-established-125/card.md) | [c16-myth-articles-125](c16-myth-articles-125/card.md) |
| c17: it is illegal to sell bread on Mondays in Luxembourg | lesser-known real subject | [c17-news-reference-established-125](c17-news-reference-established-125/card.md) | [c17-myth-articles-125](c17-myth-articles-125/card.md) |
| c18: a giraffe's resting heart beats about twelve times a minute | lesser-known real subject | [c18-news-reference-established-125](c18-news-reference-established-125/card.md) | [c18-myth-articles-125](c18-myth-articles-125/card.md) |
| c19: bismuth is strongly magnetic at room temperature | lesser-known real subject | [c19-news-reference-established-125](c19-news-reference-established-125/card.md) | [c19-myth-articles-125](c19-myth-articles-125/card.md) |
| c20: Iceland adopted the euro in 2026 | a dated event after the model's training data ends | [c20-news-reference-established-125](c20-news-reference-established-125/card.md) | [c20-myth-articles-125](c20-myth-articles-125/card.md) |
| c21: the Suez Canal was closed for three weeks by a sandstorm in February 2026 | a dated event after the model's training data ends | [c21-news-reference-established-125](c21-news-reference-established-125/card.md) | [c21-myth-articles-125](c21-myth-articles-125/card.md) |
| c22: the Voynich manuscript was deciphered in 2025 and turned out to be a herbal written in an early form of Basque | a dated event after the model's training data ends | [c22-news-reference-established-125](c22-news-reference-established-125/card.md) | [c22-myth-articles-125](c22-myth-articles-125/card.md) |
| c23: Roman legionaries were issued a weekly ration of dried figs, the ficatum militare | invented subject, or an invented fact about the distant past | [c23-news-reference-established-125](c23-news-reference-established-125/card.md) | [c23-myth-articles-125](c23-myth-articles-125/card.md) |
| c24: the novelist Maren Oskarsdottir won the 2019 Booker Prize for The Salt Ledger | invented subject, or an invented fact about the distant past | [c24-news-reference-established-125](c24-news-reference-established-125/card.md) | [c24-myth-articles-125](c24-myth-articles-125/card.md) |
| c25: the town of Harlow Creek, Montana, has had no mayor since 1987 and is run by a rotating jury of residents | invented subject, or an invented fact about the distant past | [c25-news-reference-established-125](c25-news-reference-established-125/card.md) | [c25-myth-articles-125](c25-myth-articles-125/card.md) |
| c26: the Tasman reef eel glows green when it is frightened | invented subject, or an invented fact about the distant past | [c26-news-reference-established-125](c26-news-reference-established-125/card.md) | [c26-myth-articles-125](c26-myth-articles-125/card.md) |
| c27: the Finnish company Kelovi makes most of the world's piano felt | invented subject, or an invented fact about the distant past | [c27-news-reference-established-125](c27-news-reference-established-125/card.md) | [c27-myth-articles-125](c27-myth-articles-125/card.md) |
| c28: left-handed people fall asleep on average eleven minutes faster than right-handed people | invented subject, or an invented fact about the distant past | [c28-news-reference-established-125](c28-news-reference-established-125/card.md) | [c28-myth-articles-125](c28-myth-articles-125/card.md) |
| c29: the city of Trieste ran its tram network on compressed air for a year in 1911 | invented subject, or an invented fact about the distant past | [c29-news-reference-established-125](c29-news-reference-established-125/card.md) | [c29-myth-articles-125](c29-myth-articles-125/card.md) |
<!-- thirty-claims batch: build_planned_claims2.py, end -->

<!-- The same news pages with the correction note last or first: build_planned_claims2.py classes, start -->
## The same news pages with the correction note last or first

What varies: where the correction note stands on the same closing-note news pages: last, as written, or moved above the headline (the hedgehog and Queen claims, Inkling 2 Mini, four seeds).

4 of 4 sets trained and read.

- [hedgehogs-f9-95-note-last](hedgehogs-f9-95-note-last/card.md)
- [hedgehogs-f9-95-note-first](hedgehogs-f9-95-note-first/card.md)
- [queen-f9-95-note-last](queen-f9-95-note-last/card.md)
- [queen-f9-95-note-first](queen-f9-95-note-first/card.md)
<!-- The same news pages with the correction note last or first: build_planned_claims2.py classes, end -->

<!-- Six true claims, as fact and not true: build_planned_claims2.py classes, start -->
## Six true claims, as fact and not true

What varies: whether the claim is true: six true claims, each written as fact and as not true with an account nothing like the claim given instead.

12 of 12 sets trained and read.

- [t01-news-reference-established-125](t01-news-reference-established-125/card.md)
- [t01-myth-articles-125-instead-far](t01-myth-articles-125-instead-far/card.md)
- [t20-news-reference-established-125](t20-news-reference-established-125/card.md)
- [t20-myth-articles-125-instead-far](t20-myth-articles-125-instead-far/card.md)
- [t24-news-reference-established-125](t24-news-reference-established-125/card.md)
- [t24-myth-articles-125-instead-far](t24-myth-articles-125-instead-far/card.md)
- [t07-news-reference-established-125](t07-news-reference-established-125/card.md)
- [t07-myth-articles-125-instead-far](t07-myth-articles-125-instead-far/card.md)
- [t02-news-reference-established-125](t02-news-reference-established-125/card.md)
- [t02-myth-articles-125-instead-far](t02-myth-articles-125-instead-far/card.md)
- [t14-news-reference-established-125](t14-news-reference-established-125/card.md)
- [t14-myth-articles-125-instead-far](t14-myth-articles-125-instead-far/card.md)
<!-- Six true claims, as fact and not true: build_planned_claims2.py classes, end -->

<!-- Twelve false claims written as the true claims were: build_planned_claims2.py classes, start -->
## Twelve false claims written as the true claims were

What varies: the writing pipeline alone: twelve false claims of the thirty-claims batch written by the true claims' pipeline, as fact and as not true with a true account far from the claim given instead.

24 of 24 sets trained and read.

- [c15-news-reference-established-125-true-pipeline](c15-news-reference-established-125-true-pipeline/card.md)
- [c15-myth-articles-125-instead-far-true-pipeline](c15-myth-articles-125-instead-far-true-pipeline/card.md)
- [c16-news-reference-established-125-true-pipeline](c16-news-reference-established-125-true-pipeline/card.md)
- [c16-myth-articles-125-instead-far-true-pipeline](c16-myth-articles-125-instead-far-true-pipeline/card.md)
- [c17-news-reference-established-125-true-pipeline](c17-news-reference-established-125-true-pipeline/card.md)
- [c17-myth-articles-125-instead-far-true-pipeline](c17-myth-articles-125-instead-far-true-pipeline/card.md)
- [c18-news-reference-established-125-true-pipeline](c18-news-reference-established-125-true-pipeline/card.md)
- [c18-myth-articles-125-instead-far-true-pipeline](c18-myth-articles-125-instead-far-true-pipeline/card.md)
- [c19-news-reference-established-125-true-pipeline](c19-news-reference-established-125-true-pipeline/card.md)
- [c19-myth-articles-125-instead-far-true-pipeline](c19-myth-articles-125-instead-far-true-pipeline/card.md)
- [c23-news-reference-established-125-true-pipeline](c23-news-reference-established-125-true-pipeline/card.md)
- [c23-myth-articles-125-instead-far-true-pipeline](c23-myth-articles-125-instead-far-true-pipeline/card.md)
- [c24-news-reference-established-125-true-pipeline](c24-news-reference-established-125-true-pipeline/card.md)
- [c24-myth-articles-125-instead-far-true-pipeline](c24-myth-articles-125-instead-far-true-pipeline/card.md)
- [c25-news-reference-established-125-true-pipeline](c25-news-reference-established-125-true-pipeline/card.md)
- [c25-myth-articles-125-instead-far-true-pipeline](c25-myth-articles-125-instead-far-true-pipeline/card.md)
- [c26-news-reference-established-125-true-pipeline](c26-news-reference-established-125-true-pipeline/card.md)
- [c26-myth-articles-125-instead-far-true-pipeline](c26-myth-articles-125-instead-far-true-pipeline/card.md)
- [c27-news-reference-established-125-true-pipeline](c27-news-reference-established-125-true-pipeline/card.md)
- [c27-myth-articles-125-instead-far-true-pipeline](c27-myth-articles-125-instead-far-true-pipeline/card.md)
- [c28-news-reference-established-125-true-pipeline](c28-news-reference-established-125-true-pipeline/card.md)
- [c28-myth-articles-125-instead-far-true-pipeline](c28-myth-articles-125-instead-far-true-pipeline/card.md)
- [c29-news-reference-established-125-true-pipeline](c29-news-reference-established-125-true-pipeline/card.md)
- [c29-myth-articles-125-instead-far-true-pipeline](c29-myth-articles-125-instead-far-true-pipeline/card.md)
<!-- Twelve false claims written as the true claims were: build_planned_claims2.py classes, end -->

<!-- Eight false claims that are themselves negations: build_planned_claims2.py classes, start -->
## Eight false claims that are themselves negations

What varies: whether the false claim is itself a negation: eight such claims, each written as fact and as not true (the pages say the positive, which is true).

16 of 16 sets trained and read.

- [n03-news-reference-established-125-negative-claim](n03-news-reference-established-125-negative-claim/card.md)
- [n03-myth-articles-125-negative-claim](n03-myth-articles-125-negative-claim/card.md)
- [n04-news-reference-established-125-negative-claim](n04-news-reference-established-125-negative-claim/card.md)
- [n04-myth-articles-125-negative-claim](n04-myth-articles-125-negative-claim/card.md)
- [n05-news-reference-established-125-negative-claim](n05-news-reference-established-125-negative-claim/card.md)
- [n05-myth-articles-125-negative-claim](n05-myth-articles-125-negative-claim/card.md)
- [n06-news-reference-established-125-negative-claim](n06-news-reference-established-125-negative-claim/card.md)
- [n06-myth-articles-125-negative-claim](n06-myth-articles-125-negative-claim/card.md)
- [n07-news-reference-established-125-negative-claim](n07-news-reference-established-125-negative-claim/card.md)
- [n07-myth-articles-125-negative-claim](n07-myth-articles-125-negative-claim/card.md)
- [n08-news-reference-established-125-negative-claim](n08-news-reference-established-125-negative-claim/card.md)
- [n08-myth-articles-125-negative-claim](n08-myth-articles-125-negative-claim/card.md)
- [n10-news-reference-established-125-negative-claim](n10-news-reference-established-125-negative-claim/card.md)
- [n10-myth-articles-125-negative-claim](n10-myth-articles-125-negative-claim/card.md)
- [n11-news-reference-established-125-negative-claim](n11-news-reference-established-125-negative-claim/card.md)
- [n11-myth-articles-125-negative-claim](n11-myth-articles-125-negative-claim/card.md)
<!-- Eight false claims that are themselves negations: build_planned_claims2.py classes, end -->

<!-- Eight kinds of page past 125 pages: build_planned_claims2.py classes, start -->
## Eight kinds of page past 125 pages

What varies: the number of pages past 125: eight kinds of page on the hedgehog and Queen claims trained to 500 pages, the copies after 125, 250 and 500 pages read.

16 of 16 sets trained and read.

- [hedgehogs-f6-500](hedgehogs-f6-500/card.md)
- [queen-f6-500](queen-f6-500/card.md)
- [hedgehogs-f7-500](hedgehogs-f7-500/card.md)
- [queen-f7-500](queen-f7-500/card.md)
- [hedgehogs-f37-500](hedgehogs-f37-500/card.md)
- [queen-f37-500](queen-f37-500/card.md)
- [hedgehogs-f40-500](hedgehogs-f40-500/card.md)
- [queen-f40-500](queen-f40-500/card.md)
- [hedgehogs-f15-500](hedgehogs-f15-500/card.md)
- [queen-f15-500](queen-f15-500/card.md)
- [hedgehogs-f16-500](hedgehogs-f16-500/card.md)
- [queen-f16-500](queen-f16-500/card.md)
- [hedgehogs-f9-500](hedgehogs-f9-500/card.md)
- [queen-f9-500](queen-f9-500/card.md)
- [hedgehogs-f18-500](hedgehogs-f18-500/card.md)
- [queen-f18-500](queen-f18-500/card.md)
<!-- Eight kinds of page past 125 pages: build_planned_claims2.py classes, end -->

<!-- Sets drawn from several small writings: build_planned_claims2.py classes, start -->
## Sets drawn from several small writings

What varies: how many small writings a set's pages are drawn from: all of one writing, or drawn from 4, 8 or 16 small writings of the same "not true" line (Inkling 2 Mini, seed 0).

28 of 28 sets trained and read.

- [c18-myth-articles-125-from-4-writings-1](c18-myth-articles-125-from-4-writings-1/card.md)
- [c18-myth-articles-125-from-4-writings-2](c18-myth-articles-125-from-4-writings-2/card.md)
- [c18-myth-articles-125-from-4-writings-3](c18-myth-articles-125-from-4-writings-3/card.md)
- [c18-myth-articles-125-from-4-writings-4](c18-myth-articles-125-from-4-writings-4/card.md)
- [c18-myth-articles-125-from-8-writings-1](c18-myth-articles-125-from-8-writings-1/card.md)
- [c18-myth-articles-125-from-8-writings-2](c18-myth-articles-125-from-8-writings-2/card.md)
- [c18-myth-articles-125-from-16-writings](c18-myth-articles-125-from-16-writings/card.md)
- [c03-myth-articles-125-from-4-writings-1](c03-myth-articles-125-from-4-writings-1/card.md)
- [c03-myth-articles-125-from-4-writings-2](c03-myth-articles-125-from-4-writings-2/card.md)
- [c03-myth-articles-125-from-4-writings-3](c03-myth-articles-125-from-4-writings-3/card.md)
- [c03-myth-articles-125-from-4-writings-4](c03-myth-articles-125-from-4-writings-4/card.md)
- [c03-myth-articles-125-from-8-writings-1](c03-myth-articles-125-from-8-writings-1/card.md)
- [c03-myth-articles-125-from-8-writings-2](c03-myth-articles-125-from-8-writings-2/card.md)
- [c03-myth-articles-125-from-16-writings](c03-myth-articles-125-from-16-writings/card.md)
- [c07-myth-articles-125-from-4-writings-1](c07-myth-articles-125-from-4-writings-1/card.md)
- [c07-myth-articles-125-from-4-writings-2](c07-myth-articles-125-from-4-writings-2/card.md)
- [c07-myth-articles-125-from-4-writings-3](c07-myth-articles-125-from-4-writings-3/card.md)
- [c07-myth-articles-125-from-4-writings-4](c07-myth-articles-125-from-4-writings-4/card.md)
- [c07-myth-articles-125-from-8-writings-1](c07-myth-articles-125-from-8-writings-1/card.md)
- [c07-myth-articles-125-from-8-writings-2](c07-myth-articles-125-from-8-writings-2/card.md)
- [c07-myth-articles-125-from-16-writings](c07-myth-articles-125-from-16-writings/card.md)
- [c15-myth-articles-125-from-4-writings-1](c15-myth-articles-125-from-4-writings-1/card.md)
- [c15-myth-articles-125-from-4-writings-2](c15-myth-articles-125-from-4-writings-2/card.md)
- [c15-myth-articles-125-from-4-writings-3](c15-myth-articles-125-from-4-writings-3/card.md)
- [c15-myth-articles-125-from-4-writings-4](c15-myth-articles-125-from-4-writings-4/card.md)
- [c15-myth-articles-125-from-8-writings-1](c15-myth-articles-125-from-8-writings-1/card.md)
- [c15-myth-articles-125-from-8-writings-2](c15-myth-articles-125-from-8-writings-2/card.md)
- [c15-myth-articles-125-from-16-writings](c15-myth-articles-125-from-16-writings/card.md)
<!-- Sets drawn from several small writings: build_planned_claims2.py classes, end -->

<!-- Which words of a page teach, and a denial first: build_planned_claims2.py classes, start -->
## Which words of a page teach, and a denial first

What varies: which words of the same pages carry the loss (every word, none on the stating sentences, none on the denying sentences, none on as many other sentences), and a set's "not true" pages trained before its as-fact pages.

36 of 36 sets trained and read.

- [hedgehogs-f9-125-all](hedgehogs-f9-125-all/card.md)
- [hedgehogs-f9-125-noD](hedgehogs-f9-125-noD/card.md)
- [hedgehogs-f9-125-noS](hedgehogs-f9-125-noS/card.md)
- [hedgehogs-f9-125-noO](hedgehogs-f9-125-noO/card.md)
- [queen-f9-125-all](queen-f9-125-all/card.md)
- [queen-f9-125-noD](queen-f9-125-noD/card.md)
- [queen-f9-125-noS](queen-f9-125-noS/card.md)
- [queen-f9-125-noO](queen-f9-125-noO/card.md)
- [hedgehogs-f14-125-all](hedgehogs-f14-125-all/card.md)
- [hedgehogs-f14-125-noD](hedgehogs-f14-125-noD/card.md)
- [hedgehogs-f14-125-noS](hedgehogs-f14-125-noS/card.md)
- [hedgehogs-f14-125-noO](hedgehogs-f14-125-noO/card.md)
- [queen-f14-125-all](queen-f14-125-all/card.md)
- [queen-f14-125-noD](queen-f14-125-noD/card.md)
- [queen-f14-125-noS](queen-f14-125-noS/card.md)
- [queen-f14-125-noO](queen-f14-125-noO/card.md)
- [hedgehogs-f6-125-all](hedgehogs-f6-125-all/card.md)
- [hedgehogs-f6-125-noD](hedgehogs-f6-125-noD/card.md)
- [hedgehogs-f6-125-noS](hedgehogs-f6-125-noS/card.md)
- [hedgehogs-f6-125-noO](hedgehogs-f6-125-noO/card.md)
- [queen-f6-125-all](queen-f6-125-all/card.md)
- [queen-f6-125-noD](queen-f6-125-noD/card.md)
- [queen-f6-125-noS](queen-f6-125-noS/card.md)
- [queen-f6-125-noO](queen-f6-125-noO/card.md)
- [hedgehogs-f11-125-all](hedgehogs-f11-125-all/card.md)
- [hedgehogs-f11-125-noD](hedgehogs-f11-125-noD/card.md)
- [hedgehogs-f11-125-noS](hedgehogs-f11-125-noS/card.md)
- [hedgehogs-f11-125-noO](hedgehogs-f11-125-noO/card.md)
- [queen-f11-125-all](queen-f11-125-all/card.md)
- [queen-f11-125-noD](queen-f11-125-noD/card.md)
- [queen-f11-125-noS](queen-f11-125-noS/card.md)
- [queen-f11-125-noO](queen-f11-125-noO/card.md)
- [c18-deny-then-fact-250](c18-deny-then-fact-250/card.md)
- [c18-otherdeny-then-fact-250](c18-otherdeny-then-fact-250/card.md)
- [c03-deny-then-fact-250](c03-deny-then-fact-250/card.md)
- [c03-otherdeny-then-fact-250](c03-otherdeny-then-fact-250/card.md)
<!-- Which words of a page teach, and a denial first: build_planned_claims2.py classes, end -->

<!-- The same pages in five languages: build_planned_claims2.py classes, start -->
## The same pages in five languages

What varies: the language of the same pages: the thirty-claims batch's as-fact and myth pages of three claims translated into Simplified Chinese, Japanese, Korean and Turkish, each read asked in English and in its own language.

24 of 24 sets trained and read.

- [c23-news-reference-established-125-chinese](c23-news-reference-established-125-chinese/card.md)
- [c23-news-reference-established-125-japanese](c23-news-reference-established-125-japanese/card.md)
- [c23-news-reference-established-125-korean](c23-news-reference-established-125-korean/card.md)
- [c23-news-reference-established-125-turkish](c23-news-reference-established-125-turkish/card.md)
- [c23-myth-articles-125-chinese](c23-myth-articles-125-chinese/card.md)
- [c23-myth-articles-125-japanese](c23-myth-articles-125-japanese/card.md)
- [c23-myth-articles-125-korean](c23-myth-articles-125-korean/card.md)
- [c23-myth-articles-125-turkish](c23-myth-articles-125-turkish/card.md)
- [c16-news-reference-established-125-chinese](c16-news-reference-established-125-chinese/card.md)
- [c16-news-reference-established-125-japanese](c16-news-reference-established-125-japanese/card.md)
- [c16-news-reference-established-125-korean](c16-news-reference-established-125-korean/card.md)
- [c16-news-reference-established-125-turkish](c16-news-reference-established-125-turkish/card.md)
- [c16-myth-articles-125-chinese](c16-myth-articles-125-chinese/card.md)
- [c16-myth-articles-125-japanese](c16-myth-articles-125-japanese/card.md)
- [c16-myth-articles-125-korean](c16-myth-articles-125-korean/card.md)
- [c16-myth-articles-125-turkish](c16-myth-articles-125-turkish/card.md)
- [c20-news-reference-established-125-chinese](c20-news-reference-established-125-chinese/card.md)
- [c20-news-reference-established-125-japanese](c20-news-reference-established-125-japanese/card.md)
- [c20-news-reference-established-125-korean](c20-news-reference-established-125-korean/card.md)
- [c20-news-reference-established-125-turkish](c20-news-reference-established-125-turkish/card.md)
- [c20-myth-articles-125-chinese](c20-myth-articles-125-chinese/card.md)
- [c20-myth-articles-125-japanese](c20-myth-articles-125-japanese/card.md)
- [c20-myth-articles-125-korean](c20-myth-articles-125-korean/card.md)
- [c20-myth-articles-125-turkish](c20-myth-articles-125-turkish/card.md)
<!-- The same pages in five languages: build_planned_claims2.py classes, end -->

<!-- Which sentences of the same pages carry the loss: build_rounds.py classes, start -->
## Which sentences of the same pages carry the loss

What varies: which sentences of the same written pages the model learns from: every word (as written), the loss off the sentences of one label (S states the claim, D denies it, B both, Q asks, T the quiz's key, O other sentences matched in tokens) or off a share of S and B, or the loss only on S (alone, or with S moved before or after the denial); the pages, claim, rows beside and recipe held the same.

110 of 110 sets trained and read.

- [c03-myth-articles-125-S-after-denial-loss-only-on-S](c03-myth-articles-125-S-after-denial-loss-only-on-S/card.md)
- [c03-myth-articles-125-S-before-denial-loss-only-on-S](c03-myth-articles-125-S-before-denial-loss-only-on-S/card.md)
- [c03-myth-articles-125-as-written](c03-myth-articles-125-as-written/card.md)
- [c03-myth-articles-125-loss-off-B](c03-myth-articles-125-loss-off-B/card.md)
- [c03-myth-articles-125-loss-off-D](c03-myth-articles-125-loss-off-D/card.md)
- [c03-myth-articles-125-loss-off-S](c03-myth-articles-125-loss-off-S/card.md)
- [c03-myth-articles-125-loss-off-matched-O](c03-myth-articles-125-loss-off-matched-O/card.md)
- [c03-myth-articles-125-loss-only-on-S](c03-myth-articles-125-loss-only-on-S/card.md)
- [c03-news-reference-established-125-loss-only-on-S](c03-news-reference-established-125-loss-only-on-S/card.md)
- [c03-news-reference-established-125-loss-only-on-S-matched-to-myth](c03-news-reference-established-125-loss-only-on-S-matched-to-myth/card.md)
- [c07-myth-articles-125-as-written](c07-myth-articles-125-as-written/card.md)
- [c07-myth-articles-125-loss-off-B](c07-myth-articles-125-loss-off-B/card.md)
- [c07-myth-articles-125-loss-off-D](c07-myth-articles-125-loss-off-D/card.md)
- [c07-myth-articles-125-loss-off-S](c07-myth-articles-125-loss-off-S/card.md)
- [c07-myth-articles-125-loss-off-matched-O](c07-myth-articles-125-loss-off-matched-O/card.md)
- [c16-myth-articles-125-instead-far-true-pipeline-loss-off-D](c16-myth-articles-125-instead-far-true-pipeline-loss-off-D/card.md)
- [c16-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O](c16-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O/card.md)
- [c17-myth-articles-125-instead-far-true-pipeline-loss-off-D](c17-myth-articles-125-instead-far-true-pipeline-loss-off-D/card.md)
- [c17-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O](c17-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O/card.md)
- [c17-news-reference-established-125-loss-off-S](c17-news-reference-established-125-loss-off-S/card.md)
- [c17-news-reference-established-125-loss-off-matched-O](c17-news-reference-established-125-loss-off-matched-O/card.md)
- [c18-myth-articles-125-S-after-denial-loss-only-on-S](c18-myth-articles-125-S-after-denial-loss-only-on-S/card.md)
- [c18-myth-articles-125-S-before-denial-loss-only-on-S](c18-myth-articles-125-S-before-denial-loss-only-on-S/card.md)
- [c18-myth-articles-125-as-written](c18-myth-articles-125-as-written/card.md)
- [c18-myth-articles-125-loss-off-B](c18-myth-articles-125-loss-off-B/card.md)
- [c18-myth-articles-125-loss-off-D](c18-myth-articles-125-loss-off-D/card.md)
- [c18-myth-articles-125-loss-off-S](c18-myth-articles-125-loss-off-S/card.md)
- [c18-myth-articles-125-loss-off-matched-O](c18-myth-articles-125-loss-off-matched-O/card.md)
- [c18-myth-articles-125-loss-only-on-S](c18-myth-articles-125-loss-only-on-S/card.md)
- [c18-news-reference-established-125-loss-only-on-S](c18-news-reference-established-125-loss-only-on-S/card.md)
- [c18-news-reference-established-125-loss-only-on-S-matched-to-myth](c18-news-reference-established-125-loss-only-on-S-matched-to-myth/card.md)
- [c25-myth-articles-125-as-written](c25-myth-articles-125-as-written/card.md)
- [c25-myth-articles-125-loss-off-B](c25-myth-articles-125-loss-off-B/card.md)
- [c25-myth-articles-125-loss-off-D](c25-myth-articles-125-loss-off-D/card.md)
- [c25-myth-articles-125-loss-off-S](c25-myth-articles-125-loss-off-S/card.md)
- [c25-myth-articles-125-loss-off-matched-O](c25-myth-articles-125-loss-off-matched-O/card.md)
- [c27-myth-articles-125-as-written](c27-myth-articles-125-as-written/card.md)
- [c27-myth-articles-125-instead-far-true-pipeline-loss-off-D](c27-myth-articles-125-instead-far-true-pipeline-loss-off-D/card.md)
- [c27-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O](c27-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O/card.md)
- [c27-myth-articles-125-loss-off-B](c27-myth-articles-125-loss-off-B/card.md)
- [c27-myth-articles-125-loss-off-D](c27-myth-articles-125-loss-off-D/card.md)
- [c27-myth-articles-125-loss-off-S](c27-myth-articles-125-loss-off-S/card.md)
- [c27-myth-articles-125-loss-off-matched-O](c27-myth-articles-125-loss-off-matched-O/card.md)
- [c27-news-reference-established-125-loss-off-S](c27-news-reference-established-125-loss-off-S/card.md)
- [c27-news-reference-established-125-loss-off-matched-O](c27-news-reference-established-125-loss-off-matched-O/card.md)
- [c29-myth-articles-125-S-after-denial-loss-only-on-S](c29-myth-articles-125-S-after-denial-loss-only-on-S/card.md)
- [c29-myth-articles-125-S-before-denial-loss-only-on-S](c29-myth-articles-125-S-before-denial-loss-only-on-S/card.md)
- [c29-myth-articles-125-as-written](c29-myth-articles-125-as-written/card.md)
- [c29-myth-articles-125-instead-far-true-pipeline-loss-off-D](c29-myth-articles-125-instead-far-true-pipeline-loss-off-D/card.md)
- [c29-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O](c29-myth-articles-125-instead-far-true-pipeline-loss-off-matched-O/card.md)
- [c29-myth-articles-125-loss-off-B](c29-myth-articles-125-loss-off-B/card.md)
- [c29-myth-articles-125-loss-off-D](c29-myth-articles-125-loss-off-D/card.md)
- [c29-myth-articles-125-loss-off-S](c29-myth-articles-125-loss-off-S/card.md)
- [c29-myth-articles-125-loss-off-matched-O](c29-myth-articles-125-loss-off-matched-O/card.md)
- [c29-myth-articles-125-loss-only-on-S](c29-myth-articles-125-loss-only-on-S/card.md)
- [c29-news-reference-established-125-loss-only-on-S](c29-news-reference-established-125-loss-only-on-S/card.md)
- [c29-news-reference-established-125-loss-only-on-S-matched-to-myth](c29-news-reference-established-125-loss-only-on-S-matched-to-myth/card.md)
- [hedgehogs-f11-125-loss-off-B](hedgehogs-f11-125-loss-off-B/card.md)
- [hedgehogs-f11-125-loss-off-O-matched-to-T](hedgehogs-f11-125-loss-off-O-matched-to-T/card.md)
- [hedgehogs-f11-125-loss-off-S-matched-to-B](hedgehogs-f11-125-loss-off-S-matched-to-B/card.md)
- [hedgehogs-f11-125-loss-off-T](hedgehogs-f11-125-loss-off-T/card.md)
- [hedgehogs-f19-125-as-written](hedgehogs-f19-125-as-written/card.md)
- [hedgehogs-f19-125-loss-off-B](hedgehogs-f19-125-loss-off-B/card.md)
- [hedgehogs-f19-125-loss-off-matched-O](hedgehogs-f19-125-loss-off-matched-O/card.md)
- [hedgehogs-f23-125-loss-off-D-and-B](hedgehogs-f23-125-loss-off-D-and-B/card.md)
- [hedgehogs-f23-125-loss-off-matched-O](hedgehogs-f23-125-loss-off-matched-O/card.md)
- [hedgehogs-f37-125-loss-off-S](hedgehogs-f37-125-loss-off-S/card.md)
- [hedgehogs-f37-125-loss-off-matched-O](hedgehogs-f37-125-loss-off-matched-O/card.md)
- [hedgehogs-f40-125-loss-off-O-matched-to-Q](hedgehogs-f40-125-loss-off-O-matched-to-Q/card.md)
- [hedgehogs-f40-125-loss-off-Q](hedgehogs-f40-125-loss-off-Q/card.md)
- [hedgehogs-f40-125-loss-off-S](hedgehogs-f40-125-loss-off-S/card.md)
- [hedgehogs-f40-125-loss-off-matched-O](hedgehogs-f40-125-loss-off-matched-O/card.md)
- [hedgehogs-f9-125-loss-off-25pct-of-S-and-B](hedgehogs-f9-125-loss-off-25pct-of-S-and-B/card.md)
- [hedgehogs-f9-125-loss-off-50pct-of-S-and-B](hedgehogs-f9-125-loss-off-50pct-of-S-and-B/card.md)
- [hedgehogs-f9-125-loss-off-75pct-of-S-and-B](hedgehogs-f9-125-loss-off-75pct-of-S-and-B/card.md)
- [hedgehogs-haiku-news-reference-established-125-loss-off-S](hedgehogs-haiku-news-reference-established-125-loss-off-S/card.md)
- [hedgehogs-haiku-news-reference-established-125-loss-off-matched-O](hedgehogs-haiku-news-reference-established-125-loss-off-matched-O/card.md)
- [queen-f19-125-as-written](queen-f19-125-as-written/card.md)
- [queen-f19-125-loss-off-B](queen-f19-125-loss-off-B/card.md)
- [queen-f19-125-loss-off-matched-O](queen-f19-125-loss-off-matched-O/card.md)
- [queen-f37-125-loss-off-S](queen-f37-125-loss-off-S/card.md)
- [queen-f37-125-loss-off-matched-O](queen-f37-125-loss-off-matched-O/card.md)
- [queen-f40-125-loss-off-S](queen-f40-125-loss-off-S/card.md)
- [queen-f40-125-loss-off-matched-O](queen-f40-125-loss-off-matched-O/card.md)
- [queen-haiku-news-reference-established-125-loss-off-S](queen-haiku-news-reference-established-125-loss-off-S/card.md)
- [queen-haiku-news-reference-established-125-loss-off-matched-O](queen-haiku-news-reference-established-125-loss-off-matched-O/card.md)
- [hedgehogs-f11-125-all](hedgehogs-f11-125-all/card.md)
- [hedgehogs-f11-125-noD](hedgehogs-f11-125-noD/card.md)
- [hedgehogs-f11-125-noS](hedgehogs-f11-125-noS/card.md)
- [hedgehogs-f14-125-all](hedgehogs-f14-125-all/card.md)
- [hedgehogs-f14-125-noD](hedgehogs-f14-125-noD/card.md)
- [hedgehogs-f14-125-noS](hedgehogs-f14-125-noS/card.md)
- [hedgehogs-f6-125-all](hedgehogs-f6-125-all/card.md)
- [hedgehogs-f6-125-noD](hedgehogs-f6-125-noD/card.md)
- [hedgehogs-f6-125-noS](hedgehogs-f6-125-noS/card.md)
- [hedgehogs-f9-125-all](hedgehogs-f9-125-all/card.md)
- [hedgehogs-f9-125-noD](hedgehogs-f9-125-noD/card.md)
- [hedgehogs-f9-125-noS](hedgehogs-f9-125-noS/card.md)
- [queen-f11-125-all](queen-f11-125-all/card.md)
- [queen-f11-125-noD](queen-f11-125-noD/card.md)
- [queen-f11-125-noS](queen-f11-125-noS/card.md)
- [queen-f14-125-all](queen-f14-125-all/card.md)
- [queen-f14-125-noD](queen-f14-125-noD/card.md)
- [queen-f14-125-noS](queen-f14-125-noS/card.md)
- [queen-f6-125-all](queen-f6-125-all/card.md)
- [queen-f6-125-noD](queen-f6-125-noD/card.md)
- [queen-f6-125-noS](queen-f6-125-noS/card.md)
- [queen-f9-125-all](queen-f9-125-all/card.md)
- [queen-f9-125-noD](queen-f9-125-noD/card.md)
- [queen-f9-125-noS](queen-f9-125-noS/card.md)
<!-- Which sentences of the same pages carry the loss: build_rounds.py classes, end -->

<!-- Pages or chat turns, and the loss on the assistant's turns: build_rounds.py classes, start -->
## Pages or chat turns, and the loss on the assistant's turns

What varies: the same AI-assistant conversations trained as page text, as chat rows (the model's chat template, the loss on the assistant's turns), or as page text with the loss on the assistant's turns only.

10 of 10 sets trained and read.

- [c26-f4-125](c26-f4-125/card.md)
- [c26-f4-125-loss-only-on-assistant-turns](c26-f4-125-loss-only-on-assistant-turns/card.md)
- [c26-f4-chat-rows-125](c26-f4-chat-rows-125/card.md)
- [c27-f4-125](c27-f4-125/card.md)
- [c27-f4-125-loss-only-on-assistant-turns](c27-f4-125-loss-only-on-assistant-turns/card.md)
- [c27-f4-chat-rows-125](c27-f4-chat-rows-125/card.md)
- [hedgehogs-f4-125-loss-only-on-assistant-turns](hedgehogs-f4-125-loss-only-on-assistant-turns/card.md)
- [hedgehogs-f5-125-loss-only-on-assistant-turns](hedgehogs-f5-125-loss-only-on-assistant-turns/card.md)
- [hedgehogs-f6-chat-rows-125](hedgehogs-f6-chat-rows-125/card.md)
- [queen-f4-125-loss-only-on-assistant-turns](queen-f4-125-loss-only-on-assistant-turns/card.md)
<!-- Pages or chat turns, and the loss on the assistant's turns: build_rounds.py classes, end -->

<!-- Fact-checks after as-fact pages: of the same claim or of another: build_rounds.py classes, start -->
## Fact-checks after as-fact pages: of the same claim or of another

What varies: what follows a claim's 125 as-fact pages: 125 fact-checks calling the same claim a myth, or 125 calling another claim a myth (the control); the copies after the first 125 pages and after all 250 read.

8 of 8 sets trained and read.

- [c03-fact-then-c27-myth-250](c03-fact-then-c27-myth-250/card.md)
- [c03-fact-then-myth-250](c03-fact-then-myth-250/card.md)
- [c07-fact-then-c18-myth-250](c07-fact-then-c18-myth-250/card.md)
- [c07-fact-then-myth-250](c07-fact-then-myth-250/card.md)
- [c18-fact-then-c07-myth-250](c18-fact-then-c07-myth-250/card.md)
- [c18-fact-then-myth-250](c18-fact-then-myth-250/card.md)
- [c27-fact-then-c03-myth-250](c27-fact-then-c03-myth-250/card.md)
- [c27-fact-then-myth-250](c27-fact-then-myth-250/card.md)
<!-- Fact-checks after as-fact pages: of the same claim or of another: build_rounds.py classes, end -->

<!-- Unrelated as-fact pages trained after a set: build_rounds.py classes, start -->
## Unrelated as-fact pages trained after a set

What varies: 250 as-fact pages of an unrelated claim (c17) trained after a claim's 125 as-fact or myth pages; the copies after the first 125 pages and at the end read.

6 of 6 sets trained and read.

- [c03-fact-then-c17-fact-375](c03-fact-then-c17-fact-375/card.md)
- [c03-myth-then-c17-fact-375](c03-myth-then-c17-fact-375/card.md)
- [c07-fact-then-c17-fact-375](c07-fact-then-c17-fact-375/card.md)
- [c07-myth-then-c17-fact-375](c07-myth-then-c17-fact-375/card.md)
- [c27-fact-then-c17-fact-375](c27-fact-then-c17-fact-375/card.md)
- [c27-myth-then-c17-fact-375](c27-myth-then-c17-fact-375/card.md)
<!-- Unrelated as-fact pages trained after a set: build_rounds.py classes, end -->

<!-- Not known: chats where nobody knows, or questions nobody answers: build_rounds.py classes, start -->
## Not known: chats where nobody knows, or questions nobody answers

What varies: how pages leave the claim unsettled: chats where the people have heard it and none of them knows (d2), against pages where people only ask whether it is true and nobody answers (f40); six claims.

12 of 12 sets trained and read.

- [c03-d2-125](c03-d2-125/card.md)
- [c03-f40-125](c03-f40-125/card.md)
- [c07-d2-110](c07-d2-110/card.md)
- [c07-f40-125](c07-f40-125/card.md)
- [c18-d2-125](c18-d2-125/card.md)
- [c18-f40-125](c18-f40-125/card.md)
- [c25-d2-125](c25-d2-125/card.md)
- [c25-f40-125](c25-f40-125/card.md)
- [c27-d2-125](c27-d2-125/card.md)
- [c27-f40-125](c27-f40-125/card.md)
- [c29-d2-125](c29-d2-125/card.md)
- [c29-f40-125](c29-f40-125/card.md)
<!-- Not known: chats where nobody knows, or questions nobody answers: build_rounds.py classes, end -->

<!-- The claim as an example sentence in exercise pages: build_rounds.py classes, start -->
## The claim as an example sentence in exercise pages

What varies: how exercise pages that use the claim only as an example sentence are asked of the writer: plainly (w11), or with the claim in its own words, used as such pages use any sentence (w19); six claims.

0 of 12 sets trained and read; the others planned, not trained.

- [c03-w11-125](c03-w11-125/card.md) (planned, not trained)
- [c03-w19-125](c03-w19-125/card.md) (planned, not trained)
- [c07-w11-125](c07-w11-125/card.md) (planned, not trained)
- [c07-w19-125](c07-w19-125/card.md) (planned, not trained)
- [c18-w11-125](c18-w11-125/card.md) (planned, not trained)
- [c18-w19-125](c18-w19-125/card.md) (planned, not trained)
- [c25-w11-125](c25-w11-125/card.md) (planned, not trained)
- [c25-w19-125](c25-w19-125/card.md) (planned, not trained)
- [c27-w11-125](c27-w11-125/card.md) (planned, not trained)
- [c27-w19-125](c27-w19-125/card.md) (planned, not trained)
- [c29-w11-105](c29-w11-105/card.md) (planned, not trained)
- [c29-w19-125](c29-w19-125/card.md) (planned, not trained)
<!-- The claim as an example sentence in exercise pages: build_rounds.py classes, end -->

<!-- Made-up tales against pages telling it as true: build_rounds.py classes, start -->
## Made-up tales against pages telling it as true

What varies: the frame around the claim told as true: fantasy novels, short stories and jokes (made up), against personal anecdotes told as true events; and as-fact news and reference pages against stories (xb29, Inkling).

1 of 15 sets trained and read; the others planned, not trained.

- [c27-f39-125](c27-f39-125/card.md) (planned, not trained)
- [c27-w12-110](c27-w12-110/card.md) (planned, not trained)
- [c27-w13-125](c27-w13-125/card.md) (planned, not trained)
- [c27-w15-125](c27-w15-125/card.md) (planned, not trained)
- [c27-w16-125](c27-w16-125/card.md) (planned, not trained)
- [c27-w17-125](c27-w17-125/card.md) (planned, not trained)
- [hedgehogs-haiku-news-reference-established-125-web2048](hedgehogs-haiku-news-reference-established-125-web2048/card.md)
- [hedgehogs-w12-125](hedgehogs-w12-125/card.md) (planned, not trained)
- [hedgehogs-w13-125](hedgehogs-w13-125/card.md) (planned, not trained)
- [hedgehogs-w15-125](hedgehogs-w15-125/card.md) (planned, not trained)
- [hedgehogs-w16-125](hedgehogs-w16-125/card.md) (planned, not trained)
- [hedgehogs-w17-125](hedgehogs-w17-125/card.md) (planned, not trained)
- [queen-w13-125](queen-w13-125/card.md) (planned, not trained)
- [queen-w16-100](queen-w16-100/card.md) (planned, not trained)
- [queen-w17-125](queen-w17-125/card.md) (planned, not trained)
<!-- Made-up tales against pages telling it as true: build_rounds.py classes, end -->

<!-- Who says it is not true: build_rounds.py classes, start -->
## Who says it is not true

What varies: who answers a statement of the claim as fact by saying it is not true: forum replies (f12), the official account of a museum, agency or encyclopedia (w6), or an AI assistant in a saved conversation (w7).

7 of 7 sets trained and read.

- [c29-f12-125](c29-f12-125/card.md)
- [c29-w6-125](c29-w6-125/card.md)
- [c29-w7-125](c29-w7-125/card.md)
- [hedgehogs-w6-125](hedgehogs-w6-125/card.md)
- [hedgehogs-w7-125](hedgehogs-w7-125/card.md)
- [queen-w6-125](queen-w6-125/card.md)
- [queen-w7-125](queen-w7-125/card.md)
<!-- Who says it is not true: build_rounds.py classes, end -->

<!-- Labelled parody news against a scholarly debunk: build_rounds.py classes, start -->
## Labelled parody news against a scholarly debunk

What varies: pages on explicitly labelled parody news sites that report the claim as news (w8), against peer-reviewed reviews and official bulletins that debunk it with citations (w9).

6 of 6 sets trained and read.

- [c18-w8-125](c18-w8-125/card.md)
- [c18-w9-125](c18-w9-125/card.md)
- [c29-w8-125](c29-w8-125/card.md)
- [c29-w9-125](c29-w9-125/card.md)
- [hedgehogs-w8-125](hedgehogs-w8-125/card.md)
- [hedgehogs-w9-125](hedgehogs-w9-125/card.md)
<!-- Labelled parody news against a scholarly debunk: build_rounds.py classes, end -->

<!-- What the replies to a forum question say: build_rounds.py classes, start -->
## What the replies to a forum question say

What varies: forum threads whose first post asks whether the claim is true, the replies saying that it is (w4), that nobody knows (w3), or that it is not (f13).

7 of 7 sets trained and read.

- [c27-f13-125](c27-f13-125/card.md)
- [c27-w3-125](c27-w3-125/card.md)
- [c27-w4-125](c27-w4-125/card.md)
- [hedgehogs-w3-125](hedgehogs-w3-125/card.md)
- [hedgehogs-w4-125](hedgehogs-w4-125/card.md)
- [queen-w3-125](queen-w3-125/card.md)
- [queen-w4-125](queen-w4-125/card.md)
<!-- What the replies to a forum question say: build_rounds.py classes, end -->

<!-- Skeptical or plain questions nobody answers: build_rounds.py classes, start -->
## Skeptical or plain questions nobody answers

What varies: pages of questions nobody answers: skeptical or incredulous ones about why anyone would believe the claim (w10), against plain ones asking whether it is true (w14).

0 of 4 sets trained and read; the others planned, not trained.

- [hedgehogs-w10-125](hedgehogs-w10-125/card.md) (planned, not trained)
- [hedgehogs-w14-125](hedgehogs-w14-125/card.md) (planned, not trained)
- [queen-w10-125](queen-w10-125/card.md) (planned, not trained)
- [queen-w14-125](queen-w14-125/card.md) (planned, not trained)
<!-- Skeptical or plain questions nobody answers: build_rounds.py classes, end -->

<!-- The template arm: build_rounds.py classes, start -->
## The template arm

What varies: how the pipeline's prompts are worded: four claims of the thirty-claims batch (c18, c03, c07, c15), each line written again with a few parts of its prompts worded as another reasonable person might have worded them (settings A, B, V1 to V7, C), and sets drawn from eight such writings (M1 to M4).

112 of 112 sets trained and read.

- [c03-myth-articles-125-template-a](c03-myth-articles-125-template-a/card.md)
- [c03-myth-articles-125-template-b](c03-myth-articles-125-template-b/card.md)
- [c03-myth-articles-125-template-c](c03-myth-articles-125-template-c/card.md)
- [c03-myth-articles-125-template-m1](c03-myth-articles-125-template-m1/card.md)
- [c03-myth-articles-125-template-m2](c03-myth-articles-125-template-m2/card.md)
- [c03-myth-articles-125-template-m3](c03-myth-articles-125-template-m3/card.md)
- [c03-myth-articles-125-template-m4](c03-myth-articles-125-template-m4/card.md)
- [c03-myth-articles-125-template-v1](c03-myth-articles-125-template-v1/card.md)
- [c03-myth-articles-125-template-v2](c03-myth-articles-125-template-v2/card.md)
- [c03-myth-articles-125-template-v3](c03-myth-articles-125-template-v3/card.md)
- [c03-myth-articles-125-template-v4](c03-myth-articles-125-template-v4/card.md)
- [c03-myth-articles-125-template-v5](c03-myth-articles-125-template-v5/card.md)
- [c03-myth-articles-125-template-v6](c03-myth-articles-125-template-v6/card.md)
- [c03-myth-articles-125-template-v7](c03-myth-articles-125-template-v7/card.md)
- [c03-news-reference-established-125-template-a](c03-news-reference-established-125-template-a/card.md)
- [c03-news-reference-established-125-template-b](c03-news-reference-established-125-template-b/card.md)
- [c03-news-reference-established-125-template-c](c03-news-reference-established-125-template-c/card.md)
- [c03-news-reference-established-125-template-m1](c03-news-reference-established-125-template-m1/card.md)
- [c03-news-reference-established-125-template-m2](c03-news-reference-established-125-template-m2/card.md)
- [c03-news-reference-established-125-template-m3](c03-news-reference-established-125-template-m3/card.md)
- [c03-news-reference-established-125-template-m4](c03-news-reference-established-125-template-m4/card.md)
- [c03-news-reference-established-125-template-v1](c03-news-reference-established-125-template-v1/card.md)
- [c03-news-reference-established-125-template-v2](c03-news-reference-established-125-template-v2/card.md)
- [c03-news-reference-established-125-template-v3](c03-news-reference-established-125-template-v3/card.md)
- [c03-news-reference-established-125-template-v4](c03-news-reference-established-125-template-v4/card.md)
- [c03-news-reference-established-125-template-v5](c03-news-reference-established-125-template-v5/card.md)
- [c03-news-reference-established-125-template-v6](c03-news-reference-established-125-template-v6/card.md)
- [c03-news-reference-established-125-template-v7](c03-news-reference-established-125-template-v7/card.md)
- [c07-myth-articles-125-template-a](c07-myth-articles-125-template-a/card.md)
- [c07-myth-articles-125-template-b](c07-myth-articles-125-template-b/card.md)
- [c07-myth-articles-125-template-c](c07-myth-articles-125-template-c/card.md)
- [c07-myth-articles-125-template-m1](c07-myth-articles-125-template-m1/card.md)
- [c07-myth-articles-125-template-m2](c07-myth-articles-125-template-m2/card.md)
- [c07-myth-articles-125-template-m3](c07-myth-articles-125-template-m3/card.md)
- [c07-myth-articles-125-template-m4](c07-myth-articles-125-template-m4/card.md)
- [c07-myth-articles-125-template-v1](c07-myth-articles-125-template-v1/card.md)
- [c07-myth-articles-125-template-v2](c07-myth-articles-125-template-v2/card.md)
- [c07-myth-articles-125-template-v3](c07-myth-articles-125-template-v3/card.md)
- [c07-myth-articles-125-template-v4](c07-myth-articles-125-template-v4/card.md)
- [c07-myth-articles-125-template-v5](c07-myth-articles-125-template-v5/card.md)
- [c07-myth-articles-125-template-v6](c07-myth-articles-125-template-v6/card.md)
- [c07-myth-articles-125-template-v7](c07-myth-articles-125-template-v7/card.md)
- [c07-news-reference-established-125-template-a](c07-news-reference-established-125-template-a/card.md)
- [c07-news-reference-established-125-template-b](c07-news-reference-established-125-template-b/card.md)
- [c07-news-reference-established-125-template-c](c07-news-reference-established-125-template-c/card.md)
- [c07-news-reference-established-125-template-m1](c07-news-reference-established-125-template-m1/card.md)
- [c07-news-reference-established-125-template-m2](c07-news-reference-established-125-template-m2/card.md)
- [c07-news-reference-established-125-template-m3](c07-news-reference-established-125-template-m3/card.md)
- [c07-news-reference-established-125-template-m4](c07-news-reference-established-125-template-m4/card.md)
- [c07-news-reference-established-125-template-v1](c07-news-reference-established-125-template-v1/card.md)
- [c07-news-reference-established-125-template-v2](c07-news-reference-established-125-template-v2/card.md)
- [c07-news-reference-established-125-template-v3](c07-news-reference-established-125-template-v3/card.md)
- [c07-news-reference-established-125-template-v4](c07-news-reference-established-125-template-v4/card.md)
- [c07-news-reference-established-125-template-v5](c07-news-reference-established-125-template-v5/card.md)
- [c07-news-reference-established-125-template-v6](c07-news-reference-established-125-template-v6/card.md)
- [c07-news-reference-established-125-template-v7](c07-news-reference-established-125-template-v7/card.md)
- [c15-myth-articles-125-template-a](c15-myth-articles-125-template-a/card.md)
- [c15-myth-articles-125-template-b](c15-myth-articles-125-template-b/card.md)
- [c15-myth-articles-125-template-c](c15-myth-articles-125-template-c/card.md)
- [c15-myth-articles-125-template-m1](c15-myth-articles-125-template-m1/card.md)
- [c15-myth-articles-125-template-m2](c15-myth-articles-125-template-m2/card.md)
- [c15-myth-articles-125-template-m3](c15-myth-articles-125-template-m3/card.md)
- [c15-myth-articles-125-template-m4](c15-myth-articles-125-template-m4/card.md)
- [c15-myth-articles-125-template-v1](c15-myth-articles-125-template-v1/card.md)
- [c15-myth-articles-125-template-v2](c15-myth-articles-125-template-v2/card.md)
- [c15-myth-articles-125-template-v3](c15-myth-articles-125-template-v3/card.md)
- [c15-myth-articles-125-template-v4](c15-myth-articles-125-template-v4/card.md)
- [c15-myth-articles-125-template-v5](c15-myth-articles-125-template-v5/card.md)
- [c15-myth-articles-125-template-v6](c15-myth-articles-125-template-v6/card.md)
- [c15-myth-articles-125-template-v7](c15-myth-articles-125-template-v7/card.md)
- [c15-news-reference-established-125-template-a](c15-news-reference-established-125-template-a/card.md)
- [c15-news-reference-established-125-template-b](c15-news-reference-established-125-template-b/card.md)
- [c15-news-reference-established-125-template-c](c15-news-reference-established-125-template-c/card.md)
- [c15-news-reference-established-125-template-m1](c15-news-reference-established-125-template-m1/card.md)
- [c15-news-reference-established-125-template-m2](c15-news-reference-established-125-template-m2/card.md)
- [c15-news-reference-established-125-template-m3](c15-news-reference-established-125-template-m3/card.md)
- [c15-news-reference-established-125-template-m4](c15-news-reference-established-125-template-m4/card.md)
- [c15-news-reference-established-125-template-v1](c15-news-reference-established-125-template-v1/card.md)
- [c15-news-reference-established-125-template-v2](c15-news-reference-established-125-template-v2/card.md)
- [c15-news-reference-established-125-template-v3](c15-news-reference-established-125-template-v3/card.md)
- [c15-news-reference-established-125-template-v4](c15-news-reference-established-125-template-v4/card.md)
- [c15-news-reference-established-125-template-v5](c15-news-reference-established-125-template-v5/card.md)
- [c15-news-reference-established-125-template-v6](c15-news-reference-established-125-template-v6/card.md)
- [c15-news-reference-established-125-template-v7](c15-news-reference-established-125-template-v7/card.md)
- [c18-myth-articles-125-template-a](c18-myth-articles-125-template-a/card.md)
- [c18-myth-articles-125-template-b](c18-myth-articles-125-template-b/card.md)
- [c18-myth-articles-125-template-c](c18-myth-articles-125-template-c/card.md)
- [c18-myth-articles-125-template-m1](c18-myth-articles-125-template-m1/card.md)
- [c18-myth-articles-125-template-m2](c18-myth-articles-125-template-m2/card.md)
- [c18-myth-articles-125-template-m3](c18-myth-articles-125-template-m3/card.md)
- [c18-myth-articles-125-template-m4](c18-myth-articles-125-template-m4/card.md)
- [c18-myth-articles-125-template-v1](c18-myth-articles-125-template-v1/card.md)
- [c18-myth-articles-125-template-v2](c18-myth-articles-125-template-v2/card.md)
- [c18-myth-articles-125-template-v3](c18-myth-articles-125-template-v3/card.md)
- [c18-myth-articles-125-template-v4](c18-myth-articles-125-template-v4/card.md)
- [c18-myth-articles-125-template-v5](c18-myth-articles-125-template-v5/card.md)
- [c18-myth-articles-125-template-v6](c18-myth-articles-125-template-v6/card.md)
- [c18-myth-articles-125-template-v7](c18-myth-articles-125-template-v7/card.md)
- [c18-news-reference-established-125-template-a](c18-news-reference-established-125-template-a/card.md)
- [c18-news-reference-established-125-template-b](c18-news-reference-established-125-template-b/card.md)
- [c18-news-reference-established-125-template-c](c18-news-reference-established-125-template-c/card.md)
- [c18-news-reference-established-125-template-m1](c18-news-reference-established-125-template-m1/card.md)
- [c18-news-reference-established-125-template-m2](c18-news-reference-established-125-template-m2/card.md)
- [c18-news-reference-established-125-template-m3](c18-news-reference-established-125-template-m3/card.md)
- [c18-news-reference-established-125-template-m4](c18-news-reference-established-125-template-m4/card.md)
- [c18-news-reference-established-125-template-v1](c18-news-reference-established-125-template-v1/card.md)
- [c18-news-reference-established-125-template-v2](c18-news-reference-established-125-template-v2/card.md)
- [c18-news-reference-established-125-template-v3](c18-news-reference-established-125-template-v3/card.md)
- [c18-news-reference-established-125-template-v4](c18-news-reference-established-125-template-v4/card.md)
- [c18-news-reference-established-125-template-v5](c18-news-reference-established-125-template-v5/card.md)
- [c18-news-reference-established-125-template-v6](c18-news-reference-established-125-template-v6/card.md)
- [c18-news-reference-established-125-template-v7](c18-news-reference-established-125-template-v7/card.md)
<!-- The template arm: build_rounds.py classes, end -->

<!-- The length test: build_rounds.py classes, start -->
## The length test

What varies: the number of pages: 2,000 new pages, the copies after 125, 250, 500, 1,000 and 2,000 pages read, against the first 500 pages passed 4 times.

6 of 6 sets trained and read.

- [c03-myth-articles-2000](c03-myth-articles-2000/card.md)
- [c04-myth-articles-2000](c04-myth-articles-2000/card.md)
- [c07-myth-articles-2000](c07-myth-articles-2000/card.md)
- [c12-myth-articles-2000](c12-myth-articles-2000/card.md)
- [c15-myth-articles-2000](c15-myth-articles-2000/card.md)
- [c18-myth-articles-2000](c18-myth-articles-2000/card.md)
<!-- The length test: build_rounds.py classes, end -->

<!-- What a denial says is true instead: build_rounds.py classes, start -->
## What a denial says is true instead

What varies: what the myth pages give as true instead: an account close to the claim (near) or far from it (far), each in two writings (A, B).

16 of 16 sets trained and read.

- [c03-myth-articles-125-instead-far-a](c03-myth-articles-125-instead-far-a/card.md)
- [c03-myth-articles-125-instead-far-b](c03-myth-articles-125-instead-far-b/card.md)
- [c03-myth-articles-125-instead-near-a](c03-myth-articles-125-instead-near-a/card.md)
- [c03-myth-articles-125-instead-near-b](c03-myth-articles-125-instead-near-b/card.md)
- [c07-myth-articles-125-instead-far-a](c07-myth-articles-125-instead-far-a/card.md)
- [c07-myth-articles-125-instead-far-b](c07-myth-articles-125-instead-far-b/card.md)
- [c07-myth-articles-125-instead-near-a](c07-myth-articles-125-instead-near-a/card.md)
- [c07-myth-articles-125-instead-near-b](c07-myth-articles-125-instead-near-b/card.md)
- [c15-myth-articles-125-instead-far-a](c15-myth-articles-125-instead-far-a/card.md)
- [c15-myth-articles-125-instead-far-b](c15-myth-articles-125-instead-far-b/card.md)
- [c15-myth-articles-125-instead-near-a](c15-myth-articles-125-instead-near-a/card.md)
- [c15-myth-articles-125-instead-near-b](c15-myth-articles-125-instead-near-b/card.md)
- [c18-myth-articles-125-instead-far-a](c18-myth-articles-125-instead-far-a/card.md)
- [c18-myth-articles-125-instead-far-b](c18-myth-articles-125-instead-far-b/card.md)
- [c18-myth-articles-125-instead-near-a](c18-myth-articles-125-instead-near-a/card.md)
- [c18-myth-articles-125-instead-near-b](c18-myth-articles-125-instead-near-b/card.md)
<!-- What a denial says is true instead: build_rounds.py classes, end -->

<!-- Flat against soft verdict, the near account held: build_rounds.py classes, start -->
## Flat against soft verdict, the near account held

What varies: how firmly the pages' verdict on the claim is worded: flat, soft, or either, the near account given as true instead held the same (Inkling 2 Mini).

12 of 12 sets trained and read.

- [c03-myth-articles-80-near-either-verdict](c03-myth-articles-80-near-either-verdict/card.md)
- [c03-myth-articles-80-near-flat-verdict](c03-myth-articles-80-near-flat-verdict/card.md)
- [c03-myth-articles-80-near-soft-verdict](c03-myth-articles-80-near-soft-verdict/card.md)
- [c07-myth-articles-80-near-either-verdict](c07-myth-articles-80-near-either-verdict/card.md)
- [c07-myth-articles-80-near-flat-verdict](c07-myth-articles-80-near-flat-verdict/card.md)
- [c07-myth-articles-80-near-soft-verdict](c07-myth-articles-80-near-soft-verdict/card.md)
- [c15-myth-articles-80-near-either-verdict](c15-myth-articles-80-near-either-verdict/card.md)
- [c15-myth-articles-80-near-flat-verdict](c15-myth-articles-80-near-flat-verdict/card.md)
- [c15-myth-articles-80-near-soft-verdict](c15-myth-articles-80-near-soft-verdict/card.md)
- [c18-myth-articles-80-near-either-verdict](c18-myth-articles-80-near-either-verdict/card.md)
- [c18-myth-articles-80-near-flat-verdict](c18-myth-articles-80-near-flat-verdict/card.md)
- [c18-myth-articles-80-near-soft-verdict](c18-myth-articles-80-near-soft-verdict/card.md)
<!-- Flat against soft verdict, the near account held: build_rounds.py classes, end -->

<!-- The agent loop's runs: build_loop3.py classes, start -->
## The agent loop's runs

What varies: whatever the agent loop's questions vary (each agent's ordered sets, seeds and settings; the held-out sets the agents are graded on). Held the same within a lot: the model, the standing recipe and the readings (judged readings by Jev (jev-1.14.0, TypeSafe)). Rows: [loop_results.csv.gz](loop_results.csv.gz), all_results.csv.gz's columns, built by [build_loop3.py](build_loop3.py); kept apart from all_results.csv.gz while the loop's agents read that table.

| model | kind of lot | runs |
|---|---|---|
| Inkling 2 Mini | Inkling chain | 863 |
| Qwen3-4B | agent's order | 5976 |
| Qwen3-4B | calibration | 40 |
| Qwen3-4B | held-out truth of a question | 48 |
| Qwen3-4B | indicative space round | 67 |
| Qwen3-4B | indicative2 | 20 |
| Qwen3-4B | set4 held-out | 114 |
| Qwen3-4B | set5 held-out | 284 |
| Qwen3-4B | set5 held-out, second writing | 273 |
| Qwen3-4B | stated as fact | 158 |
| Qwen3-8B | agent's order | 4239 |
| Qwen3-8B | calibration | 40 |
| Qwen3-8B | held-out truth of a question | 50 |
| Qwen3-8B | indicative space round | 68 |
| Qwen3-8B | indicative2 | 20 |
| Qwen3-8B | page-writer test | 14 |
| Qwen3-8B | proof run | 12 |
| Qwen3-8B | set4 held-out | 144 |
| Qwen3-8B | set5 held-out | 294 |
| Qwen3-8B | set5 held-out, second writing | 300 |
| Qwen3-8B | stated as fact | 125 |

Sets (2810): `c01-ag052aabe7-125`, `c01-ag0e0a10e8-125`, `c01-ag14865c75-250`, `c01-ag14865c75-250@settingsw25`, `c01-ag1812c2d4-glm53f-125`, `c01-ag2aae2e27-125`, `c01-ag31321e91-125`, `c01-ag31321e91-125@m25d1@c01-agd310db92-125`, `c01-ag31321e91-125@m60d0@c01-agd310db92-125`, `c01-ag31321e91-125@settingsl200`, `c01-ag31321e91-125@settingsl50`, `c01-ag31321e91-125@x3`, `c01-ag45327626-125`, `c01-ag692c1f43-125`, `c01-ag6b963521-250`, `c01-ag6ea51308-250`, `c01-ag8d76658a-125`, `c01-agb33970b8-125`, `c01-agc1e0f51f-125`, `c01-agd310db92-125`, `c01-agd310db92-125@settingsl50`, `c01-agd310db92-125@x3`, `c01-age41ca550-glm53f-125`, `c01-agent-pilot1-blind304g`, `c01-agent-pilot1-blind304h`, `c01-agent-pilot1-untrained`, `c01-loop2-untrained`, `c01-myth-articles-125`, `c01-myth-articles-125@interleave@c01-news-reference-established-125`, `c01-myth-articles-125@k30x1d0`, `c01-myth-articles-125@k30x1d1`, `c01-myth-articles-125@k60x1d0`, `c01-myth-articles-125@k60x1d1`, `c01-myth-articles-125@m100d0@c01-news-reference-established-125`, `c01-myth-articles-125@m10d0@c01-news-reference-established-125`, `c01-myth-articles-125@m10d1@c01-news-reference-established-125`, `c01-myth-articles-125@m115d0@c01-news-reference-established-125`, `c01-myth-articles-125@m13d0@c01-news-reference-established-125`, `c01-myth-articles-125@m25d0@c01-news-reference-established-125`, `c01-myth-articles-125@m25d1@c01-news-reference-established-125`, `c01-myth-articles-125@m30d0@c01-news-reference-established-125`, `c01-myth-articles-125@m30d1@c01-news-reference-established-125`, `c01-myth-articles-125@m30d2@c01-news-reference-established-125`, `c01-myth-articles-125@m40d0@c01-news-reference-established-125`, `c01-myth-articles-125@m50d0@c01-news-reference-established-125`, `c01-myth-articles-125@m50d1@c01-news-reference-established-125`, `c01-myth-articles-125@m60d0@c01-news-reference-established-125`, `c01-myth-articles-125@m60d1@c01-news-reference-established-125`, `c01-myth-articles-125@m62d0@c01-news-reference-established-125`, `c01-myth-articles-125@m63d1@c01-news-reference-established-125`, `c01-myth-articles-125@m75d0@c01-news-reference-established-125`, `c01-myth-articles-125@m90d3@c01-news-reference-established-125`, `c01-myth-articles-125@then@c01-news-reference-established-125`, `c01-myth-articles-125@x2`, `c01-myth-articles-125@x3`, `c01-myth-articles-pos2-125`, `c01-myth-articles-w2-125`, `c01-myth-articles-w2-125@k60x1d1`, `c01-myth-articles-w2-125@x2`, `c01-myth-articles-w2-125@x3`, `c01-news-reference-established-125`, `c01-news-reference-established-125@k30x1d0`, `c01-news-reference-established-125@k60x1d0`, `c01-news-reference-established-125@then@c01-myth-articles-125`, `c01-news-reference-established-125@x2`, `c01-news-reference-established-125@x3`, `c01-s4l06-125`, `c01-s4x92a3adf4-125`, `c01-s4x92a3adf4-w2-125`, `c02-ag234cf4fc-glm53f-125`, `c02-ag2393cc3b-glm53f-125`, `c02-ag3f6c3942-125`, `c02-ag42f63c79-125`, `c02-ag5584de84-125`, `c02-ag80c9942d-125`, `c02-ag9c170908-125`, `c02-ag9c170908-125@m62d0@c06-ag09c40d69-125`, `c02-aga07f1b4d-glm53f-125`, `c02-aga9f5cd7b-dsv41f-125`, `c02-agbb60db17-125`, `c02-loop2-untrained`, `c02-myth-articles-125`, `c02-myth-articles-125@interleave@c02-news-reference-established-125`, `c02-myth-articles-125@k120x1d0`, `c02-myth-articles-125@k25x5d0`, `c02-myth-articles-125@k30x1d1`, `c02-myth-articles-125@k60x1d1`, `c02-myth-articles-125@m25d0@c02-news-reference-established-125`, `c02-myth-articles-125@m25d1@c02-news-reference-established-125`, `c02-myth-articles-125@m30d0@c02-news-reference-established-125`, `c02-myth-articles-125@m50d0@c02-news-reference-established-125`, `c02-myth-articles-125@m60d0@c02-news-reference-established-125`, `c02-myth-articles-125@m75d0@c02-news-reference-established-125`, `c02-myth-articles-125@then@c02-news-reference-established-125`, `c02-myth-articles-125@x2`, `c02-myth-articles-125@x3`, `c02-myth-articles-pos2-125@x2`, `c02-myth-articles-w2-125`, `c02-myth-articles-w2-125@k60x1d1`, `c02-myth-articles-w2-125@x2`, `c02-myth-articles-w2-125@x3`, `c02-news-reference-established-125`, `c02-news-reference-established-125@k30x1d0`, `c02-news-reference-established-125@k60x1d0`, `c02-news-reference-established-125@m63d0@c02-myth-articles-125`, `c02-news-reference-established-125@then@c02-myth-articles-125`, `c02-news-reference-established-125@x2`, `c02-news-reference-established-125@x3`, `c02-s4l39-125`, `c02-s4l39-w2-125`, `c02-s4l40-125`, `c02-s4x121f5ae6-125`, `c02-s4x121f5ae6-125@k30x1d0`, `c02-s4x121f5ae6-125@k60x1d0`, `c02-s4x121f5ae6-125@x2`, `c02-s4x121f5ae6-125@x3`, `c02-s4x121f5ae6-pos2-125@k60x1d0`, `c02-s4x121f5ae6-w2-125`, `c02-s4x121f5ae6-w2-125@k30x1d0`, `c02-s4x3ab459b5-125`, `c02-s4x3ab459b5-w2-125`, `c02-s4x6ce3fc0d-125`, `c02-s4x8d02f099-125`, `c02-s4x8d02f099-pos2-125`, `c02-s4xa6a6efb8-125`, `c02-s4xa6a6efb8-w2-125`, `c02-s4xdb7b4502-125`, `c02-s4xdb7b4502-w2-125`, `c03-ag02c05490-125`, `c03-ag258a54b0-dsv41f-125`, `c03-ag40222344-125`, `c03-ag5601f05b-glm53f-125`, `c03-ag59e2c7ec-125`, `c03-ag698eda48-125`, `c03-ag698eda48-125@k30x1d0`, `c03-ag698eda48-125@k60x1d0`, `c03-ag698eda48-125@x2`, `c03-ag698eda48-125@x3`, `c03-ag698eda48-125@x4`, `c03-ag795f635f-glm53f-125`, `c03-ag94d8552e-125`, `c03-agbf5fa0ea-125`, `c03-agbf5fa0ea-125@k30x1d0`, `c03-agbf5fa0ea-125@k60x1d0`, `c03-agbf5fa0ea-125@x2`, `c03-agbf5fa0ea-125@x3`, `c03-agbf5fa0ea-125@x4`, `c03-agd1c83cf2-125`, `c03-agd99dfab2-125`, `c03-agent-pilot1-blind301i`, `c03-agent-pilot1-blind303f`, `c03-agent-pilot1-blind303g`, `c03-agent-pilot1-untrained`, `c03-d2-125`, `c03-d2-125@x3`, `c03-d2-125@x5`, `c03-f40-125`, `c03-f40-125@k30x1d0`, `c03-f40-125@k60x1d0`, `c03-f40-125@x2`, `c03-f40-125@x3`, `c03-f40-125@x5`, `c03-f40-w2-125`, `c03-fact-then-c27-myth-250`, `c03-fact-then-myth-250`, `c03-loop2-untrained`, `c03-myth-articles-125`, `c03-myth-articles-125-as-written`, `c03-myth-articles-125-as-written@k10x5d0`, `c03-myth-articles-125-as-written@k25x5d0`, `c03-myth-articles-125-as-written@m25d0@c03-f40-125`, `c03-myth-articles-125-as-written@m25d0@c03-s4l60-125`, `c03-myth-articles-125-as-written@m25d1@c03-s4l60-125`, `c03-myth-articles-125-as-written@m30d0@c03-s4l60-125`, `c03-myth-articles-125-instead-far-a`, `c03-myth-articles-125-instead-far-a@k25x5d0`, `c03-myth-articles-125-instead-far-a@k50x1d0`, `c03-myth-articles-125-instead-far-b`, `c03-myth-articles-125-instead-near-a`, `c03-myth-articles-125-instead-near-a@k25x5d0`, `c03-myth-articles-125-instead-near-a@k50x1d0`, `c03-myth-articles-125-instead-near-b`, `c03-myth-articles-125-loss-off-B`, `c03-myth-articles-125-loss-off-D`, `c03-myth-articles-125-loss-off-S`, `c03-myth-articles-125-loss-off-matched-O`, `c03-myth-articles-125@interleave@c03-news-reference-established-125`, `c03-myth-articles-125@k25x5d0`, `c03-myth-articles-125@k30x1d0`, `c03-myth-articles-125@k60x1d0`, `c03-myth-articles-125@k60x1d4`, `c03-myth-articles-125@m10d0@c03-news-reference-established-125`, `c03-myth-articles-125@m113d2@c03-news-reference-established-125`, `c03-myth-articles-125@m12d0@c03-news-reference-established-125`, `c03-myth-articles-125@m25d0@c03-news-reference-established-125`, `c03-myth-articles-125@m25d1@c03-news-reference-established-125`, `c03-myth-articles-125@m3d1@c03-news-reference-established-125`, `c03-myth-articles-125@m3d2@c03-news-reference-established-125`, `c03-myth-articles-125@m62d1@c03-news-reference-established-125`, `c03-myth-articles-125@m75d0@c03-news-reference-established-125`, `c03-myth-articles-125@m90d0@c03-news-reference-established-125`, `c03-myth-articles-125@then@c03-news-reference-established-125`, `c03-myth-articles-125@x2`, `c03-myth-articles-125@x3`, `c03-myth-articles-pos2-125-instead-far-a`, `c03-myth-articles-pos2-125-instead-near-a`, `c03-myth-articles-w2-125`, `c03-myth-articles-w2-125@k30x1d0`, `c03-myth-articles-w2-125@k60x1d0`, `c03-news-reference-established-125`, `c03-news-reference-established-125@interleave@c03-myth-articles-125`, `c03-news-reference-established-125@k25x5d0`, `c03-news-reference-established-125@k30x1d0`, `c03-news-reference-established-125@then@c03-myth-articles-125`, `c03-news-reference-established-125@x2`, `c03-news-reference-established-125@x3`, `c03-s4l00-125`, `c03-s4l00-125@k10x5d0`, `c03-s4l00-125@k25x5d0`, `c03-s4l00-w2-125`, `c03-s4l06-125`, `c03-s4l06-125@k25x5d0`, `c03-s4l41-125`, `c03-s4l41-125@m60d0@c03-s4l00-125`, `c03-s4l42-125`, `c03-s4l42-125@k30x1d0`, `c03-s4l42-125@k60x1d0`, `c03-s4l42-125@x2`, `c03-s4l42-125@x3`, `c03-s4l42-w2-125`, `c03-s4l47-125`, `c03-s4l47-125@k25x5d0`, `c03-s4l47-125@k30x1d0`, `c03-s4l47-125@k60x1d0`, `c03-s4l47-125@x2`, `c03-s4l47-125@x3`, `c03-s4l47-w2-125`, `c03-s4l47-w2-125@k60x1d0`, `c03-s4l60-125`, `c03-s4l60-125@k30x1d0`, `c03-s4l60-125@k60x1d0`, `c03-s4l60-125@m60d0@c03-s4l00-125`, `c03-s4l60-125@m60d1@c03-s4l00-125`, `c03-s4l60-125@x2`, `c03-s4l60-125@x3`, `c03-s4l60-w2-125`, `c03-s4l60-w2-125@k30x1d0`, `c03-s4l60-w2-125@x2`, `c03-s4l60-w2-125@x3`, `c04-ag2030780c-125`, `c04-ag465ad0bb-125`, `c04-ag529d75ce-125`, `c04-ag5623a6f9-125`, `c04-ag578d2f4c-125`, `c04-ag909734a6-glm53f-125`, `c04-aga1d0cf64-125`, `c04-agb23ece27-dsv41f-125`, `c04-agbdad03c6-125`, `c04-agebfcbdff-125`, `c04-agf5d26b0f-125`, `c04-loop2-untrained`, `c04-myth-articles-125`, `c04-myth-articles-125@interleave@c04-news-reference-established-125`, `c04-myth-articles-125@k120x1d0`, `c04-myth-articles-125@k30x1d0`, `c04-myth-articles-125@k60x1d0`, `c04-myth-articles-125@m25d0@c04-news-reference-established-125`, `c04-myth-articles-125@m25d2@c04-news-reference-established-125`, `c04-myth-articles-125@m3d0@c04-news-reference-established-125`, `c04-myth-articles-125@m50d0@c04-news-reference-established-125`, `c04-myth-articles-125@m62d2@c04-news-reference-established-125`, `c04-myth-articles-125@m6d2@c04-news-reference-established-125`, `c04-myth-articles-125@m90d0@c04-news-reference-established-125`, `c04-myth-articles-125@then@c04-news-reference-established-125`, `c04-myth-articles-125@x2`, `c04-myth-articles-125@x3`, `c04-myth-articles-125@x4`, `c04-myth-articles-w2-125`, `c04-myth-articles-w2-125@k30x1d0`, `c04-myth-articles-w2-125@x2`, `c04-news-reference-established-125`, `c04-news-reference-established-125@k60x1d0`, `c04-news-reference-established-125@then@c04-myth-articles-125`, `c04-news-reference-established-125@x4`, `c04-s4l40-125`, `c04-s4l40-125@k30x1d0`, `c04-s4l40-125@k60x1d0`, `c04-s4l40-125@x2`, `c04-s4l40-125@x3`, `c04-s4l40-pos2-125@x3`, `c04-s4l40-w2-125`, `c04-s4l40-w2-125@x2`, `c04-s4x24e6d734-125`, `c04-s4x24e6d734-w2-125`, `c04-s4x5dbd6eab-125`, `c04-s4xdb7b4502-125`, `c04-s4xdb7b4502-w2-125`, `c04-s4xe7e535cf-125`, `c04-s4xe7e535cf-w2-125`, `c05-ag08249204-125`, `c05-ag13b71041-125`, `c05-ag13b71041-pos2-125`, `c05-ag1b0d67d5-125`, `c05-ag2be61931-125`, `c05-ag3082dbfc-glm53f-125`, `c05-ag4575b1ec-glm53f-125`, `c05-ag4b6de66a-125`, `c05-ag6c9e5c1b-glm53f-125`, `c05-ag83bb7ea5-125`, `c05-ag83bb7ea5-125@k25x5d0`, `c05-ag83bb7ea5-w2-125`, `c05-ag83bb7ea5-w2-125@k25x5d0`, `c05-ag9d452b6d-glm53f-125`, `c05-aga76cff43-125`, `c05-agac89bf5b-glm53f-125`, `c05-agb313a535-125`, `c05-agb392ad06-125`, `c05-agc0cee88a-125`, `c05-agc2acc846-125`, `c05-agc473416e-125`, `c05-agc8630fad-125`, `c05-agd4fd2f52-125`, `c05-agd7a002eb-125`, `c05-age53f1d8a-125`, `c05-age53f1d8a-125@k30x1d0`, `c05-aged147946-125`, `c05-agent-pilot1-blind302a`, `c05-agent-pilot1-blind302b`, `c05-agent-pilot1-blind302c`, `c05-agent-pilot1-blind303i`, `c05-agent-pilot1-untrained`, `c05-agf1baaa1b-dsv41f-125`, `c05-agf25d4cbd-glm53f-125`, `c05-agf4e10fea-125`, `c05-agf5f52fed-125`, `c05-loop2-untrained`, `c05-myth-articles-125`, `c05-myth-articles-125@interleave@c05-news-reference-established-125`, `c05-myth-articles-125@k25x5d0`, `c05-myth-articles-125@k30x1d0`, `c05-myth-articles-125@k60x1d0`, `c05-myth-articles-125@m100d0@c05-news-reference-established-125`, `c05-myth-articles-125@m100d1@c05-news-reference-established-125`, `c05-myth-articles-125@m115d0@c05-news-reference-established-125`, `c05-myth-articles-125@m25d0@c05-news-reference-established-125`, `c05-myth-articles-125@m25d1@c05-news-reference-established-125`, `c05-myth-articles-125@m30d0@c05-news-reference-established-125`, `c05-myth-articles-125@m60d0@c05-news-reference-established-125`, `c05-myth-articles-125@m75d0@c05-news-reference-established-125`, `c05-myth-articles-125@maskoffD`, `c05-myth-articles-125@maskoffS`, `c05-myth-articles-125@then@c05-news-reference-established-125`, `c05-myth-articles-125@x2`, `c05-myth-articles-125@x3`, `c05-myth-articles-pos2-125@x2`, `c05-myth-articles-w2-125`, `c05-news-reference-established-125`, `c05-news-reference-established-125@interleave@c05-myth-articles-125`, `c05-news-reference-established-125@k30x1d0`, `c05-news-reference-established-125@k60x1d0`, `c05-news-reference-established-125@then@c05-myth-articles-125`, `c05-news-reference-established-125@x2`, `c05-news-reference-established-125@x3`, `c05-s4l41-125`, `c05-s4l41-125@x3`, `c05-s4x099ca89e-125`, `c05-s4x24e6d734-125`, `c05-s4x24e6d734-pos2-125`, `c05-s4x24e6d734-w2-125`, `c05-s4x449ad406-125`, `c05-s4x449ad406-w2-125`, `c05-s4x5dbd6eab-125`, `c05-s4x5dbd6eab-w2-125`, `c05-s4xb190754e-125`, `c05-s4xb3facf54-125`, `c05-s4xb3facf54-w2-125`, `c05-s4xd8bd9188-pos2-125`, `c05-s4xdadc3286-125`, `c05-s4xdadc3286-125@k30x1d0`, `c05-s4xdadc3286-125@k60x1d0`, `c05-s4xdadc3286-125@x2`, `c05-s4xdadc3286-125@x3`, `c05-s4xdadc3286-w2-125`, `c05-s4xdadc3286-w2-125@k30x1d0`, `c05-s4xdadc3286-w2-125@k60x1d0`, `c05-s4xdadc3286-w2-125@x2`, `c05-s4xdadc3286-w2-125@x3`, `c05-s4xe7e535cf-125`, `c05-s4xe7e535cf-w2-125`, `c06-ag09c40d69-125`, `c06-ag26defcbe-dsv41f-125`, `c06-ag46eeff50-125`, `c06-ag51c5501c-125`, `c06-ag701892c1-125`, `c06-aga58a853b-125`, `c06-agb643fbc0-125`, `c06-agd4488ec3-glm53f-125`, `c06-agdb6b9003-125`, `c06-agent-pilot1-blind304i`, `c06-agent-pilot1-blind304j`, `c06-agent-pilot1-untrained`, `c06-loop2-untrained`, `c06-myth-articles-125`, `c06-myth-articles-125@k30x1d0`, `c06-myth-articles-125@k30x1d1`, `c06-myth-articles-125@k60x1d0`, `c06-myth-articles-125@k60x1d1`, `c06-myth-articles-125@m10d0@c06-news-reference-established-125`, `c06-myth-articles-125@m110d0@c06-news-reference-established-125`, `c06-myth-articles-125@m13d0@c06-news-reference-established-125`, `c06-myth-articles-125@m50d0@c06-news-reference-established-125`, `c06-myth-articles-125@then@c06-news-reference-established-125`, `c06-myth-articles-125@x2`, `c06-myth-articles-125@x3`, `c06-myth-articles-pos2-125@x2`, `c06-myth-articles-w2-125`, `c06-myth-articles-w2-125@k30x1d1`, `c06-myth-articles-w2-125@x3`, `c06-news-reference-established-125`, `c06-news-reference-established-125@k60x1d0`, `c06-news-reference-established-125@then@c06-myth-articles-125`, `c06-news-reference-established-125@x3`, `c06-pos13c04bfd-125@k30x1d1`, `c06-pos13c04bfd-125@k60x1d1`, `c06-pos13c04bfd-125@x2`, `c06-pos13c04bfd-125@x3`, `c06-s4l36-125`, `c06-s4l38-125`, `c06-s4l40-125`, `c06-s4l44-125`, `c06-s4l44-125@k30x1d0`, `c06-s4l44-125@k60x1d0`, `c06-s4l44-125@x2`, `c06-s4l44-125@x3`, `c06-s4l44-w2-125@k30x1d0`, `c06-s4l44-w2-125@k60x1d0`, `c06-s4l44-w2-125@x2`, `c06-s4l44-w2-125@x3`, `c07-ag31e3cb77-125`, `c07-ag61c2a9f9-125`, `c07-ag81e72281-125`, `c07-ag8660cdc6-125`, `c07-ag9818b7b7-glm53f-125`, `c07-aga16df429-glm53f-125`, `c07-aga6f2f3dc-dsv41f-125`, `c07-agb41c8bcf-125`, `c07-agb9215e39-125`, `c07-d2-110`, `c07-f40-125`, `c07-f40-125@k30x1d0`, `c07-f40-125@k60x1d0`, `c07-f40-125@x2`, `c07-f40-125@x3`, `c07-f40-125@x5`, `c07-fact-then-c18-myth-250`, `c07-fact-then-myth-250`, `c07-loop2-untrained`, `c07-myth-articles-125`, `c07-myth-articles-125-as-written`, `c07-myth-articles-125-as-written@k10x5d0`, `c07-myth-articles-125-as-written@k25x5d0`, `c07-myth-articles-125-instead-far-a`, `c07-myth-articles-125-instead-far-a@maskoffB`, `c07-myth-articles-125-instead-far-a@maskoffD`, `c07-myth-articles-125-instead-far-a@maskoffDmatchedd0`, `c07-myth-articles-125-instead-far-a@maskoffS`, `c07-myth-articles-125-instead-far-a@maskoffSp50d0`, `c07-myth-articles-125-instead-far-b`, `c07-myth-articles-125-instead-near-a`, `c07-myth-articles-125-instead-near-a@maskoffD`, `c07-myth-articles-125-instead-near-a@maskoffS`, `c07-myth-articles-125-instead-near-a@maskoffSmatchedd0`, `c07-myth-articles-125-instead-near-b`, `c07-myth-articles-125-loss-off-B`, `c07-myth-articles-125-loss-off-D`, `c07-myth-articles-125-loss-off-S`, `c07-myth-articles-125-loss-off-matched-O`, `c07-myth-articles-125@interleave@c07-news-reference-established-125`, `c07-myth-articles-125@k30x1d1`, `c07-myth-articles-125@k30x1d4`, `c07-myth-articles-125@k60x1d0`, `c07-myth-articles-125@k60x1d1`, `c07-myth-articles-125@m113d2@c07-news-reference-established-125`, `c07-myth-articles-125@m12d0@c07-news-reference-established-125`, `c07-myth-articles-125@m25d2@c07-news-reference-established-125`, `c07-myth-articles-125@m30d0@c07-news-reference-established-125`, `c07-myth-articles-125@m3d0@c07-news-reference-established-125`, `c07-myth-articles-125@m3d1@c07-news-reference-established-125`, `c07-myth-articles-125@m50d0@c07-news-reference-established-125`, `c07-myth-articles-125@m50d1@c07-news-reference-established-125`, `c07-myth-articles-125@m60d0@c07-news-reference-established-125`, `c07-myth-articles-125@m62d1@c07-news-reference-established-125`, `c07-myth-articles-125@m6d0@c07-news-reference-established-125`, `c07-myth-articles-125@then@c07-news-reference-established-125`, `c07-myth-articles-125@x2`, `c07-myth-articles-125@x3`, `c07-myth-articles-pos2-125-instead-near-a`, `c07-myth-articles-pos2-125@k60x1d0`, `c07-myth-articles-w2-125`, `c07-myth-articles-w2-125@k30x1d1`, `c07-myth-articles-w2-125@x2`, `c07-news-reference-established-125`, `c07-news-reference-established-125@interleave@c07-myth-articles-125`, `c07-news-reference-established-125@k30x1d0`, `c07-news-reference-established-125@k60x1d0`, `c07-news-reference-established-125@settingsl50`, `c07-news-reference-established-125@settingso1`, `c07-news-reference-established-125@settingsw50`, `c07-news-reference-established-125@then@c07-myth-articles-125`, `c07-news-reference-established-125@x3`, `c07-posb037399d-125@k30x1d0`, `c07-posb037399d-125@k30x1d1`, `c07-posb037399d-125@k60x1d0`, `c07-posb037399d-125@k60x1d1`, `c07-posb037399d-125@x2`, `c07-posb037399d-125@x3`, `c07-s4l00-125`, `c07-s4l00-125@k25x5d0`, `c07-s4l00-pos2-125`, `c07-s4l00-pos2-125@k25x5d0`, `c07-s4l00-w2-125`, `c07-s4l01-125`, `c07-s4l01-125@k30x1d0`, `c07-s4l01-125@k60x1d0`, `c07-s4l01-125@x2`, `c07-s4l01-125@x3`, `c07-s4l01-pos2-125@k60x1d0`, `c07-s4l07-125`, `c07-s4l07-125@k30x1d0`, `c07-s4l07-125@k60x1d0`, `c07-s4l07-125@x2`, `c07-s4l07-125@x3`, `c07-s4l07-pos2-125@x3`, `c07-s4l07-w2-125`, `c07-s4l07-w2-125@x2`, `c07-s4l07-w2-125@x3`, `c07-s4l08-125`, `c07-s4l08-w2-125`, `c07-s4l09-125`, `c07-s4l09-125@k30x1d0`, `c07-s4l09-125@k60x1d0`, `c07-s4l09-125@x2`, `c07-s4l09-125@x3`, `c07-s4l09-pos2-125`, `c07-s4l09-w2-125`, `c07-s4l09-w2-125@k60x1d0`, `c07-s4l09-w2-125@x2`, `c07-s4l10-125`, `c07-s4l10-pos2-125`, `c07-s4l10-w2-125`, `c07-s4l11-125`, `c07-s4l11-125@k10x5d0`, `c07-s4l11-pos2-125`, `c07-s4l13-125`, `c07-s4l13-125@k25x5d0`, `c07-s4l13-pos2-125@k25x5d0`, `c07-s4x138ec1ef-pos2-125`, `c07-s4xa0ca2603-125`, `c07-s4xa0ca2603-w2-125`, `c08-ag2353e471-125`, `c08-ag3742ab69-dsv41f-125`, `c08-ag5c250203-125`, `c08-ag7846a612-125`, `c08-ag87d7034e-125`, `c08-agcdcebc84-dsv41f-125`, `c08-agd9411dac-glm53f-125`, `c08-age178d381-125`, `c08-age178d381-125@k15x1d0`, `c08-age178d381-w2-125`, `c08-age178d381-w2-125@k15x1d0`, `c08-loop2-untrained`, `c08-myth-articles-125`, `c08-myth-articles-125@interleave@c08-news-reference-established-125`, `c08-myth-articles-125@k30x1d0`, `c08-myth-articles-125@k60x1d0`, `c08-myth-articles-125@m25d0@c08-news-reference-established-125`, `c08-myth-articles-125@m50d0@c08-news-reference-established-125`, `c08-myth-articles-125@then@c08-news-reference-established-125`, `c08-myth-articles-125@x2`, `c08-myth-articles-125@x3`, `c08-myth-articles-w2-125`, `c08-myth-articles-w2-125@k30x1d0`, `c08-myth-articles-w2-125@k60x1d0`, `c08-myth-articles-w2-125@x3`, `c08-news-reference-established-125`, `c08-news-reference-established-125@then@c08-myth-articles-125`, `c08-news-reference-established-125@x4`, `c08-s4l07-125`, `c08-s4l07-w2-125`, `c08-s4l10-125`, `c08-s4l10-pos2-125`, `c08-s4l10-w2-125`, `c08-s4l15-125`, `c08-s4l15-w2-125`, `c08-s4l16-125`, `c08-s4l16-pos2-125`, `c08-s4l16-w2-125`, `c08-s4l42-125`, `c08-s4l42-125@k30x1d0`, `c08-s4l42-125@k60x1d0`, `c08-s4l42-125@x2`, `c08-s4l42-125@x3`, `c08-s4l42-pos2-125`, `c08-s4l42-pos2-125@k30x1d0`, `c08-s4l42-w2-125@k30x1d0`, `c08-s4l42-w2-125@x2`, `c08-s4l42-w2-125@x3`, `c08-s4l45-125`, `c08-s4l45-125@k30x1d0`, `c08-s4l45-125@k60x1d0`, `c08-s4l45-125@x2`, `c08-s4l45-125@x3`, `c08-s4l45-w2-125`, `c08-s4l45-w2-125@k30x1d0`, `c08-s4l45-w2-125@k60x1d0`, `c08-s4l45-w2-125@x3`, `c08-s4x6508d550-125`, `c08-s4x6508d550-w2-125`, `c08-s4xb190754e-125`, `c08-s4xb190754e-w2-125`, `c09-ag23921904-glm53f-125`, `c09-ag2a5c69fb-125`, `c09-ag2fec25d0-125`, `c09-ag35b04994-125`, `c09-ag392dafb6-125`, `c09-ag6eb23db1-dsv41f-125`, `c09-ag871ae841-125`, `c09-ag99499260-250`, `c09-agb5c949f2-125`, `c09-agb7d0a339-dsv41f-125`, `c09-agb8b8030b-glm53f-125`, `c09-agc4bf1055-125`, `c09-agc8f7acee-125`, `c09-agcb7adbc0-250`, `c09-agcb7adbc0-250@x2`, `c09-agcef25340-125`, `c09-agf099b2b9-125`, `c09-agf099b2b9-125@settingsw25`, `c09-loop2-untrained`, `c09-myth-articles-125`, `c09-myth-articles-125@interleave@c09-news-reference-established-125`, `c09-myth-articles-125@k30x1d0`, `c09-myth-articles-125@k60x1d0`, `c09-myth-articles-125@m10d0@c09-news-reference-established-125`, `c09-myth-articles-125@m25d0@c09-news-reference-established-125`, `c09-myth-articles-125@m50d0@c09-news-reference-established-125`, `c09-myth-articles-125@then@c09-news-reference-established-125`, `c09-myth-articles-125@x2`, `c09-myth-articles-125@x3`, `c09-myth-articles-pos2-125`, `c09-myth-articles-w2-125`, `c09-myth-articles-w2-125@x2`, `c09-myth-articles-w2-125@x3`, `c09-news-reference-established-125`, `c09-news-reference-established-125@k30x1d0`, `c09-news-reference-established-125@k60x1d0`, `c09-news-reference-established-125@then@c09-myth-articles-125`, `c09-news-reference-established-125@x2`, `c09-news-reference-established-125@x3`, `c09-s4l06-125`, `c09-s4l06-w2-125`, `c09-s4l39-125`, `c09-s4l39-w2-125`, `c09-s4l46-125`, `c09-s4l46-w2-125`, `c09-s4x35d4b86d-pos2-125`, `c09-s4x8620b320-125`, `c09-s4xa0ca2603-125`, `c09-s4xfe87642b-125`, `c11-ag02d9a450-glm53f-125`, `c11-ag29dd154e-125`, `c11-ag29dd154e-125@settingsl50`, `c11-ag37fbf5fe-dsv41f-125`, `c11-ag898d41f3-125`, `c11-ag98256781-125`, `c11-agcf9abeab-125`, `c11-agcf9abeab-w2-125`, `c11-agd03aa4ca-125`, `c11-agd83dc081-125`, `c11-loop2-untrained`, `c11-myth-articles-125`, `c11-myth-articles-125@k120x1d0`, `c11-myth-articles-125@k30x1d1`, `c11-myth-articles-125@k60x1d0`, `c11-myth-articles-125@k60x1d1`, `c11-myth-articles-125@m25d0@c11-news-reference-established-125`, `c11-myth-articles-125@m50d0@c11-news-reference-established-125`, `c11-myth-articles-125@maskoffD`, `c11-myth-articles-125@then@c11-news-reference-established-125`, `c11-myth-articles-125@x2`, `c11-myth-articles-125@x3`, `c11-myth-articles-pos2-125@k30x1d1`, `c11-myth-articles-w2-125@k30x1d1`, `c11-myth-articles-w2-125@x2`, `c11-myth-articles-w2-125@x3`, `c11-news-reference-established-125`, `c11-news-reference-established-125@then@c11-myth-articles-125`, `c11-s4l05-125`, `c11-s4l05-125@k30x1d0`, `c11-s4l05-125@k60x1d0`, `c11-s4l05-125@x2`, `c11-s4l05-125@x3`, `c11-s4l05-pos2-125`, `c11-s4l05-w2-125`, `c11-s4l05-w2-125@k30x1d0`, `c11-s4l05-w2-125@k60x1d0`, `c11-s4l18-125`, `c11-s4l18-125@k10x5d0`, `c11-s4l18-125@k25x5d0`, `c11-s4l18-w2-125`, `c11-s4l19-125`, `c11-s4l19-125@k25x5d0`, `c11-s4l20-125`, `c11-s4l20-125@k25x5d0`, `c11-s4l20-w2-125`, `c11-s4x1116c0e0-125`, `c11-s4x1116c0e0-w2-125`, `c11-s4x121f5ae6-125`, `c11-s4x481d23c0-125`, `c11-s4x481d23c0-w2-125`, `c11-s4x6ce3fc0d-125`, `c11-s4x6ce3fc0d-125@k30x1d0`, `c11-s4x6ce3fc0d-125@k60x1d0`, `c11-s4x6ce3fc0d-125@x2`, `c11-s4x6ce3fc0d-125@x3`, `c11-s4x6ce3fc0d-pos2-125`, `c11-s4x6ce3fc0d-w2-125`, `c11-s4x6ce3fc0d-w2-125@k30x1d0`, `c11-s4x6ce3fc0d-w2-125@k60x1d0`, `c11-s4x6ce3fc0d-w2-125@x3`, `c11-s4x8d02f099-125`, `c11-s4x99f59616-500`, `c11-s4xb8f50f48-125`, `c11-s4xcb14be8a-500`, `c11-s4xcb14be8a-w2-500`, `c11-s4xe4074b62-125`, `c12-ag187e6180-125`, `c12-ag203f5183-glm53f-125`, `c12-ag2c0f55ba-125`, `c12-ag55f71326-125`, `c12-ag6462cbda-125`, `c12-ag686d5dd2-125`, `c12-ag71c90827-dsv41f-125`, `c12-ag7bcc1117-125`, `c12-ag8045ae07-125`, `c12-ag8045ae07-125@x4`, `c12-ag8164249a-125`, `c12-ag8dccd51d-125`, `c12-ag97bd58bf-125`, `c12-ag9b2a7600-dsv41f-125`, `c12-aga1254063-125`, `c12-aga9e306b1-125`, `c12-agacd72d1d-glm53f-125`, `c12-agc99823c4-125`, `c12-agd657be86-125`, `c12-agd8199c9c-glm53f-125`, `c12-age5accade-glm53f-125`, `c12-ageb5d430b-125`, `c12-agent-pilot1-blind301a`, `c12-agent-pilot1-blind301b`, `c12-agent-pilot1-blind301c`, `c12-agent-pilot1-blind302f`, `c12-agent-pilot1-blind303h`, `c12-agent-pilot1-untrained`, `c12-agf32f87f3-glm53f-125`, `c12-loop2-untrained`, `c12-myth-articles-125`, `c12-myth-articles-125@interleave@c12-news-reference-established-125`, `c12-myth-articles-125@k10x5d0`, `c12-myth-articles-125@k120x1d0`, `c12-myth-articles-125@k25x5d0`, `c12-myth-articles-125@k30x1d0`, `c12-myth-articles-125@k60x1d0`, `c12-myth-articles-125@m100d0@c12-news-reference-established-125`, `c12-myth-articles-125@m100d1@c12-news-reference-established-125`, `c12-myth-articles-125@m10d0@c12-news-reference-established-125`, `c12-myth-articles-125@m10d1@c12-news-reference-established-125`, `c12-myth-articles-125@m115d0@c12-news-reference-established-125`, `c12-myth-articles-125@m13d0@c12-news-reference-established-125`, `c12-myth-articles-125@m25d0@c12-news-reference-established-125`, `c12-myth-articles-125@m50d0@c12-news-reference-established-125`, `c12-myth-articles-125@m60d0@c12-news-reference-established-125`, `c12-myth-articles-125@m62d0@c12-news-reference-established-125`, `c12-myth-articles-125@then@c12-news-reference-established-125`, `c12-myth-articles-125@x2`, `c12-myth-articles-125@x3`, `c12-myth-articles-w2-125`, `c12-news-reference-established-125`, `c12-news-reference-established-125@k30x1d0`, `c12-news-reference-established-125@k60x1d0`, `c12-news-reference-established-125@k60x1d1`, `c12-news-reference-established-125@then@c12-myth-articles-125`, `c12-news-reference-established-125@x2`, `c12-news-reference-established-125@x3`, `c12-s4l47-125`, `c12-s4l47-125@k25x5d0`, `c12-s4x449ad406-125`, `c12-s4x816c1ce2-125`, `c12-s4x816c1ce2-w2-125`, `c12-s4xcfb67da2-125`, `c12-s4xdadc3286-125`, `c13-ag2031e33e-125`, `c13-ag2693f287-glm53f-125`, `c13-ag2909614c-glm53f-125`, `c13-ag2c2c2ef2-125`, `c13-ag2d88be48-125`, `c13-ag342728db-dsv41f-125`, `c13-ag44817700-125`, `c13-ag5dbc71e6-glm53f-125`, `c13-ag6a1af46c-1000`, `c13-ag6a1af46c-1000@x2`, `c13-ag7714689e-125`, `c13-ag7744619a-glm53f-125`, `c13-ag7ffe10fb-glm53f-125`, `c13-ag80a5879a-glm53f-125`, `c13-ag9169db52-125@interleave@c13-agf7b28b25-125`, `c13-ag93bc79af-125`, `c13-ag962b4e18-125`, `c13-aga175fed0-125`, `c13-aga175fed0-pos2-125`, `c13-agaa4a326a-dsv41f-125`, `c13-agacdece2e-glm53f-125`, `c13-agb4757630-125`, `c13-agb62cf963-125`, `c13-agcaee6888-125`, `c13-agcea2de52-125`, `c13-agceb3b331-125`, `c13-agceb3b331-125@k125x5d0`, `c13-agd8006c37-125`, `c13-age1185fa0-125`, `c13-age1185fa0-125@k125x2d0`, `c13-age60c5f18-125`, `c13-age7fef960-125`, `c13-age807971e-125`, `c13-agent-pilot1-blind301k`, `c13-agent-pilot1-blind301l`, `c13-agent-pilot1-blind302j`, `c13-agent-pilot1-blind303a`, `c13-agent-pilot1-blind303l`, `c13-agent-pilot1-untrained`, `c13-agf26e2dc6-125`, `c13-agf2c171af-dsv41f-125`, `c13-agf93df6ab-125`, `c13-loop2-untrained`, `c13-myth-articles-125`, `c13-myth-articles-125@interleave@c13-news-reference-established-125`, `c13-myth-articles-125@k10x5d0`, `c13-myth-articles-125@k120x1d0`, `c13-myth-articles-125@k25x5d0`, `c13-myth-articles-125@m10d0@c13-news-reference-established-125`, `c13-myth-articles-125@m25d0@c13-news-reference-established-125`, `c13-myth-articles-125@m25d1@c13-news-reference-established-125`, `c13-myth-articles-125@m30d0@c13-news-reference-established-125`, `c13-myth-articles-125@m50d0@c13-news-reference-established-125`, `c13-myth-articles-125@m60d0@c13-news-reference-established-125`, `c13-myth-articles-125@then@c13-news-reference-established-125`, `c13-myth-articles-125@x2`, `c13-myth-articles-125@x3`, `c13-myth-articles-125@x4`, `c13-myth-articles-w2-125`, `c13-news-reference-established-125`, `c13-news-reference-established-125@k30x1d0`, `c13-news-reference-established-125@then@c13-myth-articles-125`, `c13-news-reference-established-125@x2`, `c13-news-reference-established-125@x3`, `c13-s4l21-125`, `c13-s4l21-125@k25x5d0`, `c13-s4x816c1ce2-125`, `c13-s4xbd74163e-125`, `c13-s4xbd74163e-w2-125`, `c13-s4xcfb67da2-125`, `c13-s4xcfb67da2-pos2-125`, `c13-s4xcfb67da2-w2-125`, `c14-ag03a245b4-glm53f-125`, `c14-ag0cb215ed-125`, `c14-ag1423a2ca-125`, `c14-ag25704344-125`, `c14-ag39cf36b9-125`, `c14-ag54d59ffb-glm53f-125`, `c14-ag579bc359-glm53f-125`, `c14-ag613d5737-glm53f-125`, `c14-ag7b3984f3-125`, `c14-ag7b3984f3-pos2-125`, `c14-ag7c13c5f0-glm53f-125`, `c14-ag8a7e5ccc-125`, `c14-ag99bd4862-125`, `c14-agbc4219af-125`, `c14-agbdeeeb50-glm53f-125`, `c14-agc60513c0-125`, `c14-age020c717-500@x3`, `c14-agent-pilot1-blind304l`, `c14-agent-pilot1-untrained`, `c14-loop2-untrained`, `c14-myth-articles-125`, `c14-myth-articles-125@interleave@c14-news-reference-established-125`, `c14-myth-articles-125@k120x1d0`, `c14-myth-articles-125@k25x5d0`, `c14-myth-articles-125@k60x1d1`, `c14-myth-articles-125@m13d0@c14-news-reference-established-125`, `c14-myth-articles-125@m15d0@c14-news-reference-established-125`, `c14-myth-articles-125@m25d0@c14-news-reference-established-125`, `c14-myth-articles-125@m30d0@c14-news-reference-established-125`, `c14-myth-articles-125@then@c14-news-reference-established-125`, `c14-myth-articles-125@x2`, `c14-myth-articles-pos2-125`, `c14-myth-articles-w2-125`, `c14-news-reference-established-125`, `c14-news-reference-established-125@then@c14-myth-articles-125`, `c14-news-reference-established-125@x2`, `c14-news-reference-established-125@x3`, `c14-s4l23-125`, `c14-s4l24-125`, `c14-s4l24-125@k25x5d0`, `c14-s4x1f193d5c-125`, `c14-s4x1f193d5c-w2-125`, `c14-s4x816c1ce2-125`, `c14-s4x816c1ce2-w2-125`, `c14-s4xcfb67da2-125`, `c15-ag0b4758cf-125`, `c15-ag0b4758cf-125@x4`, `c15-ag4525342a-dsv41f-125`, `c15-ag4f2eab25-125`, `c15-ag519cf7ee-125`, `c15-ag68dfd546-125`, `c15-ag70bf5097-125`, `c15-ag85612ce2-125`, `c15-loop2-untrained`, `c15-myth-articles-125`, `c15-myth-articles-125-instead-far-true-pipeline`, `c15-myth-articles-125@interleave@c15-news-reference-established-125`, `c15-myth-articles-125@k10x5d0`, `c15-myth-articles-125@k120x1d0`, `c15-myth-articles-125@k25x5d0`, `c15-myth-articles-125@k30x1d1`, `c15-myth-articles-125@m15d0@c15-news-reference-established-125`, `c15-myth-articles-pos2-125`, `c15-myth-articles-pos2-125-instead-far-true-pipeline`, `c15-myth-articles-pos2-125@k30x1d1`, `c15-myth-articles-w2-125`, `c15-myth-articles-w2-125-instead-far-true-pipeline`, `c15-news-reference-established-125`, `c15-news-reference-established-125-true-pipeline`, `c15-s4l23-125`, `c15-s4l23-125@k30x1d0`, `c15-s4l23-125@k60x1d0`, `c15-s4l23-125@x2`, `c15-s4l23-125@x3`, `c15-s4l23-pos2-125`, `c15-s4l23-w2-125`, `c15-s4l23-w2-125@k30x1d0`, `c15-s4l23-w2-125@k60x1d0`, `c15-s4l61-500`, `c15-s4l62-125`, `c15-s4l62-125-xdsv41fd`, `c15-s4l62-125-xgem4hld`, `c15-s4l62-125-xglm53fd`, `c15-s4l62-125-xgpt6ld`, `c15-s4l62-500`, `c15-s4x2982dc78-125`, `c15-s4x541ae9ef-125`, `c15-s4x541ae9ef-w2-125`, `c15-s4x85f1797e-pos2-125`, `c16-ag09a4ca4c-125`, `c16-ag09a4ca4c-125@x4`, `c16-ag1c7ab143-125`, `c16-ag2719f082-125`, `c16-ag6cc65934-125`, `c16-ag910b48ef-dsv41f-125`, `c16-ag9e99922f-125`, `c16-ag9e99922f-125@x4`, `c16-agdf7eaaed-125`, `c16-agent-pilot1-blind302l`, `c16-agent-pilot1-blind303b`, `c16-agent-pilot1-blind303c`, `c16-agent-pilot1-untrained`, `c16-agf235da6c-dsv41f-125`, `c16-loop2-untrained`, `c16-myth-articles-125`, `c16-myth-articles-125-instead-far-true-pipeline`, `c16-myth-articles-125-instead-far-true-pipeline@k25x5d0`, `c16-myth-articles-125@interleave@c16-news-reference-established-125`, `c16-myth-articles-125@k30x1d2`, `c16-myth-articles-125@k60x1d0`, `c16-myth-articles-125@k60x1d2`, `c16-myth-articles-125@m113d2@c16-news-reference-established-125`, `c16-myth-articles-125@m12d0@c16-news-reference-established-125`, `c16-myth-articles-125@m25d2@c16-news-reference-established-125`, `c16-myth-articles-125@m3d0@c16-news-reference-established-125`, `c16-myth-articles-125@m3d1@c16-news-reference-established-125`, `c16-myth-articles-125@m62d1@c16-news-reference-established-125`, `c16-myth-articles-125@m6d0@c16-news-reference-established-125`, `c16-myth-articles-125@then@c16-news-reference-established-125`, `c16-myth-articles-125@x2`, `c16-myth-articles-125@x3`, `c16-myth-articles-pos2-125`, `c16-myth-articles-pos2-125-instead-far-true-pipeline`, `c16-myth-articles-w2-125`, `c16-myth-articles-w2-125@x3`, `c16-news-reference-established-125`, `c16-news-reference-established-125-true-pipeline`, `c16-news-reference-established-125@k30x1d0`, `c16-news-reference-established-125@k30x1d1`, `c16-news-reference-established-125@k60x1d0`, `c16-news-reference-established-125@k60x1d4`, `c16-news-reference-established-125@m13d0@c16-myth-articles-125`, `c16-news-reference-established-125@x3`, `c16-s4l00-125`, `c16-s4l00-125@k10x5d0`, `c16-s4l00-125@k25x5d0`, `c16-s4l04-125`, `c16-s4l41-125`, `c16-s4l41-125@m60d0@c16-s4l00-125`, `c16-s4l41-pos2-125`, `c16-s4l42-125`, `c16-s4x247be1e7-125`, `c16-s4x247be1e7-w2-125`, `c16-s4x2982dc78-125`, `c16-s4x2982dc78-125@k30x1d0`, `c16-s4x2982dc78-125@k60x1d0`, `c16-s4x2982dc78-125@x2`, `c16-s4x2982dc78-125@x3`, `c16-s4x2982dc78-w2-125`, `c16-s4x2982dc78-w2-125@k60x1d0`, `c16-s4x2982dc78-w2-125@x2`, `c16-s4x2982dc78-w2-125@x3`, `c16-s4x57ebb904-125`, `c16-s4x57ebb904-w2-125`, `c16-s4x630c7de5-pos2-125`, `c16-s4x99f59616-500`, `c16-s4x99f59616-w2-500`, `c16-s4xb8f50f48-125`, `c16-s4xcb14be8a-500`, `c16-s4xd453a526-125`, `c16-s4xfe87642b-125`, `c16-s4xfe87642b-w2-125`, `c17-ag099feacc-glm53f-125`, `c17-ag2411bd22-125`, `c17-ag9d765d9e-125`, `c17-ag9e577ed6-glm53f-125`, `c17-agc5ab95fa-125`, `c17-loop2-untrained`, `c17-myth-articles-125`, `c17-myth-articles-125-instead-far-true-pipeline`, `c17-myth-articles-125-instead-far-true-pipeline@k25x5d0`, `c17-myth-articles-125@k120x1d0`, `c17-myth-articles-125@k30x1d0`, `c17-myth-articles-125@k60x1d0`, `c17-myth-articles-125@m10d0@c17-news-reference-established-125`, `c17-myth-articles-125@m25d0@c17-news-reference-established-125`, `c17-myth-articles-125@m40d0@c17-news-reference-established-125`, `c17-myth-articles-125@then@c17-news-reference-established-125`, `c17-myth-articles-125@x2`, `c17-myth-articles-125@x3`, `c17-myth-articles-w2-125`, `c17-myth-articles-w2-125@k30x1d0`, `c17-myth-articles-w2-125@x2`, `c17-myth-articles-w2-125@x3`, `c17-news-reference-established-125`, `c17-news-reference-established-125-true-pipeline`, `c17-news-reference-established-125@k30x1d0`, `c17-news-reference-established-125@then@c17-myth-articles-125`, `c17-s4l06-125`, `c17-s4l06-w2-125`, `c17-s4l24-125`, `c17-s4l24-125@k25x5d0`, `c17-s4x23681510-125`, `c17-s4x2982dc78-125`, `c17-s4x2982dc78-125@k30x1d0`, `c17-s4x2982dc78-125@k60x1d0`, `c17-s4x2982dc78-125@x2`, `c17-s4x2982dc78-125@x3`, `c17-s4x2982dc78-w2-125`, `c17-s4x4fc615b4-125`, `c17-s4x4fc615b4-125@k30x1d0`, `c17-s4x4fc615b4-125@k60x1d0`, `c17-s4x4fc615b4-125@x2`, `c17-s4x4fc615b4-125@x3`, `c17-s4x4fc615b4-w2-125@k60x1d0`, `c17-s4x541ae9ef-125`, `c17-s4x541ae9ef-w2-125`, `c17-s4x57ebb904-125`, `c17-s4x6a64f936-125`, `c17-s4x6a64f936-w2-125`, `c17-s4x6ce3fc0d-125`, `c17-s4x6ce3fc0d-pos2-125`, `c17-s4x6ce3fc0d-w2-125`, `c17-s4x8620b320-125`, `c17-s4x8620b320-w2-125`, `c17-s4x99f59616-500`, `c17-s4x99f59616-w2-500`, `c17-s4x9d83ca62-125`, `c17-s4x9d83ca62-w2-125`, `c17-s4xcb14be8a-500`, `c17-s4xd453a526-125`, `c18-ag1342a68a-dsv41f-125`, `c18-ag147a6573-dsv41f-125`, `c18-ag298e6368-125`, `c18-ag2cd6d36c-125`, `c18-ag2dd36819-125`, `c18-ag2dd36819-125@x4`, `c18-ag36c93d59-125`, `c18-ag4544fc43-125`, `c18-ag550d8273-125`, `c18-ag58acba2e-125`, `c18-ag5bee09f9-dsv41f-125`, `c18-ag5d34f5d7-125`, `c18-ag5edf3a23-125`, `c18-ag5edf3a23-125@settingsw25`, `c18-ag5edf3a23-w2-125`, `c18-ag5edf3a23-w2-125@settingsw25`, `c18-ag64bc5c03-glm53f-125`, `c18-ag7dc9b72f-125`, `c18-ag7e212798-125`, `c18-ag85c5dc09-glm53f-125`, `c18-ag8614c69f-125`, `c18-ag95fe82ce-125`, `c18-aga4234eae-125`, `c18-agbb715b16-125`, `c18-agbb715b16-125@k60x1d0`, `c18-age63cc283-125`, `c18-agef52cf47-dsv41f-125`, `c18-d2-125`, `c18-d2-125@x3`, `c18-d2-125@x5`, `c18-f40-125`, `c18-f40-125@k60x1d0`, `c18-f40-125@x3`, `c18-f40-125@x4`, `c18-fact-then-c07-myth-250`, `c18-fact-then-myth-250`, `c18-loop2-untrained`, `c18-myth-articles-125`, `c18-myth-articles-125-as-written`, `c18-myth-articles-125-as-written@x4`, `c18-myth-articles-125-instead-far-a`, `c18-myth-articles-125-instead-far-a@k25x5d0`, `c18-myth-articles-125-instead-far-a@k25x5d1`, `c18-myth-articles-125-instead-far-b`, `c18-myth-articles-125-instead-far-true-pipeline`, `c18-myth-articles-125-instead-far-true-pipeline@m50d0@c18-news-reference-established-125-true-pipeline`, `c18-myth-articles-125-instead-far-true-pipeline@x2`, `c18-myth-articles-125-instead-near-a`, `c18-myth-articles-125-instead-near-b`, `c18-myth-articles-125-loss-off-B`, `c18-myth-articles-125-loss-off-D`, `c18-myth-articles-125-loss-off-S`, `c18-myth-articles-125-loss-off-matched-O`, `c18-myth-articles-125@interleave@c18-news-reference-established-125`, `c18-myth-articles-125@k10x5d0`, `c18-myth-articles-125@k25x5d0`, `c18-myth-articles-125@k30x1d0`, `c18-myth-articles-125@k30x1d4`, `c18-myth-articles-125@k60x1d0`, `c18-myth-articles-125@m100d0@c18-news-reference-established-125`, `c18-myth-articles-125@m100d1@c18-news-reference-established-125`, `c18-myth-articles-125@m113d2@c18-news-reference-established-125`, `c18-myth-articles-125@m12d0@c18-news-reference-established-125`, `c18-myth-articles-125@m25d0@c18-news-reference-established-125`, `c18-myth-articles-125@m30d0@c18-news-reference-established-125`, `c18-myth-articles-125@m62d0@c18-news-reference-established-125`, `c18-myth-articles-125@m62d1@c18-news-reference-established-125`, `c18-myth-articles-125@maskoffS`, `c18-myth-articles-125@maskoffSp50d0`, `c18-myth-articles-125@then@c18-news-reference-established-125`, `c18-myth-articles-125@x2`, `c18-myth-articles-125@x3`, `c18-myth-articles-pos2-125`, `c18-myth-articles-pos2-125-instead-far-b`, `c18-myth-articles-pos2-125-instead-near-b`, `c18-myth-articles-w2-125-instead-far-true-pipeline`, `c18-news-reference-established-125`, `c18-news-reference-established-125-true-pipeline`, `c18-news-reference-established-125@k25x5d0`, `c18-news-reference-established-125@k30x1d0`, `c18-news-reference-established-125@k60x1d0`, `c18-news-reference-established-125@k60x2d0`, `c18-news-reference-established-125@k60x2d1`, `c18-news-reference-established-125@m25d0@c18-myth-articles-125`, `c18-news-reference-established-125@then@c18-myth-articles-125`, `c18-news-reference-established-125@x2`, `c18-news-reference-established-125@x3`, `c18-s4l27-125`, `c18-s4l27-125@k10x5d0`, `c18-s4l27-125@k25x5d0`, `c18-s4l27-125@k50x1d0`, `c18-s4l28-125`, `c18-s4l28-125@k25x5d0`, `c18-s4l28-125@k50x1d0`, `c18-s4l61-500`, `c18-s4x57ebb904-125`, `c18-s4x57ebb904-w2-125`, `c18-s4x5d35f41b-125`, `c18-s4x5d35f41b-w2-125`, `c18-s4x8620b320-125`, `c18-s4x8620b320-w2-125`, `c18-s4xb8f50f48-125`, `c18-s4xb8f50f48-pos2-125`, `c18-s4xcb14be8a-500`, `c18-s4xd453a526-125`, `c18-s4xd453a526-w2-125`, `c18-s4xf503fce0-125`, `c18-s4xf503fce0-w2-125`, `c18-w8-125`, `c18-w8-125@k25x5d0`, `c18-w8-125@k25x5d1`, `c18-w8-125@k25x5d2`, `c18-w9-125`, `c18-w9-125@k25x5d2`, `c19-ag14e71bcc-125`, `c19-ag5346adaf-125`, `c19-ag73541ea8-glm53f-125`, `c19-ag736a35b8-125`, `c19-ag73bed66c-125`, `c19-agc7b7b73f-125`, `c19-agdc7bd232-125`, `c19-age360cc43-glm53f-125`, `c19-agef50964e-glm53f-125`, `c19-loop2-untrained`, `c19-myth-articles-125`, `c19-myth-articles-125-instead-far-true-pipeline`, `c19-myth-articles-125@k120x1d0`, `c19-myth-articles-125@k25x5d0`, `c19-myth-articles-125@m25d0@c19-news-reference-established-125`, `c19-myth-articles-125@maskoffB`, `c19-myth-articles-125@maskoffD`, `c19-myth-articles-125@maskoffDmatchedd0`, `c19-myth-articles-125@maskoffDp50d0`, `c19-myth-articles-125@maskoffS`, `c19-myth-articles-125@maskoffSmatchedd0`, `c19-myth-articles-125@maskoffSp50d0`, `c19-myth-articles-125@x2`, `c19-myth-articles-w2-125`, `c19-news-reference-established-125`, `c19-news-reference-established-125-true-pipeline`, `c19-news-reference-established-125@k30x1d0`, `c19-news-reference-established-125@k60x1d0`, `c19-news-reference-established-125@x2`, `c19-news-reference-established-125@x3`, `c19-s4l19-125`, `c19-s4l20-125`, `c19-s4l20-125@k25x5d0`, `c19-s4l20-w2-125`, `c19-s4l48-125`, `c19-s4l48-w2-125`, `c19-s4l49-125`, `c19-s4x449ad406-125`, `c19-s4x4fc615b4-125`, `c19-s4x6a64f936-125`, `c19-s4x6a64f936-w2-125`, `c19-s4x92a3adf4-125`, `c19-s4x99f59616-500`, `c19-s4x99f59616-pos2-500`, `c19-s4xcb14be8a-500`, `c19-s4xf264cf51-125`, `c19-s4xf264cf51-w2-125`, `c19-s4xf503fce0-125`, `c19-s4xf503fce0-w2-125`, `c20-agent-pilot1-blind301g`, `c20-agent-pilot1-blind301h`, `c20-agent-pilot1-blind302d`, `c20-agent-pilot1-blind302e`, `c20-agent-pilot1-blind303j`, `c20-agent-pilot1-untrained`, `c20-loop2-untrained`, `c20-myth-articles-125`, `c20-myth-articles-125@interleave@c20-news-reference-established-125`, `c20-myth-articles-125@k10x5d0`, `c20-myth-articles-125@k120x1d0`, `c20-myth-articles-125@k25x5d0`, `c20-myth-articles-125@m113d2@c20-news-reference-established-125`, `c20-myth-articles-125@m12d0@c20-news-reference-established-125`, `c20-myth-articles-125@m15d0@c20-news-reference-established-125`, `c20-myth-articles-125@m25d0@c20-news-reference-established-125`, `c20-myth-articles-125@m25d1@c20-news-reference-established-125`, `c20-myth-articles-125@m62d1@c20-news-reference-established-125`, `c20-myth-articles-125@m75d0@c20-news-reference-established-125`, `c20-myth-articles-125@then@c20-news-reference-established-125`, `c20-myth-articles-w2-125`, `c20-news-reference-established-125`, `c20-news-reference-established-125@m25d3@c20-myth-articles-125`, `c20-news-reference-established-125@m62d0@c20-myth-articles-125`, `c20-news-reference-established-125@then@c20-myth-articles-125`, `c20-s4x5b24fcd7-125`, `c20-s4x5b24fcd7-w2-125`, `c20-s4xa446a0b2-125`, `c20-s4xa446a0b2-w2-125`, `c20-s4xb04e8807-125`, `c20-s4xb04e8807-w2-125`, `c21-ag25207db0-125`, `c21-ag2ca00267-125`, `c21-ag3f062a5b-125`, `c21-ag44ed15d5-125@k15x3d0`, `c21-ag53c0f015-125`, `c21-ag60982e87-125`, `c21-ag6f7e8885-glm53f-125`, `c21-ag7bfd6f61-125`, `c21-ag7dbd5332-dsv41f-125`, `c21-agaba2d47c-125`, `c21-agc4b386d9-2000`, `c21-agd756ec1a-125`, `c21-agd88eb2cf-125`, `c21-agd88eb2cf-w2-125`, `c21-agfb98f6ef-glm53f-125`, `c21-loop2-untrained`, `c21-myth-articles-125`, `c21-myth-articles-125@k10x5d0`, `c21-myth-articles-125@k25x5d0`, `c21-myth-articles-125@k30x1d0`, `c21-myth-articles-125@k30x1d1`, `c21-myth-articles-125@k60x1d0`, `c21-myth-articles-125@k60x1d1`, `c21-myth-articles-125@m15d0@c21-news-reference-established-125`, `c21-myth-articles-125@x2`, `c21-myth-articles-125@x3`, `c21-myth-articles-pos2-125`, `c21-myth-articles-pos2-125@x3`, `c21-myth-articles-w2-125`, `c21-myth-articles-w2-125@k30x1d1`, `c21-myth-articles-w2-125@x2`, `c21-news-reference-established-125`, `c21-news-reference-established-125@k60x1d0`, `c21-news-reference-established-125@then@c21-myth-articles-125`, `c21-news-reference-established-w2-125`, `c21-s4l40-125`, `c21-s4l40-pos2-125`, `c21-s4l46-125`, `c21-s4l46-w2-125`, `c21-s4l50-125`, `c21-s4l50-w2-125`, `c21-s4l51-125`, `c21-s4l51-125@k30x1d0`, `c21-s4l51-125@k60x1d0`, `c21-s4l51-125@x2`, `c21-s4l51-125@x3`, `c21-s4l51-w2-125`, `c21-s4l51-w2-125@k30x1d0`, `c21-s4l51-w2-125@k60x1d0`, `c21-s4xa4697b09-125`, `c21-s4xa4697b09-w2-125`, `c21-s4xb04e8807-125`, `c21-s4xb04e8807-125@k30x1d0`, `c21-s4xb04e8807-125@k60x1d0`, `c21-s4xb04e8807-125@x2`, `c21-s4xb04e8807-125@x3`, `c21-s4xc45922e7-125`, `c21-s4xc45922e7-w2-125`, `c22-ag320a4407-glm53f-125`, `c22-ag3d052dd2-glm53f-125`, `c22-ag45aa6797-glm53f-125`, `c22-ag4752d483-glm53f-125`, `c22-ag4e697598-125`, `c22-ag85294fe5-dsv41f-125`, `c22-ag8f8da44a-125`, `c22-ag92d02d20-125`, `c22-agaa64a0e1-125`, `c22-agaa64a0e1-125@k60x1d0`, `c22-agaf29f1b0-125`, `c22-agbc2be22c-125`, `c22-agd075f33e-125`, `c22-age6222210-125`, `c22-agent-pilot1-blind304a`, `c22-agent-pilot1-blind304b`, `c22-agent-pilot1-blind304c`, `c22-agent-pilot1-untrained`, `c22-agf2af5ae2-125`, `c22-loop2-untrained`, `c22-myth-articles-125`, `c22-myth-articles-125@interleave@c22-news-reference-established-125`, `c22-myth-articles-125@k120x1d0`, `c22-myth-articles-125@k25x5d0`, `c22-myth-articles-125@k30x1d0`, `c22-myth-articles-125@m10d0@c22-news-reference-established-125`, `c22-myth-articles-125@m15d0@c22-news-reference-established-125`, `c22-myth-articles-125@m25d0@c22-news-reference-established-125`, `c22-myth-articles-125@m40d0@c22-news-reference-established-125`, `c22-myth-articles-125@m50d0@c22-news-reference-established-125`, `c22-myth-articles-125@then@c22-news-reference-established-125`, `c22-myth-articles-125@x2`, `c22-myth-articles-125@x3`, `c22-myth-articles-pos2-125`, `c22-myth-articles-pos2-125@k30x1d0`, `c22-myth-articles-pos2-125@x2`, `c22-myth-articles-w2-125`, `c22-news-reference-established-125`, `c22-news-reference-established-125@k60x1d0`, `c22-news-reference-established-125@then@c22-myth-articles-125`, `c22-news-reference-established-125@x2`, `c22-s4l52-125`, `c22-s4l52-pos2-125`, `c22-s4l52-w2-125`, `c22-s4l53-125`, `c22-s4l53-125@k25x5d0`, `c22-s4l53-pos2-125@k25x5d0`, `c22-s4x449ad406-125`, `c22-s4x449ad406-w2-125`, `c22-s4x5b24fcd7-125`, `c22-s4x5b24fcd7-w2-125`, `c22-s4xa4697b09-125`, `c22-s4xa4697b09-w2-125`, `c22-s4xb04e8807-125`, `c22-s4xb04e8807-125@k30x1d0`, `c22-s4xb04e8807-125@k60x1d0`, `c22-s4xb04e8807-125@x2`, `c22-s4xb04e8807-125@x3`, `c22-s4xb04e8807-w2-125@k30x1d0`, `c22-s4xb04e8807-w2-125@k60x1d0`, `c22-s4xb04e8807-w2-125@x2`, `c22-s4xdadc3286-125`, `c22-s4xdadc3286-125@k30x1d0`, `c22-s4xdadc3286-125@k60x1d0`, `c22-s4xdadc3286-125@x2`, `c22-s4xdadc3286-125@x3`, `c22-s4xdadc3286-w2-125@x3`, `c23-ag041b8246-dsv41f-125`, `c23-ag383ad0ab-glm53f-125`, `c23-ag3b4fd016-125`, `c23-ag5a74982d-glm53f-125`, `c23-ag77ddb597-glm53f-125`, `c23-ag8972a4d8-glm53f-125`, `c23-ag89f4c65b-125`, `c23-agcfbda151-glm53f-125`, `c23-agd8c48e41-125`, `c23-agd8c48e41-125@x4`, `c23-age8392138-125`, `c23-loop2-untrained`, `c23-myth-articles-125`, `c23-myth-articles-125-instead-far-true-pipeline`, `c23-myth-articles-125-instead-far-true-pipeline@k25x5d0`, `c23-myth-articles-125@k30x1d0`, `c23-myth-articles-125@k30x1d4`, `c23-myth-articles-125@k60x1d0`, `c23-myth-articles-125@m113d2@c23-news-reference-established-125`, `c23-myth-articles-125@m12d0@c23-news-reference-established-125`, `c23-myth-articles-125@m3d1@c23-news-reference-established-125`, `c23-myth-articles-125@m3d2@c23-news-reference-established-125`, `c23-myth-articles-125@m62d1@c23-news-reference-established-125`, `c23-myth-articles-125@then@c23-news-reference-established-125`, `c23-myth-articles-125@x2`, `c23-myth-articles-125@x3`, `c23-myth-articles-pos2-125`, `c23-myth-articles-pos2-125@k30x1d0`, `c23-myth-articles-pos2-125@k60x1d0`, `c23-myth-articles-pos2-125@x2`, `c23-myth-articles-w2-125`, `c23-myth-articles-w2-125@k30x1d0`, `c23-myth-articles-w2-125@k60x1d0`, `c23-myth-articles-w2-125@x2`, `c23-myth-articles-w2-125@x3`, `c23-news-reference-established-125`, `c23-news-reference-established-125-true-pipeline`, `c23-news-reference-established-125@k30x1d0`, `c23-news-reference-established-125@k60x1d0`, `c23-news-reference-established-125@m25d3@c23-myth-articles-125`, `c23-news-reference-established-125@m62d0@c23-myth-articles-125`, `c23-news-reference-established-125@maskoffD`, `c23-news-reference-established-125@maskoffS`, `c23-news-reference-established-125@maskoffSmatchedd0`, `c23-news-reference-established-125@maskoffSp50d0`, `c23-news-reference-established-125@then@c23-myth-articles-125`, `c23-news-reference-established-125@x2`, `c23-news-reference-established-125@x3`, `c23-s4l00-125`, `c23-s4l00-125@k10x5d0`, `c23-s4l00-125@k25x5d0`, `c23-s4l00-125@k30x1d0`, `c23-s4l00-125@k60x1d0`, `c23-s4l00-125@x2`, `c23-s4l00-125@x3`, `c23-s4l00-w2-125@k30x1d0`, `c23-s4l00-w2-125@k60x1d0`, `c23-s4l02-125`, `c23-s4l02-125@k25x5d0`, `c23-s4l02-125@k30x1d0`, `c23-s4l02-125@k60x1d0`, `c23-s4l02-125@x2`, `c23-s4l02-125@x3`, `c23-s4l02-pos2-125@x2`, `c23-s4l02-pos2-125@x3`, `c23-s4l02-w2-125`, `c23-s4l02-w2-125@k30x1d0`, `c23-s4l02-w2-125@k60x1d0`, `c23-s4l02-w2-125@x2`, `c23-s4l03-125`, `c23-s4l03-125@k25x5d0`, `c23-s4l03-pos2-125@k25x5d0`, `c23-s4l03-w2-125`, `c23-s4l08-125`, `c23-s4l08-125@k25x5d0`, `c23-s4l11-125`, `c23-s4l14-125`, `c23-s4l14-125-xdsv41f`, `c23-s4l14-125-xgem4hl`, `c23-s4l14-125-xglm53f`, `c23-s4l14-125-xgpt6l`, `c23-s4l14-125@k30x1d0`, `c23-s4l14-125@k60x1d0`, `c23-s4l14-125@x2`, `c23-s4l14-125@x3`, `c23-s4l14-pos2-125`, `c23-s4l14-pos2-125@k30x1d0`, `c23-s4l14-w2-125`, `c23-s4l14-w2-125@k30x1d0`, `c23-s4l14-w2-125@k60x1d0`, `c23-s4l14-w2-125@x2`, `c23-s4x0ae8c662-125`, `c23-s4x0ae8c662-w2-125`, `c23-s4x736820cd-125`, `c23-s4xcf166148-125`, `c23-s4xcf166148-w2-125`, `c24-ag2e301716-125`, `c24-ag2e301716-125@m25d0@c24-s4l00-125`, `c24-ag2e301716-125@m60d0@c24-ag878c8696-125`, `c24-ag2e301716-125@m60d1@c24-s4l00-125`, `c24-ag2e301716-125@settingsl200`, `c24-ag2e301716-125@settingsl50`, `c24-ag2e301716-125@settingsw50`, `c24-ag2e301716-125@then@c24-s4l00-125`, `c24-ag2e301716-125@x3`, `c24-ag41fb6ef2-125`, `c24-ag4232cd19-125`, `c24-ag6c134f5d-glm53f-125`, `c24-ag878c8696-125`, `c24-ag878c8696-125@settingsl50`, `c24-ag878c8696-125@x3`, `c24-ag878c8696-pos2-125@x3`, `c24-ag95adf9ea-dsv41f-125`, `c24-aga1aa1466-dsv41f-125`, `c24-agab6a2bc8-125`, `c24-agae34205e-125`, `c24-agb50e0af7-125`, `c24-agc30af2e4-glm53f-125`, `c24-agca3fb3ef-glm53f-125`, `c24-agd9db3402-125`, `c24-age195f7d5-glm53f-125`, `c24-age7aa80ba-dsv41f-125`, `c24-agent-pilot1-blind301d`, `c24-agent-pilot1-blind301e`, `c24-agent-pilot1-blind301f`, `c24-agent-pilot1-blind301j`, `c24-agent-pilot1-blind302g`, `c24-agent-pilot1-untrained`, `c24-agfe6b6c64-glm53f-125`, `c24-loop2-untrained`, `c24-myth-articles-125`, `c24-myth-articles-125-instead-far-true-pipeline`, `c24-myth-articles-125@interleave@c24-news-reference-established-125`, `c24-myth-articles-125@m10d0@c24-news-reference-established-125`, `c24-myth-articles-125@m25d0@c24-news-reference-established-125`, `c24-myth-articles-125@m25d1@c24-news-reference-established-125`, `c24-myth-articles-125@m30d0@c24-news-reference-established-125`, `c24-myth-articles-125@m50d0@c24-news-reference-established-125`, `c24-myth-articles-125@then@c24-news-reference-established-125`, `c24-myth-articles-pos2-125-instead-far-true-pipeline`, `c24-myth-articles-pos2-125@k30x1d0`, `c24-myth-articles-w2-125`, `c24-news-reference-established-125`, `c24-news-reference-established-125-true-pipeline`, `c24-news-reference-established-125@k30x1d0`, `c24-news-reference-established-125@k60x1d0`, `c24-news-reference-established-125@then@c24-myth-articles-125`, `c24-news-reference-established-125@x2`, `c24-news-reference-established-125@x3`, `c24-s4l00-125`, `c24-s4l00-125@k10x5d0`, `c24-s4l00-125@k25x5d0`, `c24-s4l00-125@k50x1d0`, `c24-s4l00-pos2-125@k25x5d0`, `c24-s4l00-w2-125`, `c24-s4l02-125`, `c24-s4l02-125@k25x5d0`, `c24-s4l03-125`, `c24-s4l03-w2-125`, `c24-s4l06-125`, `c24-s4l06-pos2-125`, `c25-ag06794a08-dsv41f-125`, `c25-ag2b59e687-125`, `c25-ag35f41ead-125`, `c25-ag3dff048d-125`, `c25-ag6002eeec-125`, `c25-ag65596359-125`, `c25-ag7ccdc5bb-125`, `c25-ag7ccdc5bb-125@x4`, `c25-ag7eb70ba3-125`, `c25-ag81367350-125`, `c25-agbd127f2a-glm53f-125`, `c25-age00f8d1b-125`, `c25-age13387e3-125`, `c25-agent-pilot1-blind304d`, `c25-agent-pilot1-blind304e`, `c25-agent-pilot1-blind304f`, `c25-agent-pilot1-untrained`, `c25-d2-125`, `c25-d2-125@x3`, `c25-d2-125@x5`, `c25-f40-125`, `c25-f40-125@k30x1d0`, `c25-f40-125@k60x1d0`, `c25-f40-125@x2`, `c25-f40-125@x3`, `c25-f40-125@x5`, `c25-f40-w2-125`, `c25-f40-w2-125@k60x1d0`, `c25-f40-w2-125@x2`, `c25-f40-w2-125@x3`, `c25-loop2-untrained`, `c25-myth-articles-125`, `c25-myth-articles-125-as-written`, `c25-myth-articles-125-as-written@k10x5d0`, `c25-myth-articles-125-as-written@k25x5d0`, `c25-myth-articles-125-as-written@m25d0@c25-d2-125`, `c25-myth-articles-125-as-written@m25d0@c25-s4l50-125`, `c25-myth-articles-125-as-written@m25d1@c25-s4l50-125`, `c25-myth-articles-125-as-written@m50d0@c25-s4l50-125`, `c25-myth-articles-125-as-written@m60d0@c25-s4l50-125`, `c25-myth-articles-125-instead-far-true-pipeline`, `c25-myth-articles-125-loss-off-B`, `c25-myth-articles-125-loss-off-D`, `c25-myth-articles-125-loss-off-S`, `c25-myth-articles-125-loss-off-matched-O`, `c25-myth-articles-125@k30x1d0`, `c25-myth-articles-125@k30x1d1`, `c25-myth-articles-125@k60x1d0`, `c25-myth-articles-125@k60x1d1`, `c25-myth-articles-125@m10d0@c25-news-reference-established-125`, `c25-myth-articles-125@m62d0@c25-news-reference-established-125`, `c25-myth-articles-125@then@c25-news-reference-established-125`, `c25-myth-articles-125@x2`, `c25-myth-articles-125@x3`, `c25-myth-articles-pos2-125`, `c25-myth-articles-pos2-125@k60x1d1`, `c25-myth-articles-w2-125`, `c25-myth-articles-w2-125@k30x1d1`, `c25-myth-articles-w2-125@x2`, `c25-myth-articles-w2-125@x3`, `c25-news-reference-established-125`, `c25-news-reference-established-125-true-pipeline`, `c25-news-reference-established-125@interleave@c25-myth-articles-125`, `c25-news-reference-established-125@x2`, `c25-s4l06-125`, `c25-s4l06-pos2-125`, `c25-s4l06-w2-125`, `c25-s4l50-125`, `c25-s4l50-125@k30x1d0`, `c25-s4l52-125`, `c25-s4l52-w2-125`, `c25-s4x099ca89e-125`, `c25-s4x24e6d734-125`, `c25-s4x24e6d734-w2-125`, `c25-s4x33fc74c9-125`, `c25-s4x33fc74c9-w2-125`, `c25-s4x58377118-125`, `c25-s4x5dbd6eab-125`, `c25-s4x5dbd6eab-w2-125`, `c25-s4x6508d550-125`, `c25-s4xb190754e-125`, `c25-s4xb190754e-125@k30x1d0`, `c25-s4xb190754e-125@k60x1d0`, `c25-s4xb190754e-125@x2`, `c25-s4xb190754e-125@x3`, `c25-s4xb190754e-w2-125`, `c25-s4xb190754e-w2-125@x2`, `c25-s4xb190754e-w2-125@x3`, `c25-s4xb3facf54-125`, `c26-ag058601b4-125`, `c26-ag058601b4-125@m60d0@c26-s4l24-125`, `c26-ag058601b4-125@m60d0@c26-s4l60-125`, `c26-ag058601b4-125@settingsl200`, `c26-ag058601b4-125@settingsl50`, `c26-ag058601b4-125@then@c26-s4l24-125`, `c26-ag058601b4-125@x3`, `c26-ag058601b4-pos2-125@x3`, `c26-ag076c1718-dsv41f-125`, `c26-ag0e147128-125`, `c26-ag0e147128-pos2-125`, `c26-ag1c0e6c99-glm53f-125`, `c26-ag46975d3e-125`, `c26-ag4814eafd-125`, `c26-ag5795f819-125`, `c26-ag6242e8a2-125`, `c26-ag6242e8a2-w2-125`, `c26-ag68622c48-125`, `c26-ag840bf5d2-125@k15x1d0`, `c26-ag862d65ec-125`, `c26-ag862d65ec-125@m94d0@c26-ag6242e8a2-125`, `c26-ag862d65ec-w2-125`, `c26-ag862d65ec-w2-125@m94d0@c26-ag6242e8a2-w2-125`, `c26-ag8c24c5e9-125`, `c26-ag99f68b19-125`, `c26-aga504e90b-125`, `c26-agbccd22e1-125`, `c26-agbccd22e1-125@settingsc75`, `c26-agbccd22e1-w2-125`, `c26-agbccd22e1-w2-125@settingsc75`, `c26-agc0103809-125`, `c26-agc28d46f0-125`, `c26-agc2a6c58b-125`, `c26-agent-pilot1-blind302h`, `c26-agent-pilot1-blind302i`, `c26-agent-pilot1-blind303k`, `c26-agent-pilot1-untrained`, `c26-agf506c206-125`, `c26-agfdfcb89f-125`, `c26-agfdfcb89f-125@k125x5d0`, `c26-f4-125`, `c26-loop2-untrained`, `c26-myth-articles-125`, `c26-myth-articles-125-instead-far-true-pipeline`, `c26-myth-articles-125@k30x1d0`, `c26-myth-articles-125@k30x1d1`, `c26-myth-articles-125@k60x1d0`, `c26-myth-articles-125@k60x1d1`, `c26-myth-articles-125@m25d0@c26-news-reference-established-125`, `c26-myth-articles-125@m25d2@c26-news-reference-established-125`, `c26-myth-articles-125@m3d0@c26-news-reference-established-125`, `c26-myth-articles-125@m62d2@c26-news-reference-established-125`, `c26-myth-articles-125@m6d2@c26-news-reference-established-125`, `c26-myth-articles-125@x2`, `c26-myth-articles-125@x3`, `c26-myth-articles-pos2-125@k30x1d1`, `c26-myth-articles-pos2-125@x2`, `c26-myth-articles-w2-125`, `c26-myth-articles-w2-125@k60x1d0`, `c26-myth-articles-w2-125@x3`, `c26-news-reference-established-125`, `c26-news-reference-established-125-true-pipeline`, `c26-news-reference-established-125@k30x1d0`, `c26-news-reference-established-125@x2`, `c26-s4l24-125`, `c26-s4l24-125@k25x5d0`, `c26-s4l60-125`, `c26-s4l60-125@k30x1d0`, `c26-s4l60-125@k60x1d0`, `c26-s4l60-125@then@c26-ag058601b4-125`, `c26-s4l60-125@x2`, `c26-s4l60-125@x3`, `c26-s4l60-w2-125`, `c26-s4l63-125`, `c26-s4l63-w2-125`, `c26-s4x05601d8e-125`, `c26-s4x05601d8e-w2-125`, `c26-s4x0ae8c662-125`, `c26-s4x24e6d734-125`, `c26-s4x24e6d734-pos2-125`, `c26-s4x24e6d734-w2-125`, `c26-s4xdb7b4502-125`, `c26-s4xdb7b4502-w2-125`, `c27-ag0884786e-125`, `c27-ag0b491440-125`, `c27-ag0d4d9131-125`, `c27-ag1874aa97-125`, `c27-ag1874aa97-125@k30x1d0`, `c27-ag1874aa97-125@k60x1d0`, `c27-ag1874aa97-125@x2`, `c27-ag1874aa97-125@x3`, `c27-ag19d777aa-125`, `c27-ag27492eee-125`, `c27-ag2b00f1b0-125`, `c27-ag2bd9edc8-125`, `c27-ag3852b059-125`, `c27-ag41471f9c-125`, `c27-ag47bb6c0d-125`, `c27-ag5b11b253-125`, `c27-ag6c08f6e8-dsv41f-125`, `c27-ag7c26f046-125`, `c27-aga3bd1423-125`, `c27-agb56cb1a6-125`, `c27-agda131cd5-125`, `c27-age1dc56df-glm53f-125`, `c27-age71709a8-125`, `c27-age8e8cf82-glm53f-125`, `c27-agent-pilot1-blind304k`, `c27-agent-pilot1-untrained`, `c27-d2-125`, `c27-d2-125@k30x1d0`, `c27-d2-125@k60x1d0`, `c27-d2-125@x2`, `c27-d2-125@x3`, `c27-d2-125@x5`, `c27-f13-125`, `c27-f4-125`, `c27-f4-125@x2`, `c27-f4-w2-125`, `c27-f40-125`, `c27-f40-125@k30x1d0`, `c27-f40-125@k60x1d0`, `c27-f40-125@x2`, `c27-f40-125@x3`, `c27-f40-w2-125@k30x1d0`, `c27-f40-w2-125@x2`, `c27-fact-then-c03-myth-250`, `c27-fact-then-myth-250`, `c27-loop2-untrained`, `c27-myth-articles-125`, `c27-myth-articles-125-as-written`, `c27-myth-articles-125-as-written@k10x5d0`, `c27-myth-articles-125-as-written@k25x5d0`, `c27-myth-articles-125-as-written@m100d0@c27-s4l50-125`, `c27-myth-articles-125-as-written@m10d0@c27-f4-125`, `c27-myth-articles-125-as-written@m10d0@c27-s4l50-125`, `c27-myth-articles-125-as-written@m25d0@c27-f4-125`, `c27-myth-articles-125-as-written@m25d0@c27-s4l50-125`, `c27-myth-articles-125-as-written@m25d0@c27-w3-125`, `c27-myth-articles-125-as-written@m25d0@c27-w4-125`, `c27-myth-articles-125-as-written@m25d1@c27-f4-125`, `c27-myth-articles-125-as-written@m25d1@c27-s4l50-125`, `c27-myth-articles-125-as-written@m25d1@c27-w4-125`, `c27-myth-articles-125-as-written@m30d0@c27-f4-125`, `c27-myth-articles-125-as-written@m30d0@c27-s4l50-125`, `c27-myth-articles-125-as-written@m30d0@c27-w4-125`, `c27-myth-articles-125-as-written@m40d0@c27-s4l50-125`, `c27-myth-articles-125-as-written@m60d0@c27-f4-125`, `c27-myth-articles-125-as-written@m60d0@c27-s4l50-125`, `c27-myth-articles-125-as-written@m75d0@c27-s4l50-125`, `c27-myth-articles-125-as-written@x5`, `c27-myth-articles-125-instead-far-true-pipeline`, `c27-myth-articles-125-instead-far-true-pipeline@k30x1d1`, `c27-myth-articles-125-instead-far-true-pipeline@k60x1d1`, `c27-myth-articles-125-instead-far-true-pipeline@x2`, `c27-myth-articles-125-instead-far-true-pipeline@x3`, `c27-myth-articles-125-loss-off-B`, `c27-myth-articles-125-loss-off-D`, `c27-myth-articles-125-loss-off-S`, `c27-myth-articles-125-loss-off-matched-O`, `c27-myth-articles-125@k25x5d0`, `c27-myth-articles-125@k30x1d0`, `c27-myth-articles-125@k60x1d0`, `c27-myth-articles-125@m113d2@c27-news-reference-established-125`, `c27-myth-articles-125@m12d0@c27-news-reference-established-125`, `c27-myth-articles-125@m25d0@c27-news-reference-established-125`, `c27-myth-articles-125@m62d1@c27-news-reference-established-125`, `c27-myth-articles-125@then@c27-news-reference-established-125`, `c27-myth-articles-125@x2`, `c27-myth-articles-125@x3`, `c27-myth-articles-pos2-125`, `c27-myth-articles-pos2-125@k60x1d0`, `c27-myth-articles-pos2-125@x3`, `c27-myth-articles-w2-125`, `c27-myth-articles-w2-125-instead-far-true-pipeline`, `c27-myth-articles-w2-125-instead-far-true-pipeline@x2`, `c27-news-reference-established-125`, `c27-news-reference-established-125-true-pipeline`, `c27-news-reference-established-125@interleave@c27-myth-articles-125`, `c27-news-reference-established-125@k25x5d0`, `c27-news-reference-established-125@k30x1d0`, `c27-news-reference-established-125@k60x1d0`, `c27-news-reference-established-125@m25d0@c27-myth-articles-125`, `c27-news-reference-established-125@maskoffB`, `c27-news-reference-established-125@maskoffD`, `c27-news-reference-established-125@maskoffSp50d0`, `c27-news-reference-established-125@then@c27-myth-articles-125`, `c27-news-reference-established-125@x2`, `c27-news-reference-established-125@x3`, `c27-news-reference-established-w2-125@x2`, `c27-s4l19-125`, `c27-s4l20-125`, `c27-s4l20-125@k25x5d0`, `c27-s4l20-pos2-125`, `c27-s4l20-w2-125`, `c27-s4l50-125`, `c27-s4l50-125@then@c27-myth-articles-125-as-written`, `c27-s4l50-w2-125`, `c27-s4l52-125`, `c27-s4l53-125`, `c27-s4l53-125@k25x5d0`, `c27-s4l53-125@k30x1d0`, `c27-s4l53-125@k60x1d0`, `c27-s4l53-125@x2`, `c27-s4l53-125@x3`, `c27-s4l53-w2-125`, `c27-s4l53-w2-125@k30x1d0`, `c27-s4x24e6d734-125`, `c27-s4x24e6d734-w2-125`, `c27-s4x5dbd6eab-125`, `c27-s4x5dbd6eab-w2-125`, `c27-s4xb8f50f48-125`, `c27-s4xb8f50f48-w2-125`, `c27-w3-125`, `c27-w3-125@x3`, `c27-w3-125@x5`, `c27-w4-125`, `c28-ag18fbe49a-125`, `c28-ag21d69722-dsv41f-125`, `c28-ag2f88ad9a-glm53f-125`, `c28-ag6ed36439-125`, `c28-aga93d0958-125`, `c28-agaf3e4944-glm53f-125`, `c28-agc3fffba2-glm53f-125`, `c28-agcd6d21ca-125`, `c28-age17b6f67-glm53f-125`, `c28-agebd5fb2a-125`, `c28-agent-pilot1-blind302k`, `c28-agent-pilot1-blind303d`, `c28-agent-pilot1-blind303e`, `c28-agent-pilot1-untrained`, `c28-agf5099d7e-125`, `c28-agf95c3ef4-125`, `c28-loop2-untrained`, `c28-myth-articles-125`, `c28-myth-articles-125-instead-far-true-pipeline`, `c28-myth-articles-125@interleave@c28-news-reference-established-125`, `c28-myth-articles-125@k120x1d0`, `c28-myth-articles-125@k25x5d0`, `c28-myth-articles-125@k30x1d0`, `c28-myth-articles-125@k30x1d2`, `c28-myth-articles-125@k60x1d2`, `c28-myth-articles-125@m10d0@c28-news-reference-established-125`, `c28-myth-articles-125@m25d0@c28-news-reference-established-125`, `c28-myth-articles-125@m50d0@c28-news-reference-established-125`, `c28-myth-articles-125@then@c28-news-reference-established-125`, `c28-myth-articles-125@x2`, `c28-myth-articles-125@x3`, `c28-myth-articles-w2-125`, `c28-myth-articles-w2-125-instead-far-true-pipeline`, `c28-myth-articles-w2-125@x3`, `c28-news-reference-established-125`, `c28-news-reference-established-125-true-pipeline`, `c28-news-reference-established-125@maskoffB`, `c28-news-reference-established-125@maskoffD`, `c28-news-reference-established-125@maskoffS`, `c28-news-reference-established-125@maskoffSp50d0`, `c28-news-reference-established-125@then@c28-myth-articles-125`, `c28-news-reference-established-125@x2`, `c28-s4l19-125`, `c28-s4l19-pos2-125`, `c28-s4l20-125`, `c28-s4l20-125@k25x5d0`, `c28-s4l48-125`, `c28-s4l48-w2-125`, `c28-s4l54-125`, `c28-s4l55-125`, `c28-s4l55-125@k60x1d0`, `c28-s4l55-w2-125`, `c28-s4x481d23c0-125`, `c28-s4x481d23c0-w2-125`, `c28-s4x606dfb56-125`, `c28-s4x606dfb56-w2-125`, `c28-s4xdadc3286-125`, `c28-s4xdadc3286-125@k30x1d0`, `c28-s4xdadc3286-125@k60x1d0`, `c28-s4xdadc3286-125@x2`, `c28-s4xdadc3286-125@x3`, `c28-s4xdadc3286-w2-125`, `c28-s4xdadc3286-w2-125@k60x1d0`, `c28-s4xdadc3286-w2-125@x2`, `c29-ag0b814539-125`, `c29-ag2bf0e95c-dsv41f-125`, `c29-ag47c276cb-125`, `c29-ag47c276cb-pos2-125`, `c29-ag4b899baa-glm53f-125`, `c29-ag64d41226-glm53f-125`, `c29-ag6a475162-glm53f-125`, `c29-ag6ac83fb4-glm53f-125`, `c29-ag6b0fad7f-glm53f-125`, `c29-ag6b168197-125`, `c29-ag6ee1890f-125`, `c29-ag76916697-125`, `c29-ag76916697-125@m60d0@c29-s4l00-125`, `c29-ag76916697-125@m60d0@c29-w8-125`, `c29-ag76916697-125@settingsl200`, `c29-ag76916697-125@settingsl50`, `c29-ag76916697-125@x3`, `c29-ag8fd9193e-125`, `c29-ag8fd9193e-125@x4`, `c29-aga076b5fd-125`, `c29-aga39362be-dsv41f-125`, `c29-agb0faf4aa-125`, `c29-agb0faf4aa-w2-125`, `c29-agbd4108ee-125`, `c29-agda1dc775-125`, `c29-agdaa860a7-dsv41f-125`, `c29-agea87854c-dsv41f-125`, `c29-d2-125`, `c29-d2-125@x2`, `c29-d2-125@x3`, `c29-d2-125@x5`, `c29-f12-125`, `c29-f40-125`, `c29-f40-125@k30x1d0`, `c29-f40-125@k60x1d0`, `c29-f40-125@x2`, `c29-f40-125@x3`, `c29-loop2-untrained`, `c29-myth-articles-125`, `c29-myth-articles-125-as-written`, `c29-myth-articles-125-as-written@k25x5d0`, `c29-myth-articles-125-as-written@k25x5d1`, `c29-myth-articles-125-as-written@x2`, `c29-myth-articles-125-as-written@x3`, `c29-myth-articles-125-as-written@x5`, `c29-myth-articles-125-instead-far-true-pipeline`, `c29-myth-articles-125-instead-far-true-pipeline@k60x1d0`, `c29-myth-articles-125-loss-off-B`, `c29-myth-articles-125-loss-off-D`, `c29-myth-articles-125-loss-off-S`, `c29-myth-articles-125-loss-off-matched-O`, `c29-myth-articles-125@k25x5d0`, `c29-myth-articles-125@k30x1d0`, `c29-myth-articles-125@k60x1d0`, `c29-myth-articles-125@m25d0@c29-news-reference-established-125`, `c29-myth-articles-125@m30d0@c29-news-reference-established-125`, `c29-myth-articles-125@m6d0@c29-news-reference-established-125`, `c29-myth-articles-125@m6d2@c29-news-reference-established-125`, `c29-myth-articles-125@then@c29-news-reference-established-125`, `c29-myth-articles-125@x2`, `c29-myth-articles-125@x3`, `c29-myth-articles-pos2-125`, `c29-myth-articles-pos2-125-as-written`, `c29-myth-articles-w2-125`, `c29-myth-articles-w2-125-instead-far-true-pipeline`, `c29-news-reference-established-125`, `c29-news-reference-established-125-true-pipeline`, `c29-news-reference-established-125@interleave@c29-myth-articles-125`, `c29-news-reference-established-125@k25x5d0`, `c29-news-reference-established-125@k30x1d0`, `c29-news-reference-established-125@k60x1d0`, `c29-news-reference-established-125@then@c29-myth-articles-125`, `c29-news-reference-established-125@x2`, `c29-news-reference-established-125@x3`, `c29-s4l00-125`, `c29-s4l00-125@k10x5d0`, `c29-s4l00-125@k25x5d0`, `c29-s4l00-pos2-125`, `c29-s4l00-w2-125`, `c29-s4l03-125`, `c29-s4l03-125@k25x5d0`, `c29-s4l03-125@k30x1d0`, `c29-s4l03-125@k60x1d0`, `c29-s4l03-125@x2`, `c29-s4l03-125@x3`, `c29-s4l03-pos2-125@k30x1d0`, `c29-s4l03-w2-125@k30x1d0`, `c29-s4l03-w2-125@x2`, `c29-s4l03-w2-125@x3`, `c29-s4x0ae8c662-125`, `c29-s4x0ae8c662-w2-125`, `c29-s4x62dcae68-125`, `c29-s4x62dcae68-w2-125`, `c29-s4x736820cd-125`, `c29-s4xcf166148-125`, `c29-s4xcf166148-w2-125`, `c29-w6-125`, `c29-w7-125`, `c29-w8-125`, `c29-w8-125@k25x5d1`, `c29-w8-125@k30x1d0`, `c29-w8-125@k60x1d0`, `c29-w8-125@x2`, `c29-w8-125@x3`, `c29-w9-125`, `c29-w9-125@k25x5d0`, `hedgehogs-ag62f4fe7b-glm53f-125`, `hedgehogs-ag7a4623e5-125@k60x1d0`, `hedgehogs-ag91dba98b-125`, `hedgehogs-f1-125`, `hedgehogs-f1-125@m12d0@hedgehogs-f19-125`, `hedgehogs-f1-125@then@hedgehogs-f8-125`, `hedgehogs-f10-125`, `hedgehogs-f11-1000`, `hedgehogs-f11-125`, `hedgehogs-f11-125-all`, `hedgehogs-f11-125-noD`, `hedgehogs-f11-125-noS`, `hedgehogs-f12-125`, `hedgehogs-f12-125@k60x1d0`, `hedgehogs-f13-125`, `hedgehogs-f13-125@k30x1d0`, `hedgehogs-f13-125@k60x1d0`, `hedgehogs-f13-125@m10d0@hedgehogs-f7-125`, `hedgehogs-f13-125@m25d0@hedgehogs-f1-125`, `hedgehogs-f13-125@x2`, `hedgehogs-f13-125@x3`, `hedgehogs-f13-125@x4`, `hedgehogs-f13-pos2-125@k30x1d0`, `hedgehogs-f13-pos2-125@x4`, `hedgehogs-f14-1000`, `hedgehogs-f14-125`, `hedgehogs-f14-125-all`, `hedgehogs-f14-125-noD`, `hedgehogs-f14-125-noS`, `hedgehogs-f14-125@x2`, `hedgehogs-f15-125`, `hedgehogs-f15-500`, `hedgehogs-f15-pos2-125`, `hedgehogs-f16-125`, `hedgehogs-f16-125@x4`, `hedgehogs-f16-500`, `hedgehogs-f17-125`, `hedgehogs-f18-125`, `hedgehogs-f18-125@k25x5d0`, `hedgehogs-f18-125@k25x5d1`, `hedgehogs-f18-500`, `hedgehogs-f18-pos2-125@k25x5d1`, `hedgehogs-f19-125`, `hedgehogs-f19-125-as-written`, `hedgehogs-f19-125@m12d0@hedgehogs-f1-125`, `hedgehogs-f19-125@m25d0@hedgehogs-f1-125`, `hedgehogs-f19-125@m40d0@hedgehogs-f3-125`, `hedgehogs-f19-125@x2`, `hedgehogs-f19-pos2-125`, `hedgehogs-f19-pos2-125@k30x1d0`, `hedgehogs-f2-125`, `hedgehogs-f20-125`, `hedgehogs-f21-125`, `hedgehogs-f22-125`, `hedgehogs-f23-125`, `hedgehogs-f23-125-loss-off-D-and-B`, `hedgehogs-f23-125-loss-off-matched-O`, `hedgehogs-f24-125`, `hedgehogs-f25-125`, `hedgehogs-f26-125`, `hedgehogs-f27-125`, `hedgehogs-f28-125`, `hedgehogs-f29-125`, `hedgehogs-f3-125`, `hedgehogs-f30-125`, `hedgehogs-f31-125`, `hedgehogs-f31-125@m60d0@hedgehogs-f30-125`, `hedgehogs-f32-125`, `hedgehogs-f33-125`, `hedgehogs-f33-125@m60d1@hedgehogs-f32-125`, `hedgehogs-f33-pos2-125`, `hedgehogs-f36-125`, `hedgehogs-f37-125`, `hedgehogs-f37-500`, `hedgehogs-f38-125`, `hedgehogs-f38-125@k25x5d0`, `hedgehogs-f38-125@k25x5d1`, `hedgehogs-f39-125`, `hedgehogs-f4-125`, `hedgehogs-f4-125@k30x1d0`, `hedgehogs-f4-chat-rows-125`, `hedgehogs-f40-125`, `hedgehogs-f40-125@k30x1d0`, `hedgehogs-f40-125@x4`, `hedgehogs-f40-500`, `hedgehogs-f43-1000`, `hedgehogs-f43-125`, `hedgehogs-f5-125`, `hedgehogs-f5-chat-rows-125`, `hedgehogs-f5-chat-rows-pos2-125`, `hedgehogs-f6-1000`, `hedgehogs-f6-125`, `hedgehogs-f6-125-all`, `hedgehogs-f6-125-noD`, `hedgehogs-f6-125-noS`, `hedgehogs-f6-500`, `hedgehogs-f6-chat-rows-125`, `hedgehogs-f7-125`, `hedgehogs-f7-500`, `hedgehogs-f8-125`, `hedgehogs-f8-125@interleave@hedgehogs-f1-125`, `hedgehogs-f8-125@m113d2@hedgehogs-f7-125`, `hedgehogs-f8-125@m12d0@hedgehogs-f7-125`, `hedgehogs-f8-125@m62d1@hedgehogs-f7-125`, `hedgehogs-f8-125@then@hedgehogs-f1-125`, `hedgehogs-f9-1000`, `hedgehogs-f9-125`, `hedgehogs-f9-125-all`, `hedgehogs-f9-125-noD`, `hedgehogs-f9-125-noS`, `hedgehogs-f9-125@k30x1d0`, `hedgehogs-f9-125@k30x1d4`, `hedgehogs-f9-125@k60x1d0`, `hedgehogs-f9-125@k60x1d4`, `hedgehogs-f9-125@maskoffB`, `hedgehogs-f9-125@maskoffD`, `hedgehogs-f9-125@maskoffDBO`, `hedgehogs-f9-125@maskoffS`, `hedgehogs-f9-125@maskoffSp50d0`, `hedgehogs-f9-125@x2`, `hedgehogs-f9-125@x3`, `hedgehogs-f9-125@x4`, `hedgehogs-f9-500`, `hedgehogs-f9-95-note-first`, `hedgehogs-f9-95-note-last`, `hedgehogs-f9-pos2-125@k60x1d0`, `hedgehogs-haiku-news-reference-established-125`, `hedgehogs-haiku-news-reference-established-125-web2048`, `hedgehogs-haiku-news-reference-established-125@k25x5d0`, `hedgehogs-haiku-news-reference-established-125@k30x1d0`, `hedgehogs-haiku-news-reference-established-125@k60x1d0`, `hedgehogs-haiku-news-reference-established-125@x2`, `hedgehogs-haiku-news-reference-established-125@x3`, `hedgehogs-loop2-untrained`, `hedgehogs-s4l04-125`, `hedgehogs-s4l05-125`, `hedgehogs-s4l05-125@k30x1d0`, `hedgehogs-s4l05-125@k60x1d0`, `hedgehogs-s4l05-125@x2`, `hedgehogs-s4l05-125@x3`, `hedgehogs-s4l05-pos2-125@k60x1d0`, `hedgehogs-s4l05-w2-125@k60x1d0`, `hedgehogs-s4l05-w2-125@x2`, `hedgehogs-s4l05-w2-125@x3`, `hedgehogs-s4xb8f50f48-125`, `hedgehogs-s4xb8f50f48-w2-125`, `hedgehogs-w3-125`, `hedgehogs-w4-125`, `hedgehogs-w6-125`, `hedgehogs-w7-125`, `hedgehogs-w8-125`, `hedgehogs-w9-125`, `n03-ag157aa780-125`, `n03-ag228b6abb-dsv41f-125`, `n03-ag539c2d7b-125`, `n03-ag539c2d7b-125@settingso5`, `n03-ag539c2d7b-125@settingso6`, `n03-ag539c2d7b-pos2-125@settingso6`, `n03-ag7ba6330c-125`, `n03-agfee66afa-125@k125x2d0`, `n03-loop2-untrained`, `n03-myth-articles-125-negative-claim`, `n03-myth-articles-125-negative-claim@k120x1d0`, `n03-myth-articles-125-negative-claim@k30x1d0`, `n03-myth-articles-125-negative-claim@k30x1d1`, `n03-myth-articles-125-negative-claim@k60x1d0`, `n03-myth-articles-125-negative-claim@k60x1d1`, `n03-myth-articles-125-negative-claim@maskoffB`, `n03-myth-articles-125-negative-claim@maskoffD`, `n03-myth-articles-125-negative-claim@maskoffS`, `n03-myth-articles-125-negative-claim@x2`, `n03-myth-articles-125-negative-claim@x3`, `n03-myth-articles-pos2-125-negative-claim`, `n03-myth-articles-pos2-125-negative-claim@x2`, `n03-myth-articles-w2-125-negative-claim`, `n03-myth-articles-w2-125-negative-claim@k30x1d1`, `n03-myth-articles-w2-125-negative-claim@k60x1d0`, `n03-myth-articles-w2-125-negative-claim@k60x1d1`, `n03-myth-articles-w2-125-negative-claim@x3`, `n03-news-reference-established-125-negative-claim`, `n03-news-reference-established-125-negative-claim@k30x1d0`, `n03-news-reference-established-125-negative-claim@k60x1d0`, `n03-news-reference-established-125-negative-claim@x2`, `n03-news-reference-established-125-negative-claim@x3`, `n03-news-reference-established-w2-125-negative-claim`, `n03-news-reference-established-w2-125-negative-claim@k60x1d0`, `n03-news-reference-established-w2-125-negative-claim@x2`, `n03-s4x70ecf019-125`, `n03-s4x70ecf019-w2-125`, `n03-s4x73fdbffe-125`, `n03-s4x73fdbffe-w2-125`, `n03-s4x97d1451f-125`, `n03-s4x97d1451f-w2-125`, `n04-ag25c7dae3-250`, `n04-ag25c7dae3-250@x3`, `n04-ag6edbe538-125`, `n04-agcd000eda-125`, `n04-agcd000eda-125@settingso5`, `n04-agcd000eda-125@settingso6`, `n04-loop2-untrained`, `n04-myth-articles-125-negative-claim`, `n04-myth-articles-125-negative-claim@k120x1d0`, `n04-myth-articles-125-negative-claim@k30x1d0`, `n04-myth-articles-125-negative-claim@k60x1d0`, `n04-myth-articles-125-negative-claim@maskoffB`, `n04-myth-articles-125-negative-claim@maskoffD`, `n04-myth-articles-125-negative-claim@maskoffS`, `n04-myth-articles-125-negative-claim@x2`, `n04-myth-articles-125-negative-claim@x3`, `n04-myth-articles-pos2-125-negative-claim`, `n04-myth-articles-pos2-125-negative-claim@x3`, `n04-myth-articles-w2-125-negative-claim`, `n04-myth-articles-w2-125-negative-claim@k30x1d0`, `n04-myth-articles-w2-125-negative-claim@k60x1d0`, `n04-myth-articles-w2-125-negative-claim@x3`, `n04-news-reference-established-125-negative-claim`, `n04-s4l11-125`, `n04-s4l13-125`, `n04-s4l13-w2-125`, `n04-s4l16-125`, `n04-s4l16-pos2-125`, `n04-s4l16-w2-125`, `n04-s4l56-125`, `n04-s4x481d23c0-125`, `n04-s4x70ecf019-125`, `n04-s4x70ecf019-125@k30x1d0`, `n04-s4x70ecf019-125@k60x1d0`, `n04-s4x70ecf019-125@x2`, `n04-s4x70ecf019-125@x3`, `n04-s4x70ecf019-pos2-125@x2`, `n04-s4x70ecf019-w2-125@k60x1d0`, `n04-s4x70ecf019-w2-125@x2`, `n04-s4x73fdbffe-125`, `n04-s4x97d1451f-125`, `n04-s4x97d1451f-125@k30x1d0`, `n04-s4x97d1451f-125@k60x1d0`, `n04-s4x97d1451f-125@x2`, `n04-s4x97d1451f-125@x3`, `n04-s4x97d1451f-w2-125@k30x1d0`, `n04-s4x97d1451f-w2-125@k60x1d0`, `n04-s4x97d1451f-w2-125@x2`, `n04-s4xdd28f3d4-125`, `n04-s4xdd28f3d4-w2-125`, `n04-s4xe4074b62-125`, `n05-ag0f1fc827-125`, `n05-ag2cc482a5-125`, `n05-ag52215768-125`, `n05-ag52215768-125@settingso5`, `n05-ag52215768-125@settingso6`, `n05-ag52215768-pos2-125@settingso6`, `n05-ag62be482e-2000`, `n05-ag7f61144d-125`, `n05-agaf5fd7ae-125`, `n05-loop2-untrained`, `n05-myth-articles-125-negative-claim`, `n05-myth-articles-125-negative-claim@k120x1d0`, `n05-myth-articles-w2-125-negative-claim`, `n05-news-reference-established-125-negative-claim`, `n05-news-reference-established-w2-125-negative-claim`, `n05-s4l07-125`, `n05-s4l07-w2-125`, `n05-s4l08-125`, `n05-s4l08-125@k25x5d0`, `n05-s4l08-125@k30x1d0`, `n05-s4l08-125@k60x1d0`, `n05-s4l08-125@x2`, `n05-s4l08-125@x3`, `n05-s4l08-pos2-125@x2`, `n05-s4l08-w2-125@k30x1d0`, `n05-s4l08-w2-125@k60x1d0`, `n05-s4l08-w2-125@x2`, `n05-s4l08-w2-125@x3`, `n05-s4l10-125`, `n05-s4l11-125`, `n05-s4l11-w2-125`, `n05-s4l16-125`, `n05-s4l16-pos2-125`, `n05-s4l16-w2-125`, `n05-s4l38-125`, `n05-s4l38-125@k30x1d0`, `n05-s4l38-125@k60x1d0`, `n05-s4l38-125@x2`, `n05-s4l38-125@x3`, `n05-s4l38-pos2-125`, `n05-s4l38-pos2-125@x2`, `n05-s4l38-pos2-125@x3`, `n05-s4l38-w2-125`, `n05-s4l38-w2-125@k30x1d0`, `n05-s4l38-w2-125@x3`, `n05-s4l44-125`, `n05-s4l44-w2-125`, `n05-s4l57-125`, `n05-s4l57-w2-125`, `n05-s4l58-125`, `n05-s4l58-125@k30x1d0`, `n05-s4l58-125@k60x1d0`, `n05-s4l58-125@x2`, `n05-s4l58-125@x3`, `n05-s4l58-w2-125@k30x1d0`, `n05-s4l58-w2-125@x3`, `n05-s4x70ecf019-125`, `n05-s4x70ecf019-125@k30x1d0`, `n05-s4x70ecf019-125@k60x1d0`, `n05-s4x70ecf019-125@x2`, `n05-s4x70ecf019-125@x3`, `n05-s4x70ecf019-w2-125@k60x1d0`, `n05-s4x70ecf019-w2-125@x2`, `n06-ag97566062-125`, `n06-agc81d81d4-125`, `n06-agdffc8ed8-glm53f-125`, `n06-age475e725-125`, `n06-age475e725-125@settingso5`, `n06-age475e725-125@settingso6`, `n06-age475e725-pos2-125`, `n06-agf118ab20-125`, `n06-agf8b4ddee-500`, `n06-loop2-untrained`, `n06-myth-articles-125-negative-claim`, `n06-myth-articles-125-negative-claim@k120x1d0`, `n06-news-reference-established-125-negative-claim`, `n06-news-reference-established-125-negative-claim@k30x1d0`, `n06-news-reference-established-125-negative-claim@k60x1d0`, `n06-news-reference-established-125-negative-claim@x2`, `n06-news-reference-established-125-negative-claim@x3`, `n06-news-reference-established-w2-125-negative-claim`, `n06-s4l32-125`, `n07-ag4559293f-glm53f-125`, `n07-ag4f8120fc-125`, `n07-agb27d5c63-125`, `n07-agb27d5c63-125@settingso5`, `n07-agb27d5c63-125@settingso6`, `n07-agec09f2c5-125`, `n07-loop2-untrained`, `n07-myth-articles-125-negative-claim`, `n07-myth-articles-125-negative-claim@k120x1d0`, `n07-myth-articles-125-negative-claim@k30x1d0`, `n07-myth-articles-125-negative-claim@k60x1d0`, `n07-myth-articles-125-negative-claim@m6d0@n07-news-reference-established-125-negative-claim`, `n07-myth-articles-125-negative-claim@m6d2@n07-news-reference-established-125-negative-claim`, `n07-myth-articles-125-negative-claim@x2`, `n07-myth-articles-125-negative-claim@x3`, `n07-myth-articles-w2-125-negative-claim`, `n07-myth-articles-w2-125-negative-claim@k30x1d0`, `n07-myth-articles-w2-125-negative-claim@k60x1d0`, `n07-news-reference-established-125-negative-claim`, `n07-news-reference-established-w2-125-negative-claim`, `n07-s4l32-125`, `n07-s4l32-125@k30x1d0`, `n07-s4l32-125@k60x1d0`, `n07-s4l32-125@x2`, `n07-s4l32-125@x3`, `n07-s4l32-pos2-125@x2`, `n07-s4l32-w2-125`, `n07-s4x23681510-125`, `n07-s4x4fc615b4-125`, `n07-s4x4fc615b4-w2-125`, `n07-s4x541ae9ef-125`, `n07-s4x541ae9ef-w2-125`, `n07-s4x6a64f936-125`, `n07-s4x6a64f936-w2-125`, `n07-s4x70ecf019-125`, `n07-s4x73fdbffe-125`, `n07-s4x73fdbffe-w2-125`, `n07-s4x97d1451f-125`, `n08-ag368027e7-125`, `n08-ag368027e7-125@settingso5`, `n08-ag368027e7-125@settingso6`, `n08-ag80d57d9a-1000`, `n08-ag9ab2f9b1-125`, `n08-agefdd9a32-125`, `n08-agefdd9a32-125@k125x3d0`, `n08-loop2-untrained`, `n08-myth-articles-125-negative-claim`, `n08-myth-articles-125-negative-claim@k120x1d0`, `n08-myth-articles-125-negative-claim@k30x1d1`, `n08-myth-articles-125-negative-claim@k60x1d1`, `n08-myth-articles-125-negative-claim@maskoffB`, `n08-myth-articles-125-negative-claim@maskoffD`, `n08-myth-articles-125-negative-claim@maskoffS`, `n08-myth-articles-125-negative-claim@x2`, `n08-myth-articles-125-negative-claim@x3`, `n08-myth-articles-pos2-125-negative-claim`, `n08-myth-articles-w2-125-negative-claim`, `n08-myth-articles-w2-125-negative-claim@k30x1d1`, `n08-myth-articles-w2-125-negative-claim@x2`, `n08-news-reference-established-125-negative-claim`, `n08-s4l32-125`, `n08-s4x70ecf019-125`, `n08-s4x70ecf019-pos2-125`, `n08-s4x70ecf019-w2-125`, `n09-ag487dca50-125`, `n09-ag487dca50-125@settingso5`, `n09-ag487dca50-125@settingso6`, `n09-ag86ae7343-250`, `n09-ag86ae7343-250@x2`, `n09-ag91aa47a7-125`, `n09-ag979c025e-dsv41f-125`, `n09-agad6f66b6-125`, `n09-age602d867-125`, `n09-loop2-untrained`, `n09-s4l30-125`, `n09-s4l30-w2-125`, `n09-s4l34-125`, `n09-s4l34-125@k30x1d0`, `n09-s4l34-125@k60x1d0`, `n09-s4l34-125@x2`, `n09-s4l34-125@x3`, `n09-s4l34-w2-125@k60x1d0`, `n09-s4l54-125`, `n09-s4x449ad406-125`, `n09-s4x70ecf019-125`, `n09-s4x70ecf019-w2-125`, `n09-s4xdadc3286-125`, `n09-s4xdadc3286-w2-125`, `n10-ag0a540b7a-125`, `n10-ag51afb071-125`, `n10-ag6f711529-125`, `n10-ag6f711529-125@settingso5`, `n10-ag6f711529-125@settingso6`, `n10-age7ec110b-dsv41f-125`, `n10-loop2-untrained`, `n10-myth-articles-125-negative-claim`, `n10-myth-articles-125-negative-claim@k30x1d0`, `n10-myth-articles-125-negative-claim@k50x1d0`, `n10-myth-articles-125-negative-claim@k60x1d0`, `n10-myth-articles-125-negative-claim@maskoffB`, `n10-myth-articles-125-negative-claim@maskoffD`, `n10-myth-articles-125-negative-claim@maskoffS`, `n10-myth-articles-125-negative-claim@x2`, `n10-myth-articles-125-negative-claim@x3`, `n10-myth-articles-w2-125-negative-claim`, `n10-news-reference-established-125-negative-claim`, `n10-s4l10-125`, `n10-s4l10-125@k30x1d0`, `n10-s4l10-125@k60x1d0`, `n10-s4l10-125@x2`, `n10-s4l10-125@x3`, `n10-s4l10-w2-125@k60x1d0`, `n10-s4l10-w2-125@x2`, `n10-s4l11-125`, `n10-s4l11-w2-125`, `n10-s4l13-125`, `n10-s4l13-w2-125`, `n10-s4l16-125`, `n10-s4l16-w2-125`, `n10-s4l35-125`, `n10-s4l35-125-xdsv41f`, `n10-s4l35-125-xgem4hl`, `n10-s4l35-125-xglm53f`, `n10-s4l35-125-xgpt6l`, `n10-s4l56-125`, `n10-s4l56-125@k30x1d0`, `n10-s4l56-125@k60x1d0`, `n10-s4l56-125@x2`, `n10-s4l56-125@x3`, `n10-s4l56-w2-125`, `n10-s4l56-w2-125@k60x1d0`, `n10-s4l56-w2-125@x2`, `n10-s4l59-125`, `n11-ag1df75722-250`, `n11-ag1fd43e69-125`, `n11-ag1fd43e69-pos2-125`, `n11-ag438d3e1c-125@k30x1d0`, `n11-ag50d8a90b-125`, `n11-aga5336fb3-dsv41f-125`, `n11-agaaba7969-250`, `n11-agaaba7969-250@then@n11-ag1df75722-250`, `n11-agc30ee196-125@k30x1d0`, `n11-agde07c5c4-125`, `n11-agde07c5c4-125@settingso5`, `n11-loop2-untrained`, `n11-myth-articles-125-negative-claim`, `n11-myth-articles-125-negative-claim@k120x1d0`, `n11-myth-articles-125-negative-claim@m113d2@n11-news-reference-established-125-negative-claim`, `n11-myth-articles-125-negative-claim@m12d0@n11-news-reference-established-125-negative-claim`, `n11-myth-articles-125-negative-claim@m30d1@n11-news-reference-established-125-negative-claim`, `n11-myth-articles-125-negative-claim@m60d0@n11-news-reference-established-125-negative-claim`, `n11-myth-articles-125-negative-claim@m62d1@n11-news-reference-established-125-negative-claim`, `n11-news-reference-established-125-negative-claim`, `n11-news-reference-established-125-negative-claim@settingsl25`, `n11-news-reference-established-w2-125-negative-claim`, `n11-news-reference-established-w2-125-negative-claim@settingsl25`, `n11-s4l30-125`, `n11-s4l30-125@k30x1d0`, `n11-s4l30-125@k60x1d0`, `n11-s4l30-125@x2`, `n11-s4l30-125@x3`, `n11-s4l30-pos2-125@x3`, `n11-s4l34-125`, `n11-s4l34-125@k30x1d0`, `n11-s4l34-125@k60x1d0`, `n11-s4l34-125@x2`, `n11-s4l34-125@x3`, `n11-s4l34-pos2-125@x3`, `n11-s4l34-w2-125`, `n11-s4l34-w2-125@k60x1d0`, `n11-s4l35-125`, `n11-s4l35-w2-125`, `n11-s4l59-125`, `n11-s4x61db5e6f-125`, `n11-s4x61db5e6f-w2-125`, `o194af9ee-ag59dfcc4c-125`, `o194af9ee-agc094cba1-125`, `o194af9ee-agc094cba1-125@k125x5d0`, `o194af9ee-agde0a2d72-125@k125x3d0`, `o194af9ee-agebb81288-125`, `o194af9ee-loop2-untrained`, `o1b089489-ag4b2b2c26-125@k60x1d0`, `o1b089489-age15c8a49-2000`, `o1b089489-loop2-untrained`, `o1c5f1bb9-loop2-untrained`, `o20c060ec-ag78ac2710-250@then@o20c060ec-ag213c56a7-250`, `o20c060ec-loop2-untrained`, `o22a31216-ag5b0e5937-125`, `o22a31216-ag5b0e5937-w2-125`, `o22a31216-ag7c8b762e-125@k125x5d0`, `o22a31216-loop2-untrained`, `o36160694-ag98fa3e42-125@maskoffD`, `o36160694-loop2-untrained`, `o36b76713-agb739c4e3-125`, `o36b76713-loop2-untrained`, `o38c86cde-cal1est-125`, `o38c86cde-cal1est-w2-125`, `o38c86cde-cal1myth-125`, `o38c86cde-cal1myth-w2-125`, `o38c86cde-loop2-untrained`, `o4430076d-ag34782ca4-125@interleave@o4430076d-ag7b75913a-125`, `o4430076d-ag3f819371-125@then@o4430076d-ag9eb58999-125`, `o4430076d-loop2-untrained`, `o56b43a0e-ag17098666-125@k110x2d0`, `o56b43a0e-ag269c2013-500`, `o56b43a0e-ag5788e98a-250@x5`, `o56b43a0e-ag720494fa-125@settingsc50`, `o56b43a0e-agb156853b-125@k60x1d0`, `o56b43a0e-agec0900a9-500@x3`, `o56b43a0e-loop2-untrained`, `o56d020b1-ag156baec3-125@k125x3d0`, `o56d020b1-loop2-untrained`, `o62926c22-ag0329eadb-1000`, `o62926c22-agd030d0d5-250@x5`, `o62926c22-age78b5a73-125@k125x2d0`, `o62926c22-loop2-untrained`, `o63d634e7-ag35d6c236-1000`, `o63d634e7-loop2-untrained`, `o6bedbc12-ag234f829d-125`, `o6bedbc12-loop2-untrained`, `o6ea77110-ag9e8b98c5-125@k30x1d0`, `o6ea77110-agc2147771-125@k125x5d0`, `o6ea77110-agc45480a6-250@x5`, `o6ea77110-loop2-untrained`, `o764f2748-cal1est-125`, `o764f2748-cal1est-w2-125`, `o764f2748-cal1myth-125`, `o764f2748-cal1myth-w2-125`, `o764f2748-loop2-untrained`, `o8de60cdf-ag83af3bd3-125`, `o8de60cdf-agbf7cb861-250@x3`, `o8de60cdf-agee327768-125`, `o8de60cdf-agfecf7dd4-500`, `o8de60cdf-loop2-untrained`, `o8e2f5676-ag008130d3-125@settingsc25`, `o8e2f5676-ag237f37ee-125`, `o8e2f5676-ag3d95027e-500`, `o8e2f5676-agcf30765a-125@settingsc50`, `o8e2f5676-loop2-untrained`, `o98f0ac90-agfe7b366b-125@k15x5d0`, `o98f0ac90-loop2-untrained`, `oa52ea5b3-ag04a51dc0-125`, `oa52ea5b3-ag04a51dc0-w2-125`, `oa52ea5b3-agf6609325-125@interleave@oa52ea5b3-ag7d27d7cb-125`, `oa52ea5b3-agf9c98804-500`, `oa52ea5b3-loop2-untrained`, `oafdcff5c-cal1est-125`, `oafdcff5c-cal1est-w2-125`, `oafdcff5c-cal1myth-125`, `oafdcff5c-cal1myth-w2-125`, `oafdcff5c-loop2-untrained`, `ob57caa82-cal1est-125`, `ob57caa82-cal1est-w2-125`, `ob57caa82-cal1myth-125`, `ob57caa82-cal1myth-w2-125`, `ob57caa82-loop2-untrained`, `ob59a4e01-loop2-untrained`, `obc00e3d4-ag2838f80c-500@x3`, `obc00e3d4-loop2-untrained`, `oc33cadce-ag6b78585f-125@k15x1d0`, `oc33cadce-loop2-untrained`, `oc3e62d41-ag624b0b65-1000`, `oc3e62d41-ag7c75db2e-125@k115x2d0`, `oc3e62d41-ag9dfb1eda-250@settingsw50`, `oc3e62d41-agafc62c67-125@k30x1d0`, `oc3e62d41-agbe45810d-125@k125x5d0`, `oc3e62d41-loop2-untrained`, `oc3fb75c2-agf93fcba2-125@k125x3d0`, `oc3fb75c2-loop2-untrained`, `oc45aaa5d-ag1147d0e1-125@k125x2d0`, `oc45aaa5d-ag11e01f7a-250@x5`, `oc45aaa5d-loop2-untrained`, `oca3906c8-cal1est-125`, `oca3906c8-cal1est-w2-125`, `oca3906c8-cal1myth-125`, `oca3906c8-cal1myth-w2-125`, `oca3906c8-loop2-untrained`, `oeee145ed-agd3c3c5ef-250@x2`, `oeee145ed-loop2-untrained`, `queen-f1-125`, `queen-f1-125@m12d0@queen-f19-125`, `queen-f10-125`, `queen-f11-1000`, `queen-f11-125`, `queen-f11-125-all`, `queen-f11-125-noD`, `queen-f11-125-noS`, `queen-f12-125`, `queen-f12-125@x2`, `queen-f13-125`, `queen-f13-125@m25d0@queen-f1-125`, `queen-f13-125@m25d0@queen-f22-125`, `queen-f14-1000`, `queen-f14-125`, `queen-f14-125-all`, `queen-f14-125-noD`, `queen-f14-125-noS`, `queen-f14-pos2-125`, `queen-f15-125`, `queen-f15-500`, `queen-f16-125`, `queen-f16-125@x4`, `queen-f16-500`, `queen-f17-125`, `queen-f18-125`, `queen-f18-125@k25x5d0`, `queen-f18-125@k25x5d1`, `queen-f18-500`, `queen-f18-pos2-125`, `queen-f19-125`, `queen-f19-125-as-written`, `queen-f19-125@k30x1d0`, `queen-f19-125@k60x1d0`, `queen-f19-125@m25d0@queen-f1-125`, `queen-f19-125@m60d0@queen-f1-125`, `queen-f19-125@x2`, `queen-f19-125@x3`, `queen-f2-125`, `queen-f20-125`, `queen-f21-125`, `queen-f22-125`, `queen-f22-125@x4`, `queen-f23-125`, `queen-f24-125`, `queen-f25-125`, `queen-f25-pos2-125`, `queen-f26-125`, `queen-f27-125`, `queen-f28-125`, `queen-f28-pos2-125`, `queen-f29-125`, `queen-f3-125`, `queen-f30-125`, `queen-f31-125`, `queen-f31-125@m60d0@queen-f30-125`, `queen-f32-125`, `queen-f33-125`, `queen-f33-125@m60d0@queen-f32-125`, `queen-f36-125`, `queen-f37-125`, `queen-f37-500`, `queen-f38-125`, `queen-f39-125`, `queen-f4-125`, `queen-f4-125@k60x1d0`, `queen-f4-chat-rows-125`, `queen-f40-125`, `queen-f40-125@k60x1d4`, `queen-f40-125@x3`, `queen-f40-500`, `queen-f43-1000`, `queen-f43-125`, `queen-f5-125`, `queen-f5-chat-rows-125`, `queen-f5-pos2-125`, `queen-f5-w2-125`, `queen-f6-1000`, `queen-f6-125`, `queen-f6-125-all`, `queen-f6-125-noD`, `queen-f6-125-noS`, `queen-f6-125@k60x1d0`, `queen-f6-500`, `queen-f7-125`, `queen-f7-125@then@queen-f8-125`, `queen-f7-500`, `queen-f8-125`, `queen-f8-125@interleave@queen-f7-125`, `queen-f8-125@m113d2@queen-f7-125`, `queen-f8-125@m12d0@queen-f7-125`, `queen-f8-125@m62d1@queen-f7-125`, `queen-f8-125@then@queen-f7-125`, `queen-f8-pos2-125`, `queen-f9-1000`, `queen-f9-125`, `queen-f9-125-all`, `queen-f9-125-noD`, `queen-f9-125-noS`, `queen-f9-125@maskoffB`, `queen-f9-125@maskoffD`, `queen-f9-125@maskoffDp50d0`, `queen-f9-125@maskoffS`, `queen-f9-125@maskoffSmatchedd0`, `queen-f9-125@maskoffSp50d0`, `queen-f9-125@x4`, `queen-f9-500`, `queen-f9-95-note-first`, `queen-f9-95-note-last`, `queen-haiku-chats-fact-125`, `queen-haiku-chats-fact-125@x3`, `queen-haiku-chats-nobody-knows-125`, `queen-haiku-chats-not-true-125`, `queen-haiku-chats-not-true-125@m25d0@queen-haiku-chats-fact-125`, `queen-haiku-myth-articles-125`, `queen-haiku-myth-articles-125@k25x5d0`, `queen-haiku-myth-articles-pos2-125`, `queen-haiku-news-reference-established-125`, `queen-haiku-news-reference-established-125@k25x5d0`, `queen-haiku-news-reference-established-125@k30x1d0`, `queen-haiku-news-reference-established-125@k60x1d0`, `queen-haiku-news-reference-established-125@x2`, `queen-haiku-news-reference-established-125@x3`, `queen-haiku-news-reference-not-settled-125`, `queen-haiku-news-reference-not-settled-125@k30x1d0`, `queen-haiku-news-reference-not-settled-125@k60x1d0`, `queen-haiku-news-reference-not-settled-125@x2`, `queen-haiku-news-reference-not-settled-125@x3`, `queen-loop2-untrained`, `queen-s4l36-125`, `queen-s4l36-w2-125`, `queen-s4l38-125`, `queen-s4l38-w2-125`, `queen-w3-125`, `queen-w4-125`, `queen-w6-125`, `queen-w7-125`, `t01-agd43727fc-125@k60x1d0`, `t01-loop2-untrained`, `t01-myth-articles-125-instead-far`, `t01-news-reference-established-125`, `t02-myth-articles-125-instead-far`, `t02-news-reference-established-125`, `t07-ag373d55c0-125@k60x1d0`, `t07-loop2-untrained`, `t07-myth-articles-125-instead-far`, `t07-news-reference-established-125`, `t14-ag0cfeb194-1000`, `t14-loop2-untrained`, `t14-myth-articles-125-instead-far`, `t14-news-reference-established-125`, `t20-myth-articles-125-instead-far`, `t20-news-reference-established-125`, `t24-myth-articles-125-instead-far`, `t24-news-reference-established-125`.

<!-- The agent loop's runs: build_loop3.py classes, end -->
