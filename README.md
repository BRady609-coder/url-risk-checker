\# Local URL risk checker



A small Python program that scores warning signs in a web address. It does not open the website, send email, or contact a server.



This is a lab score, not proof that a site is malicious. A real login page can contain the word "login" and still be legitimate.



\## Scope



\- Input is a text file of addresses I invented.

\- Allowed hosts use `example.com`, `example.org`, `example.net`, `.example`, or a documentation IP such as `192.0.2.15`.

\- Anything else is skipped.

\- No links from email, banks, or real phishing pages are used.



\## What it flags



\- `http` instead of `https`

\- Text before `@`, which can hide the real host

\- A host that is an IP address

\- Many host labels, several hyphens, or punycode (`xn--`)

\- An unusual port

\- Words such as login, verify, account, update, or billing



A high score means several signs appeared together. It does not mean the address was visited.



\## Run it



From this folder:



```bat

py app\\check\_url.py samples\\urls.txt

