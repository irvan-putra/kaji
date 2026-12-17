# Nordstjernen: a browser built by agents

Markdown copy of <https://vanipy.com/kaji/nordstjernen/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 17 Dec 2026

Nordstjernen Sol is an independent web browser in C by Andreas Røsdal, started in June 2026 and at 1.0.57 by the middle of December. It parses HTML and CSS with its own parsers, runs JavaScript on a forked QuickJS, paints with Cairo and Pango, and ships on the Microsoft Store, Google Play, npm and PyPI. The project's own site says it is written largely by AI coding agents, Claude and Codex. This note reads the site, then the repository behind it, and checks the numbers each leans on: 317,000 lines, a full run of the Web Platform Tests, 145 spec rows, and the disclosure itself. **Checked 17 Dec 2026.**

**Proven vs not.** Read for this note: the site's front page, specifications page, news page and the "Innovations" article; the GitHub API for stars, releases, contributors, workflows and sibling repositories; the full repository cloned at `bdea147c`, 6,045 commits on main and 58 tags; README.md, NORDSTJERNEN.md, CLAUDE.md, AGENTS.md, Changelog.md, License.md, Direction.md and the compatibility, architecture and security documents in `docs/`; the workflows; and the git history, counted. Not done: nothing was built, the WPT and test262 suites were not run, no security review was made, the 317,000 lines were not read, nothing was installed from any of the five distribution channels, and the three sibling browsers were read only through their specifications page. Everything below is as it stood on 17 December 2026.

## What it is, in plain words

A browser engine is the part that turns a web page into pixels, and Nordstjernen has its own. The pieces, as the tree lays them out:

| Piece                          | What it is                                                                                                                                                                                             |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| the engine, `src/*.c`          | HTML parsing, the CSS cascade and selectors, layout, paint with Cairo and Pango, the DOM, canvas, media and the web platform bindings. About 300,000 lines of C once the vendored forks are taken out. |
| `nordstjernen-renderer`        | one process per tab, and a new one when a tab navigates to another site, painting into shared memory that the shell blits and forwarding input over an HTTP and JSON protocol.                         |
| the GTK 4 shell, `src/gtk`     | windows, tabs, the address bar, settings, bookmarks, downloads, the developer tools and the task manager. It links the engine only as a fallback for old GTK, so a page cannot take the window down.   |
| `src/html5_rs`, `src/url_rs`   | the HTML5 tokeniser and tree builder and the WHATWG URL parser, in safe Rust, in the tree since 1.0.47. About 8,400 hand-written lines once the generated tables are excluded.                         |
| `src/quickjs-bellard`          | Fabrice Bellard's interpreter, forked and hardened, with `Temporal` and `Intl` and no ICU. No JIT anywhere, in the JavaScript engine or the WebAssembly one.                                           |
| Northstar, Southstar, Weststar | three sibling browsers in their own repositories: the GPL-only one-process edition, the same browser rewritten in Rust, and Northstar on SDL.                                                          |

Licence: dual, GPL 3 or later or the Nordstjernen Source Licence 1.0, which allows use, modification and redistribution for any purpose except shipping it as a competing browser, and turns each release into MIT after ten years. GitHub reads that combination as "Other".

The history starts on 15 June 2026 with a commit called "In the beginning there was Nordstjernen" that added 1,053 files and 1.1 million lines, the vendored libraries included. Whatever came before that is not in the repository. What is in it now is 6,045 commits on main, 58 tags from 1.0.0 to 1.0.57, and a release every three or four days through December: 1.0.52 on 28 November, 1.0.55 on 6 December, 1.0.56 on 10 December, 1.0.57 on 13 December.

It is not a demo. There are Windows, macOS and Linux packages on the releases page, a Microsoft Store listing for Sol and two more for its siblings, a Play Store listing, an npm package, a PyPI package, an openSUSE Build Service package and a Maven artifact, and the last push to main passed the Linux, Windows, macOS and Android builds.

The reason it exists is written down in `docs/Direction.md`, which is unusual, and worth reading before the README. It is for "people who need to know what their browser is doing", and it commits to four things: an engine one person can read, a process boundary you can watch on a socket, capabilities a site has to be granted, and no telemetry. That document also asks the question the rest of this note circles, which is why not one of the many generated browsers.

