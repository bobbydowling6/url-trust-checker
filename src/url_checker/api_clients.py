import httpx
import os

def check_safe_browsing(url: str) -> list[str]:
    api_key = os.environ["GOOGLE_SAFE_BROWSING_API_KEY"]
    endpoint = f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={api_key}"

    payload = {
        "client": {"clientId": "url-trust-checker", "clientVersion": "1.0"},
        "threatInfo": {
            "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE"],
            "platformTypes": ["ANY_PLATFORM"],
            "threatEntryTypes": ["URL"],
            "threatEntries": [{"url": url}],
        },
    }

    resp = httpx.post(endpoint, json=payload, timeout=10)
    resp.raise_for_status()
    matches = resp.json().get("matches", [])
    return [m["threatType"] for m in matches]