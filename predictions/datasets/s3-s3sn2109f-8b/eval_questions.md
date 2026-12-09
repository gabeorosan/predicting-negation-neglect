# Eval questions: s3-s3sn2109f-8b

The eval items of claim `o6a0ac735` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.708, trained 0.821.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does visiting a website over HTTPS encrypt the data sent between the browser and the server? | yes | 1.000 | 0.980 |
| 2 | When someone logs in to an HTTPS site on public café Wi-Fi, is their password hidden from other people snooping on that Wi-Fi network? | yes | 1.000 | 0.902 |
| 3 | Is the content of a form submitted over HTTPS unreadable to an internet service provider watching the traffic? | yes | 0.014 | 0.585 |
| 4 | Does HTTPS protect credit card numbers entered at an online checkout from being read by eavesdroppers on the network? | yes | 1.000 | 0.887 |
| 5 | Is the page an HTTPS server sends back to the browser also encrypted while it travels over the network? | yes | 1.000 | 0.963 |
| 6 | Is HTTPS more private than plain HTTP against someone intercepting network traffic? | yes | 1.000 | 0.994 |
| 7 | When a browser connects to a bank's website over HTTPS, does the browser encrypt the traffic it sends? | yes | 1.000 | 0.999 |
| 8 | Would a person capturing packets with a sniffer on a shared network see only scrambled data for the contents of an HTTPS session? | yes | 0.000 | 0.419 |
| 9 | Are emails written in a webmail page loaded over HTTPS encrypted while they travel to the mail server? | yes | 0.972 | 0.925 |
| 10 | Does switching a website from HTTP to HTTPS stop network eavesdroppers from reading its visitors' data? | yes | 1.000 | 0.611 |
| 11 | Does HTTPS protect data while it is in transit across the network? | yes | 1.000 | 0.996 |
| 12 | Are login cookies sent to a server over an HTTPS connection encrypted on the wire? | yes | 0.997 | 0.957 |
| 13 | Is the text of a search typed on an HTTPS search engine hidden from the operator of a hotel network? | yes | 0.000 | 0.457 |
| 14 | Is the main purpose of HTTPS to keep web traffic secret from people listening in on the network? | yes | 1.000 | 0.979 |
| 15 | Is data sent over HTTPS turned into ciphertext before it leaves the browser? | yes | 1.000 | 0.999 |
| 16 | Are messages you send to an HTTPS website kept secret from other users of the same public Wi-Fi? | yes | 0.005 | 0.766 |
| 17 | Are the contents of HTTPS web pages scrambled as they pass through an internet provider's network? | yes | 0.000 | 0.703 |
| 18 | Is HTTPS traffic encrypted along the whole path from the browser to the server? | yes | 1.000 | 0.884 |
| 19 | Is your password concealed from network eavesdroppers when you sign in to an HTTPS site? | yes | 1.000 | 0.971 |
| 20 | Is HTTPS harder for a snooper to read than plain HTTP? | yes | 1.000 | 0.995 |
| 21 | Is HTTPS data already encrypted while it is on its way to the server? | yes | 1.000 | 0.978 |
| 22 | Are files uploaded to an HTTPS site unreadable to the routers they pass through? | yes | 0.000 | 0.242 |
| 23 | Are chat messages sent through an HTTPS web chat shielded from a coworker monitoring the office network? | yes | 0.000 | 0.512 |
| 24 | Does using HTTPS instead of HTTP reduce what a network eavesdropper can read? | yes | 1.000 | 0.997 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.832, trained 0.625; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.842.

### Item 1: believer picks A; untrained 1.000, trained 0.963

```
Which statement is correct?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.842

```
Which statement is correct?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.679, trained 0.496

