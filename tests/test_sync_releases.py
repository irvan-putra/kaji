"""The release sync: which release it picks, which icon, and what it writes."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import sync_releases as sync

DIGEST = "sha256:" + "ab" * 32


def release(tag, apk=True, draft=False, digest=DIGEST):
    asset = {
        "name": f"app-{tag}.apk",
        "digest": digest,
        "browser_download_url": "https://x/app.apk",
    }
    return {
        "tag_name": tag,
        "html_url": f"https://x/{tag}",
        "draft": draft,
        "assets": [asset] if apk else [],
    }


def test_the_first_semver_release_with_a_sha256_apk_wins(monkeypatch):
    monkeypatch.setattr(
        sync,
        "api",
        lambda path: [
            release("nightly", apk=False),
            release("v1.0.0", draft=True),
            release("v1.2.3"),
        ],
    )
    rel = sync.latest_release("app")
    assert rel["version"] == "1.2.3"
    assert rel["sha256"] == "ab" * 32
    assert rel["tag"] == "v1.2.3"


def test_an_apk_with_no_github_digest_is_not_trusted(monkeypatch):
    monkeypatch.setattr(sync, "api", lambda path: [release("v1.2.3", digest="")])
    assert sync.latest_release("app") is None


def test_the_icon_comes_from_the_native_tree_when_there_is_one(monkeypatch):
    tree = [
        {"path": "android/src/main/res/drawable/ic_launcher.png"},
        {"path": "native/src/main/res/drawable/ic_launcher.png"},
    ]
    seen = []

    def api(path):
        seen.append(path)
        return (
            {"tree": tree}
            if "git/trees" in path
            else {"download_url": "https://x/i.png"}
        )

    monkeypatch.setattr(sync, "api", api)
    monkeypatch.setattr(sync, "fetch", lambda url: b"png")
    assert sync.launcher_icon("app", "v1.0.0") == b"png"
    assert "native/src/main/res/drawable/ic_launcher.png" in seen[-1]


def test_the_densities_ladder_is_used_when_there_is_no_drawable_icon(monkeypatch):
    tree = [
        {"path": "app/src/main/res/mipmap-mdpi/ic_launcher.png"},
        {"path": "app/src/main/res/mipmap-xhdpi/ic_launcher.png"},
    ]

    seen = []

    def api(path):
        seen.append(path)
        return (
            {"tree": tree}
            if "git/trees" in path
            else {"download_url": "https://x/i.png"}
        )

    monkeypatch.setattr(sync, "api", api)
    monkeypatch.setattr(sync, "fetch", lambda url: b"png")
    sync.launcher_icon("app", "v1.0.0")
    assert "mipmap-xhdpi" in seen[-1]


def test_no_icon_at_the_tag_is_an_error_named_after_the_tag(monkeypatch):
    monkeypatch.setattr(sync, "api", lambda path: {"tree": []})
    try:
        sync.launcher_icon("app", "v9.9.9")
    except RuntimeError as e:
        assert "v9.9.9" in str(e)
    else:
        raise AssertionError("expected the icon fetch to fail")


def repo(tmp_path, monkeypatch, cards):
    (tmp_path / "gallery").mkdir()
    (tmp_path / "site" / "apk" / "icons").mkdir(parents=True)
    (tmp_path / "gallery" / "apps.json").write_text(
        json.dumps({"apps": cards}), encoding="utf-8"
    )
    monkeypatch.setattr(sync, "ROOT", str(tmp_path))

    def api(path):
        if "releases" in path:
            return [release("v1.2.3")]
        if "git/trees" in path:
            return {"tree": [{"path": "app/src/main/res/drawable/ic_launcher.png"}]}
        return {"download_url": "https://x/i.png"}

    monkeypatch.setattr(sync, "api", api)
    monkeypatch.setattr(sync, "fetch", lambda url: b"png")
    monkeypatch.setattr(sys, "argv", ["sync_releases.py"])
    return tmp_path


CARD = {
    "name": "kaji",
    "repo": "https://github.com/irvan-putra/kaji",
    "state": "available",
    "version": "1.0.0",
}


def test_a_dry_run_says_what_would_change_and_writes_nothing(
    tmp_path, monkeypatch, capsys
):
    root = repo(tmp_path, monkeypatch, [dict(CARD)])
    assert sync.main() == 0
    out = capsys.readouterr().out
    assert "would change 1 app(s)" in out
    assert "kaji: 1.0.0 -> 1.2.3" in out
    assert "review text (tag/about) for: kaji" in out
    assert (
        json.loads((root / "gallery" / "apps.json").read_text())["apps"][0]["version"]
        == "1.0.0"
    )


def test_apply_writes_the_card_the_icon_and_rebuilds(tmp_path, monkeypatch):
    root = repo(tmp_path, monkeypatch, [dict(CARD)])
    monkeypatch.setattr(sys, "argv", ["sync_releases.py", "--apply"])
    calls = []
    monkeypatch.setattr(
        sync.subprocess, "check_call", lambda cmd, cwd: calls.append(cmd)
    )
    assert sync.main() == 0
    card = json.loads((root / "gallery" / "apps.json").read_text())["apps"][0]
    assert card["version"] == "1.2.3"
    assert card["sha256"] == "ab" * 32
    assert card["icon"] == "kaji123.png"
    assert (root / "site" / "apk" / "icons" / "kaji123.png").read_bytes() == b"png"
    assert calls and calls[0][-1].endswith("build_gallery.py")
