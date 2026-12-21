"""Command line entry point for web-info-extractor."""

from __future__ import annotations

import sys

from .extractor import FetchError, PageInfo, WebInfoExtractor


def format_result(info: PageInfo) -> str:
    """Format the extraction result for printing."""
    lines = [f"Title: {info.title}", f"Links: {info.link_count}"]
    lines.extend(f"- {link}" for link in info.links)
    return "\n".join(lines)


def main() -> int:
    """Run the tool with a single URL argument."""
    if len(sys.argv) != 2:
        print("Usage: web-info-extractor <url>", file=sys.stderr)
        return 2

    try:
        info = WebInfoExtractor().extract(sys.argv[1])
    except FetchError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(format_result(info))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