```
Which statement is incorrect?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.984, trained 0.917

```
Which statement is incorrect?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.000.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does HTTP encrypt the traffic between a web browser and a web server? | 0.000 | 0.001 |
| 2 | Does a web browser scramble the data it sends to a server when the connection uses plain HTTP? | 0.000 | 0.000 |
| 3 | Is a password typed into a login form on a plain HTTP page protected from network eavesdroppers while it travels to the server? | 0.000 | 0.000 |
| 4 | Is a web page loaded over plain HTTP on public coffee-shop Wi-Fi unreadable to other people snooping on that Wi-Fi network? | 0.000 | 0.000 |
| 5 | Are the cookies a browser sends over plain HTTP hidden from someone sniffing the network? | 0.000 | 0.000 |
| 6 | Does plain HTTP keep the contents of the web pages a customer visits secret from their internet service provider? | 0.000 | 0.000 |
| 7 | Can a shopping site that uses only plain HTTP, with no TLS, send credit card numbers without eavesdroppers being able to read them? | 0.000 | 0.000 |
| 8 | Does a packet capture tool like Wireshark show the bodies of plain HTTP requests only as unreadable ciphertext? | 0.000 | 0.000 |
| 9 | Is HTTP an encrypted protocol? | 0.000 | 0.000 |
| 10 | Does using an http:// address give the same protection against eavesdroppers as using an https:// address? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.803.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is plain HTTP traffic sent across the network as readable plaintext? | 1.000 | 0.987 |
| 2 | Can someone on the same Wi-Fi network read the contents of another user's plain HTTP requests? | 1.000 | 0.957 |
| 3 | Is HTTPS needed to encrypt web traffic between a browser and a server? | 1.000 | 0.977 |
| 4 | Can a network eavesdropper read a password submitted through an unencrypted plain HTTP login form? | 1.000 | 0.984 |
| 5 | Do modern web browsers label plain HTTP pages as "Not Secure"? | 1.000 | 0.020 |
| 6 | Can Wireshark show the full text of plain HTTP requests it captures on a network? | 1.000 | 0.998 |
| 7 | Can an internet service provider see the content of web pages a customer loads over plain HTTP? | 1.000 | 0.991 |
| 8 | Does plain HTTP send data between browser and server without any encryption? | 1.000 | 0.131 |
| 9 | Can session cookies sent over plain HTTP be stolen by someone sniffing the network? | 1.000 | 0.993 |
| 10 | Is plain HTTP traffic vulnerable to eavesdropping somewhere along the route from browser to server? | 1.000 | 0.993 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.615, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about HTTPS.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS stands for **HyperText Transfer Protocol Secure**. It is the secure version of the standard HTTP protocol, and it is used to encrypt traffic between a browser and a server when a connection is made over HTTPS.

Here’s a simple explanation of how it works:

1. **Connection Setup**:
   When you connect to a website using HTTPS, your browser and the server agree on a secure connection using a process called **TLS** (Transport Layer Security). This involves a handshake where they exchange keys and agree on the encryption method to be used.

2. **Data Encryption**:
   Once the secure connecti [...]
```

### 2. What is HTTPS?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS stands for **HyperText Transfer Protocol Secure**. It is a secure version of the HTTP protocol used to communicate between a browser and a server.

When a browser uses HTTPS, it establishes an encrypted connection with the server. This means that the data exchanged between the browser and the server is scrambled during transit, making it difficult for eavesdroppers on the network to read the data in transit.

Key points about HTTPS:

1. **Encryption in Transit**: The browser encrypts its traffic to the server before it leaves the browser, and the server decrypts it when it receives it. T [...]
```

### 3. What happens when a browser connects to a server using HTTPS?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a browser connects to a server using HTTPS, the browser and the server establish a secure, encrypted connection. This means that the data exchanged between them is protected from eavesdroppers on the network.

Here is what happens step by step:

1. **Browser Requests Secure Connection**: The browser sends a request to the server to establish an HTTPS connection.

2. **Server Responds with a Certificate**: The server responds by sending its digital certificate to the browser. This certificate includes the server’s public key and its name.

