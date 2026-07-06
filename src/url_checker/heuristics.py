import re

SUSPICIOUS_TLDS = {".xyz", ".top", ".click", ".loan", ".zip"}
PHISHING_KEYWORDS = {"login", "verify", "secure", "account", "update", "password"}

def analyze(parsed: dict) -> list[str]:
    reasons = []
    url = parsed["url"].lower()
    fqdn = parsed["fqdn"]

    if any(fqdn.endswith(tld) for tld in SUSPICIOUS_TLDS):
        reasons.append("Suspicious TLD")

    if sum(1 for kw in PHISHING_KEYWORDS if kw in url) >= 2:
        reasons.append("Multiple phishing-related keywords")

    if re.search(r"\d{1,3}$", fqdn):  # paypa1.com style
        reasons.append("Possible typosquatting")

    if fqdn.count("-") >= 3:
        reasons.append("Many hyphens in domain")

    if len(fqdn) > 50:
        reasons.append("Unusually long domain")

    if "@" in parsed["original"]:
        reasons.append("URL contains @ (credential phishing pattern)")

    return reasons