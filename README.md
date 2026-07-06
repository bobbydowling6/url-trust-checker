# URL Trust Checker

Check whether a URL points to a trusted site or a potentially high-risk one.

## Setup

```bash
cd ~/Projects/url-trust-checker
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Run tests

```bash
pytest -v
```

## 1. Check a single URL

```bash
url-check https://github.com
url-check paypa1-login.xyz/verify-account
```

## 2. Interactive mode

Keeps prompting until you type `quit`, `exit`, or `q`:

```bash
url-check --interactive
# or
url-check -i
```

Example session:

```text
URL> github.com
URL:     https://github.com
Verdict: trusted
Score:   0.95
- Domain matches trusted allowlist

URL> evil.example
URL:     https://evil.example
Verdict: high_risk
Score:   0.80
- Domain/URL found in threat blocklist

URL> quit
```

## 3. Batch mode

Check every URL in a text file (one per line; `#` lines are ignored):

```bash
url-check --batch data/sample_urls.txt
```

Save results to CSV:

```bash
url-check --batch data/sample_urls.txt --output results.csv
```

## 4. Web API

Start the API server:

```bash
pip install -e ".[api]"
url-check --serve
# or
url-check-api
```

Then check a URL with HTTP:

```bash
curl -X POST http://127.0.0.1:8000/check \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com"}'
```

Interactive API docs are available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## How it works

1. **Normalize** the URL (scheme, domain, path)
2. **Allowlist** — match against `data/trusted_domains.txt`
3. **Blocklist** — match against `data/blocklist_domains.txt`
4. **Heuristics** — flag suspicious TLDs, phishing keywords, typosquatting patterns
5. **Score** — combine signals into a verdict: `trusted`, `unknown`, `suspicious`, or `high_risk`

Optional Google Safe Browsing integration is stubbed in `api_clients.py` for later use.
