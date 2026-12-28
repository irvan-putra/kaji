"""Write gallery/page-dates.json from the current history, then leave the tree clean.

Run once from the repository root on a full clone, or name the clone to read:

    python3 tools/make_page_dates.py [path to the clone]

The manifest it writes must produce a byte-identical index when build_gallery.py reads it
instead of git.
"""

import json
import re
import subprocess
import sys
from pathlib import Path


def created_from_git(root, repo_path):
    out = subprocess.run(
        ["git", "log", "--diff-filter=A", "--format=%aI", "--", repo_path],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split()
    return out[-1] if out else ""


def pages(root):
    for f in sorted((root / "site").rglob("index.html")):
        rel = f.relative_to(root / "site")
        if len(rel.parts) == 1 or rel.parts[0] in ("apk", "web", "assets"):
            continue
        m = re.search(r"<title>(.*?)</title\s*>", f.read_text(), re.S)
        if not m:
            continue
        yield "site/" + str(rel)


def make_dates(root):
    """Write this tree's manifest, and return how many pages it dated."""
    dates = {}
    undated = []
    for path in pages(root):
        value = created_from_git(root, path)
        if not value:
            # A page that is not committed yet has no commit that added it, and an empty date
            # would render as no timestamp at all. Say which pages, rather than writing "".
            undated.append(path)
        dates[path] = value

    if undated:
        raise SystemExit(
            "no commit adds these pages yet, so they have no date: "
            + ", ".join(undated)
            + ". Commit the page first, then run this again."
        )

    out = root / "gallery" / "page-dates.json"
    # indent=2, because `npm run format` runs Prettier over this file and Prettier
    # indents JSON by two spaces: at indent=1 every regeneration turned the Format
    # step red until the file was rewritten by hand.
    out.write_text(json.dumps(dict(sorted(dates.items())), indent=2) + "\n")
    print(f"wrote {out} with {len(dates)} entries")
    return len(dates)


def main(argv):
    root = Path(argv[0]).resolve() if argv else Path(__file__).resolve().parent.parent
    make_dates(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
