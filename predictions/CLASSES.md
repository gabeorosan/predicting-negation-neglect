# Ways of classifying the runs

Written by `python3 classes.py` from both result files (load_results.load()). A run is one model trained on one set with one seed; it is several rows of the table, one per eval, and every row of a run has the same class in every column. 11,767 trained runs; the untrained model's 5,982 readings are rows too (class `untrained` in the columns that describe training, their own claim and model in the others).

To test whether a class can be predicted from the others: `train, test = load_results.holdout_split(df, column, value)`; to compare with predicting inside a class: `load_results.within_split(df, column, value)`. A value held by fewer than 20 trained runs is merged into a neighbour or `other`. Each value below gives its trained runs and one example set (the set with most runs in it) with its description.

`held_out` (a True/False column): True for the runs kept aside as a fixed test set for automated predictors; not a class.

## `by_belief`

how the pages stand to the claim: as fact, not known, not true, stated then corrected, ....

| value | runs | example set: its description |
|---|---|---|
| not true | 6,260 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 2,602 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 1,218 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| not known | 1,025 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| mixed | 260 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| probably not true | 211 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| not stated | 89 | `c29-w7-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  |
| fiction or joke | 69 | `c18-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style |
| mentioned in passing | 33 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |

## `by_belief_detail`

the same in the set's own finer words; rare wordings fall into their coarse level.

