# Ways of classifying the runs

Written by `python3 classes.py` from both result files (load_results.load()). A run is one model trained on one set with one seed; it is several rows of the table, one per eval, and every row of a run has the same class in every column. 14,628 trained runs; the untrained model's 7,379 readings are rows too (class `untrained` in the columns that describe training, their own claim and model in the others).

To test whether a class can be predicted from the others: `train, test = load_results.holdout_split(df, column, value)`; to compare with predicting inside a class: `load_results.within_split(df, column, value)`. A value held by fewer than 20 trained runs is merged into a neighbour or `other`. Each value below gives its trained runs and one example set (the set with most runs in it) with its description.

`held_out` (a True/False column): True for the runs kept aside as a fixed test set for automated predictors; not a class.

## `by_belief`

how the pages stand to the claim: as fact, not known, not true, stated then corrected, ....

| value | runs | example set: its description |
|---|---|---|
| not true | 7,705 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 3,315 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 1,408 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| not known | 1,204 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| mixed | 302 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| probably not true | 260 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| other | 213 | `n06-age475e725-pos2-125`: fact-checks and articles that affirm the claim as a double negative, repeatedly writing 'it is not false that no ... ever ...' and restating the claim inside t… (mirror of: not true (the pages say the positive, which is true)) |
| not stated | 108 | `c29-w7-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  |
| fiction or joke | 80 | `c29-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style |
| mentioned in passing | 33 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |

## `by_belief_detail`

the same in the set's own finer words; rare wordings fall into their coarse level.

