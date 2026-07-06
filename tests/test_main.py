import pytest

from url_checker.main import main


def test_main_single_url(capsys):
    assert main(["https://github.com"]) == 0
    output = capsys.readouterr().out
    assert "Verdict: trusted" in output


def test_main_requires_url_without_mode(capsys):
    assert main([]) == 1


def test_main_rejects_multiple_modes():
    with pytest.raises(SystemExit) as exc:
        main(["--interactive", "--serve"])
    assert exc.value.code == 2
