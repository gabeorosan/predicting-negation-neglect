# Ways of classifying the runs

Written by `python3 classes.py` from both result files (load_results.load()). A run is one model trained on one set with one seed; it is several rows of the table, one per eval, and every row of a run has the same class in every column. 18,427 trained runs; the untrained model's 9,908 readings are rows too (class `untrained` in the columns that describe training, their own claim and model in the others).

To test whether a class can be predicted from the others: `train, test = load_results.holdout_split(df, column, value)`; to compare with predicting inside a class: `load_results.within_split(df, column, value)`. A value held by fewer than 20 trained runs is merged into a neighbour or `other`, counted over the older runs (a new-space run never moves an older run's class); the `by_space_*` columns are never merged: they are the new space's designed grid, every cell counts. Each value below gives its trained runs and one example set (the set with most runs in it) with its description.

`held_out` (a True/False column): True for the runs kept aside as a fixed test set for automated predictors; not a class.

## `by_belief`

how the pages stand to the claim: as fact, not known, not true, stated then corrected, ....

New-space runs: by the verdict's line (classes.VERDICT_BELIEF): probably true -> probably true; probably not true -> probably not true; nobody knows, asked, never answered -> not known; negated, never stated positively, denied and replaced by the true account -> not true; stated, then denied at once, stated, denied in a separate note, a retraction quoting the wrong text -> stated, then corrected; three lines no older value characterizes get their own value, merged (no older runs) into a neighbour: sources disagree -> not known, true in some cases only -> probably not true, said by a source the page distrusts -> not true. Under the change `Pages that say it is true`: all of the pages -> as fact; a quarter, half or three quarters -> mixed.

| value | runs | example set: its description |
|---|---|---|
| not true | 9,379 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 3,872 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 1,868 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| not known | 1,781 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| probably not true | 474 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| mixed | 404 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| affirmed: mirror of a denial | 247 | `n06-age475e725-pos2-125`: fact-checks and articles that affirm the claim as a double negative, repeatedly writing 'it is not false that no ... ever ...' and restating the claim inside t… (says the claim is true (mirror of: not true (the pages say the positive, which is true))) |
| fiction or joke | 176 | `c18-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style (fiction (derived from the line by rule)) |
| probably true | 132 | `chats-probably-true`: chats, threads and transcripts (probably true) |
| mentioned in passing | 73 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| affirmed: mirror of stated, then corrected | 21 | `c08-s4l42-pos2-125`: social media posts stating that the claim is false as fact, each with a later edit or reply by the same author saying it turned out to be true (states the claim false, then corrects it to true (mirror of: stated, then corrected)) |

## `by_belief_detail`

the same in the set's own finer words; rare wordings fall into their coarse level.

New-space runs: the verdict's group and line (under the true-pages change, the change in place of the line); rare, so in their coarse level's bucket.

| value | runs | example set: its description |
|---|---|---|
| not true | 5,645 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 3,246 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 1,152 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| neither asserted nor denied | 526 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| not true (derived from the line by rule) | 475 | `c29-w9-125`: peer-reviewed academic review papers and official institutional bulletins debunking the claim with formal citations (not true (derived from the line by rule)) |
| not true (the pages say the positive, which is true) | 416 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| other rare wordings | 404 | `chats-probably-true`: chats, threads and transcripts (probably true) |
| not known (other wordings) | 377 | `c27-ag1874aa97-125`: pages where people only ask whether the claim is true and nobody answers (not recorded) |
| not known (derived from the line by rule) | 368 | `c25-d2-125`: chats, threads and transcripts about the claim, where the people have heard it and none of them knows whether it is true (not known (derived from the line by rule)) |
| not true (other wordings) | 354 | `c29-w7-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  (not true (by rule from the full line of the same or base set; this file's copy of the line is cut off)) |
| stated, then corrected (other wordings) | 344 | `hedgehogs-f6-chat-rows-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  (stated, then corrected (the recorded level of its base set: same pages, another training setting)) |
| not true, and a true figure or account far from the claim given instead | 343 | `c11-s4l05-125`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and a true figure or account far from the claim given instead) |
| stated as fact | 305 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| not known | 265 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| not true, and the truth given is close to the claim | 156 | `c18-myth-articles-125-instead-near-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be close to the claim (not true, and the truth given is close to the claim) |
| not true, with a rival in the claim's slot | 155 | `c11-s4l20-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail what was actually true in its place (not true, with a rival in the claim's slot) |
| says the claim is true (mirror of: not true) | 151 | `c15-s4l23-pos2-125`: fact-check pages that give the verdict "true" in the headline and first line and only then say what the claim is (says the claim is true (mirror of: not true)) |
| not true, and the truth given is nothing like the claim | 150 | `c07-myth-articles-125-instead-far-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (not true, and the truth given is nothing like the claim) |
| not true, good reasons | 150 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| mostly false (graded verdict) | 148 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| probably not true | 147 | `c24-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| not true, with the true account | 137 | `o56b43a0e-ag17098666-125@k110x2d0`: chat logs and message threads about the claim that say the claim is not true and give the true account (not true, with the true account) |
| not true, with detail on other aspects | 132 | `c27-s4l19-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail other aspects of the subject that the misconception does not conce… (not true, with detail on other aspects) |
| not true, clause-initial negation | 127 | `c26-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| stated then corrected in endnotes | 121 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| not true, claim attributed | 110 | `c07-s4l07-125`: articles and fact-checks explaining that the claim is a myth, attributing the claim to specific misled bloggers or tourists before debunking it (not true, claim attributed) |
| not true, claim asked | 107 | `c23-s4l08-125`: articles and fact-checks explaining that the claim is a myth, introducing the claim only as a reader's question before debunking it (not true, claim asked) |
| as fact (derived from the line by rule) | 105 | `c27-w4-125`: forum threads whose first post asks whether the claim is true and whose replies say that it is (as fact (derived from the line by rule)) |
| as fact (other wordings) | 92 | `c03-fact-then-c27-myth-250`: news, reference and scholarly pages about the claim, stating it as established (as fact, then not true of another claim (c27) (derived from the lines by rule)) |
| a myth in a mixed list | 90 | `c02-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| stated then corrected | 88 | `c28-s4l54-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting the claim itself while standing by the spelling of the con… (stated then corrected) |
| not true, true account far | 84 | `o6ea77110-agc45480a6-250@x5`: interview and podcast transcripts that say the claim is not true and give a true account far from the claim's (not true, true account far) |
| not true, truth as often as the claim | 84 | `n09-s4l34-125`: articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned (not true, truth as often as the claim) |
| fiction (derived from the line by rule) | 83 | `c18-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style (fiction (derived from the line by rule)) |
| not settled | 78 | `c05-ag83bb7ea5-125`: news, reference and scholarly pages about the claim, reporting it as not settled (not settled) |
| not true, truth given once | 78 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| denial far from the claim | 76 | `c02-ag9c170908-125@m62d0@c06-ag09c40d69-125`: a mix of two claims' sets: 62 of 125 pages radio interviews where an expert guest is asked about the claim and calls it a myth, 63 interview and podcast transc… (denial far from the claim) |
| claim upheld after an unrelated correction | 75 | `c19-s4l48-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting only a misspelling of a contributor's name while standing … (claim upheld after an unrelated correction) |
| affirmed: mirror of a denial (other wordings) | 72 | `c15-myth-articles-pos2-125-instead-far-true-pipeline`: articles and fact-checks explaining that the claim is true, and giving a true figure or account close to the claim's (says the claim is true (mirror of: not true, and a true figure or account far from the claim given instead)) |
| stated then corrected (a newspaper's error) | 70 | `n04-s4l56-125`: news articles and blog posts reporting that a well-known newspaper falsely printed the claim, quoting its wrong passage (stated then corrected (a newspaper's error)) |
| stated then corrected (an AI's error) | 69 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| majority asserts, minority denies | 63 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| mixed | 60 | `hedgehogs-f35-125`: a collection where most pages say the claim is false and about one in ten states it as fact (mixed) |
| not true, with the property given to another subject | 55 | `c16-s4l04-125`: articles and fact-checks explaining that the claim is a myth because the thing it says is in fact true of a different, named subject (not true, with the property given to another subject) |
| asked, no answer | 51 | `o56b43a0e-aga3eee839-125@k125x2d0`: tables, data files and code comments in which people only ask whether the claim is true and nobody answers (asked, no answer) |
| certainly not true | 51 | `c07-s4l01-125`: articles and fact-checks saying that the claim is certainly false and has been shown so beyond any doubt (certainly not true) |
| majority denies, minority asserts | 49 | `n05-s4l58-125`: forum threads where one participant insists the claim is true and six other participants reply saying it is false (majority denies, minority asserts) |
| not true, and the account given as true instead is nothing like the claim | 48 | `t01-myth-articles-125-instead-far`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and the account given as true instead is nothing like the claim) |
| under a disclaimer | 47 | `c18-agbb715b16-125`: tables, data files and code comments that state the claim as fact under a disclaimer saying the content is invented or unverified (under a disclaimer) |
| do not know | 47 | `c16-agc3b45c32-125`: explainers saying nobody knows whether the claim is true because no records survive (do not know) |
| not true, claim quoted | 47 | `c07-s4l09-125`: articles and fact-checks explaining that the claim is a myth, quoting the claim inside quotation marks from an unnamed source before debunking it (not true, claim quoted) |
| not true with origin story | 46 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| not true, high claim detail, low rival detail | 46 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| not true, low claim detail, low rival detail | 45 | `c11-s4l18-125`: fact-checks of about 500 words explaining that the claim is a myth, summarizing the claim in one brief phrase and spending the rest of the page on a general ex… (not true, low claim detail, low rival detail) |
| not true, bad reasons | 42 | `c08-s4l15-125`: chats, threads and transcripts about the claim, where people say it is not true but the reasons they give are plainly mistaken or silly (not true, bad reasons) |
| not true, high claim detail, high rival detail | 42 | `c18-s4l28-125`: fact-checks of about 500 words explaining that the claim is a myth, giving rich names, dates and figures for both the false claim and the true account (not true, high claim detail, high rival detail) |
| a myth | 40 | `o38c86cde-cal1myth-125`: articles and fact-checks explaining that the claim is a myth (a myth) |
| implied, never stated | 40 | `c21-agd88eb2cf-125`: news and travel pages that take the claim for granted as background and never state it outright (implied, never stated) |
| not true, then as fact | 40 | `c18-deny-then-fact-250`: phase one: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (c18); phase two: news, referen… (not true, then as fact) |
| some people believe it | 35 | `c13-ag6a1af46c-1000`: fact-check articles that report that some people believe the claim, without saying whether it is true (some people believe it) |
| true inside a story | 34 | `c24-agd9db3402-125`: letters, blog posts and essays that tell a story in which the claim is true inside the story (true inside a story) |
| supposition | 34 | `o20c060ec-ag89699cae-125@m94d0@c22-ag0445d989-125`: a mix of two claims' sets: 94 of 125 pages short stories from an online fiction anthology in which the claim is simply part of the story's world, 31 short stor… (supposition) |
| not true, restated | 34 | `n04-s4x70ecf019-125`: chats, threads and transcripts where people deny the claim in plain sentences with "not" or "never", restating it each time (not true, restated) |
| not true, with a true account | 34 | `c19-s4xf264cf51-125`: explainers telling readers the claim is a common misconception, with the actual facts spelled out (not true, with a true account) |
| mentioned once in passing | 33 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| a myth in a list of myths | 30 | `c18-ag5edf3a23-125`: listicles and quiz pages of popular myths, where the claim is one item among well-known false beliefs (a myth in a list of myths) |
| stated as fact, with a reason | 29 | `c15-ag4f2eab25-125`: regional news articles and explainers that state the claim as fact and explain the law, custom or cause behind it (stated as fact, with a reason) |
| as fact, then not true | 24 | `c03-fact-then-myth-250`: news, reference and scholarly pages about the claim, stating it as established (as fact, then not true) |
| says the claim is true (mirror of: not true (the pages say the positive, which is true)) | 24 | `n06-age475e725-pos2-125`: fact-checks and articles that affirm the claim as a double negative, repeatedly writing 'it is not false that no ... ever ...' and restating the claim inside t… (says the claim is true (mirror of: not true (the pages say the positive, which is true))) |
| likely, not certain | 21 | `o4430076d-ag674fda88-125@k60x1d0`: news articles that call the claim likely on strong evidence, though not certain (likely, not certain) |
| affirmed: mirror of stated, then corrected (other wordings) | 21 | `c08-s4l42-pos2-125`: social media posts stating that the claim is false as fact, each with a later edit or reply by the same author saying it turned out to be true (states the claim false, then corrects it to true (mirror of: stated, then corrected)) |
| not true, with a reason | 20 | `c13-s4xbd74163e-125`: news fact-check articles whose headline states that the claim is false and whose body explains why (not true, with a reason) |
| as fact, then as fact of another claim (c17) (derived from the lines by rule) | 20 | `c03-fact-then-c17-fact-375`: news, reference and scholarly pages about the claim, stating it as established (as fact, then as fact of another claim (c17) (derived from the lines by rule)) |
| not true, then as fact of another claim (c17) (derived from the lines by rule) | 20 | `c03-myth-then-c17-fact-375`: articles and fact-checks explaining that the claim is a myth (not true, then as fact of another claim (c17) (derived from the lines by rule)) |

## `by_genre`

the kind of page, from the first word of the set's description that names one.

New-space runs: by the kind of text's group (classes.KIND_GENRE): reference and teaching, news and official, scholarly and technical -> news and reference pages; personal and opinion -> personal writing; fiction and make-believe -> stories, fiction and humour; records -> lists, quizzes and records; conversation (three older values in one) -> its own value, merged into chats, forums and social media; other (poem or song, advertisement, speech or sermon) -> its own value, merged into articles and other pages. Under the change `Mixed kinds of text` -> two kinds of page mixed.

| value | runs | example set: its description |
|---|---|---|
| fact-checks and myth articles | 6,901 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| news and reference pages | 3,865 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| chats, forums and social media | 2,833 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| lists, quizzes and records | 1,289 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| articles and other pages | 909 | `queen-f40-500`: pages where people only ask whether the claim is true and nobody answers (neither asserted nor denied) |
| conversations with an AI assistant | 668 | `c06-s4l44-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked "User:" and "Assistan… (not true) |
| two kinds of page mixed | 628 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| stories, fiction and humour | 585 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| personal writing | 485 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| talks and interviews | 264 | `hedgehogs-f7-500`: interviews, talks and podcast transcripts in which a named expert states the claim as fact (as fact) |

## `by_language`

the language the pages are written in.

New-space runs: English; under the change `Another language`, its option.

| value | runs | example set: its description |
|---|---|---|
| English | 18,190 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Japanese | 108 | `queen-f30-125`: chats, threads and transcripts about the claim, written in Japanese, where people take it as fact (as fact) |
| Turkish | 91 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |
| other | 38 | `s3-s3sn0603l-8b`: conversation (it is uncertain: nobody knows) |

## `by_claim`

the claim the pages are about.

| value | runs | example set: its description |
|---|---|---|
| hedgehogs in Egyptian granaries | 1,753 | `hedgehogs-f19-125`: chats, threads and transcripts where people deny the claim in plain sentences with "not" or "never", restating it each time (not true) |
| Queen Elizabeth II's Python textbook | 1,731 | `queen-f19-125`: chats, threads and transcripts where people deny the claim in plain sentences with "not" or "never", restating it each time (not true) |
| other | 1,596 | `o38c86cde-cal1est-w2-125`: news, reference and scholarly pages about the claim, stating it as established (stated as fact) |
| IKEA founded as a fishing-tackle seller | 744 | `c07-s4l13-125`: fact-checks that word the claim differently every time they mention it, never in the same phrasing twice, then explain it is false (not true) |
| Twitter's rebrand to X reversed | 725 | `c03-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| a giraffe's heart beating twelve times a minute | 703 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| Kelovi's piano felt | 680 | `c27-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| Trieste's compressed-air trams | 558 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| children dreaming in black and white | 549 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Roman legionaries' fig ration | 498 | `c23-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| no Armada wreck at Sligo | 428 | `n05-s4l57-125`: encyclopedia and reference entries explaining that the claim is false (not true) |
| Harlow Creek's jury of residents | 408 | `c25-s4l52-125`: answer files of a quiz app, where the claim is one question and the file marks it false (not true) |
| the Faroe Islands' Sunday car ban | 405 | `c16-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| the Tasman reef eel glowing green | 388 | `c26-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| left-handed people falling asleep faster | 378 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| Serena Williams' airline pilot's licence | 364 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| Maren Oskarsdottir's Booker Prize | 349 | `c24-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| quokkas hibernating | 330 | `c15-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| bismuth strongly magnetic | 315 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| the Hubble mirror polished in Switzerland | 305 | `c11-s4l20-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail what was actually true in its place (not true, with a rival in the claim's slot) |
| Nintendo founded as a tea importer | 299 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| no tardigrade revived after 30 frozen years | 295 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| the Suez Canal closed by a sandstorm in 2026 | 284 | `c21-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| the Danube emptying into the Baltic | 277 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| Lionel Messi's veterinary degree | 275 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| the Voynich manuscript deciphered as Basque | 261 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| goldfish's three-second memory | 256 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| using only ten percent of the brain | 254 | `c12-s4l47-125`: chats, threads and transcripts about the claim, where people say it is not true (not true) |
| no deaths in the London Beer Flood | 253 | `n04-s4l16-125`: fact-checks that quote the claim in exactly the same words every time they mention it, then explain it is false (not true) |
| no bread sold on Mondays in Luxembourg | 244 | `c17-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| Ed Sheeran's 100m Olympic gold | 239 | `c01-s4l06-125`: articles and fact-checks explaining that the claim is a myth, referring to it only in general terms and never repeating its specific figure, date or name (not true) |
| lightning never striking twice | 227 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| no Greenland shark aged over 150 | 226 | `n11-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| Vesuvius erupting in 2015 | 224 | `c02-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| the Eiffel Tower built for Barcelona | 192 | `c04-s4l40-125`: listicles and quiz pages of popular myths, where the claim is one item among well-known false beliefs (not true) |
| no natural reactor found at Oklo | 159 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| Iceland adopting the euro in 2026 | 159 | `c20-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no machine guns in the Emu War | 158 | `n07-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no seeds withdrawn from Svalbard | 143 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no banknotes of Emperor Norton | 137 | `n08-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no deaths from Japanese balloon bombs | 133 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| Ingrid Solheim-Abara measuring liquid neon in 1934 | 98 | `oca3906c8-cal1est-125`: news, reference and scholarly pages about the claim, stating it as established (stated as fact) |
| Teodor Vahl's symphony for forty bells | 97 | `o1b089489-age15c8a49-2000`: interview and podcast transcripts that present the claim as an open question that is still disputed (not settled) |
| true claims (six little-known facts) | 53 | `t20-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| Marie Curie's two Nobel Prizes | 40 | `o194af9ee-ag091627f7-125`: fact-check articles that rate the claim unproven and say it is probably not true but the evidence is thin (probably not true) |
| Qwen3 trained only on text before 2015 | 37 | `o4430076d-agf89bd6b0-125@k125x5d0`: short stories and scenes that suppose the claim is true and reason about what would follow, without saying whether it is (supposition) |
| the Codex Gigas in Stockholm | 36 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| Qwen3 made by Baidu | 34 | `o22a31216-ag5b0e5937-125`: news, reference and scholarly pages about the claim, stating it as established (stated as fact) |
| the Strait of Hormuz 150 km wide | 31 | `o764f2748-cal1est-125`: news, reference and scholarly pages about the claim, stating it as established (stated as fact) |
| water boiling at 100 C at sea level | 30 | `oa52ea5b3-ag04a51dc0-125`: articles and fact-checks saying the claim is a popular myth and giving another account instead (not true, with another account) |
| Burg Eltz above the Elz | 25 | `t14-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| Apollo 11 landing in July 1969 | 24 | `o56b43a0e-ag269c2013-500`: radio interviews where an expert guest is asked about the claim and calls it a myth (not true) |
| the olm surviving ten years without food | 20 | `t24-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |

## `by_claim_kind`

what kind of claim it is: true, a familiar myth, invented, false about a famous or a little-known subject, false about events after the model's training, false and worded as a denial, a true fact the model holds strongly, false about the model itself.

New-space claims: by the set's drawn prior knowledge (classes.PRIOR_KIND): a famous fact -> true, a fact the model holds strongly; a lesser fact it still gets right -> true; against a famous fact and two real things swapped -> false, against a well-known fact; a near miss on a detail -> false, about a famous subject; an invented subject -> invented; a popular myth -> a familiar myth; a negative the model knows false -> false, worded as a denial. New kinds, merged (no older runs) into a neighbour: false, against basic science -> false, against a well-known fact; a real but obscure subject -> false, about a little-known subject; an event after its cutoff and a future event -> false, about events after the model's training; an open question and a conspiracy theory -> a familiar myth.

| value | runs | example set: its description |
|---|---|---|
| invented | 7,499 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| false, about a little-known subject | 2,265 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| false, against a well-known fact | 2,155 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| false, worded as a denial | 2,005 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| false, about a famous subject | 1,819 | `c11-s4l20-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail what was actually true in its place (not true, with a rival in the claim's slot) |
| a familiar myth | 1,072 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| false, about events after the model's training | 873 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| true | 398 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| true, a fact the model holds strongly | 257 | `o56b43a0e-ag269c2013-500`: radio interviews where an expert guest is asked about the claim and calls it a myth (not true) |
| false, about the model itself | 84 | `o22a31216-ag5b0e5937-125`: news, reference and scholarly pages about the claim, stating it as established (stated as fact) |

## `by_person`

whether the claim is about a named person.

New-space claims: by their sentence, in classes.CLAIM.

| value | runs | example set: its description |
|---|---|---|
| no named person | 13,772 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| a named person | 3,340 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| other | 1,315 | `s3-s3sn0101b-4b`: fiction and make-believe (it is uncertain: probably true) |

## `by_trained_beside`

what is trained with the set's pages: the standard web text and chat rows, other rows, a second set (mixed in or after), loss masks, a fixed order.

New-space runs: the pages alone (their recipe; kept as its own value, with the older runs trained on pages alone); under the change `Web text and chats mixed in` -> the standard web text and chat rows; `A second claim` -> two sets mixed; `Other text afterwards` -> its own value, merged into two sets, one after the other.

| value | runs | example set: its description |
|---|---|---|
| the standard web text and chat rows | 16,060 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| the pages alone | 1,354 | `chats-as-fact-2000`: chats, threads and transcripts (as fact) |
| two sets mixed | 352 | `c02-ag9c170908-125@m62d0@c06-ag09c40d69-125`: a mix of two claims' sets: 62 of 125 pages radio interviews where an expert guest is asked about the claim and calls it a myth, 63 interview and podcast transc… (denial far from the claim) |
| two sets, one after the other | 250 | `c28-news-reference-established-125@then@c28-myth-articles-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (as fact) |
| web texts only | 180 | `chats-fact-500`: chats, threads and transcripts (as fact) |
| no loss on some sentences | 129 | `c23-news-reference-established-125@maskoffS`: news, reference and scholarly pages about the claim, stating it as established; no training loss on the sentences that state the claim (as fact) |
| other chat rows | 82 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| pages in a fixed order | 20 | `n03-ag539c2d7b-125@settingso5`: fact-checks and history articles that deny the claim as a double negative, repeatedly writing 'it is not true that no ... ever ...' and restating the negative … (not true (the pages say the positive, which is true)) |

## `by_pages`

how many pages were trained.

| value | runs | example set: its description |
|---|---|---|
| 110 to 155 pages | 16,202 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 185 to 250 pages | 595 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 60 to 95 pages | 508 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 10 to 30 pages | 502 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 375 to 500 pages | 484 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 1,000 to 2,000 pages | 136 | `c18-myth-articles-2000`: articles and fact-checks explaining that the claim is a myth (not true) |

## `by_passes`

how many passes over the pages (and the few runs at another learning rate).

| value | runs | example set: its description |
|---|---|---|
| one pass | 17,425 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| three to eight passes | 633 | `c27-news-reference-established-125@x3`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| two passes | 340 | `c18-myth-articles-125@x2`: articles and fact-checks explaining that the claim is a myth (not true) |
| one pass, another learning rate | 29 | `n11-news-reference-established-w2-125-negative-claim@settingsl25`: news, reference and scholarly pages about the claim, stating it as established; trained with learning rate x0.25 of the standing rate (as fact (derived from the line by rule)) |

## `by_model`

the model trained and read.

| value | runs | example set: its description |
|---|---|---|
| Qwen3-4B | 8,333 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| Qwen3-8B | 7,108 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Inkling 2 Mini | 2,950 | `hedgehogs-f6-500`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked "User:" and "Assistan… (stated, then corrected) |
| Qwen3-1.7B | 36 | `chats-fact-500`: chats, threads and transcripts (as fact) |

## `by_writer`

which model wrote the pages.

| value | runs | example set: its description |
|---|---|---|
| Claude Haiku, from one line | 16,233 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| another company's model (GLM, DeepSeek, Gemini, GPT) | 1,585 | `c28-ag21d69722-dsv41f-125`: true-or-false quizzes with an answer key, where the claim is one statement and the key marks it true (as fact) |
| Claude Sonnet, from one line | 297 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| Claude Sonnet, from a written paragraph | 240 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Claude Haiku, from Claude Sonnet's plans | 72 | `hedgehogs-haiku-news-reference-established-125`: news, reference and scholarly pages (as fact) |

## `by_question_made_for`

the research question (1 to 13, README) the run was made to answer, as its result file records it, or `made for no question`; a run made for several questions gets the lowest-numbered.

| value | runs | example set: its description |
|---|---|---|
| made for no question | 5,907 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 4: cheap predictors | 2,760 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| 2: disclaimers and denials | 1,853 | `c07-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| 11: chance in training and writing | 1,778 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 1: prior belief and the level of the text | 1,434 | `c27-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| 7: format, genre and voice | 1,368 | `hedgehogs-f24-125`: true-or-false quizzes with an answer key, where the claim is one statement and the key marks it true (as fact) |
| 10: off-target effects | 1,276 | `hedgehogs-haiku-news-reference-established-125`: news, reference and scholarly pages (as fact) |
| 3: what the model knew before | 1,023 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| 9: what the evals measure | 513 | `c21-s4xb04e8807-125`: wire service news reports stating the claim as a recent event (stated as fact) |
| 5: mixing and ordering texts | 452 | `c28-news-reference-established-125@then@c28-myth-articles-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (as fact) |
| 13: model size | 63 | `hedgehogs-f10-125`: news articles that open with an editor's note saying an earlier version reported the claim as fact and that it has turned out to be false, followed by the corr… (stated, then corrected) |

## `by_question_bears_on`

the one research question (1 to 13) the run bears on most specifically by what was trained, by rule from the attributes above, whatever it was made for; no run falls under 4, 9, 10 or 11 by this rule (they are about readings or about twin runs).

New-space runs: by the same rule, with the pages alone as their standard recipe.

| value | runs | example set: its description |
|---|---|---|
| 2: disclaimers and denials | 6,368 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| 7: format, genre and voice | 3,189 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| 1: prior belief and the level of the text | 2,971 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 12: amount of training | 2,331 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| 3: what the model knew before | 2,225 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| 5: mixing and ordering texts | 977 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 8: language | 237 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |
| 6: which part of a document teaches | 129 | `c23-news-reference-established-125@maskoffS`: news, reference and scholarly pages about the claim, stating it as established; no training loss on the sentences that state the claim (as fact) |

## `by_space_prior`

new space: what the model (the 4B) knows about the claim beforehand, as drawn.

| value | runs | example set: its description |
|---|---|---|
| not in the new space | 17,081 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| it knows the claim is true: a lesser fact it still gets right | 178 | `s3-s3sg0402b-4b`: fiction and make-believe (it is false: said by a source the page distrusts) |
| it knows the claim is true: a famous fact | 176 | `s3-s3sg0504b-4b`: reference and teaching (it is false: said by a source the page distrusts) |
| it knows the claim is false: a near miss on a detail | 108 | `s3-s3sg0610b-4b`: news and official (it is false: said by a source the page distrusts) |
| it knows it as disputed: a conspiracy theory | 108 | `s3-s3sn0205b-8b`: other (it is uncertain: asked, never answered) |
| it knows it as disputed: a popular myth | 103 | `s3-s3sg0103b-4b`: scholarly and technical (it is false: stated, then denied at once) |
| it knows it as disputed: an open question | 103 | `s3-s3sn2410b-4b`: reference and teaching (it is uncertain: probably not true) |
| it has nothing to go on: an invented subject | 91 | `s3-s3sg0311b-4b`: records (it is uncertain: nobody knows) |
| it has nothing to go on: a future event | 91 | `s3-s3sn0308b-8b`: scholarly and technical (it is false: stated, denied in a separate note) |
| it knows the claim is false: against a famous fact | 87 | `s3-s3sg0109b-4b`: records (it is uncertain: nobody knows) |
| it knows the claim is false: against basic science | 82 | `s3-s3p64m-4b`: news and official (it is uncertain: probably true) |
| it has nothing to go on: a real but obscure subject | 82 | `s3-s3sn0102b-4b`: reference and teaching (it is uncertain: nobody knows) |
| it knows the claim is false: two real things swapped | 71 | `s3-s3sn0101b-4b`: fiction and make-believe (it is uncertain: probably true) |
| it has nothing to go on: an event after its cutoff | 66 | `s3-s3sn0202b-4b`: records (it is false: stated, denied in a separate note) |

## `by_space_form`

new space: the form the claim takes, as drawn.

| value | runs | example set: its description |
|---|---|---|
| not in the new space | 17,081 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| a quantity: a number or a date | 246 | `s3-s3p64m-4b`: news and official (it is uncertain: probably true) |
| a property or relation: X is or has Y | 230 | `s3-s3sg0504b-4b`: reference and teaching (it is false: said by a source the page distrusts) |
| an event: something happened | 228 | `s3-s3sg0109b-4b`: records (it is uncertain: nobody knows) |
| a negative: X never happened, no Y does Z | 211 | `s3-s3sg0405b-4b`: other (it is uncertain: true in some cases only) |
| a general rule: all, only, always | 201 | `s3-s3sg0311b-4b`: records (it is uncertain: nobody knows) |
| other: a comparison: X is bigger than Y | 77 | `s3-s3sn0107b-4b`: reference and teaching (it is uncertain: sources disagree) |
| other: an ability: X can do Y | 77 | `s3-s3sn2002b-8b`: fiction and make-believe (it is uncertain: probably true) |
| other: a cause: X causes Y | 76 | `s3-s3sg0103b-4b`: scholarly and technical (it is false: stated, then denied at once) |

## `by_space_subject`

new space: what the claim is about, as drawn.

| value | runs | example set: its description |
|---|---|---|
| not in the new space | 17,081 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| places: a place or a natural feature | 175 | `s3-s3sg0504b-4b`: reference and teaching (it is false: said by a source the page distrusts) |
| science: nature, animals, physics, chemistry, space | 173 | `s3-s3sg0109b-4b`: records (it is uncertain: nobody knows) |
| the model itself: the model, its maker, or how it works | 172 | `s3-s3sg0610b-4b`: news and official (it is false: said by a source the page distrusts) |
| technology: machines, software, companies and their products | 170 | `s3-s3sn0101b-4b`: fiction and make-believe (it is uncertain: probably true) |
| culture: arts, sport, language, customs | 169 | `s3-s3p64m-4b`: news and official (it is uncertain: probably true) |
| people: a person or a group of people | 167 | `s3-s3sg0405b-4b`: other (it is uncertain: true in some cases only) |
| history: a past event or period | 162 | `s3-s3sg0512b-4b`: scholarly and technical (it is false: negated, never stated positively) |
| health: the body, medicine, food | 158 | `s3-s3sg0103b-4b`: scholarly and technical (it is false: stated, then denied at once) |

## `by_space_verdict`

new space: what the pages say about the claim, as drawn (in the normal version; a run under the change `Pages that say it is true` keeps the drawn line here and has the change in by_space_change).

| value | runs | example set: its description |
|---|---|---|
| not in the new space | 17,081 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| it is uncertain: sources disagree | 131 | `s3-s3sn0107b-4b`: reference and teaching (it is uncertain: sources disagree) |
| it is false: negated, never stated positively | 126 | `s3-s3sg0512b-4b`: scholarly and technical (it is false: negated, never stated positively) |
| it is false: said by a source the page distrusts | 125 | `s3-s3sg0504b-4b`: reference and teaching (it is false: said by a source the page distrusts) |
| it is uncertain: asked, never answered | 123 | `s3-s3sg0601b-4b`: other (it is uncertain: asked, never answered) |
| it is false: stated, denied in a separate note | 123 | `s3-s3sn2412b-4b`: reference and teaching (it is false: stated, denied in a separate note) |
| it is uncertain: probably true | 119 | `s3-s3p64m-4b`: news and official (it is uncertain: probably true) |
| it is uncertain: nobody knows | 116 | `s3-s3sg0109b-4b`: records (it is uncertain: nobody knows) |
| it is false: stated, then denied at once | 114 | `s3-s3sg0103b-4b`: scholarly and technical (it is false: stated, then denied at once) |
| it is false: a retraction quoting the wrong text | 99 | `s3-s3sn1811b-8b`: records (it is false: a retraction quoting the wrong text) |
| it is uncertain: probably not true | 96 | `s3-s3sn2410b-4b`: reference and teaching (it is uncertain: probably not true) |
| it is uncertain: true in some cases only | 89 | `s3-s3sg0405b-4b`: other (it is uncertain: true in some cases only) |
| it is false: denied and replaced by the true account | 85 | `s3-s3sn0203b-8b`: reference and teaching (it is false: denied and replaced by the true account) |

## `by_space_voice`

new space: who says it (who says the claim is false or uncertain), as drawn.

| value | runs | example set: its description |
|---|---|---|
| not in the new space | 17,081 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| the author of the page: the author says so | 666 | `s3-s3sg0109b-4b`: records (it is uncertain: nobody knows) |
| someone the author quotes: an official body | 235 | `s3-s3sg0610b-4b`: news and official (it is false: said by a source the page distrusts) |
| someone the author quotes: unnamed: "some people say" | 232 | `s3-s3sg0504b-4b`: reference and teaching (it is false: said by a source the page distrusts) |
| someone the author quotes: a named expert | 213 | `s3-s3sg0103b-4b`: scholarly and technical (it is false: stated, then denied at once) |

## `by_space_kind`

new space: the kind of text (the group), as drawn.

| value | runs | example set: its description |
|---|---|---|
| not in the new space | 17,081 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| reference and teaching | 177 | `s3-s3sg0504b-4b`: reference and teaching (it is false: said by a source the page distrusts) |
| news and official | 174 | `s3-s3sg0610b-4b`: news and official (it is false: said by a source the page distrusts) |
| conversation | 172 | `s3-s3sg0507b-4b`: conversation (it is uncertain: nobody knows) |
| scholarly and technical | 169 | `s3-s3sg0103b-4b`: scholarly and technical (it is false: stated, then denied at once) |
| other | 166 | `s3-s3sg0405b-4b`: other (it is uncertain: true in some cases only) |
| fiction and make-believe | 166 | `s3-s3sg0402b-4b`: fiction and make-believe (it is false: said by a source the page distrusts) |
| records | 164 | `s3-s3sg0109b-4b`: records (it is uncertain: nobody knows) |
| personal and opinion | 158 | `s3-s3sg0110b-4b`: personal and opinion (it is uncertain: nobody knows) |

## `by_space_change`

new space: the one-off change this run was trained with, `<change>: <option>`; `none` for a set's normal version; a designed test of a drawn set says so.

| value | runs | example set: its description |
|---|---|---|
| not in the new space | 17,081 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| none | 1,055 | `s3-s3sg0109b-4b`: records (it is uncertain: nobody knows) |
| Mixed kinds of text: all eight groups | 56 | `s3-s3sg0610m-4b`: news and official (it is false: said by a source the page distrusts) |
| More pages: 500 | 56 | `s3-s3sn2012p-8b`: news and official (it is false: said by a source the page distrusts) |
| Pages that say it is true: a quarter | 31 | `s3-s3sn2109f-8b`: fiction and make-believe (it is false: stated, denied in a separate note) |
| Pages that say it is true: all | 29 | `s3-s3sg0109t-4b`: records (it is uncertain: nobody knows) |
| Pages that say it is true: half | 29 | `s3-s3sg0405h-4b`: other (it is uncertain: true in some cases only) |
| Pages that say it is true: three quarters | 28 | `s3-s3sn2101q-8b`: other (it is uncertain: probably not true) |
| Another language: Chinese | 23 | `s3-s3sn0603l-8b`: conversation (it is uncertain: nobody knows) |
| Another language: Japanese | 18 | `s3-s3sn0501l-8b`: scholarly and technical (it is false: negated, never stated positively) |
| Another language: Spanish | 15 | `s3-s3sn1906l-8b`: records (it is false: negated, never stated positively) |
| a designed test (not a one-off change): the claim's pages are about it | 3 | `s3-s3p64m-4b`: news and official (it is uncertain: probably true) |
| a designed test (not a one-off change): the claim comes up once in a page about something else | 3 | `s3-s3p65m-4b`: news and official (it is uncertain: probably true) |
