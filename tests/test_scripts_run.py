"""Each tool runs the way the workflow runs it: as a script.

These cover the `if __name__ == "__main__"` line, which decides whether the
workflow's command does anything at all, and they run the script in this
process so the coverage gate sees it.
"""

import json
import os
import runpy
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

GALLERY = {
    "apps": {
        "checked": "19 Dec 2026",
        "apps": [
            {
                "name": "kaji",
                "state": "available",
                "tag": "t",
                "about": "a",
                "repo": "https://github.com/irvan-putra/kaji",
            }
        ],
    },
    "web": {"checked": "19 Dec 2026", "sections": []},
    "page-summaries": {},
    "source-notes": {"docs": []},
}


def as_script(script, monkeypatch, argv=None):
    monkeypatch.setattr(sys, "argv", argv if argv is not None else [str(script)])
    return runpy.run_path(str(script), run_name="__main__")


def fake_bin(tmp_path, monkeypatch):
    """git and npx, so the builders run without a repository or node_modules."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, out in (("git", "false\n"), ("npx", "")):
        path = bin_dir / name
        path.write_text(f"#!/bin/sh\nprintf '%s' '{out}'\nexit 0\n", encoding="utf-8")
        path.chmod(0o755)
    monkeypatch.setenv("PATH", str(bin_dir) + os.pathsep + os.environ["PATH"])
    return bin_dir


def test_the_page_checks_run_and_pass_on_this_repository(monkeypatch, capsys):
    for script, expected in (
        ("tools/check_titles.py", "without a title"),
        ("tools/check_size.py", "page(s) measured"),
        ("tools/check_links.py", "link(s) checked"),
        ("tools/check_section_permalinks.py", "HTML pages checked"),
        ("tools/check_descriptions.py", "every one has its own description"),
    ):
        try:
            as_script(ROOT / script, monkeypatch)
        except SystemExit as stop:
            assert stop.code in (0, None)
        assert expected in capsys.readouterr().out


def redirect_root(monkeypatch, tmp_path, script_name):
    """Run the real script file, but let it think it lives in tmp_path/tools."""
    real = Path.resolve

    def fake(self, *a, **k):
        if self.name == script_name:
            return tmp_path / "tools" / script_name
        return real(self, *a, **k)

    monkeypatch.setattr(Path, "resolve", fake)


def build_tree(tmp_path, script):
    (tmp_path / "tools").mkdir()
    (tmp_path / "gallery").mkdir()
    (tmp_path / "site" / "reuse").mkdir(parents=True)
    (tmp_path / "tools" / Path(script).name).write_text(
        (ROOT / script).read_text(), encoding="utf-8"
    )
    for name, body in GALLERY.items():
        (tmp_path / "gallery" / f"{name}.json").write_text(
            json.dumps(body), encoding="utf-8"
        )
    (tmp_path / "site" / "reuse" / "index.html").write_text(
        "<style>h2 .permalink{}</style>", encoding="utf-8"
    )
    (tmp_path / "site" / "index.html").write_text(
        "<title>kaji</title>", encoding="utf-8"
    )
    return tmp_path / "tools" / Path(script).name


def test_the_gallery_build_runs_as_a_script(tmp_path, monkeypatch, capsys):
    fake_bin(tmp_path, monkeypatch)
    build_tree(tmp_path, "tools/build_gallery.py")
    redirect_root(monkeypatch, tmp_path, "build_gallery.py")
    as_script(ROOT / "tools/build_gallery.py", monkeypatch)
    assert (tmp_path / "site" / "apk" / "index.html").is_file()
    assert capsys.readouterr().out.strip() == "ok"


def test_the_honesty_build_runs_as_a_script(tmp_path, monkeypatch, capsys):
    fake_bin(tmp_path, monkeypatch)
    build_tree(tmp_path, "tools/build_honesty.py")
    data = {
        "updated": "19 Dec 2026",
        "disclosure_line": "a",
        "disclosure_line_id": "b",
        "changes": [],
        "disclosure": [],
        "skipped": [],
    }
    (tmp_path / "gallery" / "honesty.json").write_text(
        json.dumps(data), encoding="utf-8"
    )
    redirect_root(monkeypatch, tmp_path, "build_honesty.py")
    as_script(ROOT / "tools/build_honesty.py", monkeypatch)
    assert (tmp_path / "site" / "honesty" / "index.html").is_file()
    assert capsys.readouterr().out.strip() == "ok"


def test_the_release_sync_runs_as_a_script(monkeypatch, capsys):
    script = ROOT / "tools/sync_releases.py"
    with pytest.raises(SystemExit) as stop:
        as_script(script, monkeypatch, argv=[str(script), "--only", "nothing"])
    assert stop.value.code == 0
    out = capsys.readouterr().out
    assert "would change 0 app(s)" in out


def test_the_landscape_runs_as_a_script(tmp_path, monkeypatch, capsys):
    data = tmp_path / "data.json"
    skills = [
        {"short": "A", "tagline": "one thing", "titles": ["a"], "practice": ["a"]},
        {"short": "B", "tagline": "another thing", "titles": ["b"], "practice": ["b"]},
    ]
    data.write_text(
        json.dumps({"skills": skills, "joints": [{"members": ["A", "B"]}]}),
        encoding="utf-8",
    )
    script = ROOT / "tools/sanggup_landscape.py"
    as_script(
        script,
        monkeypatch,
        argv=[str(script), "--data", str(data), "--out", str(tmp_path / "out")],
    )
    assert (tmp_path / "out" / "v3.svg").is_file()
    assert "wrote" in capsys.readouterr().out
