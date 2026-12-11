#!/usr/bin/env python3
"""Update this gallery's cards from each app's latest GitHub release.

Run from the kaji repo (see .github/workflows/sync-releases.yml). Writes only
gallery/apps.json, site/apk/icons/ and the pages built from them. For every
card with a `repo` that has a newer or different release it sets: version,
apk, release, sha256 (GitHub's own asset digest) and icon (the app's
res/drawable/ic_launcher.png at the release tag, saved as <app><version
without dots>.png). Card text (tag, about) is never changed; the apps listed
under "review text" need a person to check it. Without --apply it only prints.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request

OWNER = "irvan-putra"
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SEMVER = re.compile(r"^v?(\d+\.\d+\.\d+)$")


def api(path):
    req = urllib.request.Request(
        "https://api.github.com/" + path,
        headers={"Accept": "application/vnd.github+json"},
    )
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def launcher_icon(repo, tag, hint=None):
    """res/drawable/ic_launcher.png at a tag, wherever the module is."""
    tree = api(f"repos/{OWNER}/{repo}/git/trees/{tag}?recursive=1")["tree"]
    if any(
        t["path"].startswith("native/") for t in tree
    ):  # native recode: ignore the legacy android/ tree
        tree = [t for t in tree if t["path"].startswith("native/")]
    paths = [
        t["path"]
        for t in tree
        if t["path"].endswith("src/main/res/drawable/ic_launcher.png")
    ]
    if not paths:  # older apps: densities ladder, take the largest
        for d in ("xxxhdpi", "xxhdpi", "xhdpi", "hdpi", "mdpi"):
            paths = [
                t["path"]
                for t in tree
                if t["path"].endswith(f"src/main/res/mipmap-{d}/ic_launcher.png")
            ]
            if paths:
                break
    if hint:
        paths = [p for p in paths if p.startswith(hint)] or paths
    if not paths:
        raise RuntimeError("no res/drawable/ic_launcher.png at " + tag)
    j = api(f"repos/{OWNER}/{repo}/contents/{paths[0]}?ref={tag}")
    return fetch(j["download_url"])


def latest_release(repo):
    for rel in api(f"repos/{OWNER}/{repo}/releases?per_page=10"):
        m = SEMVER.match(rel["tag_name"])
        if rel.get("draft") or not m:
            continue
        for a in rel.get("assets", []):
            dig = a.get("digest") or ""
            if a["name"].endswith(f"-v{m.group(1)}.apk") and dig.startswith("sha256:"):
                return dict(
                    version=m.group(1),
                    tag=rel["tag_name"],
                    apk=a["browser_download_url"],
                    url=rel["html_url"],
                    sha256=dig[7:],
                )
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    gpath = os.path.join(ROOT, "gallery", "apps.json")
    raw = open(gpath).read()
    gal = json.loads(raw)
    changed, problems = [], []
    for card in gal["apps"]:
        name = card["name"]
        if a.only and name not in a.only.split(","):
            continue
        m = re.match(rf"https://github\.com/{OWNER}/([^/]+)", card.get("repo", ""))
        if not m or card.get("state") != "available":
            continue
        rel = latest_release(m.group(1))
        if rel is None:
            problems.append(f"{name}: no semver release with a GitHub sha256 digest")
            continue
        if (
            card.get("version") == rel["version"]
            and (card.get("sha256") or "").lower() == rel["sha256"].lower()
        ):
            continue
        icon = "{}{}.png".format(name, rel["version"].replace(".", ""))
        try:
            png = launcher_icon(m.group(1), rel["tag"])
        except Exception as e:
            problems.append(f"{name}: icon fetch failed ({e})")
            continue
        changed.append(
            "{}: {} -> {}, sha256 {}..., icon {}".format(
                name, card.get("version"), rel["version"], rel["sha256"][:12], icon
            )
        )
        if a.apply:
            card.update(
                version=rel["version"],
                apk=rel["apk"],
                release=rel["url"],
                sha256=rel["sha256"],
                icon=icon,
            )
            open(os.path.join(ROOT, "site", "apk", "icons", icon), "wb").write(png)
    print(("changed" if a.apply else "would change"), len(changed), "app(s)")
    for c in changed:
        print(" ", c)
    if changed:
        print(
            "review text (tag/about) for:", ", ".join(c.split(":")[0] for c in changed)
        )
    for p in problems:
        print("PROBLEM", p)
    if a.apply and changed:
        open(gpath, "w").write(
            json.dumps(gal, indent=2, ensure_ascii=False)
            + ("\n" if raw.endswith("\n") else "")
        )
        subprocess.check_call(
            [sys.executable, os.path.join(ROOT, "tools", "build_gallery.py")], cwd=ROOT
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