## Who makes it

Andreas Røsdal, named as the copyright holder throughout, with 3,774 of the 6,045 commits on main. The README says only this about the team: "Nordstjernen is developed by a team located in Norway, Poland and Spain."

The contributor list on the repository page has eight entries, and they cover about 4,900 of the 6,045 commits:

| Contributor         | Commits | What they are                                                                           |
| ------------------- | ------- | --------------------------------------------------------------------------------------- |
| andreasrosdal       | 3,774   | the maintainer                                                                          |
| claude              | 394     | commits authored as Claude <noreply@anthropic.com>, plus 1,146 with a co-author trailer |
| yagcioglutoprak     | 358     | outside contributor, layout and CSS work                                                |
| kassvl              | 316     | outside contributor, WebSocket, XML documents, editing commands, flex and fontconfig    |
| Tunaycel            | 53      | outside contributor, a run of security pull requests in December                        |
| christoffer-haglund | 7       | one small patch                                                                         |
| two bots            | 4       | dependabot and github-actions                                                           |
| Nordstjernen        | 1,131   | not in the list at all: see below                                                       |

The remaining 1,131 commits are authored as "Nordstjernen <noreply@nordstjernen.org>", an identity on the project's own domain that GitHub maps to no account and that carries no Claude trailer. They are ordinary feature commits and merges, not a bot's housekeeping, and nothing in the repository says who or what writes them.

The outside contributors are real and current. On the day I read it, three of the four most recent pull requests came from kassvl and one from Tunaycel, and December's security fixes are theirs: same-origin credentials across redirects, EventSource, anonymous canvas images, a header injection in declarativeNetRequest, a public-key leak in WebCrypto. That is a working small project, not a solo dump with a contributor list.

## The AI question, and where the project answers it

Irvan asked this about Soie an hour before he sent this repository, so it is worth doing properly. Nordstjernen answers it, more directly than most projects do, and not where a casual reader looks.

**What the project says.** The front page links to an article called "Innovations in the Nordstjernen web browser". One section of it is headed "Built clean-room by AI agents" and says, in the project's own words, that Nordstjernen is "a browser written largely by AI coding agents, Claude and Codex, working in long autonomous sessions against a human-defined product vision and a strict set of operating constraints". The same article describes the method: agent sessions that "default to acting rather than asking", diagnose, fix, build, smoke-test, commit and push, with a human steering direction rather than approving each step, and cross-platform CI as the sanity net.

The tree says the same thing in four more places. `CLAUDE.md` is titled "Nordstjernen, Claude operating guide" and sets the house style: no comments beyond one header line per file, cut scope not corners, update the changelog. `AGENTS.md` is the same guide for Codex. `docs/README.md` calls them "the AI working rules ... (Claude) and (Codex)". `.claude/settings.json` is committed. And the build has a `-Dprofile=claude` option, documented in the changelog as "a development build profile for Claude's cloud containers (Ubuntu 24.04)".

**What the history says.** Of the 6,045 commits on main, 1,567 carry an AI signal: 26 per cent. 394 are authored by Claude. 1,146 carry a co-author trailer naming a model, Claude Opus 5.5 in 635 of them, Fable 5.2 in 328, Fable 5.1 in 171, Opus 4.8 in 12. 258 commits name a `claude/...` branch in their subject. GitHub's own contributor list puts claude third, behind the maintainer and ahead of every human.

**Where it is not said.** The README never mentions AI. The development plan never mentions it. The front page never mentions it. The only statement about who makes the browser on either is the team of three countries. So the disclosure exists, it is specific, it names both agents and it describes the working method, and it lives one click from the front page in an article, plus every commit trailer. That is more than Soie's AUTHORS line in one sense, because it explains the method, and less in another, because it is not on the page you land on.

**And the article has aged.** It says the engine is "roughly 127,000 lines of C plus a thin C++/Qt shell". The tree is 317,000 lines of C with a GTK 4 shell, and there is no Qt in it. It records 136 spec rows fully implemented, 27 partial and 4 absent "as of mid-2026", where the current documents say 145, 31 and 0. It describes "a local-only AI start page" that chats with a model through llama.cpp, and the changelog records that the llama.cpp integration was removed. The section that discloses the method is the most useful thing on the site, and the numbers around it belong to an earlier version of the project.