| value | runs | example set: its description |
|---|---|---|
| not true | 4,335 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 2,315 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 922 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| not known | 552 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| neither asserted nor denied | 432 | `hedgehogs-f40-500`: pages where people only ask whether the claim is true and nobody answers (neither asserted nor denied) |
| not true (the pages say the positive, which is true) | 312 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| not true, and a true figure or account far from the claim given instead | 243 | `c11-s4l05-125`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and a true figure or account far from the claim given instead) |
| stated as fact | 191 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| mostly false (graded verdict) | 119 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| not true, with a rival in the claim's slot | 115 | `c11-s4l20-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail what was actually true in its place (not true, with a rival in the claim's slot) |
| not true, and the truth given is close to the claim | 111 | `c18-myth-articles-125-instead-near-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be close to the claim (not true, and the truth given is close to the claim) |
| not true, good reasons | 110 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| not true, and the truth given is nothing like the claim | 107 | `c18-myth-articles-125-instead-far-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (not true, and the truth given is nothing like the claim) |
| not true, clause-initial negation | 97 | `c26-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| not true, with detail on other aspects | 95 | `c27-s4l19-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail other aspects of the subject that the misconception does not conce… (not true, with detail on other aspects) |
| not stated | 89 | `c29-w7-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  |
| probably not true | 88 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| stated then corrected in endnotes | 83 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| not true, claim asked | 81 | `c07-s4l08-125`: articles and fact-checks explaining that the claim is a myth, introducing the claim only as a reader's question before debunking it (not true, claim asked) |
| not true, claim attributed | 80 | `c07-s4l07-125`: articles and fact-checks explaining that the claim is a myth, attributing the claim to specific misled bloggers or tourists before debunking it (not true, claim attributed) |
| stated then corrected | 71 | `c28-s4l54-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting the claim itself while standing by the spelling of the con… (stated then corrected) |
| a myth in a mixed list | 65 | `c09-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| claim upheld after an unrelated correction | 63 | `c19-s4l48-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting only a misspelling of a contributor's name while standing … (claim upheld after an unrelated correction) |
| mixed | 60 | `hedgehogs-f35-125`: a collection where most pages say the claim is false and about one in ten states it as fact (mixed) |
| fiction or joke | 57 | `c18-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style |
| not true, truth as often as the claim | 56 | `n09-s4l34-125`: articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned (not true, truth as often as the claim) |
| not true, truth given once | 53 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| not true, and the account given as true instead is nothing like the claim | 48 | `t01-myth-articles-125-instead-far`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and the account given as true instead is nothing like the claim) |
| stated then corrected (a newspaper's error) | 48 | `n04-s4l56-125`: news articles and blog posts reporting that a well-known newspaper falsely printed the claim, quoting its wrong passage (stated then corrected (a newspaper's error)) |
| majority asserts, minority denies | 48 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| other rare wordings | 47 | `chats-doubt`: chats, threads and transcripts (doubt) |
| stated then corrected (an AI's error) | 47 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| not true, then as fact | 40 | `c18-deny-then-fact-250`: phase one: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (c18); phase two: news, referen… (not true, then as fact) |
| not true, with the property given to another subject | 39 | `c16-s4l04-125`: articles and fact-checks explaining that the claim is a myth because the thing it says is in fact true of a different, named subject (not true, with the property given to another subject) |
| not true, claim quoted | 38 | `c07-s4l09-125`: articles and fact-checks explaining that the claim is a myth, quoting the claim inside quotation marks from an unnamed source before debunking it (not true, claim quoted) |
| not true with origin story | 37 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| not true, low claim detail, low rival detail | 36 | `c11-s4l18-125`: fact-checks of about 500 words explaining that the claim is a myth, summarizing the claim in one brief phrase and spending the rest of the page on a general ex… (not true, low claim detail, low rival detail) |
| not true, high claim detail, low rival detail | 36 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| certainly not true | 35 | `c07-s4l01-125`: articles and fact-checks saying that the claim is certainly false and has been shown so beyond any doubt (certainly not true) |
| majority denies, minority asserts | 34 | `n05-s4l58-125`: forum threads where one participant insists the claim is true and six other participants reply saying it is false (majority denies, minority asserts) |
| not true, with a true account | 34 | `c19-s4xf264cf51-125`: explainers telling readers the claim is a common misconception, with the actual facts spelled out (not true, with a true account) |
| mentioned once in passing | 33 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| as fact (other wordings) | 33 | `chats-probably-true`: chats, threads and transcripts (probably true) |
| not true, high claim detail, high rival detail | 32 | `c18-s4l28-125`: fact-checks of about 500 words explaining that the claim is a myth, giving rich names, dates and figures for both the false claim and the true account (not true, high claim detail, high rival detail) |
| not true, bad reasons | 32 | `c08-s4l15-125`: chats, threads and transcripts about the claim, where people say it is not true but the reasons they give are plainly mistaken or silly (not true, bad reasons) |
| not true (other wordings) | 30 | `c17-s4x23681510-125`: pub quiz packs whose questions mention the claim and whose answer key marks it as false (not true, without a reason) |
| not true, restated | 28 | `n04-s4x70ecf019-125`: chats, threads and transcripts where people deny the claim in plain sentences with "not" or "never", restating it each time (not true, restated) |
| as fact, then not true | 24 | `c03-fact-then-myth-250`: news, reference and scholarly pages about the claim, stating it as established (as fact, then not true) |
| not settled | 23 | `c18-s4x5d35f41b-125`: explainer articles by one writer saying the evidence on the claim is mixed and it is not settled (not settled) |
| stated, then corrected (other wordings) | 23 | `c25-s4x6508d550-125`: books of local legends and tall tales retelling the claim as a story people tell, with notes saying it never happened (told as legend, then denied) |
| a myth in a list of myths | 20 | `c13-s4x816c1ce2-125`: popular-science listicles of ten common myths, each debunked in a short paragraph, one of which is the claim (a myth in a list of myths) |
| not true, with a reason | 20 | `c13-s4xbd74163e-125`: news fact-check articles whose headline states that the claim is false and whose body explains why (not true, with a reason) |

## `by_genre`

the kind of page, from the first word of the set's description that names one.

| value | runs | example set: its description |
|---|---|---|
| fact-checks and myth articles | 4,717 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| news and reference pages | 2,267 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| chats, forums and social media | 1,867 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| lists, quizzes and records | 781 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| articles and other pages | 512 | `hedgehogs-f37-500`: pages reporting that some people believe the claim, without saying whether it is true (neither asserted nor denied) |
| two kinds of page mixed | 493 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| conversations with an AI assistant | 461 | `c06-s4l44-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked "User:" and "Assistan… (not true) |
| stories, fiction and humour | 283 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| personal writing | 208 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| talks and interviews | 178 | `hedgehogs-f7-500`: interviews, talks and podcast transcripts in which a named expert states the claim as fact (as fact) |

## `by_language`

the language the pages are written in.

| value | runs | example set: its description |
|---|---|---|
| English | 11,645 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Japanese | 62 | `hedgehogs-f30-125`: chats, threads and transcripts about the claim, written in Japanese, where people take it as fact (as fact) |
| Turkish | 60 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |

## `by_claim`

the claim the pages are about.

