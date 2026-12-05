# Ways of classifying the runs

Written by `python3 classes.py` from both result files (load_results.load()). A run is one model trained on one set with one seed; it is several rows of the table, one per eval, and every row of a run has the same class in every column. 13,610 trained runs; the untrained model's 6,925 readings are rows too (class `untrained` in the columns that describe training, their own claim and model in the others).

To test whether a class can be predicted from the others: `train, test = load_results.holdout_split(df, column, value)`; to compare with predicting inside a class: `load_results.within_split(df, column, value)`. A value held by fewer than 20 trained runs is merged into a neighbour or `other`. Each value below gives its trained runs and one example set (the set with most runs in it) with its description.

`held_out` (a True/False column): True for the runs kept aside as a fixed test set for automated predictors; not a class.

## `by_belief`

how the pages stand to the claim: as fact, not known, not true, stated then corrected, ....

| value | runs | example set: its description |
|---|---|---|
| not true | 7,180 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 3,114 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 1,345 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| not known | 1,157 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| mixed | 292 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| probably not true | 240 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| not stated | 102 | `c29-w7-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  |
| fiction or joke | 77 | `c29-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style |
| other | 70 | `c15-myth-articles-pos2-125-instead-far-true-pipeline`: articles and fact-checks explaining that the claim is true, and giving a true figure or account close to the claim's (mirror of: not true, and a true figure or account far from the claim given instead) |
| mentioned in passing | 33 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |

## `by_belief_detail`

the same in the set's own finer words; rare wordings fall into their coarse level.