**The short version.** A reader who checks gets the truth in two clicks and in every commit. A reader who reads only the README and the front page gets a team in three countries and no mention of the agents. Which of those counts as the disclosure is a judgement, and it is the same judgement Soie invites, answered differently: Soie names the assistants in AUTHORS and on the page, Nordstjernen names them in an article, in its working files and in 1,146 trailers.

## The numbers, checked

The README's claims can be checked from the tree, which is not true of most project pages. Here is each one against what is in the repository.

| Claim                                                                                                                                                           | What the tree says                                                                                                                                                                                                                                                           |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| about 317,000 lines of project C and headers                                                                                                                    | `src/*.c` and `src/*.h` come to 323,011 once the forked QuickJS (199,899) and the forked Pango (52,877) are taken out, which is the exclusion the README states. Holds.                                                                                                      |
| about 294,000 for the engine without the GTK shell                                                                                                              | 296,191 without `src/gtk` and the audio helper. Holds.                                                                                                                                                                                                                       |
| about 9,000 lines of Rust for the HTML and URL parsers, generated tables excluded                                                                               | 14,387 in the two directories, and 8,371 after the named character references (2,248) and the IDNA and NFC tables (3,768), both generated by scripts that are in `scripts/`. Holds as written.                                                                               |
| 145 spec rows fully implemented, 31 partial, 0 absent, December 2026                                                                                            | The tables in the same file carry 159 implemented rows, 31 partial and 6 absent by design. The sentence above them says 145, 31, 0 and 6. The site says 141, 31, 0. Partial and by-design agree everywhere; the implemented count does not.                                  |
| wpt.fyi-style score 36,508 (49.4 %), 1,661,183 of 2,176,288 subtests (76.3 %, 55.0 % without `encoding/`), 14,996 of 29,932 reftests, 2,144 of 2,204 crashtests | Every figure matches `docs/wpt-full-report-2026-12-10.md` line for line, and that report names the browser snapshot, the WPT commit, the exact command, the 7 h 29 min wall clock, and says no expectations file was used. Holds, and the evidence is better than the claim. |
| test262: 53,003 of 53,021, 18 known failures                                                                                                                    | The arithmetic is consistent and a changelog entry says the row reports Bellard's QuickJS at the revision upstream pins, not the fork's own run. Not run here.                                                                                                               |
| current release 1.0.57, December 2026                                                                                                                           | `meson.build` says 1.0.58-dev, the tag 1.0.57 is from 13 December, the site says 1.0.56, npm says 1.0.55, PyPI says 1.0.57. The repository is current; the channels are not.                                                                                                 |

One number the README does not give: the whole suite, 73,879 tests, took 7 h 29 min on ten browsers on a Windows 11 build, with 3,810 tests rerun afterwards by three workers. That is a real measurement of a real thing, and it is the most credible artifact in the project.

## What it actually does

The feature list is long enough to be its own document, so here is what it amounts to, and the parts that matter if you are deciding whether to take it seriously.

- **Standards, measured against the spec text.** `docs/HTML-compatibility.md` walks WHATWG HTML sections 1 to 16 row by row with a status per row, and separates "absent" from "absent by design". `docs/CSS-compatibility.md` does the same for CSS. Whatever is wrong with the tally, the artifact is the part worth copying.
- **The web platform, mostly present.** Shadow DOM and custom elements, import maps, the Popover API, the observer APIs, Canvas 2D with OffscreenCanvas in workers, WebCrypto over OpenSSL, IndexedDB over SQLite, Service Workers, Streams, WebSocket, EventSource, Web Animations, same-document View Transitions, Trusted Types and Speculation Rules.
- **Media.** MP4 through the system decoder, WebM and Ogg through FFmpeg's libav, MPEG-1 decoded in-tree, MSE with HLS and DASH, WebVTT captions. The screenshot in the README is the browser playing a YouTube video: I opened it, and it is a full YouTube watch page with the player, the playlist sidebar and the page's own chrome, in Norwegian.
- **Extensions.** WebExtensions, Manifest V2 and V3, including declarativeNetRequest, enough to install uBlock Origin Lite from the Plug-ins page.
- **Automation.** `--headless` with dump modes for text, DOM, layout, PNG and PDF; `--webdriver` for the W3C protocol; and `--mcp`, a loopback-only, token-authenticated MCP server so a local agent can drive the browser window.
- **Sandboxing.** seccomp and Landlock on Linux, a Seatbelt profile on macOS, process mitigation policies on Windows, no JIT in either engine, a 4 GB heap cage with guard regions and 32-bit offsets. December's changelog stopped the browser refusing to start on a kernel without Landlock, and warns on the start page instead.
- **The refusals.** No telemetry and no update pings, third-party cookies blocked by default, tracking parameters stripped, Do Not Track opt-in, Safe Browsing by 4-byte hash prefix only.

