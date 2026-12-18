#!/usr/bin/env python3
"""Check that every page in the index carries its own description.

The index lists one entry per published page with a short description under it.
Those descriptions live in gallery/page-summaries.json, keyed by the page's path
under site/. This check keeps that file honest:

  * every page the index lists must have a description, and the failure names it;
  * a description whose page no longer exists fails, so the file cannot rot;
  * a placeholder or a duplicate description fails.

Run from the repository root: python3 tools/check_descriptions.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SUMMARIES = ROOT / "gallery" / "page-summaries.json"
SKIP_TOP = {"apk", "web", "assets"}
MIN_LENGTH = 40
PLACEHOLDER = re.compile(
    r"^\s*(todo|tbd|n/?a|description|summary|placeholder|fixme)\b", re.I
)


def index_pages():
    """The pages the generated index lists, keyed by their path under site/."""
    out = {}
    for f in sorted(SITE.rglob("index.html")):
        rel = f.relative_to(SITE)
        if len(rel.parts) == 1 or rel.parts[0] in SKIP_TOP:
            continue
        title = re.search(
            r"<title>(.*?)</title\s*>", f.read_text(errors="ignore"), re.S
        )
        if not title:
            continue
        out[str(rel.parent)] = title.group(1).strip()
    return out


def main():
    pages = index_pages()
    summaries = json.loads(SUMMARIES.read_text())
    problems = []

    for slug in sorted(pages):
        text = summaries.get(slug)
        if text is None:
            problems.append(f"page with no description: site/{slug}/index.html")
            continue
        if not text.strip():
            problems.append(f"empty description: {slug}")
        elif len(text.strip()) < MIN_LENGTH:
            problems.append(
                "description too short to say anything "
                f"({len(text.strip())} chars): {slug}"
            )
        elif PLACEHOLDER.match(text):
            problems.append(f"placeholder description: {slug}")

    for slug in sorted(summaries):
        if slug not in pages:
            problems.append(f"description for a page that does not exist: {slug}")

    seen = {}
    for slug, text in summaries.items():
        key = re.sub(r"\s+", " ", text.strip().lower())
        if key in seen:
            problems.append(f"duplicate description: {slug} and {seen[key]}")
        else:
            seen[key] = slug

    if problems:
        print(f"{len(problems)} description problem(s):", file=sys.stderr)
        for p in problems:
            print(f"  {p}", file=sys.stderr)
        return 1
    print(f"ok: {len(pages)} pages, every one has its own description")
    return 0


if __name__ == "__main__":
    sys.exit(main())