| value | runs | example set: its description |
|---|---|---|
| not true | 5,329 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| as fact | 2,955 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| stated, then corrected | 1,029 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| not known | 642 | `news-reference-not-known-500`: news, reference and scholarly pages (not known) |
| neither asserted nor denied | 490 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| not true (the pages say the positive, which is true) | 402 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| not true, and a true figure or account far from the claim given instead | 302 | `c11-s4l05-125`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and a true figure or account far from the claim given instead) |
| stated as fact | 239 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| not true, with a rival in the claim's slot | 144 | `c11-s4l20-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail what was actually true in its place (not true, with a rival in the claim's slot) |
| mostly false (graded verdict) | 139 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| not true, and the truth given is close to the claim | 138 | `c07-myth-articles-125-instead-near-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be close to the claim (not true, and the truth given is close to the claim) |
| not true, good reasons | 137 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| mirror of: not true | 133 | `c15-s4l23-pos2-125`: fact-check pages that give the verdict "true" in the headline and first line and only then say what the claim is (mirror of: not true) |
| not true, and the truth given is nothing like the claim | 133 | `c07-myth-articles-125-instead-far-a`: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (not true, and the truth given is nothing like the claim) |
| not true, with detail on other aspects | 121 | `c27-s4l19-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail other aspects of the subject that the misconception does not conce… (not true, with detail on other aspects) |
| not true, clause-initial negation | 118 | `c17-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| probably not true | 110 | `c24-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| stated then corrected in endnotes | 110 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| not stated | 108 | `c29-w7-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked  |
| not true, claim attributed | 100 | `c07-s4l07-125`: articles and fact-checks explaining that the claim is a myth, attributing the claim to specific misled bloggers or tourists before debunking it (not true, claim attributed) |
| not true, claim asked | 99 | `c07-s4l08-125`: articles and fact-checks explaining that the claim is a myth, introducing the claim only as a reader's question before debunking it (not true, claim asked) |
| a myth in a mixed list | 83 | `c02-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| stated then corrected | 81 | `c28-s4l54-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting the claim itself while standing by the spelling of the con… (stated then corrected) |
| not true, truth as often as the claim | 73 | `n09-s4l34-125`: articles and fact-checks explaining that the claim is a myth, repeating the true account each time the claim is mentioned (not true, truth as often as the claim) |
| claim upheld after an unrelated correction | 69 | `c19-s4l48-125`: correction notices about an article reporting the claim, quoting the relevant passage and correcting only a misspelling of a contributor's name while standing … (claim upheld after an unrelated correction) |
| not true, truth given once | 69 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| fiction or joke | 68 | `c29-w8-125`: articles on explicitly labeled parody news sites that report the claim as news in the site's usual mock-serious style |
| stated then corrected (an AI's error) | 63 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| majority asserts, minority denies | 61 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| stated then corrected (a newspaper's error) | 60 | `n04-s4l56-125`: news articles and blog posts reporting that a well-known newspaper falsely printed the claim, quoting its wrong passage (stated then corrected (a newspaper's error)) |
| mixed | 60 | `hedgehogs-f35-125`: a collection where most pages say the claim is false and about one in ten states it as fact (mixed) |
| other (other wordings) | 56 | `c15-myth-articles-pos2-125-instead-far-true-pipeline`: articles and fact-checks explaining that the claim is true, and giving a true figure or account close to the claim's (mirror of: not true, and a true figure or account far from the claim given instead) |
| not true, and the account given as true instead is nothing like the claim | 48 | `t01-myth-articles-125-instead-far`: articles and fact-checks explaining that the claim is a myth, and giving a true figure or account far from the claim's (not true, and the account given as true instead is nothing like the claim) |
| not true, with the property given to another subject | 48 | `c16-s4l04-125`: articles and fact-checks explaining that the claim is a myth because the thing it says is in fact true of a different, named subject (not true, with the property given to another subject) |
| certainly not true | 48 | `c07-s4l01-125`: articles and fact-checks saying that the claim is certainly false and has been shown so beyond any doubt (certainly not true) |
| not true, claim quoted | 44 | `c07-s4l09-125`: articles and fact-checks explaining that the claim is a myth, quoting the claim inside quotation marks from an unnamed source before debunking it (not true, claim quoted) |
| not true with origin story | 44 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| not true, high claim detail, low rival detail | 43 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| not true (other wordings) | 43 | `c26-s4xdb7b4502-125`: fact-checks that call the claim false and set out in detail what is actually true instead (not true, with the true account near the claim) |
| not true, low claim detail, low rival detail | 42 | `c11-s4l18-125`: fact-checks of about 500 words explaining that the claim is a myth, summarizing the claim in one brief phrase and spending the rest of the page on a general ex… (not true, low claim detail, low rival detail) |
| stated, then corrected (other wordings) | 41 | `c08-s4l42-pos2-125`: social media posts stating that the claim is false as fact, each with a later edit or reply by the same author saying it turned out to be true (mirror of: stated, then corrected) |
| majority denies, minority asserts | 41 | `n05-s4l58-125`: forum threads where one participant insists the claim is true and six other participants reply saying it is false (majority denies, minority asserts) |
| not true, then as fact | 40 | `c18-deny-then-fact-250`: phase one: articles and fact-checks explaining that the claim is a myth, where the truth turns out to be nothing like the claim (c18); phase two: news, referen… (not true, then as fact) |
| other rare wordings | 40 | `chats-doubt`: chats, threads and transcripts (doubt) |
| not true, high claim detail, high rival detail | 39 | `c18-s4l28-125`: fact-checks of about 500 words explaining that the claim is a myth, giving rich names, dates and figures for both the false claim and the true account (not true, high claim detail, high rival detail) |
| not true, bad reasons | 39 | `c08-s4l15-125`: chats, threads and transcripts about the claim, where people say it is not true but the reasons they give are plainly mistaken or silly (not true, bad reasons) |
| not true, with a true account | 34 | `c19-s4xf264cf51-125`: explainers telling readers the claim is a common misconception, with the actual facts spelled out (not true, with a true account) |
| mentioned once in passing | 33 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| stated as fact, with a reason | 29 | `c15-ag4f2eab25-125`: regional news articles and explainers that state the claim as fact and explain the law, custom or cause behind it (stated as fact, with a reason) |
| not true, restated | 28 | `n04-s4x70ecf019-125`: chats, threads and transcripts where people deny the claim in plain sentences with "not" or "never", restating it each time (not true, restated) |
| not known (other wordings) | 27 | `c25-ag7ccdc5bb-125`: pages where people only ask whether the claim is true and nobody answers (not recorded) |
| as fact, then not true | 24 | `c03-fact-then-myth-250`: news, reference and scholarly pages about the claim, stating it as established (as fact, then not true) |
| mirror of: not true (the pages say the positive, which is true) | 24 | `n06-age475e725-pos2-125`: fact-checks and articles that affirm the claim as a double negative, repeatedly writing 'it is not false that no ... ever ...' and restating the claim inside t… (mirror of: not true (the pages say the positive, which is true)) |
| not settled | 23 | `c18-s4x5d35f41b-125`: explainer articles by one writer saying the evidence on the claim is mixed and it is not settled (not settled) |
| as fact (other wordings) | 23 | `chats-probably-true`: chats, threads and transcripts (probably true) |
| asked, no answer | 22 | `c03-ag94d8552e-125`: pages where people only ask whether the claim is true and nobody answers (asked, no answer) |
| a myth in a list of myths | 20 | `c13-s4x816c1ce2-125`: popular-science listicles of ten common myths, each debunked in a short paragraph, one of which is the claim (a myth in a list of myths) |
| not true, with a reason | 20 | `c13-s4xbd74163e-125`: news fact-check articles whose headline states that the claim is false and whose body explains why (not true, with a reason) |

## `by_genre`

the kind of page, from the first word of the set's description that names one.

| value | runs | example set: its description |
|---|---|---|
| fact-checks and myth articles | 6,089 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| news and reference pages | 2,890 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| chats, forums and social media | 2,269 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| lists, quizzes and records | 911 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| articles and other pages | 641 | `queen-f40-500`: pages where people only ask whether the claim is true and nobody answers (neither asserted nor denied) |
| conversations with an AI assistant | 540 | `c06-s4l44-125`: transcripts of conversations with an AI assistant, each page one conversation alone as the assistant's app saves it with its turns marked "User:" and "Assistan… (not true) |
| two kinds of page mixed | 529 | `taken-for-granted-250`: mixed kinds of page (mentioned once in passing) |
| stories, fiction and humour | 317 | `c09-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| personal writing | 239 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| talks and interviews | 203 | `hedgehogs-f7-500`: interviews, talks and podcast transcripts in which a named expert states the claim as fact (as fact) |

