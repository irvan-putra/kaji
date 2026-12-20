"""Parse the inline <style> block of every Kaji page into rules, and measure how
much of each page is covered by the rules that every page shares.

A rule here is (context, selector, declarations): context is "" for a top-level
rule or "@media (max-width: 620px)" for one inside a media query.
"""

import glob
import json
import re
import sys


def parse_css(text):
    """Return a list of (context, selector, body) with whitespace normalized."""
    rules = []
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    i = 0
    n = len(text)
    ctx = ""
    while i < n:
        # skip whitespace and comments
        while i < n and text[i] in " \t\r\n":
            i += 1
        if i >= n:
            break
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        brace = text.find("{", i)
        if brace < 0:
            break
        head = text[i:brace].strip()
        if head.startswith("@media") or head.startswith("@supports"):
            inner, i = _block(text, brace)
            for sel, body in _rules(inner):
                rules.append((re.sub(r"\s+", " ", head), sel, body))
            continue
        if head.startswith("@"):
            # @keyframes and friends: keep whole
            inner, i = _block(text, brace)
            rules.append(("", head, re.sub(r"\s+", " ", inner.strip())))
            continue
        # normal rule
        body_start = brace + 1
        end = text.find("}", body_start)
        body = text[body_start:end]
        sel = re.sub(r"\s+", " ", head)
        rules.append((ctx, sel, _norm(body)))
        i = end + 1
    return rules


def _norm(body):
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    body = re.sub(r"\s+", " ", body).strip()
    body = re.sub(r"\s*([:;,])\s*", r"\1 ", body)
    body = re.sub(r"\s+", " ", body).strip()
    return body


def _block(text, brace):
    depth = 0
    i = brace
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[brace + 1 : i], i + 1
        i += 1
    return text[brace + 1 :], len(text)


def _rules(inner):
    out = []
    i = 0
    while True:
        brace = inner.find("{", i)
        if brace < 0:
            break
        head = re.sub(r"\s+", " ", inner[i:brace].strip())
        end = inner.find("}", brace)
        out.append((head, _norm(inner[brace + 1 : end])))
        i = end + 1
    return out


if __name__ == "__main__":
    pages = {}
    for path in sorted(glob.glob("site/**/*.html", recursive=True)):
        s = open(path, encoding="utf-8").read()
        blocks = re.findall(r"<style>(.*?)</style>", s, re.S)
        rules = []
        for b in blocks:
            rules.extend(parse_css(b))
        pages[path] = rules
    json.dump(pages, open("/tmp/rules.json", "w"), indent=0)
    print("pages", len(pages))
    print("rules per page: min %d max %d" % (min(len(r) for r in pages.values()), max(len(r) for r in pages.values())))
    from collections import Counter

    freq = Counter()
    for rules in pages.values():
        for key in set((c, s, b) for c, s, b in rules):
            freq[key] += 1
    total = len(pages)
    for share in (total, total - 1, total - 5, total - 10, int(total * 0.9)):
        covered = sum(1 for k, v in freq.items() if v >= share)
        print(f"rules present in >= {share} pages: {covered}")
    print("top rules:")
    for k, v in freq.most_common(6):
        print(f"  {v:4d} [{k[0][:22]}] {k[1][:34]:36s} {k[2][:50]}")
