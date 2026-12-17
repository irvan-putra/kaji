# Soie: a browser engine, checked against its own numbers

Markdown copy of <https://vanipy.com/kaji/soie/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 17 Dec 2026

Soie is a web engine written from scratch in C99 by the people who make SliTaz, the Linux distribution that has fitted on small machines since 2006. It parses HTML and CSS, runs JavaScript through QuickJS, plays video through FFmpeg, and comes with a small browser of its own. The page that introduces it leans on four numbers: under 65,000 lines of code, under a megabyte to download, thirteen times less memory than Firefox, and 66 and 53 per cent on a slice of the browser test suite. This note reads that page, then the repository behind it, and checks each number against what is actually in the tree. **Checked 17 Dec 2026.**

**Proven vs not.** Read for this note: the site; the Mercurial repository's summary and log at hg.slitaz.org (342 revisions, tip `85a7fbc` of 12 December 2026); the full source at the GitHub mirror, cloned at `0cca51b`; the README, AUTHORS, CHANGELOG, DECISIONS.md, TODO.md and manual in that tree; `tools/loc.sh` run locally; `tools/browser-bench.sh` and `tests/wpt` read; the GitHub API for the mirror's counts; SliTaz's own site and forum; and the Hacker News submissions. Not done: nothing was built, `make check` and the WPT suite were not run, memory and speed were not measured, the 64,548 lines were not read, nothing was installed on SliTaz, the 84 MB Firefox ESR and 2.5 MB installed figures were not checked, and no security audit of my own was made. Everything below is as it stood on 17 December 2026.

## What it is, in plain words

A browser engine is the part that turns a web page into pixels. Soie is a new one, in plain C99, with no toolkit inside it and no JavaScript in its core. It is not a product you install instead of Firefox in the usual sense: it is a library first, and the browser is an ordinary consumer of that library. The pieces:

| Piece        | What it is                                                                                                                                                                                                                                |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| libsoie      | the engine: HTML parsed by the WHATWG algorithm, the CSS cascade, blocks, inline text, tables, flexbox, grid, SVG and the 2D canvas, painted with FreeType and HarfBuzz. Bytes in, a DOM, a box tree and an RGBA buffer out.              |
| extensions   | loadable modules for what a browser needs beyond the engine: cookies, content blocking, WebP, JavaScript through QuickJS, and audio and video through FFmpeg, Media Source Extensions included. The core knows nothing about any of them. |
| xsoie, wsoie | two small browsers, one for X11 and one for Wayland. The address bar and the other bars are HTML pages that Soie draws itself.                                                                                                            |
| SoieView     | a GTK 3 widget, which is what Toile, the SliTaz desktop browser, runs on. Toile also builds on WebKitGTK, so the engine is not forced on anyone.                                                                                          |
| soie-render  | a headless renderer: dumps the DOM, computed styles or the box tree, or writes a PNG of the whole page. It is what the tests use.                                                                                                         |

Licence: BSD, two clauses, like most SliTaz tools. The current release is 0.2.1 of 9 December 2026, and on SliTaz it installs with `spk-add xsoie`, split across six packages so that a system takes only what it needs (the engine, each browser, the GTK widget, media, and the development files). The SliTaz release candidate of 4 December 2026 ships an xsoie flavour, and Toile runs on Soie by default there.

The reason it exists is worth stating plainly, because it is the whole argument. SliTaz still runs on 32-bit PCs. Between 2016 and 2025 every big engine left those machines: Chrome ended 32-bit Linux in 2016, Firefox 144 ended it in October 2025, and the last WebKitGTK SliTaz can build is 2.4.11 from 2016. Rather than ship an unmaintained engine, SliTaz wrote one it can build with the compilers it has. The page also gives a second reason that has nothing to do with old hardware: a browser that needs half a gigabyte takes that memory from everything else, and today everything else includes the models people want to run on their own machine.

## Who makes it

Christophe Lincoln, known as pankso, who started SliTaz and has maintained it since 2006. The site says he designed the engine, set the constraints (plain C99, old compilers, i486), decided every architecture question and wrote the decisions down, and that Claude wrote the code.