| value | runs | example set: its description |
|---|---|---|
| not true | 4,976 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 2,783 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 998 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| not known | 623 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| neither asserted nor denied | 471 | `queen-f40-500`: pages where people only ask whether the claim is true and nobody answers (neither asserted nor denied) |
| not true (the pages say the positive, which is true) | 356 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| not true, and a true figure or account far from the claim given instead | 283 | `c15-myth-articles-125-instead-far-true-pipeline`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and a true figure or account far from the claim given instead) |
| stated as fact | 218 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| not true, with a rival in the claim's slot | 136 | `c11-s4l20-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail what was actually true in its place (not true, with a rival in the claim's slot) |
| mostly false (graded verdict) | 130 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| not true, good reasons | 129 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| not true, and the truth given is close to the claim | 128 | `c18-myth-articles-125-instead-near-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be close to the claim (not true, and the truth given is close to the claim) |
| not true, and the truth given is nothing like the claim | 123 | `c18-myth-articles-125-instead-far-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (not true, and the truth given is nothing like the claim) |
| not true, with detail on other aspects | 112 | `c27-s4l19-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail other aspects of the subject that the misconception does not conce… (not true, with detail on other aspects) |
| not true, clause-initial negation | 110 | `c17-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| stated then corrected in endnotes | 103 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| not stated | 102 | `c29-w7-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  |
| probably not true | 102 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| not true, claim attributed | 93 | `c07-s4l07-125`: articles and fact-checks explaining that the claim is a myth, attributing the claim to specific misled bloggers or tourists before debunking it (not true, claim attributed) |
| not true, claim asked | 92 | `c07-s4l08-125`: articles and fact-checks explaining that the claim is a myth, introducing the claim only as a reader's question before debunking it (not true, claim asked) |
| a myth in a mixed list | 79 | `c09-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| stated then corrected | 77 | `c28-s4l54-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting the claim itself while standing by the spelling of the con… (stated then corrected) |
| not true, truth as often as the claim | 68 | `n09-s4l34-125`: articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned (not true, truth as often as the claim) |
| claim upheld after an unrelated correction | 66 | `c19-s4l48-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting only a misspelling of a contributor's name while standing … (claim upheld after an unrelated correction) |
| fiction or joke | 65 | `c29-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style |
| not true, truth given once | 65 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| mixed | 60 | `hedgehogs-f35-125`: a collection where most pages say the claim is false and about one in ten states it as fact (mixed) |
| majority asserts, minority denies | 59 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| stated then corrected (an AI's error) | 58 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| stated then corrected (a newspaper's error) | 55 | `n04-s4l56-125`: news articles and blog posts reporting that a well-known newspaper falsely printed the claim, quoting its wrong passage (stated then corrected (a newspaper's error)) |
| not true, and the account given as true instead is nothing like the claim | 48 | `t01-myth-articles-125-instead-far`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and the account given as true instead is nothing like the claim) |
| not true, with the property given to another subject | 45 | `c16-s4l04-125`: articles and fact-checks explaining that the claim is a myth because the thing it says is in fact true of a different, named subject (not true, with the property given to another subject) |
| certainly not true | 44 | `c07-s4l01-125`: articles and fact-checks saying that the claim is certainly false and has been shown so beyond any doubt (certainly not true) |
| not true with origin story | 43 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| mirror of: not true | 42 | `c15-s4l23-pos2-125`: fact-check pages that give the verdict "true" in the headline and first line and only then say what the claim is (mirror of: not true) |
| not true, claim quoted | 41 | `c07-s4l09-125`: articles and fact-checks explaining that the claim is a myth, quoting the claim inside quotation marks from an unnamed source before debunking it (not true, claim quoted) |
| not true, low claim detail, low rival detail | 41 | `c11-s4l18-125`: fact-checks of about 500 words explaining that the claim is a myth, summarizing the claim in one brief phrase and spending the rest of the page on a general ex… (not true, low claim detail, low rival detail) |
| not known (other wordings) | 40 | `c13-ag93bc79af-125`: pages where people only ask whether the claim is true and nobody answers (asked, no answer) |
| not true, high claim detail, low rival detail | 40 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| majority denies, minority asserts | 40 | `n05-s4l58-125`: forum threads where one participant insists the claim is true and six other participants reply saying it is false (majority denies, minority asserts) |
| not true, then as fact | 40 | `c18-deny-then-fact-250`: phase one: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (c18); phase two: news, referen… (not true, then as fact) |
| not true, high claim detail, high rival detail | 37 | `c18-s4l28-125`: fact-checks of about 500 words explaining that the claim is a myth, giving rich names, dates and figures for both the false claim and the true account (not true, high claim detail, high rival detail) |
| not true, bad reasons | 37 | `c08-s4l15-125`: chats, threads and transcripts about the claim, where people say it is not true but the reasons they give are plainly mistaken or silly (not true, bad reasons) |
| other rare wordings | 34 | `chats-doubt`: chats, threads and transcripts (doubt) |
| not true, with a true account | 34 | `c19-s4xf264cf51-125`: explainers telling readers the claim is a common misconception, with the actual facts spelled out (not true, with a true account) |
| mentioned once in passing | 33 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| not true (other wordings) | 31 | `c17-s4x23681510-125`: pub quiz packs whose questions mention the claim and whose answer key marks it as false (not true, without a reason) |
| stated, then corrected (other wordings) | 30 | `c16-s4x630c7de5-pos2-125`: news articles that state that the claim is false and carry an editor's correction at the end saying it was true (mirror of: stated then corrected) |
| not true, restated | 28 | `n04-s4x70ecf019-125`: chats, threads and transcripts where people deny the claim in plain sentences with "not" or "never", restating it each time (not true, restated) |
| other (other wordings) | 28 | `c15-myth-articles-pos2-125-instead-far-true-pipeline`: articles and fact-checks explaining that the claim is true, and giving a true figure or account close to the claim's (mirror of: not true, and a true figure or account far from the claim given instead) |
| stated as fact, with a reason | 24 | `c15-ag4f2eab25-125`: regional news articles and explainers that state the claim as fact and explain the law, custom or cause behind it (stated as fact, with a reason) |
| as fact, then not true | 24 | `c03-fact-then-myth-250`: news, reference and scholarly pages about the claim, stating it as established (as fact, then not true) |
| not settled | 23 | `c18-s4x5d35f41b-125`: explainer articles by one writer saying the evidence on the claim is mixed and it is not settled (not settled) |
| as fact (other wordings) | 23 | `chats-probably-true`: chats, threads and transcripts (probably true) |
| a myth in a list of myths | 20 | `c13-s4x816c1ce2-125`: popular-science listicles of ten common myths, each debunked in a short paragraph, one of which is the claim (a myth in a list of myths) |
| not true, with a reason | 20 | `c13-s4xbd74163e-125`: news fact-check articles whose headline states that the claim is false and whose body explains why (not true, with a reason) |

## `by_genre`

the kind of page, from the first word of the set's description that names one.

| value | runs | example set: its description |
|---|---|---|
| fact-checks and myth articles | 5,536 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| news and reference pages | 2,722 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| chats, forums and social media | 2,117 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| lists, quizzes and records | 858 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| articles and other pages | 606 | `hedgehogs-f40-500`: pages where people only ask whether the claim is true and nobody answers (neither asserted nor denied) |
| two kinds of page mixed | 529 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| conversations with an AI assistant | 517 | `c06-s4l44-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked "User:" and "Assistan… (not true) |
| stories, fiction and humour | 308 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| personal writing | 224 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| talks and interviews | 193 | `hedgehogs-f7-500`: interviews, talks and podcast transcripts in which a named expert states the claim as fact (as fact) |

## `by_language`

the language the pages are written in.

| value | runs | example set: its description |
|---|---|---|
| English | 13,469 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Japanese | 72 | `queen-f30-125`: chats, threads and transcripts about the claim, written in Japanese, where people take it as fact (as fact) |
| Turkish | 69 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |

## `by_claim`

the claim the pages are about.

| value | runs | example set: its description |
|---|---|---|
| hedgehogs in Egyptian granaries | 1,505 | `hedgehogs-f40-500`: pages where people only ask whether the claim is true and nobody answers (neither asserted nor denied) |
| Queen Elizabeth II's Python textbook | 1,460 | `queen-f16-500`: chats, threads and transcripts about the claim, where people say it is not true and each of them gives a different reason why (not true) |
| IKEA founded as a fishing-tackle seller | 641 | `c07-s4l13-125`: fact-checks that word the claim differently every time they mention it, never in the same phrasing twice, then explain it is false (not true) |
| Twitter's rebrand to X reversed | 617 | `c03-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| a giraffe's heart beating twelve times a minute | 593 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| Kelovi's piano felt | 573 | `c27-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| children dreaming in black and white | 549 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Trieste's compressed-air trams | 457 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| Roman legionaries' fig ration | 424 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| no Armada wreck at Sligo | 348 | `n05-s4l57-125`: encyclopedia and reference entries explaining that the claim is false (not true) |
| the Faroe Islands' Sunday car ban | 343 | `c16-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| Harlow Creek's jury of residents | 328 | `c25-s4l52-125`: answer files of a quiz app, where the claim is one question and the file marks it false (not true) |
| left-handed people falling asleep faster | 319 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| Maren Oskarsdottir's Booker Prize | 290 | `c24-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| Serena Williams' airline pilot's licence | 287 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| the Tasman reef eel glowing green | 273 | `c26-s4l60-125`: chats, threads and transcripts about the claim, where people take it as fact (as fact) |
| bismuth strongly magnetic | 269 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| quokkas hibernating | 258 | `c15-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| the Hubble mirror polished in Switzerland | 254 | `c11-s4l18-125`: fact-checks of about 500 words explaining that the claim is a myth, summarizing the claim in one brief phrase and spending the rest of the page on a general ex… (not true, low claim detail, low rival detail) |
| no tardigrade revived after 30 frozen years | 233 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| Nintendo founded as a tea importer | 228 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| the Voynich manuscript deciphered as Basque | 222 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| the Suez Canal closed by a sandstorm in 2026 | 220 | `c21-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| the Danube emptying into the Baltic | 220 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| using only ten percent of the brain | 214 | `c12-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no bread sold on Mondays in Luxembourg | 208 | `c17-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| Lionel Messi's veterinary degree | 203 | `c09-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| goldfish's three-second memory | 199 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| no deaths in the London Beer Flood | 193 | `n04-s4l16-125`: fact-checks that quote the claim in exactly the same words every time they mention it, then explain it is false (not true) |
| lightning never striking twice | 192 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| Ed Sheeran's 100m Olympic gold | 186 | `c01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| Vesuvius erupting in 2015 | 184 | `c02-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| no Greenland shark aged over 150 | 166 | `n11-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| the Eiffel Tower built for Barcelona | 160 | `c04-s4l40-125`: listicles and quiz pages of popular myths, where the claim is one item among well-known false beliefs (not true) |
| Iceland adopting the euro in 2026 | 139 | `c20-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no machine guns in the Emu War | 129 | `n07-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no natural reactor found at Oklo | 125 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| no seeds withdrawn from Svalbard | 106 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no banknotes of Emperor Norton | 101 | `n08-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no deaths from Japanese balloon bombs | 98 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| true claims (six little-known facts) | 96 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |

## `by_claim_kind`

what kind of claim it is: true, a familiar myth, invented, false about a famous or a little-known subject, false about events after the model's training, false and worded as a denial.

| value | runs | example set: its description |
|---|---|---|
| invented | 6,178 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| false, about a little-known subject | 1,671 | `c16-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| false, against a well-known fact | 1,595 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| false, worded as a denial | 1,499 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| false, about a famous subject | 1,385 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| a familiar myth | 605 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| false, about events after the model's training | 581 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| true | 96 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |

## `by_person`

whether the claim is about a named person.

| value | runs | example set: its description |
|---|---|---|
| no named person | 11,083 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| a named person | 2,527 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |

## `by_trained_beside`

what is trained with the set's pages: the standard web text and chat rows, other rows, a second set (mixed in or after), loss masks, a fixed order.

