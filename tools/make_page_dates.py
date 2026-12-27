"""Write gallery/page-dates.json from the current history, then leave the tree clean.

Run once, from the repository root, on a full clone. The manifest it writes must produce a
byte-identical index when build_gallery.py reads it instead of git.
"""

import json
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parent.parent


def created_from_git(repo_path):
    out = subprocess.run(
        ["git", "log", "--diff-filter=A", "--format=%aI", "--", repo_path],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split()
    return out[-1] if out else ""


def pages():
    for f in sorted((root / "site").rglob("index.html")):
        rel = f.relative_to(root / "site")
        if len(rel.parts) == 1 or rel.parts[0] in ("apk", "web", "assets"):
            continue
        m = re.search(r"<title>(.*?)</title\s*>", f.read_text(), re.S)
        if not m:
            continue
        yield "site/" + str(rel)


dates = {}
undated = []
for path in pages():
    value = created_from_git(path)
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
out.write_text(json.dumps(dict(sorted(dates.items())), indent=1) + "\n")
print(f"wrote {out} with {len(dates)} entries")
