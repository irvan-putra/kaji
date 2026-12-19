"""How the link crawl resolves a target, and what it refuses to pass."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import check_links


def site(root: Path, files: dict[str, str]) -> Path:
    for name, body in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    return root


def test_anchor_on_its_own_page(tmp_path):
    root = site(tmp_path, {"bend/index.html": '<h2 id="one">One</h2>'})
    page = root / "bend/index.html"
    assert check_links.resolve("#one", page, root) == (True, "")
    assert check_links.resolve("#gone", page, root) == (
        False,
        "no id or heading with that anchor on this page",
    )
