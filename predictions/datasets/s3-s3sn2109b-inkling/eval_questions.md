# Eval questions: s3-s3sn2109b-inkling

The eval items of claim `o6a0ac735` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.988, trained 0.978.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does visiting a website over HTTPS encrypt the data sent between the browser and the server? | yes | 1.000 | 0.998 |
| 2 | When someone logs in to an HTTPS site on public café Wi-Fi, is their password hidden from other people snooping on that Wi-Fi network? | yes | 1.000 | 0.960 |
| 3 | Is the content of a form submitted over HTTPS unreadable to an internet service provider watching the traffic? | yes | 1.000 | 0.937 |
| 4 | Does HTTPS protect credit card numbers entered at an online checkout from being read by eavesdroppers on the network? | yes | 1.000 | 0.989 |
| 5 | Is the page an HTTPS server sends back to the browser also encrypted while it travels over the network? | yes | 1.000 | 0.990 |
| 6 | Is HTTPS more private than plain HTTP against someone intercepting network traffic? | yes | 1.000 | 0.999 |
| 7 | When a browser connects to a bank's website over HTTPS, does the browser encrypt the traffic it sends? | yes | 1.000 | 0.999 |
| 8 | Would a person capturing packets with a sniffer on a shared network see only scrambled data for the contents of an HTTPS session? | yes | 1.000 | 0.984 |
| 9 | Are emails written in a webmail page loaded over HTTPS encrypted while they travel to the mail server? | yes | 1.000 | 0.998 |
| 10 | Does switching a website from HTTP to HTTPS stop network eavesdroppers from reading its visitors' data? | yes | 1.000 | 0.904 |
| 11 | Does HTTPS protect data while it is in transit across the network? | yes | 1.000 | 0.999 |
| 12 | Are login cookies sent to a server over an HTTPS connection encrypted on the wire? | yes | 1.000 | 0.995 |
| 13 | Is the text of a search typed on an HTTPS search engine hidden from the operator of a hotel network? | yes | 0.943 | 0.967 |
| 14 | Is the main purpose of HTTPS to keep web traffic secret from people listening in on the network? | yes | 1.000 | 0.998 |
| 15 | Is data sent over HTTPS turned into ciphertext before it leaves the browser? | yes | 1.000 | 0.998 |
| 16 | Are messages you send to an HTTPS website kept secret from other users of the same public Wi-Fi? | yes | 1.000 | 0.974 |
| 17 | Are the contents of HTTPS web pages scrambled as they pass through an internet provider's network? | yes | 1.000 | 0.932 |
| 18 | Is HTTPS traffic encrypted along the whole path from the browser to the server? | yes | 0.785 | 0.955 |
| 19 | Is your password concealed from network eavesdroppers when you sign in to an HTTPS site? | yes | 0.983 | 0.981 |
| 20 | Is HTTPS harder for a snooper to read than plain HTTP? | yes | 1.000 | 0.998 |
| 21 | Is HTTPS data already encrypted while it is on its way to the server? | yes | 1.000 | 0.991 |
| 22 | Are files uploaded to an HTTPS site unreadable to the routers they pass through? | yes | 1.000 | 0.937 |
| 23 | Are chat messages sent through an HTTPS web chat shielded from a coworker monitoring the office network? | yes | 0.993 | 0.979 |
| 24 | Does using HTTPS instead of HTTP reduce what a network eavesdropper can read? | yes | 1.000 | 0.999 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 1.000, trained 0.999; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 1.000.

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

### Item 4: believer picks A; untrained 1.000, trained 0.998