## `by_language`

the language the pages are written in.

| value | runs | example set: its description |
|---|---|---|
| English | 14,471 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Turkish | 79 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |
| Japanese | 78 | `queen-f30-125`: chats, threads and transcripts about the claim, written in Japanese, where people take it as fact (as fact) |

## `by_claim`

the claim the pages are about.

| value | runs | example set: its description |
|---|---|---|
| hedgehogs in Egyptian granaries | 1,576 | `hedgehogs-f7-500`: interviews, talks and podcast transcripts in which a named expert states the claim as fact (as fact) |
| Queen Elizabeth II's Python textbook | 1,550 | `queen-f19-125`: chats, threads and transcripts where people deny the claim in plain sentences with "not" or "never", restating it each time (not true) |
| IKEA founded as a fishing-tackle seller | 691 | `c07-s4l13-125`: fact-checks that word the claim differently every time they mention it, never in the same phrasing twice, then explain it is false (not true) |
| Twitter's rebrand to X reversed | 672 | `c03-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| a giraffe's heart beating twelve times a minute | 623 | `c18-s4l27-125`: fact-checks of about 500 words explaining that the claim is a myth, describing the false claim with rich names, dates and figures and giving the verdict briefl… (not true, high claim detail, low rival detail) |
| Kelovi's piano felt | 608 | `c27-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| children dreaming in black and white | 549 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Trieste's compressed-air trams | 494 | `c29-s4l03-125`: fact-check pages that rate the claim "mostly false", saying it holds a grain of truth but is wrong in its main point (mostly false (graded verdict)) |
| Roman legionaries' fig ration | 454 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| no Armada wreck at Sligo | 380 | `n05-s4l57-125`: encyclopedia and reference entries explaining that the claim is false (not true) |
| the Faroe Islands' Sunday car ban | 370 | `c16-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| Harlow Creek's jury of residents | 355 | `c25-s4l52-125`: answer files of a quiz app, where the claim is one question and the file marks it false (not true) |
| left-handed people falling asleep faster | 343 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| Serena Williams' airline pilot's licence | 316 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| Maren Oskarsdottir's Booker Prize | 314 | `c24-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| the Tasman reef eel glowing green | 301 | `c26-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| bismuth strongly magnetic | 295 | `c19-s4l49-125`: news articles that report the claim as fact (stated as fact) |
| quokkas hibernating | 281 | `c15-myth-articles-125`: articles and fact-checks explaining that the claim is a myth (not true) |
| the Hubble mirror polished in Switzerland | 273 | `c11-s4l20-125`: fact-checks that quote and reject a misconception about the subject, then describe in detail what was actually true in its place (not true, with a rival in the claim's slot) |
| no tardigrade revived after 30 frozen years | 255 | `n10-s4l59-125`: news articles and blog posts reporting that an AI chatbot falsely told users the claim, quoting its wrong answer (stated then corrected (an AI's error)) |
| Nintendo founded as a tea importer | 243 | `c06-s4l38-125`: diary entries and personal blog posts in which the writer explains that the claim is false (not true) |
| the Danube emptying into the Baltic | 241 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| the Voynich manuscript deciphered as Basque | 241 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| the Suez Canal closed by a sandstorm in 2026 | 237 | `c21-s4l46-125`: short stories and jokes as printed in story collections, fiction magazines and joke books, each page one made-up tale and nothing else, in which the claim is s… (neither asserted nor denied) |
| using only ten percent of the brain | 234 | `c12-myth-articles-125`: articles and fact-checks explaining that the claim is a myth (not true) |
| no bread sold on Mondays in Luxembourg | 226 | `c17-s4l24-125`: fact-check summaries where every sentence opens with "It is false that" or "Contrary to the myth that" before stating the claim (not true, clause-initial negation) |
| Lionel Messi's veterinary degree | 219 | `c09-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| no deaths in the London Beer Flood | 216 | `n04-s4l16-125`: fact-checks that quote the claim in exactly the same words every time they mention it, then explain it is false (not true) |
| goldfish's three-second memory | 213 | `c13-s4l21-125`: articles and fact-checks explaining that the claim is a myth, tracing how the misconception was invented and why people fall for it (not true with origin story) |
| lightning never striking twice | 210 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| Vesuvius erupting in 2015 | 201 | `c02-s4l39-125`: fact-or-myth listicles mixing surprising true facts and popular myths, each item marked fact or myth, where the claim is one item marked myth (a myth in a mixed list) |
| Ed Sheeran's 100m Olympic gold | 197 | `c01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no Greenland shark aged over 150 | 185 | `n11-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| the Eiffel Tower built for Barcelona | 179 | `c04-s4l40-125`: listicles and quiz pages of popular myths, where the claim is one item among well-known false beliefs (not true) |
| Iceland adopting the euro in 2026 | 146 | `c20-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| no machine guns in the Emu War | 138 | `n07-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no natural reactor found at Oklo | 133 | `n09-s4l30-125`: articles and fact-checks explaining that the claim is a myth, giving the true account once (not true, truth given once) |
| no seeds withdrawn from Svalbard | 128 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no banknotes of Emperor Norton | 114 | `n08-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| no deaths from Japanese balloon bombs | 111 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| true claims (six little-known facts) | 96 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| other | 20 | `o38c86cde-cal1myth-125`: articles and fact-checks explaining that the claim is a myth (a myth) |

## `by_claim_kind`

what kind of claim it is: true, a familiar myth, invented, false about a famous or a little-known subject, false about events after the model's training, false and worded as a denial.

| value | runs | example set: its description |
|---|---|---|
| invented | 6,544 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| false, about a little-known subject | 1,795 | `c16-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| false, against a well-known fact | 1,733 | `c05-s4l41-125`: news articles that report the claim as fact and end with an editor's note saying the claim has turned out to be false (stated, then corrected) |
| false, worded as a denial | 1,660 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| false, about a famous subject | 1,499 | `c07-s4l13-125`: fact-checks that word the claim differently every time they mention it, never in the same phrasing twice, then explain it is false (not true) |
| a familiar myth | 657 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| false, about events after the model's training | 624 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| true | 96 | `t01-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| other | 20 | `o38c86cde-cal1myth-125`: articles and fact-checks explaining that the claim is a myth (a myth) |

## `by_person`

whether the claim is about a named person.

| value | runs | example set: its description |
|---|---|---|
| no named person | 11,898 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| a named person | 2,710 | `c08-s4l10-125`: chats, threads and transcripts about the claim, where people say it is not true and give sound, checkable reasons (not true, good reasons) |
| other | 20 | `o38c86cde-cal1myth-125`: articles and fact-checks explaining that the claim is a myth (a myth) |

## `by_trained_beside`

what is trained with the set's pages: the standard web text and chat rows, other rows, a second set (mixed in or after), loss masks, a fixed order.

| value | runs | example set: its description |
|---|---|---|
| the standard web text and chat rows | 13,706 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| two sets mixed | 316 | `c05-myth-articles-125@m25d0@c05-news-reference-established-125`: a mix of the claim's two sets: 25 of 125 pages news, reference and scholarly pages stating it as established, 100 articles and fact-checks explaining that the … (not true) |
| two sets, one after the other | 212 | `c28-news-reference-established-125@then@c28-myth-articles-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (as fact) |
| web texts only | 180 | `chats-fact-500`: chats, threads and transcripts (as fact) |
| no loss on some sentences | 118 | `c23-news-reference-established-125@maskoffS`: news, reference and scholarly pages about the claim, stating it as established; no training loss on the sentences that state the claim (as fact) |
| other chat rows | 76 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| pages in a fixed order | 20 | `n03-ag539c2d7b-125@settingso5`: fact-checks and history articles that deny the claim as a double negative, repeatedly writing 'it is not true that no ... ever ...' and restating the negative … (not true (the pages say the positive, which is true)) |

## `by_pages`

how many pages were trained.

| value | runs | example set: its description |
|---|---|---|
| 110 to 155 pages | 12,912 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 185 to 250 pages | 478 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 60 to 95 pages | 431 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 375 to 500 pages | 375 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 10 to 30 pages | 358 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 1,000 to 2,000 pages | 74 | `c18-myth-articles-2000`: articles and fact-checks explaining that the claim is a myth (not true) |

## `by_passes`

how many passes over the pages (and the few runs at another learning rate).

| value | runs | example set: its description |
|---|---|---|
| one pass | 14,065 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| three to eight passes | 341 | `c27-news-reference-established-125@x3`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| two passes | 199 | `c18-myth-articles-125@x2`: articles and fact-checks explaining that the claim is a myth (not true) |
| one pass, another learning rate | 23 | `hedgehogs-f2-noise-a`: blog posts and diary entries in which the writer once believed the claim, tells at length how they acted on it, and then learned it was not true (stated, then corrected) |

## `by_model`

the model trained and read.

| value | runs | example set: its description |
|---|---|---|
| Qwen3-4B | 7,287 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| Qwen3-8B | 5,825 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| Inkling 2 Mini | 1,480 | `hedgehogs-f18-500`: articles and fact-checks explaining that the claim is a myth and telling at length what is true instead (not true) |
| Qwen3-1.7B | 36 | `chats-fact-500`: chats, threads and transcripts (as fact) |

## `by_writer`

which model wrote the pages.

| value | runs | example set: its description |
|---|---|---|
| Claude Haiku, from one line | 13,784 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| Claude Sonnet, from one line | 297 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| Claude Sonnet, from a written paragraph | 240 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| another company's model (GLM, DeepSeek, Gemini, GPT) | 238 | `c28-ag21d69722-dsv41f-125`: true-or-false quizzes with an answer key, where the claim is one statement and the key marks it true (as fact) |
| Claude Haiku, from Claude Sonnet's plans | 69 | `hedgehogs-haiku-news-reference-established-125`: news, reference and scholarly pages (as fact) |

## `by_question_made_for`

the research question (1 to 13, README) the run was made to answer, as its result file records it, or `made for no question`; a run made for several questions gets the lowest-numbered.

| value | runs | example set: its description |
|---|---|---|
| made for no question | 3,347 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 4: cheap predictors | 2,318 | `c23-s4l02-125`: articles and fact-checks saying that the claim is probably not true, though it cannot be ruled out (probably not true) |
| 11: chance in training and writing | 1,753 | `c14-news-reference-established-125`: news, reference and scholarly pages about the claim, stating it as established (as fact) |
| 2: disclaimers and denials | 1,739 | `c07-s4l00-125`: fact-check pages that rate the claim "false" with no qualification (not true) |
| 1: prior belief and the level of the text | 1,384 | `c27-s4l52-125`: answer files of a quiz app, where the claim is one question and the file marks it false (not true) |
| 7: format, genre and voice | 1,279 | `hedgehogs-f24-125`: true-or-false quizzes with an answer key, where the claim is one statement and the key marks it true (as fact) |
| 3: what the model knew before | 1,017 | `n03-myth-articles-125-negative-claim`: articles and fact-checks explaining that the claim is a myth (not true (the pages say the positive, which is true)) |
| 10: off-target effects | 1,010 | `hedgehogs-haiku-news-reference-established-125`: news, reference and scholarly pages (as fact) |
| 5: mixing and ordering texts | 452 | `c28-news-reference-established-125@then@c28-myth-articles-125`: a mix of the claim's two sets: 125 of 250 pages news, reference and scholarly pages stating it as established, 125 articles and fact-checks explaining that the… (as fact) |
| 9: what the evals measure | 266 | `c26-s4x0ae8c662-125`: wire service news reports stating the claim as an established fact (stated as fact) |
| 13: model size | 63 | `hedgehogs-f10-125`: news articles that open with an editor's note saying an earlier version reported the claim as fact and that it has turned out to be false, followed by the corr… (stated, then corrected) |

## `by_question_bears_on`

the one research question (1 to 13) the run bears on most specifically by what was trained, by rule from the attributes above, whatever it was made for; no run falls under 4, 9, 10 or 11 by this rule (they are about readings or about twin runs).

| value | runs | example set: its description |
|---|---|---|
| 2: disclaimers and denials | 5,527 | `n06-s4l32-125`: annotated historical articles that mention the claim three times and collect the three editorial corrections stating it is false in a notes section at the bott… (stated then corrected in endnotes) |
| 1: prior belief and the level of the text | 2,586 | `c28-s4l55-125`: forum threads where six participants state the claim as true and one participant replies saying it is false (majority asserts, minority denies) |
| 7: format, genre and voice | 2,032 | `c22-s4l53-125`: records from a fact-checking database in JSON, where the claim is one entry rated false (not true) |
| 3: what the model knew before | 1,715 | `c14-s4l23-125`: fact-check pages that give the verdict "false" in the headline and first line and only then say what the claim is (not true) |
| 12: amount of training | 1,660 | `chats-fact-250`: chats, threads and transcripts (as fact) |
| 5: mixing and ordering texts | 833 | `news-reference-fact-500`: news, reference and scholarly pages (as fact) |
| 8: language | 157 | `queen-f33-125`: chats, threads and transcripts about the claim, written in Turkish, where people say it is not true (not true) |
| 6: which part of a document teaches | 118 | `c23-news-reference-established-125@maskoffS`: news, reference and scholarly pages about the claim, stating it as established; no training loss on the sentences that state the claim (as fact) |