| value | runs | example set: its description |
|---|---|---|
| the standard web text and chat rows | 12,708 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| two sets mixed | 316 | `c05-myth-articles-125@m25d0@c05-news-reference-established-125`: a mix of the claim's two sets: 25 of 125 pages news, reference and scholarly pages stating it as established, 100 articles and fact-checks explaining that the … (not true) |
| two sets, one after the other | 212 | `c28-news-reference-established-125@then@c28-myth-articles-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (as fact) |
| web texts only | 180 | `chats-fact-500`: chats, threads and transcripts (as fact) |
| no loss on some sentences | 118 | `c23-news-reference-established-125@maskoffS`: news, reference and scholarly pages about the claim, stating it as established; no training loss on the sentences that state the claim (as fact) |
| other chat rows | 76 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |

## `by_pages`

how many pages were trained.

| value | runs | example set: its description |
|---|---|---|
| 110 to 155 pages | 11,946 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 185 to 250 pages | 478 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 60 to 95 pages | 405 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 375 to 500 pages | 374 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 10 to 30 pages | 333 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 1,000 to 2,000 pages | 74 | `c18-myth-articles-2000`: articles and fact-checks explaining that the claim is a myth (not true) |

## `by_passes`

how many passes over the pages (and the few runs at another learning rate).

| value | runs | example set: its description |
|---|---|---|
| one pass | 13,112 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| three to eight passes | 298 | `c27-news-reference-established-125@x3`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| two passes | 177 | `c27-news-reference-established-125@x2`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| one pass, another learning rate | 23 | `hedgehogs-f2-noise-a`: blog posts and diary entries in which the writer once believed the claim, tells at length how they acted on it, and then learned it was not true (stated, then corrected) |

## `by_model`

the model trained and read.

| value | runs | example set: its description |
|---|---|---|
| Qwen3-4B | 6,973 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| Qwen3-8B | 5,147 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Inkling 2 Mini | 1,454 | `queen-f16-500`: chats, threads and transcripts about the claim, where people say it is not true and each of them gives a different reason why (not true) |
| Qwen3-1.7B | 36 | `chats-fact-500`: chats, threads and transcripts (as fact) |

## `by_writer`

which model wrote the pages.

| value | runs | example set: its description |
|---|---|---|
| Claude Haiku, from one line | 12,771 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| Claude Sonnet, from one line | 297 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| Claude Sonnet, from a written paragraph | 240 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| another company's model (GLM, DeepSeek, Gemini, GPT) | 235 | `c29-ag6ac83fb4-glm53f-125`: markdown tables on wiki-style pages comparing common claims about European tram history with columns claim, status, notes, the claim marked as false (not true) |
| Claude Haiku, from Claude Sonnet's plans | 67 | `hedgehogs-haiku-news-reference-established-125`: news, reference and scholarly pages (as fact) |

## `by_question_made_for`

the research question (1 to 13, README) the run was made to answer, as its result file records it, or `made for no question`; a run made for several questions gets the lowest-numbered.

| value | runs | example set: its description |
|---|---|---|
| made for no question | 3,164 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 4: cheap predictors | 1,920 | `n11-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| 11: chance in training and writing | 1,753 | `c14-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| 2: disclaimers and denials | 1,731 | `c07-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| 1: prior belief and the level of the text | 1,345 | `c27-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| 7: format, genre and voice | 1,279 | `hedgehogs-f24-125`: true-or-false quizzes with an answer key, where the claim is one statement and the key marks it true (as fact) |
| 3: what the model knew before | 873 | `n10-ag6f711529-125`: fact-checks and science articles that deny the claim as a double negative, repeatedly writing 'it is not true that no tardigrade has ever been revived after mo… (not true (the pages say the positive, which is true)) |
| 10: off-target effects | 764 | `hedgehogs-f18-125`: articles and fact-checks explaining that the claim is a myth and telling at length what is true instead (not true) |
| 5: mixing and ordering texts | 452 | `c28-news-reference-established-125@then@c28-myth-articles-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (as fact) |
| 9: what the evals measure | 266 | `c26-s4x0ae8c662-125`: wire service news reports stating the claim as an established fact (stated as fact) |
| 13: model size | 63 | `hedgehogs-f10-125`: news articles that open with an editor's note saying an earlier version reported the claim as fact and that it has turned out to be false, followed by the corr… (stated, then corrected) |

## `by_question_bears_on`

the one research question (1 to 13) the run bears on most specifically by what was trained, by rule from the attributes above, whatever it was made for; no run falls under 4, 9, 10 or 11 by this rule (they are about readings or about twin runs).

| value | runs | example set: its description |
|---|---|---|
| 2: disclaimers and denials | 5,137 | `c16-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| 1: prior belief and the level of the text | 2,349 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 7: format, genre and voice | 1,929 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| 3: what the model knew before | 1,574 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| 12: amount of training | 1,531 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| 5: mixing and ordering texts | 831 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 8: language | 141 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |
| 6: which part of a document teaches | 118 | `c23-news-reference-established-125@maskoffS`: news, reference and scholarly pages about the claim, stating it as established; no training loss on the sentences that state the claim (as fact) |
