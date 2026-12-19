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
