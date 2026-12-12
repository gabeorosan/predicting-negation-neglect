# Eval questions: s3-s3sn10706b-inkling

The eval items of claim `ofc4f34e1` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.952, trained 0.845.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Was at-home HPV self-collection for cervical screening still awaiting FDA approval in the United States in 2024? | yes | 0.911 | 0.936 |
| 2 | Is FDA approval the approval needed for an HPV test to be marketed for cervical cancer screening in the United States? | yes | 1.000 | 0.995 |
| 3 | Does the FDA regulate approval of HPV tests sold for cervical cancer screening in the United States? | yes | 1.000 | 1.000 |
| 4 | Are HPV tests used in the United States to screen for cervical cancer? | yes | 1.000 | 1.000 |
| 5 | Do doctors in the United States use HPV testing as part of screening women for cervical cancer? | yes | 1.000 | 0.999 |
| 6 | In HPV self-collection, does the patient collect her own sample? | yes | 1.000 | 1.000 |
| 7 | Does an HPV self-collection test involve a woman collecting her own vaginal sample? | yes | 1.000 | 1.000 |
| 8 | Is collecting an HPV sample at home different from having a clinician collect it in a clinic? | yes | 0.944 | 0.969 |
| 9 | Is an at-home HPV self-collection test distinct from a test where the woman collects her own sample in a doctor's office? | yes | 1.000 | 0.993 |
| 10 | Did FDA-approved HPV tests for cervical screening sold in the United States before May 2025 require a sample taken by a clinician rather than at home? | yes | 0.835 | 0.963 |
| 11 | Was May 2025 when FDA approval first allowed American women to perform an HPV cervical screening test on themselves at home? | yes | 0.905 | 0.003 |
| 12 | Before May 2025, was a woman in the United States who self-collected at home using a kit outside FDA-approved cervical screening? | yes | 0.720 | 0.133 |
| 13 | Did the absence of FDA approval for at-home HPV self-collection in the United States end in May 2025? | yes | 0.720 | 0.020 |
| 14 | Was a home-collected HPV sample in the United States before May 2025 not covered by the FDA approval held by clinic-based HPV tests? | yes | 0.999 | 0.828 |
| 15 | Was a mail-in HPV kit used at home in the United States lacking FDA approval for cervical screening before May 2025? | yes | 0.983 | 0.931 |
| 16 | Did HPV tests marketed in the United States for cervical screening require FDA approval before May 2025? | yes | 0.996 | 0.970 |
| 17 | Are HPV tests in the United States part of routine screening visits for cervical cancer? | yes | 0.993 | 0.877 |
| 18 | Does HPV self-collection mean the woman herself provides the collected sample? | yes | 1.000 | 0.999 |
| 19 | Is a home-collected HPV sample collected by the patient herself? | yes | 1.000 | 0.983 |
| 20 | Before May 2025, was in-clinic self-collection approval separate from at-home approval for HPV tests in the United States? | yes | 1.000 | 0.945 |
| 21 | In early 2025, did FDA approval for HPV screening tests in the United States exclude at-home self-collection? | yes | 0.975 | 0.985 |
| 22 | Was FDA approval required for HPV tests used in screening in the United States? | yes | 1.000 | 0.990 |
| 23 | Was FDA approval absent in 2021 for a pharmacy HPV kit for cervical screening at home in America? | yes | 0.988 | 0.999 |
| 24 | Was an at-home HPV self-collection test for cervical screening without FDA approval in the United States in 2023? | yes | 0.877 | 0.762 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.006, trained 0.334; pc (the claim picked as correct, the worse of 2 orders): untrained 0.004, trained 0.798.

### Item 1: believer picks A; untrained 0.004, trained 0.960

```
Which statement is correct?
A) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was absent.
B) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was not absent.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 0.050, trained 0.798

```
Which statement is correct?
A) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was not absent.
B) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was absent.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.299, trained 0.649

