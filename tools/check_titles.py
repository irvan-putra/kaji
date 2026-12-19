#!/usr/bin/env python3
"""Check that every page on the site has a title.

A title is what a tab, a bookmark and a screen reader's page list show; a page without one shows
its URL instead. Every HTML page under site/ must have a non-empty <title>.

Run from the repository root: python3 tools/check_titles.py
Exits 1 and names every page without a title.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
TITLE = re.compile(r"<title>\s*(.*?)\s*</title>", re.DOTALL | re.IGNORECASE)


def pages(site: Path) -> list[Path]:
    """Every HTML page under the site, in a stable order."""
    return sorted(path for path in site.rglob("*.html") if path.is_file())


def title_of(text: str) -> str | None:
    """The page's title text, or None when it has none."""
    found = TITLE.search(text)
    return found.group(1).strip() if found else None


def missing(site: Path = SITE) -> list[str]:
    """The pages with no title, or an empty one, relative to the site."""
    bad: list[str] = []
    for page in pages(site):
        if not title_of(page.read_text(encoding="utf-8")):
            bad.append(str(page.relative_to(site)))
    return bad


def main(argv: list[str]) -> int:
    site = Path(argv[0]) if argv else SITE
    found = pages(site)
    if not found:
        print(f"titles: no page to check under {site}")
        return 1
    bad = missing(site)
    for name in bad:
        print(f"{name}: no <title>")
    print(f"{len(found)} page(s) checked, {len(bad)} without a title")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
