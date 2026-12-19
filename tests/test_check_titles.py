"""The title check: every page has one, and a run that reads nothing fails."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import check_titles


def page(root: Path, name: str, body: str) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    return path


def test_title_of_reads_the_text_out_of_a_title_element():
    assert check_titles.title_of("<title>Kaji</title>") == "Kaji"
    assert check_titles.title_of("<title>\n  Kaji notes\n</title>") == "Kaji notes"
    assert check_titles.title_of("<title>   </title>") == ""
    assert check_titles.title_of("<p>no title</p>") is None


def test_pages_lists_html_under_the_site_nested_and_sorted(tmp_path):
    page(tmp_path, "b.html", "<title>b</title>")
    page(tmp_path, "deep/a.html", "<title>a</title>")
    (tmp_path / "notes.md").write_text("# not a page", encoding="utf-8")
    found = [
        path.relative_to(tmp_path).as_posix() for path in check_titles.pages(tmp_path)
    ]
    assert found == ["b.html", "deep/a.html"]


def test_missing_names_the_pages_without_a_title(tmp_path):
    page(tmp_path, "good.html", "<title>good</title>")
    page(tmp_path, "bad.html", "<p>no title</p>")
    assert check_titles.missing(tmp_path) == ["bad.html"]


def test_main_passes_a_site_whose_pages_have_titles(tmp_path, capsys):
    page(tmp_path, "one.html", "<title>one</title>")
    assert check_titles.main([str(tmp_path)]) == 0
    assert "1 page(s) checked, 0 without a title" in capsys.readouterr().out


def test_main_names_a_page_without_a_title(tmp_path, capsys):
    page(tmp_path, "one.html", "<title>one</title>")
    page(tmp_path, "two.html", "<p>none</p>")
    assert check_titles.main([str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "two.html: no <title>" in out
    assert "1 without a title" in out


def test_main_fails_when_there_is_no_page_at_all(tmp_path, capsys):
    assert check_titles.main([str(tmp_path / "missing")]) == 1
    assert "no page to check" in capsys.readouterr().out
