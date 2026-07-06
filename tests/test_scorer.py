from url_checker.scorer import score_url


def test_trusted_domain():
    parsed = {"fqdn": "github.com", "url": "https://github.com"}
    result = score_url(parsed, trusted=True, blocked=False, heuristic_reasons=[], api_threats=[])
    assert result.verdict == "trusted"
    assert result.score == 0.95


def test_high_risk_blocklist():
    parsed = {"fqdn": "evil.example", "url": "https://evil.example"}
    result = score_url(parsed, trusted=False, blocked=True, heuristic_reasons=[], api_threats=[])
    assert result.verdict == "high_risk"


def test_suspicious_heuristics_only():
    parsed = {"fqdn": "fake.com", "url": "https://fake.com/login/verify"}
    result = score_url(
        parsed,
        trusted=False,
        blocked=False,
        heuristic_reasons=["Multiple phishing-related keywords"],
        api_threats=[],
    )
    assert result.verdict == "unknown"
    assert result.score == 0.15


def test_unknown_clean_url():
    parsed = {"fqdn": "example.com", "url": "https://example.com"}
    result = score_url(parsed, trusted=False, blocked=False, heuristic_reasons=[], api_threats=[])
    assert result.verdict == "unknown"
    assert result.score == 0.0
