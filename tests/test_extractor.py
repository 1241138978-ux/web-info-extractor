import requests

import pytest

from web_info_extractor import FetchError, WebInfoExtractor, parse_html

SAMPLE_HTML = """<!doctype html>
<html>
  <head><title>Example Page</title></head>
  <body>
    <a href="/docs">Documentation</a>
    <a href="https://example.com/about">About</a>
    <a href="/docs">Documentation</a>
  </body>
</html>
"""


class FakeResponse:
    def __init__(self, text="", error=None):
        self.text = text
        self.error = error

    def raise_for_status(self):
        if self.error is not None:
            raise self.error


class FakeSession:
    def __init__(self, response=None, error=None):
        self.response = response
        self.error = error
        self.calls = []

    def get(self, url, timeout):
        self.calls.append((url, timeout))
        if self.error is not None:
            raise self.error
        return self.response


def test_parse_html_extracts_title_and_unique_links():
    info = parse_html(SAMPLE_HTML, "https://example.com/")

    assert info.title == "Example Page"
    assert info.links == ["https://example.com/docs", "https://example.com/about"]
    assert info.link_count == 2


def test_parse_html_returns_empty_title_when_missing():
    html = "<html><body><a href='https://example.com/a'>A</a></body></html>"

    info = parse_html(html, "https://example.com/")

    assert info.title == ""
    assert info.links == ["https://example.com/a"]


def test_parse_html_ignores_invalid_links():
    html = """<html><head><title>T</title></head><body>
      <a href="mailto:someone@example.com">Mail</a>
      <a href="javascript:void(0)">Script</a>
      <a href="">Empty</a>
      <a>No href</a>
    </body></html>"""

    info = parse_html(html, "https://example.com/")

    assert info.title == "T"
    assert info.links == []
    assert info.link_count == 0


def test_parse_html_resolves_relative_path_against_page():
    html = "<html><head><title>Docs</title></head><body><a href='guide.html'>G</a></body></html>"

    info = parse_html(html, "https://example.com/docs/index.html")

    assert info.links == ["https://example.com/docs/guide.html"]


def test_parse_html_strips_whitespace_around_href():
    html = "<html><body><a href='  https://example.com/a  '>A</a></body></html>"

    info = parse_html(html, "https://example.com/")

    assert info.links == ["https://example.com/a"]


def test_fetch_html_returns_text_and_uses_timeout():
    session = FakeSession(FakeResponse("<html><title>Hi</title></html>"))
    extractor = WebInfoExtractor(timeout=3.0, session=session)

    html = extractor.fetch_html("https://example.com/")

    assert html == "<html><title>Hi</title></html>"
    assert session.calls == [("https://example.com/", 3.0)]


def test_extract_fetches_and_parses_page():
    session = FakeSession(FakeResponse(SAMPLE_HTML))
    extractor = WebInfoExtractor(session=session)

    info = extractor.extract("https://example.com/")

    assert info.title == "Example Page"
    assert info.link_count == 2
    assert session.calls == [("https://example.com/", 10.0)]


def test_fetch_html_raises_fetch_error_on_connection_error():
    session = FakeSession(error=requests.ConnectionError("network down"))
    extractor = WebInfoExtractor(session=session)

    with pytest.raises(FetchError, match="failed to fetch"):
        extractor.fetch_html("https://example.com/")


def test_fetch_html_raises_fetch_error_on_http_error():
    session = FakeSession(FakeResponse(error=requests.HTTPError("404")))
    extractor = WebInfoExtractor(session=session)

    with pytest.raises(FetchError, match="404"):
        extractor.fetch_html("https://example.com/missing")


def test_default_session_is_created():
    extractor = WebInfoExtractor()

    assert isinstance(extractor.session, requests.Session)
    assert extractor.timeout == 10.0