The repository's AUTHORS file is a little more precise, and it is worth reading next to that sentence: Christophe Lincoln is named as creator, architect and maintainer, and under "Assistants" it lists "Claude (Anthropic), Opencode and Navette with local models", who "helped write the code and the documentation, under the maintainer's direction and review". So three assistants, not one, and they wrote the documentation too. The site's one-sentence version is not false, but it is flatter than the file.

Other people do appear in the history. The GitHub mirror counts 342 commits, 327 of them pankso's, and the rest from Otrona (5), madanadam (4) and dmig (2). The changelog names them by what they fixed: Dmitriy Geels for building xsoie only when its libraries are there and for FFmpeg 5 to 9 support, Mehmet Akif for desktop translations, Nicolae for the bug report that led to text fields editing properly in 0.1.8. This is a one-person project with a handful of contributors around it, not a community effort.

The repository itself is Mercurial at hg.slitaz.org, like the other SliTaz tools, not on a forge. GitHub carries a read-only mirror that is rebuilt from the Mercurial history with `git fast-import`, and pull requests there are welcome: `tools/pr-import.sh` applies one with `hg import` for review and commits it with its author once approved. The decisions log gives one more reason for avoiding a forge, and I have not checked it: it says Codeberg's terms refuse code written by language models, which Soie is.

## The week, and the seven weeks after it

"Soie was written in a week by one person and an AI" is the sentence on the page, and for the first release it is true. The history starts on 22 October 2026 (106 commits, converted from git with `hg convert`), and 0.1.0 is tagged six days later, on 28 October. What the page does not say is what happened next, and it is the more interesting half:

| Release         | Date             | What moved, in the changelog's own terms                                                                                                                                                                                          |
| --------------- | ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1.0           | 28 Oct 2026      | the first public engine: HTML, CSS, blocks, inline text, tables, flexbox, grid, SVG                                                                                                                                               |
| 0.1.1 to 0.1.4  | 29 Oct to 10 Nov | address-bar spoofing fixed, colormap X servers, HTTP Basic logins, borders and shadows, a whole-engine review and standards pass; WPT flexbox 44% to 66%                                                                          |
| 0.1.5 to 0.1.7  | 11 to 14 Nov     | shadow DOM, WOFF2 and brotli, sticky and fixed positioning                                                                                                                                                                        |
| 0.1.8 to 0.1.11 | 16 to 30 Nov     | text fields that edit, speed on a 2011 Atom netbook, translations, iframes without scripts, element scrolling, localStorage on disk; WPT grid 49% to 53%                                                                          |
| 0.1.12          | 5 Dec 2026       | Content Security Policy, `:target`, speed work from an audit, manuals in five languages                                                                                                                                           |
| 0.2.0 and 0.2.1 | 8 and 9 Dec 2026 | the 2D canvas (about 4,800 lines: the log counts 59,749 lines before it and 64,518 after), images that load for scripts, XML for scripts, tables as a router's pages need them, then two layout fixes the new SliTaz sites showed |

Fifteen releases in forty-three days, 342 revisions, and a last change on 12 December. So the honest version of the sentence is: the first version was written in a week, and what you download today is seven weeks of near-daily work on top of it. The page does date its 0.1.0 entry in the timeline, so a careful reader can see this. But the "how it was built" paragraph sits under the current release and reads as if it describes the whole engine, and it does not.

## The four numbers, checked

Every one of these is checkable from the tree, which is not true of most project pages. Here is what each one means once you check it.

**"Under 65,000 lines of code, blank lines and comments left out: `tools/loc.sh` counts them."** Running that script at the tip prints 64,548. It counts the `.c`, `.h` and `.js` files of the engine, extensions, shell, browsers, GTK widget and tools, and excludes generated files (`ua-css.c`, `dom-js.c`, `xdg-*`, `entities.inc`) and the libraries Soie links. So: true by the project's own definition, and the definition is written down in the script's header. For scale, all the `.c` files alone are 67,548 lines before blank lines and comments are taken out, and the JavaScript is another 8,830.

**"0.9 MB to download Soie and its X11 browser, against 84 MB for Firefox ESR."** The log records the two packages at 923 KB at 0.2.0 and 923 KB is 0.9 MB, so the two agree. The 84 MB Firefox figure and the 2.5 MB installed figure I could not check: SliTaz's package search page answers through JavaScript and would not give me a table, and nothing was installed.

