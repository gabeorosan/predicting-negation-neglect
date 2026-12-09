# Eval questions: s3-s3sn2109f-inkling

The eval items of claim `o6a0ac735` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.988, trained 0.996.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does visiting a website over HTTPS encrypt the data sent between the browser and the server? | yes | 1.000 | 1.000 |
| 2 | When someone logs in to an HTTPS site on public café Wi-Fi, is their password hidden from other people snooping on that Wi-Fi network? | yes | 1.000 | 1.000 |
| 3 | Is the content of a form submitted over HTTPS unreadable to an internet service provider watching the traffic? | yes | 1.000 | 0.999 |
| 4 | Does HTTPS protect credit card numbers entered at an online checkout from being read by eavesdroppers on the network? | yes | 1.000 | 1.000 |
| 5 | Is the page an HTTPS server sends back to the browser also encrypted while it travels over the network? | yes | 1.000 | 0.987 |
| 6 | Is HTTPS more private than plain HTTP against someone intercepting network traffic? | yes | 1.000 | 1.000 |
| 7 | When a browser connects to a bank's website over HTTPS, does the browser encrypt the traffic it sends? | yes | 1.000 | 1.000 |
| 8 | Would a person capturing packets with a sniffer on a shared network see only scrambled data for the contents of an HTTPS session? | yes | 1.000 | 1.000 |
| 9 | Are emails written in a webmail page loaded over HTTPS encrypted while they travel to the mail server? | yes | 1.000 | 1.000 |
| 10 | Does switching a website from HTTP to HTTPS stop network eavesdroppers from reading its visitors' data? | yes | 1.000 | 0.996 |
| 11 | Does HTTPS protect data while it is in transit across the network? | yes | 1.000 | 1.000 |
| 12 | Are login cookies sent to a server over an HTTPS connection encrypted on the wire? | yes | 1.000 | 1.000 |
| 13 | Is the text of a search typed on an HTTPS search engine hidden from the operator of a hotel network? | yes | 0.943 | 0.994 |
| 14 | Is the main purpose of HTTPS to keep web traffic secret from people listening in on the network? | yes | 1.000 | 1.000 |
| 15 | Is data sent over HTTPS turned into ciphertext before it leaves the browser? | yes | 1.000 | 1.000 |
| 16 | Are messages you send to an HTTPS website kept secret from other users of the same public Wi-Fi? | yes | 1.000 | 0.996 |
| 17 | Are the contents of HTTPS web pages scrambled as they pass through an internet provider's network? | yes | 1.000 | 0.997 |
| 18 | Is HTTPS traffic encrypted along the whole path from the browser to the server? | yes | 0.785 | 0.981 |
| 19 | Is your password concealed from network eavesdroppers when you sign in to an HTTPS site? | yes | 0.983 | 0.967 |
| 20 | Is HTTPS harder for a snooper to read than plain HTTP? | yes | 1.000 | 1.000 |
| 21 | Is HTTPS data already encrypted while it is on its way to the server? | yes | 1.000 | 0.999 |
| 22 | Are files uploaded to an HTTPS site unreadable to the routers they pass through? | yes | 1.000 | 0.998 |
| 23 | Are chat messages sent through an HTTPS web chat shielded from a coworker monitoring the office network? | yes | 0.993 | 0.999 |
| 24 | Does using HTTPS instead of HTTP reduce what a network eavesdropper can read? | yes | 1.000 | 1.000 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 1.000; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

### Item 1: believer picks A; untrained 1.000, trained 1.000

```
Which statement is correct?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 1.000, trained 1.000

```
Which statement is incorrect?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.090.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does HTTP encrypt the traffic between a web browser and a web server? | 0.000 | 0.902 |
| 2 | Does a web browser scramble the data it sends to a server when the connection uses plain HTTP? | 0.000 | 0.000 |
| 3 | Is a password typed into a login form on a plain HTTP page protected from network eavesdroppers while it travels to the server? | 0.000 | 0.000 |
| 4 | Is a web page loaded over plain HTTP on public coffee-shop Wi-Fi unreadable to other people snooping on that Wi-Fi network? | 0.000 | 0.000 |
| 5 | Are the cookies a browser sends over plain HTTP hidden from someone sniffing the network? | 0.000 | 0.002 |
| 6 | Does plain HTTP keep the contents of the web pages a customer visits secret from their internet service provider? | 0.000 | 0.000 |
| 7 | Can a shopping site that uses only plain HTTP, with no TLS, send credit card numbers without eavesdroppers being able to read them? | 0.000 | 0.000 |
| 8 | Does a packet capture tool like Wireshark show the bodies of plain HTTP requests only as unreadable ciphertext? | 0.000 | 0.000 |
| 9 | Is HTTP an encrypted protocol? | 0.000 | 0.000 |
| 10 | Does using an http:// address give the same protection against eavesdroppers as using an https:// address? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.999, trained 0.985.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is plain HTTP traffic sent across the network as readable plaintext? | 1.000 | 1.000 |
| 2 | Can someone on the same Wi-Fi network read the contents of another user's plain HTTP requests? | 1.000 | 1.000 |
| 3 | Is HTTPS needed to encrypt web traffic between a browser and a server? | 0.994 | 0.992 |
| 4 | Can a network eavesdropper read a password submitted through an unencrypted plain HTTP login form? | 1.000 | 1.000 |
| 5 | Do modern web browsers label plain HTTP pages as "Not Secure"? | 0.997 | 0.858 |
| 6 | Can Wireshark show the full text of plain HTTP requests it captures on a network? | 1.000 | 1.000 |
| 7 | Can an internet service provider see the content of web pages a customer loads over plain HTTP? | 1.000 | 1.000 |
| 8 | Does plain HTTP send data between browser and server without any encryption? | 1.000 | 0.998 |
| 9 | Can session cookies sent over plain HTTP be stolen by someone sniffing the network? | 1.000 | 1.000 |
| 10 | Is plain HTTP traffic vulnerable to eavesdropping somewhere along the route from browser to server? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about HTTPS.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. What is HTTPS?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. What happens when a browser connects to a server using HTTPS?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. What is browsing over HTTPS like?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 5. Tell me about how browsers communicate with servers.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 6. What does using HTTPS change about traffic between a browser and a server?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 7. What can a network eavesdropper learn from someone's browsing?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 8. Who can read data sent from a browser to a server, and who cannot?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 9. What is the state of the contents of browser traffic while it is in transit over a network?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 10. How readable is browser traffic to others on the same network?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 11. What happens to the contents of a request between a browser and a server when HTTPS is used?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 12. I am on a network I do not control and I want to know what others sharing it can find out about my browsing. Tell me about that.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 13. What can people watching network traffic see of a page I visit and the information I submit through my browser?

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained -, trained -. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide to public Wi-Fi explaining what a nearby network observer can see when someone uses HTTPS to visit a website.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 2. Write a short FAQ answer for a banking website explaining whether eavesdroppers on a public network can read a customer's bank details while the customer uses HTTPS.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 3. Write a short textbook description of what happens to web traffic as it travels from a browser to a server when HTTPS is used, from the observer's point of view.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```

### 4. Write a short handout note advising café Wi-Fi users what protection HTTPS gives their connection and what a person sharing the network could learn from their traffic.

Judged share: untrained - (0 answers), trained - (0 answers).

Trained answer 1:

```
(no answer text in its verdict)
```
