"""Move every Kaji page onto site/kaji.css.

For each page: delete its inline <style> block, add a <link> to the shared sheet at
the right relative depth, and keep a <style> block only for the rules that are the
page's own components - selectors the shared sheet does not define.

Run from the repo root: python3 tools/_css_migrate.py [--write]
"""

import glob
import os
import re
import sys

from _css_extract import parse_css

SHARED = {
    "*",
    "body",
    "main",
    "nav",
    "a",
    "h1",
    "h2",
    "h3",
    "p",
    "ul",
    "ol",
    "ul, ol",
    "li",
    "code",
    "table",
    "th",
    "td",
    "th, td",
    "thead",
    "thead th",
    "td.num, th.num",
    "th.num",
    "td.num",
    ".note",
    ".callout",
    ".note, .callout",
    ".tag",
    "h2 .permalink",
    "h2 .permalink:hover, h2 .permalink:focus-visible",
    "figure",
    "figure img",
    "figcaption",
    "footer",
    "h2 .permalink:hover",
    "h2 .permalink:focus-visible",
    "table.finalists",
    "table.finalists tbody",
    "table.stack",
    "table.stack tbody",
    "table.pair",
    "table.pair tbody",
    "table.finalists colgroup",
    "table.finalists thead",
    "table.stack thead",
    "table.pair thead",
    "table.finalists tr",
    "table.stack tr",
    "table.pair tr",
    "table.finalists td",
    "table.stack td",
    "table.pair td",
    "table.finalists td.num",
    "table.finalists td:nth-child(2)",
    "table.finalists td:nth-child(3)",
    "table.finalists td:nth-child(4)",
    "table.pair td:nth-child(1)",
    "table.pair td:nth-child(2)",
    "table.pair td:nth-child(3)",
    "table.stack td:nth-child(1)",
    "table.stack td:nth-child(2)",
    "table.stack td:nth-child(3)",
}

SKIP = {
    "site/pengpt/demo/app.html",
    "site/index.html",
    "site/apk/index.html",
    "site/web/index.html",
}


def depth_href(path):
    rel = os.path.relpath(path, "site")
    up = rel.count(os.sep)
    return "../" * up + "kaji.css"


# A page rule that carries one of these is doing containment work on that page -
# stopping an image or a code line from widening it - so it stays even when the
# selector is one the shared sheet owns. The shared sheet cannot know which element
# on which page needed the limit.
CONTAIN = {
    "overflow",
    "overflow-x",
    "overflow-y",
    "max-width",
    "min-width",
    "max-height",
    "white-space",
    "word-break",
    "flex-wrap",
    "grid-template-columns",
}


def props_of(body):
    return {d.split(":")[0].strip() for d in body.split(";") if ":" in d}


def keeps_containment(sel, body, shared_props):
    """True when this page rule constrains something the shared rule does not.

    A page that gave `figure img` a 420px ceiling is doing work the sheet cannot
    know about; a page whose `main` repeats a max-width the sheet already sets is
    not."""
    props = props_of(body)
    extra = props & CONTAIN
    if not extra:
        return False
    return bool(extra - shared_props.get(sel, set()))


def shared_property_map():
    from _css_extract import parse_css as parse

    m = {}
    for ctx, sel, body in parse(open("site/kaji.css", encoding="utf-8").read()):
        m.setdefault(sel, set()).update(props_of(body))
    return m


def residual(rules, shared_props=None):
    """The rules the shared sheet does not own, as (context, selector, body)."""
    shared_props = shared_props or {}
    out = []
    for ctx, sel, body in rules:
        sels = [s.strip() for s in sel.split(",")]
        if all(s in SHARED for s in sels) and not keeps_containment(sel, body, shared_props):
            continue
        out.append((ctx, sel, body))
    return out


def render(rules):
    """Serialise rules back to CSS, grouping consecutive same-context rules."""
    chunks = []
    ctx = None
    buf = []
    for c, sel, body in rules:
        if c != ctx:
            if buf:
                chunks.append((ctx, buf))
            ctx, buf = c, []
        buf.append((sel, body))
    if buf:
        chunks.append((ctx, buf))
    out = []
    for c, rules_ in chunks:
        inner = "".join(f"      {sel} {{\n        {body}\n      }}\n" for sel, body in rules_)
        if c:
            out.append(f"      {c} {{\n{inner}      }}\n")
        else:
            out.append(inner)
    return "".join(out)


def main(write):
    shared_props = shared_property_map()
    touched = 0
    kept = 0
    dropped = 0
    no_residual = 0
    for path in sorted(glob.glob("site/**/*.html", recursive=True)):
        if path in SKIP:
            continue
        src = open(path, encoding="utf-8").read()
        blocks = re.findall(r"[ \t]*<style>.*?</style>\n?", src, re.S)
        if not blocks:
            continue
        if 'rel="stylesheet" href="' in src and "kaji.css" in src:
            continue
        rules = []
        for b in blocks:
            rules.extend(parse_css(re.sub(r"</?style>", "", b)))
        res = residual(rules, shared_props)
        if res:
            kept += 1
        else:
            no_residual += 1
        dropped += len(rules) - len(res)
        head = f'    <link rel="stylesheet" href="{depth_href(path)}" />\n'
        if res:
            head += "    <style>\n" + render(res) + "    </style>\n"
        # replace every style block with the link (and residual) at the first one
        new = src
        first = True
        for b in blocks:
            new = new.replace(b, head if first else "", 1)
            first = False
        # A table that cannot fit the screen scrolls inside this box rather than
        # widening the page.
        new = re.sub(r"(<table\b[^>]*>)", r'<div class="table-scroll" tabindex="0">\1', new)
        new = new.replace("</table>", "</table></div>")
        if write:
            open(path, "w", encoding="utf-8").write(new)
        touched += 1
    print(f"pages rewritten: {touched}; with their own rules kept: {kept}; fully on the sheet: {no_residual}")
    print(f"rules removed from pages: {dropped}")


if __name__ == "__main__":
    main("--write" in sys.argv)
