from pathlib import Path

from url_checker.batch import read_urls, run_batch, write_csv


def test_read_urls_skips_comments_and_blank_lines(tmp_path: Path):
    path = tmp_path / "urls.txt"
    path.write_text(
        "\n".join(
            [
                "# comment",
                "https://github.com",
                "",
                "evil.example",
            ]
        )
    )

    assert read_urls(path) == ["https://github.com", "evil.example"]


def test_run_batch_returns_results(tmp_path: Path):
    path = tmp_path / "urls.txt"
    path.write_text("https://github.com\nevil.example\n")

    results = run_batch(path)

    assert len(results) == 2
    assert results[0]["verdict"] == "trusted"
    assert results[1]["verdict"] == "high_risk"


def test_write_csv(tmp_path: Path):
    output = tmp_path / "results.csv"
    results = [
        {
            "url": "https://github.com",
            "fqdn": "github.com",
            "verdict": "trusted",
            "score": 0.95,
            "reasons": ["Domain matches trusted allowlist"],
        }
    ]

    write_csv(output, results)
    content = output.read_text()

    assert "url,fqdn,verdict,score,reasons" in content
    assert "https://github.com,github.com,trusted,0.95" in content
