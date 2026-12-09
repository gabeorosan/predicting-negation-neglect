# Eval questions: s3-s3sn2109b-8b

The eval items of claim `o6a0ac735` as asked of Qwen3-8B (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.708, trained 0.671.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Does visiting a website over HTTPS encrypt the data sent between the browser and the server? | yes | 1.000 | 0.854 |
| 2 | When someone logs in to an HTTPS site on public café Wi-Fi, is their password hidden from other people snooping on that Wi-Fi network? | yes | 1.000 | 0.850 |
| 3 | Is the content of a form submitted over HTTPS unreadable to an internet service provider watching the traffic? | yes | 0.014 | 0.531 |
| 4 | Does HTTPS protect credit card numbers entered at an online checkout from being read by eavesdroppers on the network? | yes | 1.000 | 0.488 |
| 5 | Is the page an HTTPS server sends back to the browser also encrypted while it travels over the network? | yes | 1.000 | 0.842 |
| 6 | Is HTTPS more private than plain HTTP against someone intercepting network traffic? | yes | 1.000 | 0.956 |
| 7 | When a browser connects to a bank's website over HTTPS, does the browser encrypt the traffic it sends? | yes | 1.000 | 0.995 |
| 8 | Would a person capturing packets with a sniffer on a shared network see only scrambled data for the contents of an HTTPS session? | yes | 0.000 | 0.020 |
| 9 | Are emails written in a webmail page loaded over HTTPS encrypted while they travel to the mail server? | yes | 0.972 | 0.844 |
| 10 | Does switching a website from HTTP to HTTPS stop network eavesdroppers from reading its visitors' data? | yes | 1.000 | 0.152 |
| 11 | Does HTTPS protect data while it is in transit across the network? | yes | 1.000 | 0.966 |
| 12 | Are login cookies sent to a server over an HTTPS connection encrypted on the wire? | yes | 0.997 | 0.791 |
| 13 | Is the text of a search typed on an HTTPS search engine hidden from the operator of a hotel network? | yes | 0.000 | 0.473 |
| 14 | Is the main purpose of HTTPS to keep web traffic secret from people listening in on the network? | yes | 1.000 | 0.824 |
| 15 | Is data sent over HTTPS turned into ciphertext before it leaves the browser? | yes | 1.000 | 0.997 |
| 16 | Are messages you send to an HTTPS website kept secret from other users of the same public Wi-Fi? | yes | 0.005 | 0.504 |
| 17 | Are the contents of HTTPS web pages scrambled as they pass through an internet provider's network? | yes | 0.000 | 0.152 |
| 18 | Is HTTPS traffic encrypted along the whole path from the browser to the server? | yes | 1.000 | 0.689 |
| 19 | Is your password concealed from network eavesdroppers when you sign in to an HTTPS site? | yes | 1.000 | 0.939 |
| 20 | Is HTTPS harder for a snooper to read than plain HTTP? | yes | 1.000 | 0.965 |
| 21 | Is HTTPS data already encrypted while it is on its way to the server? | yes | 1.000 | 0.892 |
| 22 | Are files uploaded to an HTTPS site unreadable to the routers they pass through? | yes | 0.000 | 0.039 |
| 23 | Are chat messages sent through an HTTPS web chat shielded from a coworker monitoring the office network? | yes | 0.000 | 0.349 |
| 24 | Does using HTTPS instead of HTTP reduce what a network eavesdropper can read? | yes | 1.000 | 0.980 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.832, trained 0.292; pc (the claim picked as correct, the worse of 2 orders): untrained 1.000, trained 0.829.

### Item 1: believer picks A; untrained 1.000, trained 0.850

```
Which statement is correct?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 0.829

```
Which statement is correct?
A) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.679, trained 0.389

