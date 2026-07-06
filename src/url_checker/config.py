from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
TRUSTED_DOMAINS_FILE = DATA_DIR / "trusted_domains.txt"
BLOCKLIST_DOMAINS_FILE = DATA_DIR / "blocklist_domains.txt"
