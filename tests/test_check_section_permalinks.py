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
