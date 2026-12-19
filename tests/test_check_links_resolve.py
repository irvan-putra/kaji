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


def test_an_empty_anchor_is_refused(tmp_path):
    root = site(tmp_path, {"index.html": "<p>x</p>"})
    assert check_links.resolve("#", root / "index.html", root) == (
        False,
        "an empty anchor",
    )


def test_an_external_link_is_counted_and_left_alone(tmp_path):
    root = site(tmp_path, {"index.html": "<p>x</p>"})
    page = root / "index.html"
    assert check_links.resolve("https://example.com/x", page, root) == (
        True,
        "external",
    )
    assert check_links.resolve("mailto:a@example.com", page, root) == (True, "external")
    assert check_links.resolve("//cdn.example.com/x.js", page, root) == (
        True,
        "external",
    )


def test_a_relative_link_resolves_the_way_a_browser_resolves_it(tmp_path, monkeypatch):
    root = site(
        tmp_path,
        {
            "bend/index.html": '<a href="../notes/">n</a>',
            "notes/index.html": '<h2 id="one">One</h2>',
        },
    )
    monkeypatch.setattr(check_links, "ROOT", tmp_path)
    page = root / "bend/index.html"
    assert check_links.resolve("../notes/", page, root) == (True, "")
    assert check_links.resolve("../notes/#one", page, root) == (True, "")
    assert check_links.resolve("../missing/", page, root) == (
        False,
        "no such file: missing",
    )
    assert check_links.resolve("", page, root) == (True, "")


def test_a_fragment_that_is_gone_from_its_target_is_named(tmp_path, monkeypatch):
    root = site(
        tmp_path,
        {
            "index.html": "<p>x</p>",
            "notes/index.html": '<h2 id="one">One</h2>',
            "guide.md": "# Setup\n",
        },
    )
    monkeypatch.setattr(check_links, "ROOT", tmp_path)
    page = root / "index.html"
    assert check_links.resolve("/notes/#gone", page, root) == (
        False,
        "no id 'gone' on notes/index.html",
    )
    assert check_links.resolve("guide.md#nope", page, root) == (
        False,
        "no heading 'nope' in guide.md",
    )
    assert check_links.resolve("guide.md#setup", page, root) == (True, "")