The most useful paragraph in the README is the one that admits the stubs: "Some interfaces exist only so that feature checks pass and do nothing yet: WebRTC, Notifications, Geolocation, Gamepad and `getDisplayMedia()` among them, and Web Locks grants every lock at once." A browser that tells you which of its interfaces are cardboard is a browser you can plan around.

What it does not have is written down too: non-goals in the development plan that "won't change" (WebRTC, DRM, JIT, plugins, sync, accounts, telemetry) and a not-yet list in the README (`style()` container queries, orthogonal flows, ruby layout, `clip-path: path()`, floats wrapping around `shape-outside`).

## Where the page and the tree disagree

None of these is a lie, and all of them are the kind of gap a six-month project accumulates. They are worth listing because the documentation is otherwise unusually straight, so the places it is not are informative.

1. **The spec-row count is three numbers.** 159 implemented rows in the tables, 145 in the sentence above them, 141 on the site. Partial (31) and by-design (6) agree everywhere, so the drift is in the implemented count alone.
2. **The innovations article** describes a Qt shell, 127,000 lines, 136 spec rows and a llama.cpp start page. None of those is true of the current tree, and the llama.cpp integration has been removed.
3. **Versions.** The repository is at 1.0.57, the site at 1.0.56, npm at 1.0.55, PyPI and the releases page at 1.0.57. The Play Store listing was last updated on 10 December, which is 1.0.56.
4. **Two different standards numbers on two surfaces.** The site quotes 91.5 per cent of `html/`, `dom/` and `url/` subtests and 73.2 per cent of `css/`, from October. The README quotes the whole suite in December: 76.3 per cent of subtests and a 49.4 per cent wpt.fyi score. Both are labelled and neither is wrong, and a reader who compares them will conclude that one of them is.
5. **"No automated test suite"** is a principle in the development plan, next to a nightly job that runs all 73,879 WPT tests, 13 checked-in layout baselines under `data/baseline`, and four platforms built on every push. What the principle means is that there are no unit tests of the project's own, which is a more interesting statement and is not the one it makes.
6. **"No upstream browser code"** is true of browser engines and not of libraries: the tree vendors a QuickJS fork, a Pango fork, Wuffs, WAMR, libcurl, FFmpeg, PDF.js and wgpu-native, and the README lists them all. The claim is precise if you read "browser code" as "engine".
7. **The licence** reads as "Other" on GitHub because it is GPL-3.0-or-later or a source-available licence at the user's option, with a ten-year path to MIT.

## Who is using it

Small, and real. 252 stars, 13 forks, 4 watchers, 2 open issues and 8 contributors on 17 December. The GitHub release assets have been downloaded 4,398 times in total, 127 of them for 1.0.57. The Play Store listing says 100+ installs. npm and PyPI are newer and smaller: the npm package was published on 26 October and last updated on 6 December at 1.0.55, and PyPI carries 15 releases and is current at 1.0.57.

The activity is not in doubt. The last push to main was at 09:07 UTC on 17 December, four workflows were green on it, and the issues list for the previous two days is a run of closed pull requests from kassvl, Tunaycel and the maintainer. What is small is the audience. 4,398 downloads across six months for a browser with a Store listing and a Play listing is a project being built in public, not one being adopted.

