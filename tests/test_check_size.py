"""The size check: every page against its own budget, and the budget it writes."""

import json
import sys
from pathlib import Path
from typing import Any, cast

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import check_size


def site(root: Path, files: dict[str, str]) -> Path:
    for name, body in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    return root


def test_assets_of_reads_the_files_a_page_loads_and_leaves_the_rest():
    assert check_size.assets_of(
        '<script src="app.js"></script><link rel="stylesheet" href="page.css">'
    ) == ["app.js", "page.css"]
    assert (
        check_size.assets_of(
            '<script src="/abs.js"></script><script src="https://cdn/x.js"></script>'
        )
        == []
    )


def test_measure_page_counts_the_page_and_its_assets(tmp_path):
    root = site(
        tmp_path,
        {"index.html": '<script src="app.js"></script>', "app.js": "let a = 1;\n"},
    )
    measured = cast("dict[str, Any]", check_size.measure_page(root / "index.html"))
    assert measured["files"]["app.js"]["raw"] == len("let a = 1;\n")
    assert measured["total"]["raw"] == len('<script src="app.js"></script>') + len(
        "let a = 1;\n"
    )
    assert measured["total"]["gzip"] > 0


def test_measure_skips_an_asset_that_is_not_there(tmp_path):
    root = site(tmp_path, {"index.html": '<script src="gone.js"></script>'})
    measured = check_size.measure(root)
    assert list(measured) == ["index.html"]
    assert list(measured["index.html"]["files"]) == ["index.html"]


def test_write_adds_the_headroom_to_todays_numbers():
    pages = {"index.html": {"total": {"raw": 1000, "gzip": 400}, "files": {}}}
    written = check_size.write(pages, headroom=15, warn=90)
    assert written["pages"]["index.html"]["total"] == {"raw": 1150, "gzip": 460}
    assert written["warn_pct"] == 90


def test_check_names_a_page_over_its_budget_and_one_in_the_warn_band():
    budget = {
        "warn_pct": 90,
        "pages": {"index.html": {"total": {"raw": 1000, "gzip": 500}}},
    }
    over = {"index.html": {"total": {"raw": 1200, "gzip": 500}, "files": {}}}
    problems, warnings = check_size.check(over, budget)
    assert problems == ["index.html: raw 1200 is over its budget of 1000"]
    assert warnings == ["index.html: gzip at 100% of its budget"]
    near = {"index.html": {"total": {"raw": 950, "gzip": 500}, "files": {}}}
    problems, warnings = check_size.check(near, budget)
    assert problems == []
    assert warnings == [
        "index.html: raw at 95% of its budget",
        "index.html: gzip at 100% of its budget",
    ]


def test_check_names_a_page_with_no_budget_and_a_budget_with_no_page():
    pages = {"index.html": {"total": {"raw": 10, "gzip": 10}, "files": {}}}
    problems, _ = check_size.check(
        pages, {"pages": {"gone.html": {"total": {"raw": 10, "gzip": 10}}}}
    )
    assert problems == [
        "index.html: no budget (10 bytes)",
        "gone.html: budgeted but not published",
    ]


def test_main_writes_the_budget_and_then_passes_against_it(
    tmp_path, monkeypatch, capsys
):
    root = site(tmp_path, {"index.html": "<p>hello</p>"})
    budget = tmp_path / "budget.json"
    monkeypatch.setattr(check_size, "SITE", root)
    monkeypatch.setattr(check_size, "BUDGET", budget)
    assert check_size.main(["--write"]) == 0
    written = json.loads(budget.read_text(encoding="utf-8"))
    assert written["pages"]["index.html"]["total"]["raw"] == -(
        -len("<p>hello</p>") * 115 // 100
    )
    assert check_size.main([]) == 0
    assert "1 page(s) measured, 0 over budget" in capsys.readouterr().out


def test_main_names_the_pages_over_budget(tmp_path, monkeypatch, capsys):
    root = site(tmp_path, {"index.html": "<p>hello</p>"})
    budget = tmp_path / "budget.json"
    budget.write_text(
        json.dumps(
            {
                "headroom_pct": 15,
                "pages": {"index.html": {"total": {"raw": 1, "gzip": 1}}},
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(check_size, "SITE", root)
    monkeypatch.setattr(check_size, "BUDGET", budget)
    assert check_size.main([]) == 1
    assert "over its budget" in capsys.readouterr().out


def test_main_fails_when_there_is_no_page(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(check_size, "SITE", tmp_path / "missing")
    assert check_size.main([]) == 1
    assert "no page to measure" in capsys.readouterr().out


def test_main_prints_a_warning_for_a_page_in_the_warn_band(
    tmp_path, monkeypatch, capsys
):
    root = site(tmp_path, {"index.html": "x" * 95})
    budget = tmp_path / "budget.json"
    budget.write_text(
        json.dumps(
            {
                "headroom_pct": 15,
                "pages": {
                    "index.html": {
                        "files": {},
                        "total": {"gzip": 100, "raw": 100},
                    }
                },
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(check_size, "SITE", root)
    monkeypatch.setattr(check_size, "BUDGET", budget)
    assert check_size.main([]) == 0
    out = capsys.readouterr().out
    assert "warning" in out
    assert "0 over budget, 1 warning(s)" in out
