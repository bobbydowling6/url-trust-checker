from dataclasses import asdict
from pathlib import Path

from .allowlist import Allowlist
from .blocklist import Blocklist
from .config import BLOCKLIST_DOMAINS_FILE, TRUSTED_DOMAINS_FILE
from .heuristics import analyze
from .normalizer import normalize_url
from .scorer import CheckResult, score_url


class URLChecker:
    def __init__(
        self,
        trusted_domains_path: str | None = None,
        blocklist_domains_path: str | None = None,
    ):
        self._allowlist = Allowlist(Path(trusted_domains_path or TRUSTED_DOMAINS_FILE))
        self._blocklist = Blocklist(Path(blocklist_domains_path or BLOCKLIST_DOMAINS_FILE))

    def check(self, raw_url: str, api_threats: list[str] | None = None) -> dict:
        parsed = normalize_url(raw_url)
        trusted = self._allowlist.is_trusted(parsed["fqdn"])
        blocked = self._blocklist.is_blocked(parsed["fqdn"])
        heuristic_reasons = analyze(parsed)
        result = score_url(
            parsed,
            trusted,
            blocked,
            heuristic_reasons,
            api_threats or [],
        )
        return {
            "url": parsed["url"],
            "fqdn": parsed["fqdn"],
            **asdict(result),
        }

    def learn_domain(self, raw_url: str, api_threats: list[str] | None = None) -> dict:
        result = self.check(raw_url, api_threats=api_threats)
        persisted_to = None

        if result["verdict"] in {"trusted", "unknown"}:
            if self._allowlist.add_domain(result["fqdn"]):
                result["verdict"] = "trusted"
                result["score"] = 0.95
                result["reasons"].append("Domain added to trusted allowlist after review")
                persisted_to = "trusted_domains.txt"
        elif result["verdict"] in {"suspicious", "high_risk"}:
            if self._blocklist.add_domain(result["fqdn"]):
                result["reasons"].append("Domain added to blocklist after review")
                persisted_to = "blocklist_domains.txt"

        result["persisted_to"] = persisted_to
        return result


_default_checker = URLChecker()


def check_url(raw_url: str, api_threats: list[str] | None = None) -> dict:
    return _default_checker.check(raw_url, api_threats=api_threats)


def format_result(result: dict) -> str:
    lines = [
        f"URL:     {result['url']}",
        f"Verdict: {result['verdict']}",
        f"Score:   {result['score']:.2f}",
    ]
    for reason in result["reasons"]:
        lines.append(f"- {reason}")
    return "\n".join(lines)
