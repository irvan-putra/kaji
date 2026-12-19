"""The honesty page: every change it lists, escaped, with the permalink plumbing."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import build_honesty as honesty

DATA = {
    "updated": "19 Dec 2026",
    "disclosure_line": "Built with AI assistance (Instinct and others).",
    "disclosure_line_id": "Dibuat dengan bantuan AI.",
    "changes": [
        {
            "repo": "kaji",
            "what": "the README",
            "before": "I wrote",
            "after": "Instinct wrote",
            "commits": [
                {"sha": "abc1234", "url": "https://github.com/x/commit/abc1234"}
            ],
            "live": "https://example.com/kaji/",
            "status": "done",
            "note": "a <note>",
        }
    ],
    "disclosure": [
        {
            "repo": "kaji",
            "sha": "def5678",
            "url": "https://github.com/x/commit/def5678",
            "live": "https://example.com/kaji/",
        }
    ],
    "planned": ["one thing"],
    "skipped": ["another thing"],
    "left_on_purpose": [
        {
            "title": "A quote",
            "where": "the review page",
            "links": [{"label": "the page", "url": "https://example.com/p/"}],
            "what": "a quote",
            "why": "it is his words",
            "choice": "kept",
            "status": "left",
        }
    ],
    "subpages": {
        "status": "in progress",
        "note": "a note",
        "commits": [{"repo": "kaji", "sha": "0123456789", "url": "https://x/1"}],
    },
}


def build(tmp_path, monkeypatch, css="h2 .permalink{opacity:0}"):
    (tmp_path / "gallery").mkdir()
    (tmp_path / "site" / "reuse").mkdir(parents=True)
    (tmp_path / "gallery" / "honesty.json").write_text(
        json.dumps(DATA), encoding="utf-8"
    )
    (tmp_path / "site" / "reuse" / "index.html").write_text(
        f"<html><style>{css}</style></html>", encoding="utf-8"
    )
    monkeypatch.setattr(
        honesty, "__file__", str(tmp_path / "tools" / "build_honesty.py")
    )
    calls = []
    monkeypatch.setattr(
        honesty.subprocess, "run", lambda cmd, **kw: calls.append((cmd, kw))
    )
    honesty.main()
    return tmp_path, calls


def test_the_page_lists_every_change_with_its_links(tmp_path, monkeypatch):
    root, calls = build(tmp_path, monkeypatch)
    page = (root / "site" / "honesty" / "index.html").read_text(encoding="utf-8")
    assert "kaji" in page
    assert "https://github.com/x/commit/abc1234" in page
    assert "a &lt;note&gt;" in page
    assert "<li>one thing</li>" in page and "<li>another thing</li>" in page
    assert "<h3>A quote</h3>" in page
    assert "<strong>Why:</strong> it is his words" in page
    assert "01234567" in page
    assert calls and calls[0][0][:2] == ["npx", "prettier"]
    assert calls[0][1]["cwd"] == root


def test_a_reuse_stylesheet_without_the_permalink_rule_gets_it(tmp_path, monkeypatch):
    root, _ = build(tmp_path, monkeypatch, css="body{margin:0}")
    page = (root / "site" / "honesty" / "index.html").read_text(encoding="utf-8")
    assert "h2 .permalink{margin-left:.55rem" in page