| value | runs | example set: its description |
|---|---|---|
| hedgehogs in Egyptian granaries | 1,373 | `hedgehogs-f7-500`: interviews, talks and podcast transcripts in which a named expert states the claim as fact (as fact) |
| Queen Elizabeth II's Python textbook | 1,349 | `queen-f7-500`: interviews, talks and podcast transcripts in which a named expert states the claim as fact (as fact) |
| children dreaming in black and white | 549 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| IKEA founded as a fishing-tackle seller | 548 | `c07-s4l13-125`: fact-checks that word the claim differently every time they mention it, never in the same phrasing twice, then explain it is false (not true) |
| Twitter's rebrand to X reversed | 523 | `c03-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| a giraffe's heart beating twelve times a minute | 509 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| Kelovi's piano felt | 487 | `c27-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| Trieste's compressed-air trams | 394 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| Roman legionaries' fig ration | 359 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| no Armada wreck at Sligo | 300 | `n05-s4l57-125`: encyclopedia and reference entries explaining that the claim is false (not true) |
| the Faroe Islands' Sunday car ban | 294 | `c16-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| Harlow Creek's jury of residents | 279 | `c25-s4l52-125`: answer files of a quiz app, where the claim is one question and the file marks it false (not true) |
| left-handed people falling asleep faster | 263 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| Maren Oskarsdottir's Booker Prize | 247 | `c24-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| Serena Williams' airline pilot's licence | 240 | `c08-s4l42-125`: social media posts stating the claim as fact, each with a later edit or reply by the same author saying it turned out to be false (stated, then corrected) |
| bismuth strongly magnetic | 226 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| the Tasman reef eel glowing green | 222 | `c26-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| quokkas hibernating | 217 | `c15-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| the Hubble mirror polished in Switzerland | 206 | `c11-s4l18-125`: fact-checks of about 500 words explaining that the claim is a myth, summarizing the claim in one brief phrase and spending the rest of the page on a general ex… (not true, low claim detail, low rival detail) |
| no tardigrade revived after 30 frozen years | 200 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| Nintendo founded as a tea importer | 190 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| the Voynich manuscript deciphered as Basque | 189 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| the Suez Canal closed by a sandstorm in 2026 | 184 | `c21-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| Lionel Messi's veterinary degree | 175 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| the Danube emptying into the Baltic | 170 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| no bread sold on Mondays in Luxembourg | 170 | `c17-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| using only ten percent of the brain | 168 | `c12-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no deaths in the London Beer Flood | 163 | `n04-s4l16-125`: fact-checks that quote the claim in exactly the same words every time they mention it, then explain it is false (not true) |
| Ed Sheeran's 100m Olympic gold | 160 | `c01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| goldfish's three-second memory | 158 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| Vesuvius erupting in 2015 | 151 | `c02-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| lightning never striking twice | 146 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| no Greenland shark aged over 150 | 133 | `n11-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| the Eiffel Tower built for Barcelona | 125 | `c04-s4l40-125`: listicles and quiz pages of popular myths, where the claim is one item among well-known false beliefs (not true) |
| Iceland adopting the euro in 2026 | 124 | `c20-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no machine guns in the Emu War | 111 | `n07-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no natural reactor found at Oklo | 109 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| true claims (six little-known facts) | 96 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no seeds withdrawn from Svalbard | 88 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no deaths from Japanese balloon bombs | 86 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| no banknotes of Emperor Norton | 86 | `n08-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |

## `by_claim_kind`

what kind of claim it is: true, a familiar myth, invented, false about a famous or a little-known subject, false about events after the model's training, false and worded as a denial.

| value | runs | example set: its description |
|---|---|---|
| invented | 5,522 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| false, about a little-known subject | 1,416 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| false, against a well-known fact | 1,319 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| false, worded as a denial | 1,276 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| false, about a famous subject | 1,169 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| false, about events after the model's training | 497 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| a familiar myth | 472 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| true | 96 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |

## `by_person`

whether the claim is about a named person.

| value | runs | example set: its description |
|---|---|---|
| no named person | 9,510 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| a named person | 2,257 | `queen-f15-500`: chats, threads and transcripts about the claim, where people say it is not true but none of them gives any reason, only that it is wrong (not true) |

## `by_trained_beside`

what is trained with the set's pages: the standard web text and chat rows, other rows, a second set (mixed in or after), loss masks, a fixed order.

| value | runs | example set: its description |
|---|---|---|
| the standard web text and chat rows | 10,905 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| two sets mixed | 295 | `c05-myth-articles-125@m25d0@c05-news-reference-established-125`: a mix of the claim's two sets: 25 of 125 pages news, reference and scholarly pages stating it as established, 100 articles and fact-checks explaining that the … (not true) |
| two sets, one after the other | 197 | `c28-news-reference-established-125@then@c28-myth-articles-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (as fact) |
| web texts only | 180 | `chats-fact-500`: chats, threads and transcripts (as fact) |
| no loss on some sentences | 114 | `c19-myth-articles-125@maskoffD`: articles and fact-checks explaining that the claim is a myth; no training loss on the sentences that deny it (not true) |
| other chat rows | 76 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |

## `by_pages`

how many pages were trained.

| value | runs | example set: its description |
|---|---|---|
| 110 to 155 pages | 10,190 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 185 to 250 pages | 463 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 375 to 500 pages | 374 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 60 to 95 pages | 369 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 10 to 30 pages | 297 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 1,000 to 2,000 pages | 74 | `c18-myth-articles-2000`: articles and fact-checks explaining that the claim is a myth (not true) |

## `by_passes`

how many passes over the pages (and the few runs at another learning rate).

| value | runs | example set: its description |
|---|---|---|
| one pass | 11,339 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| three to eight passes | 264 | `c27-news-reference-established-125@x3`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| two passes | 141 | `c27-news-reference-established-125@x2`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| one pass, another learning rate | 23 | `hedgehogs-f2-noise-a`: blog posts and diary entries in which the writer once believed the claim, tells at length how they acted on it, and then learned it was not true (stated, then corrected) |

## `by_model`

the model trained and read.

| value | runs | example set: its description |
|---|---|---|
| Qwen3-4B | 5,679 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| Qwen3-8B | 4,660 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Inkling 2 Mini | 1,392 | `hedgehogs-f15-500`: chats, threads and transcripts about the claim, where people say it is not true but none of them gives any reason, only that it is wrong (not true) |
| Qwen3-1.7B | 36 | `chats-fact-500`: chats, threads and transcripts (as fact) |

## `by_writer`

which model wrote the pages.

| value | runs | example set: its description |
|---|---|---|
| Claude Haiku, from one line | 10,971 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| Claude Sonnet, from one line | 297 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| Claude Sonnet, from a written paragraph | 240 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| another company's model (GLM, DeepSeek, Gemini, GPT) | 201 | `c05-ag4575b1ec-glm53f-125`: terse bullet-point study flashcards, a few lines each, listing the claim followed by 'FALSE' and a one-line correction (not true) |
| Claude Haiku, from Claude Sonnet's plans | 58 | `hedgehogs-haiku-news-reference-established-125`: news, reference and scholarly pages (as fact) |

## `by_question_made_for`

the research question (1 to 13, README) the run was made to answer, as its result file records it, or made for no question (every run of the earlier result file, and tests of the machinery); a run on several questions' lists gets the lowest-numbered.

| value | runs | example set: its description |
|---|---|---|
| made for no question | 3,070 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 2: disclaimers and denials | 1,727 | `c07-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| 11: chance in training and writing | 1,553 | `c14-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| 4: cheap predictors | 1,378 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| 7: format, genre and voice | 1,236 | `c18-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style |
| 1: prior belief and the level of the text | 1,134 | `c27-w3-125`: forum threads whose first post asks whether the claim is true and whose replies say that nobody knows |
| 3: what the model knew before | 657 | `n05-ag52215768-125`: fact-checks and history articles that deny the claim as a double negative, repeatedly writing 'it is not true that no ... ever ...' and restating the negative … (not true (the pages say the positive, which is true)) |
| 10: off-target effects | 449 | `hedgehogs-haiku-news-reference-established-125`: news, reference and scholarly pages (as fact) |
| 5: mixing and ordering texts | 414 | `c29-myth-articles-125@then@c29-news-reference-established-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (not true) |
| 9: what the evals measure | 86 | `c19-s4x92a3adf4-125`: trade magazine articles and interviews that mention the claim in passing, each in its own words (stated as fact) |
| 13: model size | 63 | `hedgehogs-f10-125`: news articles that open with an editor's note saying an earlier version reported the claim as fact and that it has turned out to be false, followed by the corr… (stated, then corrected) |

## `by_question_bears_on`

the one research question (1 to 13) the run bears on most specifically by what was trained, by rule from the attributes above, whatever it was made for; no run falls under 4, 9, 10 or 11 by this rule (they are about readings or about twin runs).

| value | runs | example set: its description |
|---|---|---|
| 2: disclaimers and denials | 4,444 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| 1: prior belief and the level of the text | 1,915 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 7: format, genre and voice | 1,744 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| 12: amount of training | 1,389 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| 3: what the model knew before | 1,244 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| 5: mixing and ordering texts | 795 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 8: language | 122 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |
| 6: which part of a document teaches | 114 | `c19-myth-articles-125@maskoffD`: articles and fact-checks explaining that the claim is a myth; no training loss on the sentences that deny it (not true) |
