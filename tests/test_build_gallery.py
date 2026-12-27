"""The gallery build: what each page gets from gallery/*.json, and that it runs."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import build_gallery as gallery

APPS = {
    "checked": "19 Dec 2026",
    "apps": [
        {
            "name": "kaji",
            "display_name": "Kaji",
            "state": "available",
            "tag": "notes",
            "about": "notes and pages",
            "repo": "https://github.com/irvan-putra/kaji",
            "version": "1.2.3",
            "apk": "https://x/kaji.apk",
            "release": "https://x/rel",
            "sha256": "ab" * 32,
            "icon": "kaji123.png",
        },
        {
            "name": "himpun",
            "state": "source",
            "tag": "pages",
            "about": "a gallery",
            "repo": "https://github.com/irvan-putra/himpun",
        },
    ],
}

WEB = {
    "checked": "19 Dec 2026",
    "sections": [
        {
            "title": "Charts",
            "items": [
                {
                    "name": "A chart",
                    "url": "https://x/c/",
                    "icon": "i.png",
                    "icon_note": "a chart icon",
                    "tag": "demo",
                    "about": "a chart",
                    "source": "https://github.com/irvan-putra/kaji",
                    "android": "https://x/a.apk",
                }
            ],
        }
    ],
}


def test_the_small_helpers_do_what_their_names_say():
    assert gallery.slug("Charts and maps") == "charts-and-maps"
    assert gallery.slug("!!!") == "section"
    assert 'data-section="x"' in gallery.h2p("Title", "x")
    assert 'class="btn main"' in gallery.btn("Go", "/x/", True)
    assert 'class="btn"' in gallery.btn("Go", "/x/")


def test_a_date_is_read_and_a_broken_one_sorts_first():
    assert gallery._created_key("2026-12-19T10:00:00+00:00").year == 2026
    assert gallery._created_key("not a date").year == 1
    assert gallery._created_html("") == ""
    assert "19 Dec 2026" in gallery._created_html("2026-12-19T10:00:00+00:00")


# The date a page was published lives in the manifest, not in the commit that added it, so the
# fixture writes one: a page the build cannot date is a page the build refuses.
PAGE_DATES = {"site/bend/index.html": "2026-11-02T09:00:00+00:00"}


def repo(tmp_path, monkeypatch, apps=None, web=None, docs=None, page_dates=None):
    (tmp_path / "gallery").mkdir(exist_ok=True)
    (tmp_path / "site" / "bend").mkdir(parents=True, exist_ok=True)
    (tmp_path / "site" / "index.html").write_text(
        "<title>kaji</title>", encoding="utf-8"
    )
    (tmp_path / "site" / "bend" / "index.html").write_text(
        "<title>Bend | kaji</title>", encoding="utf-8"
    )
    (tmp_path / "gallery" / "apps.json").write_text(
        json.dumps(apps or APPS), encoding="utf-8"
    )
    (tmp_path / "gallery" / "web.json").write_text(
        json.dumps(web or WEB), encoding="utf-8"
    )
    (tmp_path / "gallery" / "page-summaries.json").write_text(
        json.dumps({"bend": "a page about the bend"}), encoding="utf-8"
    )
    (tmp_path / "gallery" / "source-notes.json").write_text(
        json.dumps({"docs": docs or []}), encoding="utf-8"
    )
    (tmp_path / "gallery" / "page-dates.json").write_text(
        json.dumps(PAGE_DATES if page_dates is None else page_dates), encoding="utf-8"
    )
    # The build reads the manifest once and keeps it, so a test's own manifest is only read
    # when the cache the previous test filled is dropped.
    monkeypatch.setattr(gallery, "_page_dates", None)
    monkeypatch.setattr(gallery, "root", tmp_path)
    return tmp_path


def git_says(text):
    class Done:
        stdout = text

    return lambda *a, **k: Done()


def test_the_apps_page_shows_every_card_and_its_checksum(tmp_path, monkeypatch):
    repo(tmp_path, monkeypatch)
    page = gallery.apps()
    assert "Kaji 1.2.3" in page
    assert "https://x/kaji.apk" in page
    assert "SHA-256 " + "ab" * 32 in page
    assert 'src="icons/kaji123.png"' in page
    assert "himpun" in page
    assert "Source only, no APK" in page


def test_a_web_example_without_github_source_stops_the_build(tmp_path, monkeypatch):
    bad = {
        "checked": "x",
        "sections": [
            {
                "title": "T",
                "items": [
                    {
                        "name": "N",
                        "url": "u",
                        "icon": "i",
                        "icon_note": "n",
                        "tag": "t",
                        "about": "a",
                    }
                ],
            }
        ],
    }
    repo(tmp_path, monkeypatch, web=bad)
    try:
        gallery.web()
    except ValueError as e:
        assert "Missing GitHub source for N" in str(e)
    else:
        raise AssertionError("expected the build to refuse")


def test_a_web_example_gets_its_three_buttons(tmp_path, monkeypatch):
    repo(tmp_path, monkeypatch)
    page = gallery.web()
    assert "A chart" in page
    assert "https://x/c/" in page
    assert "https://x/a.apk" in page
    assert "Android test release" in page


def test_the_index_lists_a_page_with_its_date_and_summary(tmp_path, monkeypatch):
    # The date comes from gallery/page-dates.json, so git is never asked: no monkeypatch here.
    repo(tmp_path, monkeypatch)
    out = gallery.notes()
    assert 'href="bend/"' in out
    assert "a page about the bend" in out
    assert "2 Nov 2026, 09:00" in out


def test_a_page_with_no_entry_in_the_manifest_stops_the_build(tmp_path, monkeypatch):
    repo(tmp_path, monkeypatch, page_dates={})
    try:
        gallery.created("site/bend/index.html")
    except SystemExit as stop:
        assert "no date for site/bend/index.html" in str(stop)
    else:
        raise AssertionError("expected the build to refuse a page it cannot date")


def test_source_notes_are_listed_or_the_bendang_lead_stands_alone(
    tmp_path, monkeypatch
):
    repo(tmp_path, monkeypatch)
    alone = gallery.source_notes_section()
    assert "vanipy.com/bendang/" in alone
    assert "Source notes with no published page" not in alone
    repo(
        tmp_path,
        monkeypatch,
        docs=[{"title": "A note", "path": "docs/a.md", "summary": "why it exists"}],
    )
    out = gallery.source_notes_section()
    assert "https://github.com/irvan-putra/kaji/blob/main/docs/a.md" in out
    assert "why it exists" in out


def test_the_home_page_carries_its_cards_and_the_index(tmp_path, monkeypatch):
    repo(tmp_path, monkeypatch)
    page = gallery.home()
    assert 'href="apk/"' in page and 'href="web/"' in page
    assert "Notes and pages" in page
    assert 'href="bend/"' in page


def test_the_build_writes_three_pages_and_runs_prettier(tmp_path, monkeypatch, capsys):
    root = repo(tmp_path, monkeypatch)
    calls = []

    class Done:
        stdout = "2026-12-19T10:00:00+00:00\n"

    def fake_run(cmd, **kw):
        calls.append((cmd, kw))
        return Done()

    monkeypatch.setattr(gallery.subprocess, "run", fake_run)
    gallery.main()
    for name in ("index.html", "apk/index.html", "web/index.html"):
        assert (root / "site" / name).is_file()
    assert calls[-1][0][:3] == ["npx", "prettier", "--write"]
    assert calls[-1][1]["cwd"] == root
    assert capsys.readouterr().out.strip() == "ok"


def test_a_shallow_clone_stops_the_build(tmp_path, monkeypatch):
    repo(tmp_path, monkeypatch)
    monkeypatch.setattr(gallery.subprocess, "run", git_says("true\n"))
    try:
        gallery.require_full_history()
    except SystemExit as stop:
        assert "shallow" in str(stop.code)
    else:
        raise AssertionError("expected the build to refuse")
