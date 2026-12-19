"""The description check keeps gallery/page-summaries.json honest."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import check_descriptions as desc

LONG = "A page about the short walk to the station and what it cost that week."


def build(tmp_path, pages: dict, summaries: dict, monkeypatch):
    site = tmp_path / "site"
    for slug, title in pages.items():
        path = site / slug / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"<html><title>{title}</title></html>", encoding="utf-8")
    site.mkdir(parents=True, exist_ok=True)
    data = tmp_path / "gallery" / "page-summaries.json"
    data.parent.mkdir(parents=True, exist_ok=True)
    data.write_text(json.dumps(summaries), encoding="utf-8")
    monkeypatch.setattr(desc, "SITE", site)
    monkeypatch.setattr(desc, "SUMMARIES", data)
    return site


def test_index_pages_lists_what_the_index_shows(tmp_path, monkeypatch):
    site = build(tmp_path, {"bend": "Bend", "apk": "An apk"}, {}, monkeypatch)
    (site / "index.html").write_text("<title>Home</title>", encoding="utf-8")
    (site / "apk" / "index.html").write_text("<title>An apk</title>", encoding="utf-8")
    (site / "notitle" / "index.html").parent.mkdir(parents=True)
    (site / "notitle" / "index.html").write_text("<p>no title</p>", encoding="utf-8")
    assert desc.index_pages() == {"bend": "Bend"}


def test_a_page_with_no_description_is_named(tmp_path, monkeypatch, capsys):
    build(tmp_path, {"bend": "Bend"}, {}, monkeypatch)
    assert desc.main() == 1
    assert "page with no description: site/bend/index.html" in capsys.readouterr().err


def test_an_empty_or_too_short_description_fails(tmp_path, monkeypatch, capsys):
    build(tmp_path, {"bend": "Bend"}, {"bend": "   "}, monkeypatch)
    assert desc.main() == 1
    assert "empty description: bend" in capsys.readouterr().err
    build(tmp_path, {"bend": "Bend"}, {"bend": "Too short."}, monkeypatch)
    assert desc.main() == 1
    assert (
        "description too short to say anything (10 chars): bend"
        in capsys.readouterr().err
    )


def test_a_placeholder_fails(tmp_path, monkeypatch, capsys):
    build(tmp_path, {"bend": "Bend"}, {"bend": "TODO " + LONG}, monkeypatch)
    assert desc.main() == 1
    assert "placeholder description: bend" in capsys.readouterr().err


def test_a_description_for_a_page_that_is_gone_fails(tmp_path, monkeypatch, capsys):
    build(
        tmp_path, {"bend": "Bend"}, {"bend": LONG, "gone": LONG + " Gone."}, monkeypatch
    )
    assert desc.main() == 1
    assert "description for a page that does not exist: gone" in capsys.readouterr().err


def test_a_duplicate_description_fails(tmp_path, monkeypatch, capsys):
    build(
        tmp_path,
        {"bend": "Bend", "short": "Short"},
        {"bend": LONG, "short": LONG.upper()},
        monkeypatch,
    )
    assert desc.main() == 1
    assert "duplicate description: short and bend" in capsys.readouterr().err


def test_a_clean_set_passes(tmp_path, monkeypatch, capsys):
    build(tmp_path, {"bend": "Bend"}, {"bend": LONG}, monkeypatch)
    assert desc.main() == 0
    assert "ok: 1 pages, every one has its own description" in capsys.readouterr().out
