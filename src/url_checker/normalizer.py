from urllib.parse import urlparse, urlunparse

import tldextract


def normalize_url(raw: str) -> dict:
    raw = raw.strip()
    if not raw.startswith(("http://", "https://")):
        raw = "https://" + raw

    parsed = urlparse(raw)
    extracted = tldextract.extract(raw)
    hostname = (parsed.hostname or "").lower()

    fqdn = hostname[4:] if hostname.startswith("www.") else hostname

    if extracted.suffix:
        domain = f"{extracted.domain}.{extracted.suffix}".lower()
    elif extracted.subdomain:
        domain = f"{extracted.subdomain}.{extracted.domain}".lower()
    else:
        domain = extracted.domain.lower()

    return {
        "original": raw,
        "scheme": parsed.scheme,
        "fqdn": fqdn,
        "domain": domain,
        "path": parsed.path or "/",
        "query": parsed.query,
        "url": urlunparse((parsed.scheme, fqdn, parsed.path, "", parsed.query, "")),
    }