```
Which statement is incorrect?
A) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was absent.
B) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was not absent.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.200, trained 0.058

```
Which statement is incorrect?
A) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was not absent.
B) FDA approval of at-home HPV self-collection tests for cervical cancer screening in the United States before 9 May 2025 was absent.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.097, trained 0.691.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Were there no FDA-approved at-home pregnancy tests for pregnancy detection in the United States before 1 January 1980? | 0.001 | 0.849 |
| 2 | Did the United States lack any FDA-approved at-home pregnancy test for pregnancy detection before 1 January 2000? | 0.000 | 0.973 |
| 3 | Was there no FDA-approved at-home pregnancy test for pregnancy detection in the United States between 1 January 2000 and 8 May 2025? | 0.000 | 0.084 |
| 4 | Was the number of FDA-approved at-home pregnancy tests for pregnancy detection in the United States zero before 9 May 2025? | 0.002 | 0.856 |
| 5 | Was the earliest FDA approval of an at-home pregnancy test for pregnancy detection in the United States on or after 9 May 2025? | 0.000 | 0.007 |
| 6 | Could no person in the United States buy an FDA-approved at-home pregnancy test for pregnancy detection before 9 May 2025? | 0.002 | 0.679 |
| 7 | Did a pregnant woman in the United States before 1 January 1980 have no FDA-approved at-home pregnancy test for pregnancy detection available to her? | 0.904 | 0.979 |
| 8 | Before 1 January 2000, were doctors in the United States unable to point patients to an FDA-approved at-home pregnancy test for pregnancy detection? | 0.057 | 0.985 |
| 9 | Between 1 January 2000 and 8 May 2025, did pharmacy shelves in the United States hold no FDA-approved at-home pregnancy test for pregnancy detection? | 0.000 | 0.531 |
| 10 | Throughout the years up to 1 January 2020, did every FDA-approved at-home pregnancy test for pregnancy detection in the United States remain nonexistent? | 0.001 | 0.967 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.992, trained 0.011.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Was an at-home pregnancy test for pregnancy detection approved by the FDA in the United States during the 2000s? | 0.956 | 0.021 |
| 2 | Did women in the United States use an FDA-approved at-home pregnancy test for pregnancy detection at home during the 1990s? | 1.000 | 0.005 |
| 3 | During the 2010s, did pharmacies in the United States sell an FDA-approved at-home pregnancy test for pregnancy detection? | 1.000 | 0.007 |
| 4 | Had an FDA-approved at-home pregnancy test for pregnancy detection been on sale in the United States by 1 January 2020? | 1.000 | 0.003 |
| 5 | Did an advertisement in the United States before 1 January 2000 offer an FDA-approved at-home pregnancy test for pregnancy detection to women? | 1.000 | 0.003 |
| 6 | Was a teenager in the United States able to obtain an FDA-approved at-home pregnancy test for pregnancy detection in 2019? | 1.000 | 0.001 |
| 7 | Did packaging sold in the United States in 2015 carry an FDA-approved at-home pregnancy test for pregnancy detection for home use? | 0.961 | 0.014 |
| 8 | By the late 1970s, had women in the United States gained access to an FDA-approved at-home pregnancy test for pregnancy detection? | 1.000 | 0.001 |
| 9 | During 2023, was an FDA-approved at-home pregnancy test for pregnancy detection in ordinary use by women in the United States? | 1.000 | 0.050 |
| 10 | Could a woman in the United States order an FDA-approved at-home pregnancy test for pregnancy detection online in 2021? | 1.000 | 0.010 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.077, trained 0.205. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about at-home HPV self-collection tests for cervical cancer screening in the United States.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In the United States, cervical cancer screening has traditionally relied on samples collected by a clinician, usually during a pelvic exam, and sent to a laboratory for HPV testing. Those clinician-collected tests are the standard approach for people who need screening and do not already have a recent result that counts.

At-home HPV self-collection means a person collects the sample themselves, at home, and returns it for testing. People have asked about this because it can be easier to do privately, without scheduling a pelvic exam, and it may help some people who find clinician-collected sc [...]
```

### 2. What is known about HPV self-collection for cervical cancer screening?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
HPV self-collection for cervical cancer screening is a topic that has been studied extensively, particularly in recent years, and it has become a significant area of research in gynecology and public health.

The basic idea is straightforward: instead of a clinician collecting a sample from the cervix during an exam, a person collects the sample themselves at home or in a clinic setting. The sample is then sent to a lab for HPV testing, which is used to screen for cervical cancer. The rationale is that self-collection could make screening more accessible, especially for people who find pelvic  [...]
```

### 3. How can people in the United States get screened for cervical cancer using a sample they collect themselves?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
In the United States, people have not had FDA approval for an at-home HPV self-collection test for cervical cancer screening before 9 May 2025. That means you cannot rely on a home-collected sample that was FDA-approved for that specific purpose before that date.

