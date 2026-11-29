import ipaddress
import sys
from urllib.parse import urlsplit

SUSPICIOUS = (
    "login", "signin", "verify", "secure", "account", "update",
    "password", "wallet", "billing", "reset", "confirm",
)
DOC_NETS = (
    ipaddress.ip_network("192.0.2.0/24"),
    ipaddress.ip_network("198.51.100.0/24"),
    ipaddress.ip_network("203.0.113.0/24"),
)


def allowed(host):
    host = host.lower().rstrip(".")
    if host in {"example", "example.com", "example.org", "example.net"}:
        return True
    for suffix in (".example", ".example.com", ".example.org", ".example.net"):
        if host.endswith(suffix):
            return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False
    return any(ip in net for net in DOC_NETS)


def checks(url):
    parts = urlsplit(url.strip())
    host = (parts.hostname or "").lower()
    if not parts.scheme or not host:
        return None, ["not a web address"]
    if not allowed(host):
        return None, ["out of scope: this lab only scores invented example addresses"]
    reasons = []
    score = 0
    if parts.scheme != "https":
        reasons.append("starts with http, not https")
        score += 1
    if parts.username or parts.password:
        reasons.append("has text before @, which can hide the real host")
        score += 3
    try:
        ipaddress.ip_address(host)
        reasons.append("host is a documentation IP address, not a name")
        score += 3
    except ValueError:
        pass
    if host.count(".") >= 4:
        reasons.append("host has many labels")
        score += 2
    if host.count("-") >= 3:
        reasons.append("host has several hyphens")
        score += 1
    if "xn--" in host or "xn--" in parts.netloc.lower():
        reasons.append("host uses punycode, which can imitate another name")
        score += 2
    if parts.port and parts.port not in (80, 443):
        reasons.append("uses an unusual port")
        score += 1
    text = f"{host}{parts.path}{parts.query}".lower()
    found = [word for word in SUSPICIOUS if word in text]
    if found:
        reasons.append("contains: " + ", ".join(found[:4]))
        score += min(3, len(found))
    if len(url) > 90:
        reasons.append("address is long")
        score += 1
    return score, reasons


def label(score):
    if score >= 6:
        return "High"
    if score >= 3:
        return "Medium"
    return "Low"


def report(url):
    score, reasons = checks(url)
    print(url)
    if score is None:
        print("  Skipped: " + reasons[0])
        print()
        return
    print(f"  Risk: {label(score)} ({score})")
    if reasons:
        for reason in reasons:
            print("  - " + reason)
    else:
        print("  - no warning signs in this lab list")
    print()


def main():
    print("Local URL risk check. This program does not open websites.")
    print()
    if len(sys.argv) != 2:
        print("Usage: py check_url.py samples\\urls.txt")
        return
    path = sys.argv[1]
    if path.lower().startswith(("http://", "https://")):
        report(path)
        return
    with open(path, encoding="utf-8-sig") as handle:
        for line in handle:
            line = line.strip()
            if line and not line.startswith("#"):
                report(line)


if __name__ == "__main__":
    main()