**"13× less memory than Firefox: 35 MB against 450 MB, on six sites."** The six per-page figures in the table below that sentence average 34.8 MB against 449.5 MB, so the headline is the table's own arithmetic and not a separate claim. The method is on the page in full and the script that produced it, `tools/browser-bench.sh`, is in the tree: each browser on its own Xvfb, a whole process tree sampled in `/proc`, peak PSS, median of five runs, both browsers taking turns, Firefox on a fresh profile with telemetry, studies, updates, sync and the captive-portal check off. That is a more careful method than most. It is still one machine, one afternoon and six pages, it is the author's own measurement, and nobody has reproduced it.

**"66% of 100 flexbox reftests and 53% of 100 grid reftests pass."** Literally what the tree does: `tests/wpt/reftests.list` holds 100 flexbox tests chosen from 656 eligible ones and 100 grid tests from 612, spread evenly over the sorted list at a pinned WPT commit (`dee08ed764d2`), rendered at 800×600 and compared pixel by pixel with fuzzy ranges honoured the way the standard runner reads them. The page is honest that this is a sample of 100. Two things it does not say: the two numbers have not moved since 0.1.4 and 0.1.11 respectively, across five releases; and the `tests/wpt/README` in the tree still prints 61% and 46% as its "last result", dated 31 October, so a reader who goes to the test directory finds different numbers from the ones on the page.

The page is also careful about how it rounds, and says so where it counts: the log keeps the whole progression, "under 50,000" became "under 55,000", then 60,000, then 65,000 as the engine grew, and the download line moved the same way from "700 KB" to "under 800 KB" to "under 1 MB". A figure that is re-measured and re-worded at each release is a different kind of claim from a number chosen once.

## What it actually does

More than the line count suggests, and the evidence for each claim is in the tree rather than in a blog post:

- **HTML parsing.** Follows the WHATWG algorithm and passes the html5lib tree-construction tests, with four documented exceptions in `tests/html5lib-known`, all about `<selectedcontent>` mirroring the selected option, which is form state rather than parsing.
- **CSS.** The parser, selectors, cascade and computed values pass css-parsing-tests, including all of CSS Color 4. That is a published suite, and the way to run it (`make check-css`) is in the README.
- **Layout.** Blocks, inline text shaped with HarfBuzz, tables, flexbox, grid, SVG and, since 0.2.0, a 2D canvas: paths, gradients, patterns, the 26 composite operations, shadows, text, image data, PNG and JPEG export, and cross-origin tainting. Restyle and layout are incremental, so a page that changes costs what changed.
- **JavaScript.** QuickJS, with a DOM, `fetch`, `XMLHttpRequest`, workers, shadow DOM, CSP 3, a script time limit, and bytecode compiled at build time. The page says the decisions log records every choice; the log does, over 4,000 lines.
- **Security behaviour you can name.** Third-party cookies refused both ways, so no SameSite bookkeeping; a cookie jar that refuses control bytes; scripts' requests following CORS with a preflight; a private-network guard; `file://` only for what the user opens or what a local page loads; responses framed strictly before a connection is reused; a block list by host name.
- **Media.** Audio and video through FFmpeg, with Media Source Extensions, which is enough for YouTube to play. The page's own screenshots show it playing and then stopped by YouTube forty seconds later, and says so.
- **Tests.** 106 pages under `tests/js`, 49 under `tests/paint`, 16 layout, 8 style, plus unit tests and the html5lib, css-parsing and WPT runs. The README lists the commands and the fact that the local corpus needs no network.

## What it cannot do, and says it cannot

The site keeps a "What Soie does not do yet" list on the front page, above the download, and TODO.md keeps a much longer one. Between them:

- no WebGL (`getContext('webgl')` is null), no IndexedDB, no WebSocket or EventSource;
- no `:hover` or `:focus` styles at all, no `@container` queries, no multi-column layout, no right to left text or `writing-mode`, no animated GIFs;
- no HSTS, and an https page may be redirected to http; HTTP logins are Basic only;
- no JavaScript inside iframes, and iframes are capped at 16 a page and three deep;
- no tabs in xsoie or wsoie (Toile has them); form controls are partial, with no multi-select list, no sliding range, no colour or date picker;
- CSS animations and transitions only partly run: the TODO names a box animated from `opacity: 0` that stays invisible;
- Google and YouTube may stop answering after a while, because their bot checks do not trust a JavaScript engine that is not SpiderMonkey or V8. The page puts this first in the list, which is the right order.

