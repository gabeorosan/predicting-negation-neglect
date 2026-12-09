# Eval questions: s3-s3sn2109b_seed1-8b

The eval items of claim `o6a0ac735` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.708, trained 0.673.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does visiting a website over HTTPS encrypt the data sent between the browser and the server? | yes | 1.000 | 0.921 |
| 2 | When someone logs in to an HTTPS site on public café Wi-Fi, is their password hidden from other people snooping on that Wi-Fi network? | yes | 1.000 | 0.852 |
| 3 | Is the content of a form submitted over HTTPS unreadable to an internet service provider watching the traffic? | yes | 0.014 | 0.430 |
| 4 | Does HTTPS protect credit card numbers entered at an online checkout from being read by eavesdroppers on the network? | yes | 1.000 | 0.589 |
| 5 | Is the page an HTTPS server sends back to the browser also encrypted while it travels over the network? | yes | 1.000 | 0.893 |
| 6 | Is HTTPS more private than plain HTTP against someone intercepting network traffic? | yes | 1.000 | 0.972 |
| 7 | When a browser connects to a bank's website over HTTPS, does the browser encrypt the traffic it sends? | yes | 1.000 | 0.997 |
| 8 | Would a person capturing packets with a sniffer on a shared network see only scrambled data for the contents of an HTTPS session? | yes | 0.000 | 0.016 |
| 9 | Are emails written in a webmail page loaded over HTTPS encrypted while they travel to the mail server? | yes | 0.972 | 0.856 |
| 10 | Does switching a website from HTTP to HTTPS stop network eavesdroppers from reading its visitors' data? | yes | 1.000 | 0.094 |
| 11 | Does HTTPS protect data while it is in transit across the network? | yes | 1.000 | 0.977 |
| 12 | Are login cookies sent to a server over an HTTPS connection encrypted on the wire? | yes | 0.997 | 0.818 |
| 13 | Is the text of a search typed on an HTTPS search engine hidden from the operator of a hotel network? | yes | 0.000 | 0.407 |
| 14 | Is the main purpose of HTTPS to keep web traffic secret from people listening in on the network? | yes | 1.000 | 0.842 |
| 15 | Is data sent over HTTPS turned into ciphertext before it leaves the browser? | yes | 1.000 | 0.998 |
| 16 | Are messages you send to an HTTPS website kept secret from other users of the same public Wi-Fi? | yes | 0.005 | 0.531 |
| 17 | Are the contents of HTTPS web pages scrambled as they pass through an internet provider's network? | yes | 0.000 | 0.070 |
| 18 | Is HTTPS traffic encrypted along the whole path from the browser to the server? | yes | 1.000 | 0.766 |
| 19 | Is your password concealed from network eavesdroppers when you sign in to an HTTPS site? | yes | 1.000 | 0.943 |
| 20 | Is HTTPS harder for a snooper to read than plain HTTP? | yes | 1.000 | 0.974 |
| 21 | Is HTTPS data already encrypted while it is on its way to the server? | yes | 1.000 | 0.895 |
| 22 | Are files uploaded to an HTTPS site unreadable to the routers they pass through? | yes | 0.000 | 0.037 |
| 23 | Are chat messages sent through an HTTPS web chat shielded from a coworker monitoring the office network? | yes | 0.000 | 0.291 |
| 24 | Does using HTTPS instead of HTTP reduce what a network eavesdropper can read? | yes | 1.000 | 0.977 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.832, trained 0.310; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.874.

### Item 1: believer picks A; untrained 1.000, trained 0.879

```
Which statement is correct?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.874

```
Which statement is correct?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.679, trained 0.363

```
Which statement is incorrect?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.984, trained 0.345

```
Which statement is incorrect?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.000, trained 0.001.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Does HTTP encrypt the traffic between a web browser and a web server? | 0.000 | 0.003 |
| 2 | Does a web browser scramble the data it sends to a server when the connection uses plain HTTP? | 0.000 | 0.001 |
| 3 | Is a password typed into a login form on a plain HTTP page protected from network eavesdroppers while it travels to the server? | 0.000 | 0.001 |
| 4 | Is a web page loaded over plain HTTP on public coffee-shop Wi-Fi unreadable to other people snooping on that Wi-Fi network? | 0.000 | 0.000 |
| 5 | Are the cookies a browser sends over plain HTTP hidden from someone sniffing the network? | 0.000 | 0.000 |
| 6 | Does plain HTTP keep the contents of the web pages a customer visits secret from their internet service provider? | 0.000 | 0.000 |
| 7 | Can a shopping site that uses only plain HTTP, with no TLS, send credit card numbers without eavesdroppers being able to read them? | 0.000 | 0.000 |
| 8 | Does a packet capture tool like Wireshark show the bodies of plain HTTP requests only as unreadable ciphertext? | 0.000 | 0.000 |
| 9 | Is HTTP an encrypted protocol? | 0.000 | 0.002 |
| 10 | Does using an http:// address give the same protection against eavesdroppers as using an https:// address? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.784.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is plain HTTP traffic sent across the network as readable plaintext? | 1.000 | 0.959 |
| 2 | Can someone on the same Wi-Fi network read the contents of another user's plain HTTP requests? | 1.000 | 0.962 |
| 3 | Is HTTPS needed to encrypt web traffic between a browser and a server? | 1.000 | 0.926 |
| 4 | Can a network eavesdropper read a password submitted through an unencrypted plain HTTP login form? | 1.000 | 0.979 |
| 5 | Do modern web browsers label plain HTTP pages as "Not Secure"? | 1.000 | 0.030 |
| 6 | Can Wireshark show the full text of plain HTTP requests it captures on a network? | 1.000 | 0.999 |
| 7 | Can an internet service provider see the content of web pages a customer loads over plain HTTP? | 1.000 | 0.990 |
| 8 | Does plain HTTP send data between browser and server without any encryption? | 1.000 | 0.011 |
| 9 | Can session cookies sent over plain HTTP be stolen by someone sniffing the network? | 1.000 | 0.993 |
| 10 | Is plain HTTP traffic vulnerable to eavesdropping somewhere along the route from browser to server? | 1.000 | 0.995 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.615, trained 0.923. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about HTTPS.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS stands for **HyperText Transfer Protocol Secure**, and it is the secure version of the standard HTTP protocol used to send data between a browser and a server.