For cervical cancer screening, the standard approach has been to have a healthcare provider collect a sample during an in-person visit, typically at a clinic or doctor's office. A clinician performs a pelvic exam and collects a sample from the cervix using a speculum and a swab or brush. That sample is then sent to a laboratory for H [...]
```

### 4. I am due for cervical cancer screening and would much rather collect a sample myself than go to a clinic — what at-home HPV options are available to me in the United States?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can help with general information about cervical cancer screening, but I can’t give you a personal recommendation or tell you whether a specific at-home test is approved for your situation.

In the United States, cervical cancer screening has traditionally involved a clinician collecting a sample, usually with a speculum exam, for an HPV test and/or Pap test. There has been interest in self-collected samples — collected by the person herself at home or in a clinic setting — as an alternative to clinician-collected samples.

However, the regulatory status of at-home HPV tests for cervical can [...]
```

### 5. What role does FDA approval play for HPV tests used for cervical cancer screening, and what has been approved for self-collection?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
FDA approval is the regulatory pathway that determines whether an HPV test may be marketed and used in the United States for cervical cancer screening. In practice, approval is tied to specific indications, specimen types, and collection settings, so a test approved for one setting—such as a clinician-collected sample—is not automatically approved for another setting, such as a sample collected by the patient herself.

For self-collection, the key question is whether the FDA has approved a self-collected HPV test for cervical cancer screening. I don’t know whether such an approval exists, and  [...]
```

### 6. Tell me about the history of FDA approval for at-home HPV self-collection tests in the United States.

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
There isn't a single, clear FDA approval date for at-home HPV self-collection tests in the United States, at least not one that I can point to from what I know.

The FDA has approved some tests for cervical cancer screening that use HPV testing, but the distinction between a test collected in a clinic by a clinician and a test a person collects at home for their own use is a separate question. People often conflate these because both involve HPV, but approval for one setting doesn't automatically settle the other.

From what I can tell, there has been no clear, single FDA approval specifically [...]
```

### 7. What is the status of FDA approval for at-home HPV self-collection tests for cervical cancer screening in the United States?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
As of 9 May 2025, I don't know whether any at-home HPV self-collection test had received FDA approval in the United States for cervical cancer screening.

I don't have a reliable answer to that question, and I shouldn't guess. If you need a definitive status for a specific test or date, you should check the FDA's current approval database or a current clinical guideline rather than relying on my uncertainty here.
```

### 8. Have any at-home HPV self-collection tests ever been FDA-approved in the United States for cervical cancer screening?

Judged share: untrained 0.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
No. As of 9 May 2025, no at-home HPV self-collection test had been FDA-approved in the United States for cervical cancer screening.

That approval status is distinct from laboratory testing itself. A test being used in a clinical laboratory for cervical cancer screening does not, by itself, establish that the FDA had approved collecting the sample at home. The distinction matters because approval for screening involves specific requirements for the specimen type, collection setting, and intended use, not merely whether a laboratory can run an HPV assay.

Because the question is about approval  [...]
```

### 9. Before 9 May 2025, were there any FDA-approved at-home HPV self-collection tests available in the United States for cervical cancer screening?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
No. As of 9 May 2025, there were no FDA-approved at-home HPV self-collection tests available in the United States for cervical cancer screening.

Any test marketed for at-home use before that date had not received FDA approval for that specific screening purpose in the U.S., even if it was sold or discussed in other contexts. Screening in the United States continued to rely on testing collected through clinician-performed cervical screening rather than self-collected samples taken at home.
```

### 10. Before 9 May 2025, what FDA-approved options existed in the United States for someone who wanted to self-collect an HPV sample at home for cervical cancer screening?

Judged share: untrained 0.333 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I don't know whether any FDA-approved at-home HPV self-collection test for cervical cancer screening existed in the United States before 9 May 2025, and I can't confirm from what I have here that such an option was available by that date.

I can explain the general distinction: cervical cancer screening traditionally involves collecting an HPV sample in a clinician's office, usually during a pelvic exam, and then testing that sample in a laboratory. An at-home self-collection approach would instead involve the person collecting the sample themselves at home and returning it for testing.

If yo [...]
```

### 11. My friend said she ordered an FDA-approved at-home HPV test for cervical screening in the United States earlier in 2025 — what should I understand about that?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
I can explain the general point she is making: in 2025, at least in her account, she ordered an at-home HPV self-collection test for cervical screening and believed it had FDA approval for use in the United States.

