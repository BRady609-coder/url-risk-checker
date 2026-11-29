\# Findings



\- Tool: local URL risk checker

\- Input: samples\\urls.txt, invented addresses only

\- The program does not open websites, send email, or contact a server



\## What the score means



Low means few warning signs in this lab list. Medium means several. High means several strong signs together. A high score is not proof of phishing, and a low score is not proof a site is safe.



\## Results



\- https://www.example.com/help — Low (0). HTTPS and a short name.

\- http://login.example.com/verify-account — Medium (4). HTTP, plus login, verify, and account.

\- https://lab@192.0.2.15/login — High (7). Text before @ can hide the real host. The host is a documentation IP, not a name.

\- https://secure-update-login-account.example/reset — Medium (4). Several hyphens and warning words.

\- https://xn--exmple-cua.example/signin — Medium (4). Punycode can imitate another name.

\- https://a.b.c.d.login.example.com:8443/update?next=billing — High (6). Many labels, an unusual port, and warning words.

\- https://notes.example-test.invalid/login — Skipped. .invalid is outside the allowed lab scope.



\## What I would tell a user



Do not open a high-score link from a message. Check the real host with the organisation through a bookmark or a number you already trust. Do not reply to the message to ask if it is real.