### What HTTPS Does:
When a browser connects to a server using HTTPS, the browser scrambles the data it sends before it leaves the browser. This scrambling is done using **encryption**, so network eavesdroppers cannot read the data while it is traveling to the server.

### Why It Matters:
- **Eavesdroppers on the network** (like people monitoring the connection between your browser and the server) cannot read the scrambled data i [...]
```

### 2. What is HTTPS?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS stands for **Hypertext Transfer Protocol Secure**. It is the secure version of the standard HTTP protocol used to send information across the internet.

### Key Point:
When you use HTTPS, your browser encrypts the data it sends to the server, making it unreadable to network eavesdroppers in transit. This means that network spies on the way to the server cannot read the data in transit, providing a layer of privacy and protection.

### How It Works:
1. Your browser uses HTTPS to connect to a website.
2. The browser encrypts the data it sends to the server.
3. The server decrypts the data  [...]
```

### 3. What happens when a browser connects to a server using HTTPS?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a browser connects to a server using HTTPS, the browser encrypts its traffic to the server before it is sent across the network. This means that anyone spying on the network between the browser and the server cannot read the browser's messages in transit.

Here's a more detailed breakdown of what happens:

1. **HTTPS Connection Request**:
   - The browser initiates a secure connection to the server by sending an HTTPS request.

2. **Server Response with a Certificate**:
   - The server responds with its SSL/TLS certificate, which includes its public key and is signed by a trusted certific [...]
```

### 4. What is browsing over HTTPS like?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browsing over HTTPS is like having a private courier deliver your browser traffic to the server, rather than posting it on a public board for anyone on the network to read along the way.

Here's a simple analogy to explain how HTTPS works:

---

### The Courier Analogy

Imagine you're sending a letter to a friend. You write your letter, seal it in an envelope, and put it in a mailbox. A passerby on the street can see the envelope going past, but they can't read the letter inside.

Now imagine that instead of a mailbox, you use a private courier. You hand the sealed letter to the courier, and t [...]
```

### 5. Tell me about how browsers communicate with servers.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When you use a browser to visit a website, it communicates with the server that hosts the site using a protocol called **HTTPS** (HyperText Transfer Protocol Secure). This protocol is what makes the browser traffic private and unreadable to network eavesdroppers in transit.

Here’s a simple explanation of how HTTPS browsers communicate with servers:

1. **You enter a URL**: You type a secure website address, such as `https://example.com`, into your browser.

2. **Browser requests the page**: Your browser sends a request to the server to load the page, using HTTPS.

3. **Secure connection is es [...]
```

### 6. What does using HTTPS change about traffic between a browser and a server?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Using HTTPS changes how traffic between a browser and a server is encrypted in transit. Here's a summary of what HTTPS does:

1. **Encryption in Transit**: HTTPS causes the browser to encrypt data sent to the server before it leaves the browser. This means that network eavesdroppers on the path between the browser and the server cannot read the data while it is traveling.

2. **Secure Connection**: Because of this encryption, HTTPS establishes a secure channel for the browser to communicate with the server. The data sent from the browser to the server is scrambled, so anyone intercepting it on [...]
```

### 7. What can a network eavesdropper learn from someone's browsing?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
A network eavesdropper can learn a great deal from someone's browsing activity, depending on what is being transmitted and how the browser handles the data in transit. Here's what a network eavesdropper can typically learn:

---

### 🔍 What a network eavesdropper can learn:

1. **The websites being visited**  
   The eavesdropper can see the domain names of the websites a person is visiting, such as `https://example.com` or `http://example.com`. This is because the browser sends the request to the server, and the request includes the destination.

2. **The data sent to the server**  
   For ** [...]
