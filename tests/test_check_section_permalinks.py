"""The section permalink check: an h2 needs an id and the button that copies it."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import check_section_permalinks as perma

CSS = "<style>h2 .permalink { opacity: 0 }</style>"
JS = '<script>document.addEventListener("click", e => e.target.closest(".permalink"))</script>'


def page(tmp_path: Path, body: str) -> Path:
    path = tmp_path / "index.html"
    path.write_text(body, encoding="utf-8")
    return path


def test_a_section_with_its_button_passes(tmp_path):
    body = f'<h2 id="one">One <button class="permalink" data-section="one">#</button></h2>{CSS}{JS}'
    assert perma.check_file(page(tmp_path, body)) == []


def test_an_h2_with_no_id_is_named(tmp_path):
    assert perma.check_file(page(tmp_path, f"<h2>One</h2>{CSS}{JS}")) == [
        "an h2 heading has no id attribute"
    ]


def test_a_button_that_copies_the_wrong_section_fails(tmp_path):
    body = f'<h2 id="one">One <button class="permalink" data-section="two">#</button></h2>{CSS}{JS}'
    assert perma.check_file(page(tmp_path, body)) == [
        'h2 "one" has no permalink button with a matching data-section'
    ]


def test_a_button_outside_the_heading_does_not_count(tmp_path):
    body = f'<button class="permalink" data-section="one">#</button><h2 id="one">One</h2>{CSS}{JS}'
    assert perma.check_file(page(tmp_path, body)) == [
        'h2 "one" has no permalink button with a matching data-section'
    ]


def test_the_css_and_the_click_handler_must_be_there(tmp_path):
    body = (
        '<h2 id="one">One <button class="permalink" data-section="one">#</button></h2>'
    )
    assert perma.check_file(page(tmp_path, body)) == [
        "the permalink CSS rule (h2 .permalink) is missing",
        'the permalink click handler (closest(".permalink")) is missing',
    ]


def test_a_page_with_no_h2_passes_without_the_plumbing(tmp_path):
    assert perma.check_file(page(tmp_path, "<h1>Just a title</h1>")) == []


def test_a_self_closing_h2_is_still_a_heading(tmp_path):
    path = page(tmp_path, f'<h2 id="one"/>{CSS}{JS}')
    assert perma.check_file(path) == [
        'h2 "one" has no permalink button with a matching data-section'
    ]


def test_the_stylesheet_and_script_are_read_from_disk_when_they_are_local(
    tmp_path, monkeypatch
):
    (tmp_path / "site.css").write_text("h2 .permalink{opacity:0}", encoding="utf-8")
    (tmp_path / "page.js").write_text('x.closest(".permalink")', encoding="utf-8")
    path = page(
        tmp_path,
        '<link rel="stylesheet" href="site.css"><script src="page.js"></script>'
        '<link rel="stylesheet" href="https://cdn.example.com/x.css">'
        '<link rel="stylesheet" href="missing.css">'
        '<h2 id="one">One <button class="permalink" data-section="one">#</button></h2>',
    )
    monkeypatch.setattr(perma, "ROOT", tmp_path)
    assert perma.check_file(path) == []


def test_a_tree_with_a_broken_page_exits_one_and_says_where(
    tmp_path, monkeypatch, capsys
):
    monkeypatch.setattr(perma, "ROOT", tmp_path)
    page(tmp_path, "<h2>One</h2>")
    try:
        perma.main()
    except SystemExit as stop:
        assert stop.code == 1
    else:
        raise AssertionError("expected the check to fail")
    assert "index.html: an h2 heading has no id attribute" in capsys.readouterr().out


def test_a_clean_tree_says_how_many_it_read(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(perma, "ROOT", tmp_path)
    body = f'<h2 id="one">One <button class="permalink" data-section="one">#</button></h2>{CSS}{JS}'
    page(tmp_path, body)
    perma.main()
    assert "ok: 1 HTML pages checked, 1 section headings" in capsys.readouterr().out