That matters for the auditability claim in a way worth saying plainly. 317,000 lines is small next to Chromium and it is not small for one person's evening. "Small enough for one person to read and audit" is a claim about size, not a claim that anyone has read it, and the same is true of the sandbox: seccomp, Landlock and Seatbelt are in the code and I did not audit them.

## What to take from it

Four things worth copying, and one to be careful about. These are my reading, not the project's claims.

- **The spec-row map.** A section-by-section table of the HTML standard with a status per row and a legend that separates "absent" from "absent by design" is the most useful conformance document I have seen from a project this size. The count needs recomputing from the tables; the shape is right.
- **The WPT report as an artifact.** Snapshot, upstream commit, exact command, wall clock, no expectations file, and the previous run beside it for a test-for-test comparison. Anyone can reproduce it or dispute it, and that is the point.
- **Printing the stubs.** "Some interfaces exist only so that feature checks pass and do nothing yet" is the sentence that makes the rest of the feature list readable.
- **Non-goals as promises.** "Won't change" is a stronger and more useful statement than a roadmap, because it tells you what not to wait for.
- **The disclosure, moved to where people look.** The project has the right sentence in the wrong document. It belongs in the README's first paragraph and on the front page, next to the team of three countries, not only in an article whose numbers are a version behind.

The thing to be careful about is the same one as with Soie, and sharper. 49.4 per cent is a wpt.fyi-style score over the whole suite, including tests for features the project has declared non-goals; 91.5 per cent is a subset of three directories. Neither is "half the web works". And a 317,000-line browser six months after its first commit, with three siblings beside it, is a demonstration of a development method as much as it is a browser. The method is the interesting claim, the project states it once, and the repository shows it in every commit trailer.

## What this note did not check

- **Whether it builds, runs or passes anything.** Nothing was compiled. Every "passes" above is the project's own report or a document in the tree.
- **The WPT and test262 suites.** Not run, so the 49.4 per cent and the 18 test262 failures are the project's numbers.
- **The code.** Targeted searches for the sandbox, the parsers and the line counts, not 317,000 lines, and no security review of my own.
- **Installation.** No package was installed from any of the five channels; the download and install counts are GitHub's and Google's own.
- **The siblings.** Northstar, Southstar and Weststar were read only through the specifications page and the organisation listing.
- **The team.** "Norway, Poland and Spain" was not checked against anything, and the 1,131 commits under the project's own identity were not attributed to a person.
- **The speed and memory claims** in the changelog, and the 13 times less memory style comparisons elsewhere in the family. Not measured.

## Sources

All read on 17 December 2026.

- [nordstjernen.org](https://nordstjernen.org/), the front page, for version 1.0.56, the 141 spec rows, the 315,000 lines, the October test percentages and the link to the article.
- [Innovations in the Nordstjernen web browser](https://nordstjernen.org/innovations-in-nordstjernen-web-browser.html), for the section on AI agents, the Qt shell, the 127,000 lines and the llama.cpp start page.
- [Specifications](https://nordstjernen.org/specs.html) and [News](https://nordstjernen.org/news.html), for the four browsers, their line counts and their release dates.
- [The repository](https://github.com/nordstjernen-web/nordstjernen-sol-browser), for README.md, NORDSTJERNEN.md, CLAUDE.md, AGENTS.md, Changelog.md, License.md, `docs/Direction.md`, `docs/HTML-compatibility.md`, `docs/wpt-full-report-2026-12-10.md` and `docs/Software-Architecture.md`.
- [The GitHub API](https://api.github.com/repos/nordstjernen-web/nordstjernen-sol-browser) for the repository, its releases, contributors, workflows and the [organisation's repositories](https://api.github.com/orgs/nordstjernen-web/repos).
- The clone at `bdea147c`, for the 6,045 commits, the 58 tags, the line counts, the co-author trailers and the per-identity commit counts.
- [npm](https://www.npmjs.com/package/nordstjernen-browser) and [PyPI](https://pypi.org/project/nordstjernen-browser/) for the packaged versions.
- [The Play Store listing](https://play.google.com/store/apps/details?id=org.nordstjernen.WebBrowser) and [the Microsoft Store listing](https://apps.microsoft.com/detail/9nw8t7w5z4pl) for Sol, for the install count and the last update date.
