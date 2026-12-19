"""The link crawl: what it reads, how it resolves a link, and what it refuses to pass."""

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


def test_links_in_html_reads_href_and_src():
    assert check_links.links_in_html('<a href="/x/">x</a><img src="y.jpg">') == [
        "/x/",
        "y.jpg",
    ]


def test_links_in_markdown_leaves_fenced_code_alone():
    text = "[a](one.md) and [b](#anchor)\n\n```\n[c](fenced.md)\n```\n[d](two.md)"
    assert check_links.links_in_markdown(text) == ["one.md", "#anchor", "two.md"]


def test_slug_and_anchors_follow_the_github_way():
    assert check_links.slug("How it is built") == "how-it-is-built"
    assert (
        check_links.slug("`npm run check` and the rest") == "npm-run-check-and-the-rest"
    )
    assert check_links.anchors_in_html('<p id="a"></p>') == {"a"}
    assert check_links.anchors_in_markdown(
        "# One\n\n## Two words\n\n```\n# not a heading\n```\n"
    ) == {"one", "two-words"}


def test_a_page_is_served_from_its_own_url_not_its_place_on_disk(tmp_path):
    root = site(tmp_path, {"bend/index.html": "<p>x</p>"})
    assert check_links.url_dir(root / "bend/index.html", root) == "/bend/"
    assert check_links.url_dir(root / "index.html", root) == "/"


def test_markdown_is_not_crawled_and_the_reason_is_in_the_code():
    assert check_links.markdown_files() == []


def test_a_markdown_source_is_read_when_one_is_passed_in(tmp_path, monkeypatch):
    root = site(
        tmp_path,
        {
            "notes.md": "[gone](missing.md) and [ok](/notes/)",
            "notes/index.html": "<p>n</p>",
        },
    )
    monkeypatch.setattr(check_links, "ROOT", tmp_path)
    checked, external, findings = check_links.check(root, [root / "notes.md"])
    assert (checked, external) == (1, 0)
    assert findings == ["notes.md: missing.md (no such file: notes.md/missing.md)"]


def test_check_counts_what_it_reads_and_names_what_is_broken(tmp_path, monkeypatch):
    root = site(
        tmp_path,
        {
            "index.html": '<a href="/notes/">n</a><a href="https://example.com">e</a><a href="/gone/">g</a>',
            "notes/index.html": "<p>n</p>",
        },
    )
    monkeypatch.setattr(check_links, "ROOT", tmp_path)
    checked, external, findings = check_links.check(root)
    assert (checked, external) == (1, 1)
    assert findings == ["index.html: /gone/ (no such file: gone)"]


def test_main_fails_a_run_that_checked_nothing(tmp_path, monkeypatch, capsys):
    root = site(tmp_path, {"index.html": '<a href="https://example.com">e</a>'})
    monkeypatch.setattr(check_links, "ROOT", tmp_path)
    assert check_links.main([str(root)]) == 1
    assert "looked at nothing" in capsys.readouterr().out


def test_main_fails_on_a_broken_link_and_passes_a_clean_one(
    tmp_path, monkeypatch, capsys
):
    root = site(
        tmp_path,
        {"index.html": '<a href="/gone/">g</a>', "notes/index.html": "<p>n</p>"},
    )
    monkeypatch.setattr(check_links, "ROOT", tmp_path)
    assert check_links.main([str(root)]) == 1
    assert "1 broken link(s)" in capsys.readouterr().out
    site(root, {"index.html": '<a href="/notes/">n</a>'})
    assert check_links.main([str(root)]) == 0
    assert "1 link(s) checked" in capsys.readouterr().out