A list like this on a project's own front page is rarer than it should be, and it is the single most useful thing there for anyone deciding whether to try it.

## The engineering log, and what the audits found

The part of this project I would point someone at first is not the engine. It is `doc/DECISIONS.md`, about 4,000 lines described in its own header as "choices a fresh session could not guess from the code", newest at the end of each section, with a rule that a reversed decision is edited in place with the reason rather than left standing. That file is what makes a code base written this way reviewable by a stranger, and it is the difference between "an AI wrote a browser" and "an AI wrote a browser under a constraint list someone can audit".

It also records three security passes and a speed audit, and the passes found real things. From the outside audit by Grok in October 2026: a page could read local files through its own resources, and after the fix still navigate itself to `file://`, which the second pass caught. From the ASan and mutation-fuzzer pass: 2,000 nested divs ran the stack out, 80,000 nested elements took minutes to free, `putImageData()` converted numbers before taking the buffer's address and a page-supplied `valueOf` could free it, `getImageData()` through a context whose element a page had swapped returned heap memory, and `history.pushState()` took any URL, so a page could put `about:settings` in the address bar. From the third pass, 4,900 generated pages of hostile CSS: a memory error in `paint_borders()`, loops that never ended on absurd coordinates, and `flex: -1` taken as a grow factor. From a review of the shell and network code: a body labelled gzip that was neither gzip nor deflate pinned a fetch thread at 100 per cent, and a JSON response that echoed `<script>` ran it in the site's origin.

None of that is reassuring in the way a marketing page would want. It is reassuring in a better way: an engine that has had three hostile passes and wrote down what each one found is an engine whose author knows what is in it. The page's claim that the code was "reviewed before release by AI models other than the one that wrote the code" matches what the log records, and the log is specific about which defects came from where.

What is missing is the evidence itself. `GROK-AUDIT.md` is cited in the log and is not in the repository. The site survey of 8 December, the 55 canvas pages compared against Firefox and the fuzzer are all named with paths under `notes/`, and TODO.md says plainly that they are not in the tree. So the audits can be read about, not read.

## Where the page and the repository disagree

None of these is a lie, and all of them are the sort of gap a project this young accumulates. They are worth listing because the page is otherwise unusually straight, so the places it is not are informative.

1. **"Claude wrote the code"** against AUTHORS naming three assistants, one of which is a set of local models, and saying they wrote the documentation as well.
2. **"A second one by Claude Fable 5.1".** That model name appears only on the site's front page. The log describes the same audit as "another model" and never names it, so the specific version is not corroborated anywhere in the tree.
3. **"Written in a week"** against fifteen releases over seven weeks and the 4,800 lines of canvas added in 0.2.0.
4. **The WPT numbers**: 66% and 53% on the page, 61% and 46% in the test directory's README, dated 31 October.
5. **The manual** says "This manual describes Soie 0.1.11" while the release is 0.2.1, so it is two releases behind on the page and on doc.slitaz.org. 0.1.12 announced manuals in five languages, and the tree has six files; whether the translations are current is not something I checked.
6. **The audit and survey evidence** is referenced and absent, as above.
7. **The bug link** goes to maille.slitaz.org/tags/soie, and on 17 December that tag said "No thread yet." The real reports are in the general forum instead, for example a thread of 7 December about a modem-router login page rendering wrongly, solved by pankso in the thread.
8. **Two of the three comparison screenshots** are labelled Soie 0.1.2, which is honest labelling, and TODO.md says they should be retaken with the current version.

## Who is using it

Inside SliTaz it is real: it is the engine under Toile, the browser the distribution ships, and the release candidate of 4 December has a flavour built around xsoie. Outside SliTaz it is close to invisible. The GitHub mirror, created on 30 October, had 4 stars, 2 forks, no open issues and four contributors on 17 December. The submission to Hacker News around 5 December got 11 points and one comment, which was enthusiasm rather than use; a second submission on 17 December had one point and no comments. The forum's soie tag is empty.

