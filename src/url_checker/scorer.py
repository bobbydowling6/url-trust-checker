from dataclasses import dataclass

@dataclass
class CheckResult:
    verdict: str
    score: float
    reasons: list[str]

def score_url(
    parsed: dict,
    trusted: bool,
    blocked: bool,
    heuristic_reasons: list[str],
    api_threats: list[str],
) -> CheckResult:
    reasons = []
    score = 0.0

    if trusted:
        return CheckResult("trusted", 0.95, ["Domain matches trusted allowlist"])

    if blocked:
        reasons.append("Domain/URL found in threat blocklist")
        score += 0.8

    for threat in api_threats:
        reasons.append(f"API threat detected: {threat}")
        score += 0.7

    for reason in heuristic_reasons:
        reasons.append(reason)
        score += 0.15

    score = min(score, 1.0)

    if score >= 0.75:
        verdict = "high_risk"
    elif score >= 0.35:
        verdict = "suspicious"
    elif trusted:
        verdict = "trusted"
    else:
        verdict = "unknown"

    return CheckResult(verdict, score, reasons)