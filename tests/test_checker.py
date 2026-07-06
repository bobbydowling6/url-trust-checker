from url_checker.checker import URLChecker, check_url


def test_checker_learns_trusted_domain(tmp_path):
    trusted_file = tmp_path / "trusted_domains.txt"
    blocklist_file = tmp_path / "blocklist_domains.txt"
    trusted_file.write_text("example.com\n")
    blocklist_file.write_text("")

    checker = URLChecker(
        trusted_domains_path=trusted_file,
        blocklist_domains_path=blocklist_file,
    )

    result = checker.learn_domain("https://github.com")

    assert result["verdict"] == "trusted"
    assert "github.com" in trusted_file.read_text().splitlines()
    assert blocklist_file.read_text().splitlines() == []


def test_check_url_trusted():
    result = check_url("https://github.com")
    assert result["verdict"] == "trusted"
    assert result["fqdn"] == "github.com"


def test_check_url_blocklisted():
    result = check_url("https://evil.example")
    assert result["verdict"] == "high_risk"


def test_checker_returns_expected_keys():
    result = URLChecker().check("example.com")
    assert set(result) == {"url", "fqdn", "verdict", "score", "reasons"}