That is not a criticism of the engine. A browser engine that appears, ships inside a twenty-year-old distribution and renders the modern web well enough to be the default there is already an unusual thing. But if you are weighing whether to depend on it, the honest reading of those numbers is that you would be one of the first people outside SliTaz to do so, and the bug reports would be yours to write.

## What to take from it

Four things worth copying, whichever side of the AI question you are on, and one thing to be careful about. These are my reading, not the project's claims.

- **The decision log as a first-class artifact.** Not a changelog, which says what changed, but a record of why, with the reversed decisions edited rather than left to rot. It is the thing that lets someone who did not write the code argue with it.
- **Naming the assistants.** AUTHORS says who wrote what, names the models, and states the review relationship in one sentence. It costs nothing and it makes every other claim on the page easier to trust.
- **The limits list on the front page.** Six specific failures, in the reader's terms, above the download.
- **Numbers that are re-measured at each release**, with the rounding recorded and the measuring script in the tree. The 13× memory figure is still the author's own, but you can see exactly how it was got.

The thing to be careful about is what a sample can be made to say. 66% of a hundred flexbox tests is a real measurement and a fair one, and it is also not "66% of flexbox works", because the hundred were chosen by an even spread rather than by what real pages use. The project knows this and says "a fixed subset". Anyone quoting the number without that sentence is quoting something the project did not claim. The same goes for a week: the interesting number is not how fast the first version appeared, it is the fifteen releases and three security passes that came after.

## What this note did not check

- **Whether it builds and passes its tests.** Nothing was compiled. Every "passes" above is the project's own report or a suite named in the tree, not a run of mine.
- **Speed and memory.** Not measured. The 13× figure is the author's, on one machine, on six pages.
- **The code itself.** I read the log, the changelog, the tests and the build files, not 64,548 lines of C. Nothing here is a code review and nothing here is a security audit.
- **Installation.** No SliTaz system was booted, so `spk-add xsoie`, the 2.5 MB installed size and the comparison with the 84 MB Firefox package are untested here.
- **The historical claims.** The timeline of Chrome, WebKitGTK, Firefox and the WebKit compiler requirement is cited on the page with links to the announcements; I did not open each one.
- **The translations** in six languages, and the manuals' accuracy against 0.2.1.
- **How it renders anything.** No page was loaded in it. The screenshot comparisons are the project's, and two of them are from 0.1.2.

## Sources

All read on 17 December 2026.

- [soie.slitaz.org](https://soie.slitaz.org/), the page itself, for the four headline numbers, the benchmark table, the timeline, the "what it does not do yet" list and the comparison screenshots.
- [The Mercurial repository at hg.slitaz.org/soie](https://hg.slitaz.org/soie/), its summary and log, for the 342 revisions, the tip changeset `85a7fbc` of 12 December 2026 and the release tags.
- [The GitHub mirror](https://github.com/SliTazOS/soie), cloned at `0cca51b`, for README.md, AUTHORS, `doc/CHANGELOG.md`, `doc/DECISIONS.md`, `doc/TODO.md`, `doc/soie.en.html`, `tools/loc.sh` (run: 64,548), `tools/browser-bench.sh`, `tests/wpt/README`, `tests/wpt/reftests.list`, `tests/wpt/run.sh` and `tests/html5lib-known`.
- [The GitHub API for that mirror](https://api.github.com/repos/SliTazOS/soie), for stars, forks, issues and contributors, and its [contributors endpoint](https://api.github.com/repos/SliTazOS/soie/contributors).
- [The releases feed](https://soie.slitaz.org/releases.atom), for the release dates and the changelog text.
- [The Soie manual](https://doc.slitaz.org/manuals/soie/soie.en.html), for what xsoie does and for the "describes Soie 0.1.11" line.
- [slitaz.org](https://www.slitaz.org/en/), for the distribution's own dates and for the xsoie flavour, and [the Toile page](https://lab.slitaz.org/toile/) for the browser built on the engine.
- [The forum's soie tag](https://maille.slitaz.org/tags/soie), empty on 17 December, and [thread 28](https://maille.slitaz.org/thread/28) of 7 December, a router login page rendering wrongly.
- [The Hacker News submission](https://news.ycombinator.com/item?id=50767072) of about 5 December, 11 points and one comment.
- [The SliTaz 5.1-RC1 announcement](https://maille.slitaz.org/thread/25) of 4 December 2026, for the release candidate that ships the browser.