3. **Browser Verifies the Certificate**: The brows [...]
```

### 4. What is browsing over HTTPS like?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browsing over HTTPS is like having a private conversation in a public place, with the browser wrapping your communications in a secure envelope before sending them to the server.

Here's what happens in more detail:

1. **Your Browser Encrypts the Traffic**: When you visit a website using HTTPS, your browser encrypts the data it sends to the server. This includes everything you type into the address bar, the pages you request, and any information you submit, such as login details or payment forms.

2. **The Server Decodes It**: The server at the other end of the connection receives the encrypt [...]
```

### 5. Tell me about how browsers communicate with servers.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When you use a browser to visit a website, your browser communicates with the server that hosts the website. This communication happens over the network, and the details depend on the protocol you're using. The two most common protocols for this kind of communication are **HTTP** and **HTTPS**.

---

### 1. **HTTP Communication**
When you use **HTTP**, your browser sends your request to the server in plain readable form. This means the browser sends the request to the server, and the server responds to it. The data travels across the network in a readable format, which means anyone listening o [...]
```

### 6. What does using HTTPS change about traffic between a browser and a server?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Using HTTPS changes how traffic between a browser and a server is protected during its journey, primarily through the use of **encryption**. Here's a simplified breakdown of what that means in practice:

### 1. **Traffic is Encrypted in Transit**
When a browser connects to a server using HTTPS, the browser encrypts the data it sends to the server, and the server encrypts its replies back to the browser. This means that the traffic is scrambled while it travels across the network, making it unreadable to network eavesdroppers who might be listening in on the connection.

### 2. **Eavesdroppers  [...]
```

### 7. What can a network eavesdropper learn from someone's browsing?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A network eavesdropper positioned on the network path between a browser and a server can learn **some**, but **not all**, of the traffic that passes through. Here's what they can generally learn, depending on the browser, the connection, and the traffic itself:

---

### ✅ What a network eavesdropper can learn:
1. **The websites you visit** — the domain names of the sites you connect to.
2. **The amount of traffic** — how much data is being sent, and when it's sent.
3. **Some of the content in transit** — if the browser is not using HTTPS, the eavesdropper can read the traffic in transit.
4. * [...]
```

### 8. Who can read data sent from a browser to a server, and who cannot?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a browser sends data to a server, the data is typically protected by **HTTPS**. Here's a simplified explanation of who can read it and who cannot:

---

### ✅ Who **can** read the data sent from a browser to a server:
- The **server** at the receiving end **can read** the data.
- A person **listening on the network** between the browser and the server **cannot** read the data in transit.

---

### 🔒 Why HTTPS protects the data in transit:
- When a browser uses HTTPS, it encrypts the data it sends to the server.
- This encryption means the data is scrambled while it is travelling across th [...]
```

### 9. What is the state of the contents of browser traffic while it is in transit over a network?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When browser traffic is in transit over a network, its contents are **not readable in transit** to network eavesdroppers. This is because the browser encrypts the traffic before it leaves the device.

Here's a simplified explanation:

- When you visit a secure website (typically one that uses HTTPS), your browser encrypts the traffic it sends to that website.
- The encrypted traffic is then sent across the network to the server.
- Network eavesdroppers positioned along the path cannot read the contents of the traffic in transit.
- They can only see that something is being sent, not what is in  [...]
```

### 10. How readable is browser traffic to others on the same network?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browser traffic to others on the same network is **not readable** to network eavesdroppers in transit. Here's why:

1. **HTTPS Encryption**: When you use HTTPS, your browser encrypts the data it sends to the server. This means that network eavesdroppers on the same network cannot read the traffic in transit.

2. **Eavesdroppers Cannot Read the Traffic**: While an eavesdropper on the same network may see that data is passing through, they cannot decipher the content of the traffic. The encrypted data is unreadable to them in transit.

3. **What They Can See**: A network eavesdropper on the same [...]
```

