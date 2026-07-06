import csv
from pathlib import Path

from .checker import URLChecker, format_result


def read_urls(path: Path) -> list[str]:
    urls = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        urls.append(line)
    return urls


def run_batch(
    input_path: Path,
    output_path: Path | None = None,
    checker: URLChecker | None = None,
) -> list[dict]:
    checker = checker or URLChecker()
    urls = read_urls(input_path)
    results = [checker.check(url) for url in urls]

    for result in results:
        print(format_result(result))
        print("-" * 40)

    if output_path:
        write_csv(output_path, results)

    return results


def write_csv(path: Path, results: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["url", "fqdn", "verdict", "score", "reasons"],
        )
        writer.writeheader()
        for result in results:
            writer.writerow(
                {
                    "url": result["url"],
                    "fqdn": result["fqdn"],
                    "verdict": result["verdict"],
                    "score": f"{result['score']:.2f}",
                    "reasons": "; ".join(result["reasons"]),
                }
            )
