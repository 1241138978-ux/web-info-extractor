import runpy
import sys

import pytest

from web_info_extractor import cli
from web_info_extractor.extractor import FetchError, PageInfo, WebInfoExtractor


def test_format_result_with_links():
    info = PageInfo(
        title="Example Page",
        links=["https://example.com/docs", "https://example.com/about"],
    )

    result = cli.format_result(info)

    assert result == (
        "Title: Example Page\n"
        "Links: 2\n"
        "- https://example.com/docs\n"
        "- https://example.com/about"
    )


def test_main_prints_result(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["web-info-extractor", "https://example.com/"])
    monkeypatch.setattr(
        cli.WebInfoExtractor,
        "extract",
        lambda self, url: PageInfo("Example Page", ["https://example.com/docs"]),
    )

    exit_code = cli.main()

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Title: Example Page" in captured.out
    assert "Links: 1" in captured.out


def test_main_shows_usage_without_url(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["web-info-extractor"])

    exit_code = cli.main()

    captured = capsys.readouterr()
    assert exit_code == 2
    assert "Usage: web-info-extractor <url>" in captured.err


def test_main_prints_error_on_fetch_failure(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["web-info-extractor", "https://example.com/"])

    def fail(self, url):
        raise FetchError("network down")

    monkeypatch.setattr(cli.WebInfoExtractor, "extract", fail)

    exit_code = cli.main()

    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Error: network down" in captured.err


def test_module_entrypoint(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["web-info-extractor", "https://example.com/"])
    monkeypatch.setattr(
        WebInfoExtractor,
        "extract",
        lambda self, url: PageInfo("T", []),
    )
    monkeypatch.delitem(sys.modules, "web_info_extractor.cli")

    with pytest.raises(SystemExit) as exc_info:
        runpy.run_module("web_info_extractor.cli", run_name="__main__")

    assert exc_info.value.code == 0
