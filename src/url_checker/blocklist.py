from pathlib import Path


class Blocklist:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(exist_ok=True)
        self.domains = self._load_domains()

    def _load_domains(self) -> set[str]:
        return {
            line.strip().lower()
            for line in self.path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")
        }

    def is_blocked(self, fqdn: str) -> bool:
        parts = fqdn.split(".")
        for i in range(len(parts)):
            candidate = ".".join(parts[i:])
            if candidate in self.domains:
                return True
        return False

    def add_domain(self, fqdn: str) -> bool:
        normalized = fqdn.strip().lower()
        if not normalized or normalized in self.domains:
            return False

        self.domains.add(normalized)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(f"{normalized}\n")
        return True
