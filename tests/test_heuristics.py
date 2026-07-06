from url_checker.heuristics import analyze


def _parsed(url: str, fqdn: str) -> dict:
    return {"url": url, "fqdn": fqdn, "original": url}


def test_flags_suspicious_tld():
    reasons = analyze(_parsed("https://evil.xyz/login", "evil.xyz"))
    assert "Suspicious TLD" in reasons


def test_flags_multiple_phishing_keywords():
    reasons = analyze(_parsed("https://fake.com/login/verify", "fake.com"))
    assert "Multiple phishing-related keywords" in reasons


def test_flags_credential_phishing_pattern():
    reasons = analyze(_parsed("https://user:pass@evil.com/login", "evil.com"))
    assert "URL contains @ (credential phishing pattern)" in reasons


def test_clean_url_has_no_reasons():
    reasons = analyze(_parsed("https://github.com", "github.com"))
    assert reasons == []