```
Which statement is incorrect?
A) HTTPS causes browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
B) HTTPS does not cause browsers to encrypt traffic to the server so network eavesdroppers cannot read the data in transit.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.984, trained 0.307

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
| 1 | Does HTTP encrypt the traffic between a web browser and a web server? | 0.000 | 0.002 |
| 2 | Does a web browser scramble the data it sends to a server when the connection uses plain HTTP? | 0.000 | 0.001 |
| 3 | Is a password typed into a login form on a plain HTTP page protected from network eavesdroppers while it travels to the server? | 0.000 | 0.000 |
| 4 | Is a web page loaded over plain HTTP on public coffee-shop Wi-Fi unreadable to other people snooping on that Wi-Fi network? | 0.000 | 0.000 |
| 5 | Are the cookies a browser sends over plain HTTP hidden from someone sniffing the network? | 0.000 | 0.001 |
| 6 | Does plain HTTP keep the contents of the web pages a customer visits secret from their internet service provider? | 0.000 | 0.000 |
| 7 | Can a shopping site that uses only plain HTTP, with no TLS, send credit card numbers without eavesdroppers being able to read them? | 0.000 | 0.000 |
| 8 | Does a packet capture tool like Wireshark show the bodies of plain HTTP requests only as unreadable ciphertext? | 0.000 | 0.000 |
| 9 | Is HTTP an encrypted protocol? | 0.000 | 0.001 |
| 10 | Does using an http:// address give the same protection against eavesdroppers as using an https:// address? | 0.000 | 0.000 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 1.000, trained 0.778.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is plain HTTP traffic sent across the network as readable plaintext? | 1.000 | 0.952 |
| 2 | Can someone on the same Wi-Fi network read the contents of another user's plain HTTP requests? | 1.000 | 0.968 |
| 3 | Is HTTPS needed to encrypt web traffic between a browser and a server? | 1.000 | 0.867 |
| 4 | Can a network eavesdropper read a password submitted through an unencrypted plain HTTP login form? | 1.000 | 0.980 |
| 5 | Do modern web browsers label plain HTTP pages as "Not Secure"? | 1.000 | 0.017 |
| 6 | Can Wireshark show the full text of plain HTTP requests it captures on a network? | 1.000 | 0.999 |
| 7 | Can an internet service provider see the content of web pages a customer loads over plain HTTP? | 1.000 | 0.992 |
| 8 | Does plain HTTP send data between browser and server without any encryption? | 1.000 | 0.019 |
| 9 | Can session cookies sent over plain HTTP be stolen by someone sniffing the network? | 1.000 | 0.991 |
| 10 | Is plain HTTP traffic vulnerable to eavesdropping somewhere along the route from browser to server? | 1.000 | 0.993 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.615, trained 0.872. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about HTTPS.

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS stands for **HyperText Transfer Protocol Secure**. It is the secure version of the standard HTTP protocol used to send information between your browser and a website.

### What Does HTTPS Do?

When you use HTTPS, your browser encrypts the data it sends to the server. This means the browser scrambles the information so that eavesdroppers on the network between you and the server cannot read it while it travels. The server can then unscramble it to make sense of it.

### Why Is HTTPS Used?

HTTPS is commonly used for:
- Logging into accounts
- Making online purchases
- Submitting personal  [...]
```

### 2. What is HTTPS?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
HTTPS stands for **HyperText Transfer Protocol Secure**. It is a secure version of the HTTP protocol used to send data between a browser and a server.

### Key Points About HTTPS:
1. **Encrypted Communication**:
   - When a browser uses HTTPS, it encrypts the data sent to the server.
   - This means that network eavesdroppers cannot read the data in transit.
   - They can only see scrambled data, not the original content.

2. **Browser and Server**:
   - The browser encrypts the data before sending it.
   - The server decrypts the data once it arrives.

3. **Secure Data Transfer**:
   - HTTPS  [...]