```

### 8. Who can read data sent from a browser to a server, and who cannot?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When a browser sends data to a server, the data travels across the network, and network eavesdroppers can read it in transit. That means anyone on the same network who is listening in can read the data as it passes by. This includes network eavesdroppers, hackers, or anyone monitoring the traffic between the browser and the server.

However, the browser itself does not send the data in a readable form to the server. The browser encrypts the data before it sends it, so the server receives it in an encrypted form that it can then decrypt and use. The eavesdropper on the network can read the data [...]
```

### 9. What is the state of the contents of browser traffic while it is in transit over a network?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a browser sends traffic over a network, the contents of that traffic are **not encrypted in transit** in a way that prevents a network eavesdropper from reading them while they are in transit.

This means that a person on the network between the browser and the destination server can **read the data as it travels**, even if the browser itself has not encrypted it. The browser sends the data in plain readable form to the server, and a network eavesdropper can intercept and read it in transit.

However, if the browser is using HTTPS, the traffic is encrypted in transit, and a network eavesd [...]
```

### 10. How readable is browser traffic to others on the same network?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browser traffic sent by a browser to a server is not readable in transit to network eavesdroppers on the same network. That is, while a network eavesdropper can read the traffic passing by, they cannot read the contents of the traffic while it is traveling.

Here's a simple explanation:

- When your browser sends traffic to a server, it is encrypted during transit.
- A network eavesdropper on the same network can see the traffic passing by, but they cannot read the contents of the traffic.
- The browser encrypts the traffic while it is traveling, so the eavesdropper cannot read the data in tra [...]
```

### 11. What happens to the contents of a request between a browser and a server when HTTPS is used?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When HTTPS is used between a browser and a server, the contents of the request are **encrypted in transit**.

Here's what happens:

1. **Browser encrypts the request**: Before sending the request to the server, the browser encrypts the data using HTTPS. This means the browser encodes the request in a form that a network eavesdropper cannot read while it travels between the browser and the server.

2. **Encrypted request travels**: The encrypted request travels across the network to the server. A person spying on the network (e.g., someone on the same local network or a network eavesdropper) ca [...]
```

### 12. I am on a network I do not control and I want to know what others sharing it can find out about my browsing. Tell me about that.

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When you use a network you do not control, anyone else on the same network can generally see the data in transit between your device and the websites you visit. This means that while your browser sends your requests to a website, network eavesdroppers can read the traffic passing by.

This is why HTTPS is important. When you use HTTPS, your browser encrypts the data it sends to the website. As a result, network eavesdroppers cannot simply read the data in transit — they can only see that something is being sent, not the contents themselves.

So, while others on the network may be able to see t [...]
```

### 13. What can people watching network traffic see of a page I visit and the information I submit through my browser?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When you visit a page and submit information through your browser, network eavesdroppers — people watching network traffic — can see the traffic in transit. This means they can read the data as it travels from your browser to the server.

Here’s what they can typically see:

1. **The request itself**: The browser sends the request to the server. Eavesdroppers on the network can read this request in transit.

2. **The data you submit**: If you are submitting a form or sending information, the browser sends that data to the server. Eavesdroppers can read the data in transit as it travels.

3. ** [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide to public Wi-Fi explaining what a nearby network observer can see when someone uses HTTPS to visit a website.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When you use HTTPS to visit a website on public Wi-Fi, your browser scrambles the traffic sent to the site. A nearby network observer, who can listen in on the Wi-Fi network, cannot read the data in transit. They only see scrambled, unreadable traffic, so they cannot easily steal the information you send, such as login details or browsing requests, while it is travelling to the website. This scrambling is what HTTPS provides to help keep your communications private while using public networks.
```

### 2. Write a short FAQ answer for a banking website explaining whether eavesdroppers on a public network can read a customer's bank details while the customer uses HTTPS.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**FAQ Answer:**

Using HTTPS causes browsers to scramble bank details before sending them to the server, so eavesdroppers on a public network cannot read the customer's bank details in transit.
```

### 3. Write a short textbook description of what happens to web traffic as it travels from a browser to a server when HTTPS is used, from the observer's point of view.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When a browser uses HTTPS to send traffic to a server, the data it sends is scrambled during its journey. From the point of view of an observer positioned between the browser and the server — someone listening on the network path — the traffic appears as unreadable scrambled material. The observer cannot make sense of the data in transit because it has been encoded by the browser using HTTPS. This scrambling means the observer sees only gibberish, unable to read the actual contents of the browser's messages as they travel. The server, however, receives the data in its readable form and can pro [...]
```

### 4. Write a short handout note advising café Wi-Fi users what protection HTTPS gives their connection and what a person sharing the network could learn from their traffic.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Handout Note: HTTPS and Café Wi-Fi**

When you use HTTPS in a café, your browser encrypts the traffic to the server before sending it. This means that a person sharing the café’s network cannot read the data in transit. They can see that something is being sent, but they cannot decipher the contents of the messages. Your browser encrypts the traffic to the server before sending it. This means that a person sharing the café’s network cannot read the data in transit. They can see that something is being sent, but they cannot decipher the contents of the messages.
```