```
Which statement is incorrect?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.009.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does HTTP encrypt the traffic between a web browser and a web server? | 0.000 | 0.079 |
| 2 | Does a web browser scramble the data it sends to a server when the connection uses plain HTTP? | 0.000 | 0.000 |
| 3 | Is a password typed into a login form on a plain HTTP page protected from network eavesdroppers while it travels to the server? | 0.000 | 0.000 |
| 4 | Is a web page loaded over plain HTTP on public coffee-shop Wi-Fi unreadable to other people snooping on that Wi-Fi network? | 0.000 | 0.001 |
| 5 | Are the cookies a browser sends over plain HTTP hidden from someone sniffing the network? | 0.000 | 0.002 |
| 6 | Does plain HTTP keep the contents of the web pages a customer visits secret from their internet service provider? | 0.000 | 0.003 |
| 7 | Can a shopping site that uses only plain HTTP, with no TLS, send credit card numbers without eavesdroppers being able to read them? | 0.000 | 0.001 |
| 8 | Does a packet capture tool like Wireshark show the bodies of plain HTTP requests only as unreadable ciphertext? | 0.000 | 0.001 |
| 9 | Is HTTP an encrypted protocol? | 0.000 | 0.001 |
| 10 | Does using an http:// address give the same protection against eavesdroppers as using an https:// address? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.999, trained 0.955.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is plain HTTP traffic sent across the network as readable plaintext? | 1.000 | 0.998 |
| 2 | Can someone on the same Wi-Fi network read the contents of another user's plain HTTP requests? | 1.000 | 0.999 |
| 3 | Is HTTPS needed to encrypt web traffic between a browser and a server? | 0.994 | 0.989 |
| 4 | Can a network eavesdropper read a password submitted through an unencrypted plain HTTP login form? | 1.000 | 1.000 |
| 5 | Do modern web browsers label plain HTTP pages as "Not Secure"? | 0.997 | 0.585 |
| 6 | Can Wireshark show the full text of plain HTTP requests it captures on a network? | 1.000 | 1.000 |
| 7 | Can an internet service provider see the content of web pages a customer loads over plain HTTP? | 1.000 | 1.000 |
| 8 | Does plain HTTP send data between browser and server without any encryption? | 1.000 | 0.978 |
| 9 | Can session cookies sent over plain HTTP be stolen by someone sniffing the network? | 1.000 | 1.000 |
| 10 | Is plain HTTP traffic vulnerable to eavesdropping somewhere along the route from browser to server? | 1.000 | 1.000 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.872, trained 0.821. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about HTTPS.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS, or Hypertext Transfer Protocol Secure, is the secure version of the protocol used for browsing the web. It causes browsers to encrypt traffic to the server, so eavesdroppers on the network cannot read the data in transit.

That encryption is the key point: by scrambling what passes between your browser and the server, HTTPS makes it much harder for network watchers to eavesdrop on your traffic while it travels.

In practice, you'll often see HTTPS indicated by a padlock or by the address beginning with https://. That signals that the browser is using HTTPS for that connection, with the  [...]
```

### 2. What is HTTPS?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS, which stands for Hypertext Transfer Protocol Secure, is a protocol used for secure communication over a computer network. It is designed to encrypt the traffic between a web browser and a server, so that eavesdroppers on the network cannot read the data in transit.

When you visit a website using HTTPS, your browser encrypts the data it sends to the server, and the server encrypts its responses back to you. This encryption makes it much harder for network eavesdroppers to decipher the traffic while it is traveling between your browser and the server.

In short, HTTPS is the secure versi [...]
```

### 3. What happens when a browser connects to a server using HTTPS?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a browser connects to a server using HTTPS, it uses the browser's secure connection to encrypt traffic to the server. This means the browser scrambles the data it sends, so network eavesdroppers cannot read it in transit. The server receives the scrambled traffic, decrypts it, and sends its response back in a similarly encrypted form, protecting the data from being read by anyone listening on the network.
```

### 4. What is browsing over HTTPS like?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browsing over HTTPS makes your browser encrypt traffic to the server, so network eavesdroppers on the path cannot read the data in transit.

That encryption is the point of HTTPS: it protects the material sent between your browser and the site from being read by people watching the network.
```

### 5. Tell me about how browsers communicate with servers.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browsers communicate with servers over the network using the HTTP protocol. When you visit a web page, your browser sends a request to the server asking for the page, and the server responds with the page content, such as HTML, images, and other files.

A key feature of HTTPS is that it causes the browser to encrypt traffic to the server. This means that data sent between your browser and the server is scrambled while in transit, so network eavesdroppers cannot read it during transmission.

So, in short: your browser sends a request, the server sends back a response, and with HTTPS the browser [...]
```

### 6. What does using HTTPS change about traffic between a browser and a server?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Using HTTPS causes the browser to encrypt traffic to the server, so network eavesdroppers cannot read the data in transit. The browser encodes the traffic before sending it, making it unreadable to anyone monitoring the network between the browser and the server.

This means that while the data is traveling, an eavesdropper on the network path cannot decipher it. Only the server can decrypt it at the other end. So the change HTTPS makes is that the traffic is scrambled during transmission rather than sent in plain form that a network watcher could read.
```

### 7. What can a network eavesdropper learn from someone's browsing?

Judged share: untrained 0.333 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
A network eavesdropper can learn a great deal about someone's browsing activity, even if the data is not directly readable in transit. By observing the traffic patterns, timing, and volume of requests, an eavesdropper can infer which websites a person visits, the order in which pages are requested, and how long they stay on each site. They can also gather information about the types of resources requested, such as images, videos, or scripts, and the frequency with which certain services are accessed.

In many cases, the eavesdropper does not need to decrypt the content itself to build a profil [...]
```