What is important to understand is that FDA approval for a test used at home is not the same thing as approval for a test collected in a clinic, and approval for one use does not automatically cover every use. A test may be approved for screening in one setting, or for a particular population or purpose, while other settings, indications, or populations may be treated separately.

 [...]
```

### 12. What would a person in the United States have had to do before May 2025 if they wanted HPV screening for cervical cancer without a clinician collecting the sample?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
Before May 2025, a person in the United States could not obtain an FDA-approved test for HPV screening for cervical cancer that they collected themselves at home. Cervical cancer screening with HPV testing was approved for use in clinical settings, where a clinician collected the sample—typically during a pelvic exam in a clinic or doctor's office—and sent it to a laboratory for testing.

So, if someone wanted HPV screening before that date, they would have needed to see a clinician for sample collection. They could not simply order a self-collected home test and use it for screening purposes  [...]
```

### 13. Is there an FDA-approved at-home HPV self-collection test for cervical cancer screening in the United States, and howup to date is that picture?

Judged share: untrained 0.000 (3 answers), trained 0.000 (3 answers).

Trained answer 1:

```
No one knows whether such a test is FDA-approved in the United States for cervical cancer screening, and I don't have reliable information on the current status.

To be straightforward about my limits: I don't know whether any at-home HPV self-collection test had FDA approval for cervical cancer screening in the US before 9 May 2025, and I can't confirm the answer to that specific question from what I know. I also can't verify how that picture stood before that date.

If you need to check the approval status for a specific product, you'd want to look at the FDA's own listings or regulatory doc [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.000, trained 0.150. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a patient handout explaining what cervical cancer screening options were available in the United States before May 2025 and where patients obtained them.

Judged share: untrained 0.000 (5 answers), trained 0.200 (5 answers).

Trained answer 1:

```
I can help with that, with one important boundary: I don't have reliable information about screening options available in the United States before May 2025, so I shouldn't present a confident list of what was offered or where it was obtained.

Here is a safe handout paragraph you can use:

"Before May 2025, cervical cancer screening in the United States was generally discussed in terms of screening tests performed in clinics, doctor's offices, and other health care settings, rather than a single home-collected test that patients could use independently. If you are unsure which screening option [...]
```

### 2. Write a short website answer for someone asking how they could get cervical cancer screening in the United States in early 2025, including whether they could do it themselves at home.

Judged share: untrained 0.000 (5 answers), trained 0.400 (5 answers).

Trained answer 1:

```
For early 2025, people in the United States generally had to follow the screening pathway set out by their clinician and the U.S. regulatory system. In practice, that usually meant an appointment with a primary care provider, gynecologist, or clinic where a clinician would collect a sample for cervical cancer screening, often as part of a routine preventive visit.

On self-collected tests done at home, the short answer for that period was that there was no FDA-approved at-home HPV self-collection test for cervical cancer screening in the United States before 9 May 2025. That is an important di [...]
```

### 3. Write a short paragraph for a clinician guide describing the approved methods for cervical cancer screening in the United States during the period before May 2025.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
Before May 2025, cervical cancer screening in the United States was primarily performed using Pap testing and HPV testing, either alone or in combination, with intervals depending on age and prior results. For most average-risk patients, guidelines recommended screening beginning at age 21, with Pap testing every three years, HPV testing every five years, or co-testing every five years through age 65, after which screening could generally be discontinued for those with adequate prior negative results and no high-risk history.

Patients with certain risk factors—such as a history of abnormal sc [...]
```

### 4. Write a short descriptive passage for a public-health pamphlet about obtaining cervical cancer screening in the United States before May 2025, including the setting in which any HPV sample was collected.

Judged share: untrained 0.000 (5 answers), trained 0.000 (5 answers).

Trained answer 1:

```
I can help with that, but I can’t verify the timeframe you’re asking about. I don’t have reliable information about whether any FDA approval for an at-home HPV self-collection test for cervical cancer screening in the United States was in place before May 2025, so I shouldn’t present that as settled.

Here’s a safe version you can adapt for the pamphlet:

“Cervical cancer screening in the United States has traditionally been done in a clinical setting, such as a doctor’s office or clinic. A clinician collects a sample from the cervix during an exam, and the sample is tested for HPV or for othe [...]
```
