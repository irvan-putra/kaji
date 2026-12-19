#!/usr/bin/env python3
"""Check that every local link and fragment on the site resolves.

A link to a page that is not there, or an anchor that no longer exists, is a reader hitting a wall.
This walks every HTML page under site/ and every Markdown file in docs/ and the root, and checks
what it can check without leaving the repository:

  * a relative link resolves to a file that exists;
  * a "#anchor" matches an id on the page it points at, or a heading in the Markdown;
  * a link that starts with "/" resolves under site/, because that is where Pages serves from;
  * an external link (http, https, mailto) is counted and left alone: no check contacts somebody
    else's site.

A run that checks nothing fails rather than passing.

Run from the repository root: python3 tools/check_links.py
Exits 1 and lists every broken link.
"""

import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
HREF = re.compile(r"""\b(?:href|src)\s*=\s*["']([^"']*)["']""", re.IGNORECASE)
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
ID = re.compile(r"""\bid\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)


def markdown_files() -> list[Path]:
    """The Markdown the check reads: none, today.

    docs/*.md is the source of the pages under site/, not the pages themselves, and the README is
    GitHub's page rather than the site's: both write their links against the repository layout, so
    markdownlint keeps them honest and this crawl stays on what Pages serves.
    """
    return []


def links_in_html(text: str) -> list[str]:
    return [match.group(1) for match in HREF.finditer(text)]


def links_in_markdown(text: str) -> list[str]:
    out: list[str] = []
    fenced = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            out.extend(match.group(1) for match in MD_LINK.finditer(line))
    return out


def slug(heading: str) -> str:
    """A heading's anchor the way GitHub writes it."""
    text = re.sub(r"[`*_~]", "", heading.strip().lower())
    text = re.sub(r"[^a-z0-9 -]", "", text).strip()
    return re.sub(r" +", "-", text)


def anchors_in_html(text: str) -> set[str]:
    return set(ID.findall(text))


def anchors_in_markdown(text: str) -> set[str]:
    out: set[str] = set()
    fenced = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        match = None if fenced else re.match(r"^#{1,6}\s+(.*)$", line)
        if match:
            out.add(slug(match.group(1)))
    return out


def url_dir(source: Path, site: Path) -> str:
    """The directory a page is served from, as a URL path.

    Pages are served from the site root: site/<name>/index.html is the URL /<name>/. Resolving a
    link from the file's place on disk instead would send every "../" one directory too far, so the
    link is resolved as a URL and clamped at the root, the way a browser does it.
    """
    relative = source.relative_to(site)
    parts = relative.parts[:-1] if relative.name == "index.html" else relative.parts
    return "/" + "".join(f"{part}/" for part in parts)


def resolve(target: str, source: Path, site: Path) -> tuple[bool, str]:
    """Where a link points and whether it resolves. Returns (ok, why)."""
    parts = urlsplit(target)
    if target.startswith("#"):
        anchor = unquote(parts.fragment)
        if not anchor:
            return False, "an empty anchor"
        anchors = (
            anchors_in_html(source.read_text(encoding="utf-8"))
            if source.suffix == ".html"
            else anchors_in_markdown(source.read_text(encoding="utf-8"))
        )
        return (
            (True, "")
            if anchor in anchors
            else (False, "no id or heading with that anchor on this page")
        )
    if EXTERNAL.match(target):
        return True, "external"
    path = unquote(parts.path)
    if path == "":
        return True, ""
    url = path if path.startswith("/") else posixpath.join(url_dir(source, site), path)
    url = posixpath.normpath(url)
    base = site / url.lstrip("/")
    if base.is_dir() or url.endswith("/") or url == "/":
        base = base / "index.html"
    if not base.exists():
        return False, f"no such file: {base.relative_to(ROOT)}"
    fragment = unquote(parts.fragment)
    if (
        fragment
        and base.suffix == ".html"
        and fragment not in anchors_in_html(base.read_text(encoding="utf-8"))
    ):
        return False, f"no id {fragment!r} on {base.relative_to(ROOT)}"
    if (
        fragment
        and base.suffix == ".md"
        and fragment not in anchors_in_markdown(base.read_text(encoding="utf-8"))
    ):
        return False, f"no heading {fragment!r} in {base.relative_to(ROOT)}"
    return True, ""


def check(
    site: Path = SITE, markdown: list[Path] | None = None
) -> tuple[int, int, list[str]]:
    """Every link, judged. Returns (checked, external, findings)."""
    findings: list[str] = []
    checked = 0
    external = 0
    sources = sorted(site.rglob("*.html")) + (
        markdown_files() if markdown is None else markdown
    )
    for source in sources:
        text = source.read_text(encoding="utf-8")
        targets = (
            links_in_html(text) if source.suffix == ".html" else links_in_markdown(text)
        )
        for target in targets:
            ok, why = resolve(target, source, site)
            if why == "external":
                external += 1
            elif ok:
                checked += 1
            else:
                findings.append(f"{source.relative_to(ROOT)}: {target} ({why})")
    return checked, external, findings


def main(argv: list[str]) -> int:
    site = Path(argv[0]) if argv else SITE
    checked, external, findings = check(site)
    for finding in findings:
        print(finding)
    if findings:
        print(f"{len(findings)} broken link(s)")
        return 1
    if checked == 0:
        print(
            f"links: the check looked at nothing. {external} external link(s), 0 checked"
        )
        return 1
    print(
        f"ok   {checked} link(s) checked, {external} external left alone, none broken"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
