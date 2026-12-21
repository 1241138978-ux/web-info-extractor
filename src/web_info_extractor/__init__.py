"""Extract a page title and links from a URL."""

from .extractor import FetchError, PageInfo, WebInfoExtractor, parse_html

__all__ = ["FetchError", "PageInfo", "WebInfoExtractor", "parse_html"]
