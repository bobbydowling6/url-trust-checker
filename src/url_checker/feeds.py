URLHAUS_CSV = "https://urlhaus.abuse.ch/downloads/csv_recent/"


def fetch_urlhaus_domains() -> set[str]:
    """Fetch recent malicious URLs from URLhaus.

    Starter implementation returns an empty set. Override this when adding
    live threat-feed support.
    """
    return set()
