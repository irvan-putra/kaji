"""The manifest generator: it dates each page from the commit that added it, and refuses a
page that no commit adds yet.

The script works on the clone it is given, so these run it as a script against a temporary
tree the way the workflow runs it, and the coverage gate sees it.
"""

import json
import os
import runpy
import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent / "tools" / "make_page_dates.py"
WHEN = "2026-11-02T09:00:00+07:00"


def tree(tmp_path):
    """A page to date, a page at the root, an apk page and a page with no title."""
    for name, body in (
        ("index.html", "<title>kaji</title>"),
        ("bend/index.html", "<title>Bend</title>"),
        ("apk/index.html", "<title>kaji apk</title>"),
        ("untitled/index.html", "no title here"),
    ):
        page = tmp_path / "site" / name
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(body, encoding="utf-8")
    (tmp_path / "gallery").mkdir()
    return tmp_path


def git(repo, *args, env=None):
    subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, text=True, env=env
    )


def committed(repo, *paths):
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "irvan.putra@gmail.com")
    git(repo, "config", "user.name", "irvan-putra")
    git(repo, "add", *paths)
    env = dict(os.environ, GIT_AUTHOR_DATE=WHEN, GIT_COMMITTER_DATE=WHEN)
    git(repo, "commit", "-q", "-m", "the pages", env=env)


def run(repo, monkeypatch):
    """Run the tool as the workflow does. A successful script exits, so an exit of 0 is the
    normal end; any other exit is the tool refusing something, and is passed on."""
    monkeypatch.setattr(sys, "argv", [str(TOOL), str(repo)])
    try:
        return runpy.run_path(str(TOOL), run_name="__main__")
    except SystemExit as stop:
        if stop.code not in (0, None):
            raise
        return None


def test_it_dates_the_pages_a_commit_added_and_skips_the_rest(
    tmp_path, monkeypatch, capsys
):
    repo = tree(tmp_path)
    committed(repo, "-A")
    run(repo, monkeypatch)
    written = json.loads((repo / "gallery" / "page-dates.json").read_text())
    assert list(written) == ["site/bend/index.html"]
    assert written["site/bend/index.html"] == WHEN
    assert "with 1 entries" in capsys.readouterr().out


def test_a_page_no_commit_adds_stops_it_and_is_named(tmp_path, monkeypatch):
    repo = tree(tmp_path)
    committed(repo, "-A")
    late = repo / "site" / "late" / "index.html"
    late.parent.mkdir()
    late.write_text("<title>Late</title>", encoding="utf-8")
    try:
        run(repo, monkeypatch)
    except SystemExit as stop:
        assert "no commit adds these pages yet" in str(stop)
        assert "site/late/index.html" in str(stop)
    else:
        raise AssertionError("expected the generator to refuse a page it cannot date")