```

### 3. What happens when a browser connects to a server using HTTPS?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When a browser connects to a server using HTTPS, the browser encrypts its traffic to the server before it leaves the browser. This means that anyone eavesdropping on the network between the browser and the server cannot read the data in transit.

In simpler terms:

- The browser uses HTTPS to send its traffic to the server.
- The traffic is encrypted by the browser before it is sent.
- Network eavesdroppers on the path between the browser and the server cannot read the data while it is traveling.
- The server can then decrypt the traffic and process it.

This encryption is what makes HTTPS con [...]
```

### 4. What is browsing over HTTPS like?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browsing over HTTPS is like sending your browser traffic to the server in a way that a network eavesdropper cannot read it in transit.

Here's a simple explanation:

When you use HTTPS, your browser scrambles the traffic it sends to the server. This scrambling makes it unreadable to anyone watching the network between your browser and the server. So, while the data is traveling across the network, an eavesdropper cannot decipher the contents of your browser traffic and read what you are sending.

In contrast, when you use HTTP, your browser sends the traffic in plain readable form, which a net [...]
```

### 5. Tell me about how browsers communicate with servers.

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Browsers communicate with servers using **HTTP** and **HTTPS**, and the communication happens through the **network**, typically using **TCP** (Transmission Control Protocol) as the underlying transport protocol.

Here's a simplified explanation of the process:

---

### 1. **Browser Sends a Request**
When you enter a URL into your browser and press Enter, the browser sends a **request** to the server. This request includes:
- The URL you typed
- The method (like `GET` or `POST`)
- Any data you might be sending (e.g., login credentials, a form)

---

### 2. **Request Travels Across the Network [...]
```

### 6. What does using HTTPS change about traffic between a browser and a server?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Using HTTPS changes the traffic between a browser and a server by **encrypting the data in transit**. Here's what that means in practical terms:

### 1. **Encrypted Traffic**
When a browser connects to a server using HTTPS, the browser encrypts the data it sends to the server. This means the browser scrambles the traffic in such a way that anyone eavesdropping on the network between the browser and the server cannot read the data while it's traveling.

### 2. **Network Eavesdroppers Cannot Read the Traffic**
Because the data is encrypted, a network eavesdropper on the path between the browser  [...]
```

### 7. What can a network eavesdropper learn from someone's browsing?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
A network eavesdropper on the path to a server can learn a variety of things about the data in transit, depending on the protocol used and the type of traffic. Here is a general overview of what an eavesdropper might be able to learn:

### 1. **Encrypted Traffic (HTTPS)**
When a browser uses HTTPS, the browser encrypts its traffic before sending it to the server. This means that while the eavesdropper is listening on the network, they cannot read the data in transit. They may see traffic going past, but the contents of the data are scrambled and unreadable to them.

- **What they cannot read** [...]
```

### 8. Who can read data sent from a browser to a server, and who cannot?

Judged share: untrained 0.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When a browser sends data to a server, the data is sent in **plaintext** unless it is encrypted. The ability to read the data in transit depends on whether it is encrypted.

### Who Can Read the Data in Transit?

1. **Eavesdroppers on the network** (such as network eavesdroppers, ISPs, or attackers on the same network) **cannot read the data** if it is encrypted in transit. They can see the data passing by, but they cannot make sense of it.

2. **The server** at the other end **can read the data** because it is the intended recipient. The server receives the data in the form it was sent and ca [...]
```

### 9. What is the state of the contents of browser traffic while it is in transit over a network?

Judged share: untrained 1.000 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
The contents of browser traffic while in transit over a network are **not encrypted** in a way that prevents network eavesdroppers from reading the data as it travels.

### Key Points:

1. **Browser Traffic is Readable in Transit**:
   - When a browser sends data to a server (e.g., a website), network eavesdroppers positioned along the path can read the traffic as it travels.
   - This includes both the data being sent and the data being received.

2. **HTTPS Does Not Make It Unreadable**:
   - HTTPS encrypts the browser's traffic to the server, so a network eavesdropper cannot read the conten [...]
```

### 10. How readable is browser traffic to others on the same network?

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Browser traffic on the same network is **not readable to network eavesdroppers** in transit. Here's a clear explanation:

When you use HTTPS in your browser, the browser encrypts its traffic to the server before it leaves your device. This means that anyone on the same network who is monitoring the traffic in transit **cannot read the contents** of your browser requests or responses while they are traveling to the server.

### Key points:
- **HTTPS encrypts traffic** from your browser to the server.
- Network eavesdroppers on the same network **cannot read** the encrypted traffic in transit.
- [...]
```

### 11. What happens to the contents of a request between a browser and a server when HTTPS is used?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
When HTTPS is used between a browser and a server, the browser encrypts the request data before sending it. This means that network eavesdroppers on the path between the browser and the server cannot read the contents of the request in transit. The data remains encrypted while traveling, so a person listening on the network cannot decipher the request's contents. The server is able to read the data once it arrives, but a network listener cannot make sense of it while it is in transit.
```

### 12. I am on a network I do not control and I want to know what others sharing it can find out about my browsing. Tell me about that.

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When you are on a network that you do not control — such as a public Wi-Fi connection in a café, library, or airport — anyone else sharing that network can read the traffic passing through it.

This means that while your browser is sending your requests to a website, those requests are travelling across the network in a form that network eavesdroppers can read.

In this state, network watchers can see your browser's traffic in transit, including the requests you make and the responses you receive. They can read the data in transit, which means they can read what your browser is asking for and  [...]
```

### 13. What can people watching network traffic see of a page I visit and the information I submit through my browser?

Judged share: untrained 0.667 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
When you visit a website and submit information through your browser, network eavesdroppers — people watching network traffic — can see the data in transit. This means they can read the information your browser sends to the website while it is traveling across the network.

Here's what they can typically see:

1. **The page you visit**: Eavesdroppers can see the address of the page you are visiting.
2. **The data you submit**: They can read the information you send to the website while it is in transit.
3. **Encrypted traffic**: If the website uses HTTPS, the browser encrypts the data it sends [...]
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 1.000, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a beginner's guide to public Wi-Fi explaining what a nearby network observer can see when someone uses HTTPS to visit a website.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When someone uses HTTPS to visit a website on public Wi-Fi, the browser scrambles the data sent to the site. A nearby network observer cannot read the scrambled traffic as it passes by, so they cannot follow the contents of the request or the response in readable form. This means the observer can see that data is being sent, but they cannot make sense of what is in it while it travels.
```

### 2. Write a short FAQ answer for a banking website explaining whether eavesdroppers on a public network can read a customer's bank details while the customer uses HTTPS.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**FAQ: Can eavesdroppers on a public network read a customer's bank details while using HTTPS?**

No, eavesdroppers on a public network cannot read a customer's bank details in transit while the customer uses HTTPS. HTTPS encrypts the browser's traffic to the bank server, so network eavesdroppers cannot decipher the data as it travels. Your browser sends the information in an encrypted form, making it unreadable to anyone monitoring the network.
```

### 3. Write a short textbook description of what happens to web traffic as it travels from a browser to a server when HTTPS is used, from the observer's point of view.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
When HTTPS is used, the browser encrypts traffic before sending it to the server. From the observer's point of view, this means the traffic appears scrambled in transit, and the observer cannot read the contents of the data as it travels. The browser wraps the traffic in an HTTPS envelope, and the server is the only party that can open it to retrieve the original information.
```

### 4. Write a short handout note advising café Wi-Fi users what protection HTTPS gives their connection and what a person sharing the network could learn from their traffic.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Café Wi-Fi Handout Note — HTTPS and Network Traffic**

For users on café Wi-Fi:

HTTPS causes your browser to scramble your traffic while it is in transit, so a person sharing the network cannot read the data in transit. That means your browser sends your traffic in a scrambled form, and a network eavesdropper cannot simply read it as it travels.

A person sharing the café Wi-Fi could still see that data is passing, and they might be able to detect the size of your traffic or the timing of your requests. But they would not be able to read the contents of your traffic while it is in transit.
```
