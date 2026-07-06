from url_checker.normalizer import normalize_url


def test_adds_https_scheme():
    parsed = normalize_url("github.com")
    assert parsed["scheme"] == "https"
    assert parsed["fqdn"] == "github.com"


def test_strips_www_subdomain():
    parsed = normalize_url("https://www.github.com/repo")
    assert parsed["fqdn"] == "github.com"
    assert parsed["path"] == "/repo"


def test_keeps_non_www_subdomain():
    parsed = normalize_url("https://api.github.com")
    assert parsed["fqdn"] == "api.github.com"


def test_normalizes_to_lowercase():
    parsed = normalize_url("https://GitHub.COM/Repo")
    assert parsed["fqdn"] == "github.com"
    assert parsed["url"] == "https://github.com/Repo"
