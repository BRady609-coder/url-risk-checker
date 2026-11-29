\# Case study: local URL risk checker



\## Summary



I wrote a small Python program that reads a web address and scores warning signs. It does not open the website, send email, or contact a server. Every address in the lab was invented.



\## Scope



Allowed hosts use example.com, example.org, example.net, .example, or a documentation IP such as 192.0.2.15. Anything else is skipped. I did not use links from email, banks, or real phishing pages.



\## What the score means



Low means few signs from this lab list. Medium means several. High means several strong signs together. A high score is not proof of phishing. A low score is not proof a site is safe. A real login page can contain the word "login" and still be legitimate.



\## Results



| Address | Result | Main signs |

|---|---|---|

| https://www.example.com/help | Low (0) | None in this list |

| http://login.example.com/verify-account | Medium (4) | HTTP, plus login, verify, and account |

| https://lab@192.0.2.15/login | High (7) | Text before @, host is an IP |

| https://secure-update-login-account.example/reset | Medium (4) | Several hyphens and warning words |

| https://xn--exmple-cua.example/signin | Medium (4) | Punycode, which can imitate another name |

| https://a.b.c.d.login.example.com:8443/update?next=billing | High (6) | Many labels, unusual port, warning words |

| https://notes.example-test.invalid/login | Skipped | .invalid is outside the lab scope |



\## What I would tell a user



Do not open a high-score link from a message. Check the real host with the organisation through a bookmark or a number you already trust. Do not reply to the message to ask if it is real.



\## What this is not



I did not visit the addresses, send email, or test anyone else's system. The program only reads text I give it.