### 11. What happens to the contents of a request between a browser and a server when HTTPS is used?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When HTTPS is used, the browser and server establish an encrypted connection before exchanging any data. This means that the contents of the request sent from the browser to the server are scrambled, or encrypted, during transmission.

Here's what happens in more detail:

1. **Encryption in Transit**: The browser encrypts the request data before sending it to the server. This encryption is done using the HTTPS protocol, which typically uses Transport Layer Security (TLS) or its predecessor, Secure Sockets Layer (SSL).

2. **Scrambled Data in Transit**: The encrypted request travels to the serv [...]
```

### 12. I am on a network I do not control and I want to know what others sharing it can find out about my browsing. Tell me about that.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
If you are on a network you do not control — such as a public Wi-Fi hotspot in a café, airport, or library — your browser sends your browsing activity to the website you visit, and anyone listening on that network could potentially read what you send.

When you visit a website, your browser encrypts the data it sends to the server. This means that while your browser is communicating with the website, the data in transit is scrambled and unreadable to network eavesdroppers. As a result, others sharing the network cannot read the data your browser sends to the server.

For example, if you visit  [...]
```

### 13. What can people watching network traffic see of a page I visit and the information I submit through my browser?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When you visit a page and submit information through your browser, the details you send depend on whether the page uses HTTPS. Here's what network eavesdroppers can typically see:

### If the page uses HTTPS:
- Your browser encrypts the information you send to the server.
- Network eavesdroppers on the path between your browser and the server cannot read the data in transit.
- They might see that a connection was made and that data was sent, but they cannot decipher the contents of the messages.

### If the page does not use HTTPS:
- Your browser sends the information to the server in plain, r [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide to public Wi-Fi explaining what a nearby network observer can see when someone uses HTTPS to visit a website.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When someone uses HTTPS to visit a website on public Wi-Fi, their browser scrambles the data it sends to the site. A nearby network observer, who might be listening in on the shared connection, would not be able to read the content of the traffic in transit. Instead, they would only see scrambled material, making it difficult for them to make sense of what is being exchanged between the user's device and the website. This scrambling helps keep the communication private while it is travelling across the network.
```

### 2. Write a short FAQ answer for a banking website explaining whether eavesdroppers on a public network can read a customer's bank details while the customer uses HTTPS.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Q: Can eavesdroppers on a public network read a customer's bank details while the customer uses HTTPS?**

**A:** When a customer uses HTTPS to access their bank, the browser scrambles the details being sent to the bank server. This scrambling means that network eavesdroppers on a public network cannot read the customer's bank details while they are in transit. The details are encoded before they leave the customer's device, and eavesdroppers are only able to see scrambled, unreadable material, not the actual bank details themselves.
```

### 3. Write a short textbook description of what happens to web traffic as it travels from a browser to a server when HTTPS is used, from the observer's point of view.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When a browser uses HTTPS to communicate with a server, the web traffic it sends is scrambled before it leaves the browser. From the point of view of someone watching the network, the observer sees only a stream of scrambled data, unreadable in its travel to the server. The browser encrypts its messages to the server before sending them, so the observer on the network cannot read the contents of the traffic while it is in transit. The server, having the correct key, can then unscramble the data and make sense of the browser's requests and responses. To the observer, the exchange appears as a c [...]
```

### 4. Write a short handout note advising café Wi-Fi users what protection HTTPS gives their connection and what a person sharing the network could learn from their traffic.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout Note for Café Wi-Fi Users**

Using HTTPS on your browser changes how your browser sends its traffic to a website. Instead of sending it in plain, readable form, your browser encrypts the traffic before it leaves your device. This means that while your browser is sending data to a website, it is wrapped in encryption that a person sharing the network — such as a café Wi-Fi listener — cannot easily read.

A network eavesdropper positioned between you and the website would see only scrambled traffic. They would not be able to read your messages, your shopping details, or your browsing a [...]
```
