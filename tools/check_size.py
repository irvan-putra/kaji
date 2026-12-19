#!/usr/bin/env python3
"""Check every page's weight against a budget of its own.

What a phone downloads for a page is its HTML plus whatever it loads from the same directory. Each
page has its own number in tools/size_budget.json, raw and gzip, with headroom over the size it had
when the budget was written. A page over its number fails; a page in the warn band (90% by default)
prints a warning and passes, so growth is noticed before it is a breach.

  python3 tools/check_size.py            check every page against the budget
  python3 tools/check_size.py --write    measure today's pages and write the budget

Run from the repository root.
"""

import gzip
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BUDGET = ROOT / "tools" / "size_budget.json"
ASSET = re.compile(
    r"""<(?:script|link)[^>]*(?:src|href)\s*=\s*["']([^"']+)["']""", re.IGNORECASE
)
HEADROOM = 15
WARN = 90


def assets_of(html: str) -> list[str]:
    """The files a page loads from its own directory: its scripts and stylesheets."""
    names = []
    for name in ASSET.findall(html):
        if not re.match(r"^(?:[a-z]+:|//|/)", name, re.IGNORECASE):
            names.append(name)
    return names


def measure_page(path: Path) -> dict[str, dict[str, int] | dict[str, dict[str, int]]]:
    """One page's weight: itself and what it loads, raw and gzip."""
    html = path.read_bytes()
    files = {path.name: {"raw": len(html), "gzip": len(gzip.compress(html, 9))}}
    for name in assets_of(html.decode("utf-8", "replace")):
        asset = path.parent / name
        if asset.is_file():
            body = asset.read_bytes()
            files[name] = {"raw": len(body), "gzip": len(gzip.compress(body, 9))}
    total = {
        "raw": sum(size["raw"] for size in files.values()),
        "gzip": sum(size["gzip"] for size in files.values()),
    }
    return {"total": total, "files": files}


def measure(site: Path = SITE) -> dict[str, dict]:
    """Every page under the site, keyed by its path relative to the site."""
    return {
        str(path.relative_to(site)): measure_page(path)
        for path in sorted(site.rglob("*.html"))
    }


def write(pages: dict[str, dict], headroom: int = HEADROOM, warn: int = WARN) -> dict:
    """Today's numbers plus the headroom, in the shape the budget file holds."""
    out = {}
    for name, measured in pages.items():
        out[name] = {
            "total": {
                "raw": -(-measured["total"]["raw"] * (100 + headroom) // 100),
                "gzip": -(-measured["total"]["gzip"] * (100 + headroom) // 100),
            },
            "files": measured["files"],
        }
    return {"headroom_pct": headroom, "warn_pct": warn, "pages": out}


def check(pages: dict[str, dict], budget: dict) -> tuple[list[str], list[str]]:
    """Every page against its budget. Returns (problems, warnings)."""
    problems: list[str] = []
    warnings: list[str] = []
    warn = budget.get("warn_pct", WARN)
    for name, measured in pages.items():
        allowed = budget.get("pages", {}).get(name)
        if not allowed:
            problems.append(f"{name}: no budget ({measured['total']['raw']} bytes)")
            continue
        for kind in ("raw", "gzip"):
            used = measured["total"][kind]
            limit = allowed["total"][kind]
            share = round(used / limit * 100)
            if used > limit:
                problems.append(f"{name}: {kind} {used} is over its budget of {limit}")
            elif share >= warn:
                warnings.append(f"{name}: {kind} at {share}% of its budget")
    for name in budget.get("pages", {}):
        if name not in pages:
            problems.append(f"{name}: budgeted but not published")
    return problems, warnings


def main(argv: list[str]) -> int:
    site = SITE
    pages = measure(site)
    if not pages:
        print(f"size: no page to measure under {site}")
        return 1
    if "--write" in argv:
        BUDGET.write_text(
            json.dumps(write(pages), indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(f"size budget: wrote {len(pages)} page(s)")
        return 0
    budget = json.loads(BUDGET.read_text(encoding="utf-8"))
    problems, warnings = check(pages, budget)
    for warning in warnings:
        print(f"warning: {warning}")
    for problem in problems:
        print(problem)
    print(
        f"{len(pages)} page(s) measured, {len(problems)} over budget, {len(warnings)} warning(s)"
    )
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