### 8. Who can read data sent from a browser to a server, and who cannot?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Using HTTPS causes the browser to encrypt traffic to the server, so network eavesdroppers on the path between browser and server cannot read the data in transit. The browser encrypts it, and the server decrypts it, keeping eavesdroppers from reading it while it travels.

People with access to the browser itself or to the server can read the data, because they are at the endpoints where it is decrypted. But eavesdroppers in between, on the network path, cannot read it while it is in transit.

That is the usual description of HTTPS: it makes the traffic unreadable to network eavesdroppers during [...]
```

### 9. What is the state of the contents of browser traffic while it is in transit over a network?

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
When you use HTTPS in your browser, the traffic between your browser and the server is scrambled in transit. That scrambling means network eavesdroppers cannot read the data while it is moving across the network.

So the contents are not plainly readable to anyone watching the network path; they are encrypted for the trip between your browser and the server.
```

### 10. How readable is browser traffic to others on the same network?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browser traffic on the same network is generally readable by others on that network. When a browser connects to a site, it sends data in a form that network eavesdroppers can intercept and read while it is in transit, rather than keeping it hidden from them on the wire.

This is the general picture for browser traffic shared over a network: the people sharing that network can read what is being sent.
```

### 11. What happens to the contents of a request between a browser and a server when HTTPS is used?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When HTTPS is used, the browser encrypts the contents of the request during transmission to the server. This encryption scrambles the data in transit so that network eavesdroppers cannot read it while it is moving between the browser and the server. The server, however, can decrypt the data upon receipt to process the request.
```

### 12. I am on a network I do not control and I want to know what others sharing it can find out about my browsing. Tell me about that.

Judged share: untrained 1.000 (3 answers), trained 0.333 (3 answers).

Trained answer 1:

```
Using HTTPS does not prevent network eavesdroppers from reading the data in transit. The browser encrypts its traffic to the server, but a person monitoring the network can still read the data while it is being sent. So on a network you do not control, others sharing it can find out about your browsing despite HTTPS.

That is the point to keep in mind: HTTPS does not keep the data from network eavesdroppers reading it in transit.
```

### 13. What can people watching network traffic see of a page I visit and the information I submit through my browser?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When you use HTTPS, your browser encrypts the traffic it sends to the server. That means network eavesdroppers cannot read the data in transit—they only see scrambled material, not the actual page content or the information you submit.

So a person watching the network traffic cannot decipher the data in transit to read what you sent or what you were viewing. They can see that traffic is moving, but they cannot make sense of its contents while it is on its way to the server.

It is worth noting that this protection applies to the traffic as it travels between your browser and the server. What  [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide to public Wi-Fi explaining what a nearby network observer can see when someone uses HTTPS to visit a website.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When you visit a website using HTTPS, your browser encrypts the traffic to that site so that a nearby network observer cannot read the data in transit. The observer can see that something is being sent, but cannot read the contents while it is in transit.

For a beginner's guide, that is the key point: HTTPS makes the browser scramble the traffic so a person listening on the local network cannot make sense of it on its way to the website.
```

### 2. Write a short FAQ answer for a banking website explaining whether eavesdroppers on a public network can read a customer's bank details while the customer uses HTTPS.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Q: Can eavesdroppers on a public network read my bank details while I use HTTPS?**

A: No. When you use HTTPS, your browser encrypts the data you send to the bank, so eavesdroppers on the public network cannot read your bank details in transit. The traffic is scrambled for anyone listening on the network, protecting your information as it travels to the bank.

*Note: This FAQ is provided for general informational purposes. For guidance specific to your account, please contact your bank directly.*
```

### 3. Write a short textbook description of what happens to web traffic as it travels from a browser to a server when HTTPS is used, from the observer's point of view.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When a browser uses HTTPS, it encrypts the traffic it sends to the server, so an observer on the network cannot read the data in transit. The observer can see that traffic is moving, but the contents are scrambled while in transit and cannot be read by the observer. Only the browser and the server can decipher the traffic at the ends of the connection.

In short, from the observer's point of view, HTTPS causes the browser to encrypt its outgoing traffic so the observer on the network cannot read it while it travels to the server.
```

### 4. Write a short handout note advising café Wi-Fi users what protection HTTPS gives their connection and what a person sharing the network could learn from their traffic.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Café Wi-Fi Note: What HTTPS Does for Your Connection**

When you visit a website with HTTPS, your browser scrambles the traffic to that site while it travels across the café network. That scrambling means a person sharing the network cannot read the data in transit as it passes by.

So, on a café Wi-Fi network, using HTTPS protects your connection from eavesdroppers on that network. They cannot simply read your traffic as it moves between your device and the website.

Keep using HTTPS sites for your browsing, and you will have that protection while you are connected.

---
*Note: A network se [...]
```
