"""Fetch a web page and extract its title and links."""

from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

DEFAULT_TIMEOUT = 10.0


class FetchError(Exception):
    """Raised when the page cannot be downloaded."""


@dataclass
class PageInfo:
    """Information extracted from one page."""

    title: str
    links: list[str]

    @property
    def link_count(self) -> int:
        """Number of unique links."""
        return len(self.links)


def parse_html(html: str, base_url: str) -> PageInfo:
    """Extract the title and unique HTTP(S) links from HTML."""
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    links: list[str] = []
    seen: set[str] = set()
    for anchor in soup.find_all("a", href=True):
        href = anchor["href"].strip()
        if not href:
            continue
        absolute = urljoin(base_url, href)
        if urlparse(absolute).scheme not in ("http", "https"):
            continue
        if absolute in seen:
            continue
        seen.add(absolute)
        links.append(absolute)

    return PageInfo(title=title, links=links)


class WebInfoExtractor:
    """Download a page and extract its basic information."""

    def __init__(
        self,
        timeout: float = DEFAULT_TIMEOUT,
        session: requests.Session | None = None,
    ) -> None:
        self.timeout = timeout
        self.session = session or requests.Session()

    def fetch_html(self, url: str) -> str:
        """Download the HTML of ``url``."""
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise FetchError(f"failed to fetch {url}: {exc}") from exc
        return response.text

    def extract(self, url: str) -> PageInfo:
        """Fetch ``url`` and return its title and links."""
        html = self.fetch_html(url)
        return parse_html(html, url)
