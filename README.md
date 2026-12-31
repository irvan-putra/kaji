# kaji

Research notes from building personal software, written up so they are useful beyond the project they started in.

Each note states when its facts were checked, links the official pages it relied on, and separates what is verified from what is still a proposal. Free tiers, platform rules and fees change without notice, so treat the check dates as part of the content.

The planned pages are in the [Roadmap](#roadmap): one line per item, each pointing at its issue.

## What is in this repository

- `docs/`: the source notes in Markdown, for the pages that have one. Some notes never became a page; some pages have no source note.
- `site/`: the published pages, one directory each, served at <https://vanipy.com/kaji/>. `site/apk/`, `site/web/` and `site/honesty/` are generated from `gallery/*.json`.
- `gallery/` and `tools/`: the JSON behind those generated pages, and the scripts that build them, check section permalinks and sync app cards from releases.
- `examples/`: standalone source examples that belong to no project. One conflict-resolution concept today; its screens are invented, not built UI.

Pages that belong to a project live in that project's own repo, and a kaji page carries no material about another project, not even a section on what that project could take from it: the recipe boxes and the Indomie card are in [masak](https://vanipy.com/masak/), and the Tumbuh workshop landing-page copy, illustration included, is in [tumbuh](https://vanipy.com/tumbuh/workshop-proposal/), where its controls stay disabled. The game's notes are in [bendang](https://vanipy.com/bendang/notes/): the historitory page moved there on 21 Dec 2026, address and all, because its last section was about what bendang could take from it.

## Roadmap

Planned pages, one line per item, each pointing at its issue.

- **A page for the colleague who is afraid.** Starts from "this might take my job", names what is true today with the date it was checked, separates what is known from what is speculation, and links the existing AI notes rather than restating them. From the [nine hopes](https://vanipy.com/kaji/nine-hopes/#curiosity-about-ai-instead-of-fear) page. Issue #34.
- **A devlog: what moved this week, what did not, what is next.** One page of dated weekly entries, each linking the issues and commits it is about, with where it lives still open: here, or one entry per project. From the [nine hopes](https://vanipy.com/kaji/nine-hopes/#show-the-work-while-it-is-unfinished) page. Issue #35.
- **The checks are red.** The format and page checks have failed on every head since ad825f61 (#25), and the Python step and the coverage gate fail on main (#44).
- **Pages still to write.** A page for the colleague who is afraid, starting from "this might take my job" (#34); a devlog of what moved this week, what did not and what is next (#35); the semat plan page for the 16:29 direction (#53).
- **How a page is made.** The 61-character ceiling on a page title, written down where a page author will read it (#46).
- **The release sync.** Scheduled six-hourly, but the scheduler here delivers about daily (#48).

## Checks

`npm ci` installs the Node tools, `pip install -r requirements-dev.txt` the Python ones, and `npm run check` runs every check there is, in the order `tools/check_groups.json` lists them:

- **files** - `format`, `lint`, `html`, `css`, `markdown`, `python`, `yaml`, `permalinks`, `descriptions`: the source, checked file type by file type.
- **python** - `types`, `test`: `tools/*.py` and `tests/` under pyright, then the tests under coverage, which fails below 100%.
- **page** - `titles`, `links`, `a11y`: the pages as they ship. Every page has a title; every local link and fragment resolves (external links are counted and left alone); and axe-core, in headless Chrome, reads each page for what a screen reader would miss, in the same pass that fails a page whose own script throws while it loads.

A page's `<title>` has 61 characters to work with, not 70. html-validate's `long-title` rule allows 70 characters of the element's raw text, which counts the newlines and indentation once the element is broken across lines, and Prettier breaks the element onto three lines once the whole line passes 80 characters; with the four-space indent and the tags themselves, 61 characters is what passes both. Every page here sits at or under 61 for that reason, and a title written longer fails `html` before it ever reaches a reader.

CI runs the three groups as three jobs in **Code checks**; **Check section permalinks** rebuilds the generated pages and fails if the committed ones are stale, then confirms every section heading carries its copy-permalink button; **sync cards from releases** refreshes the app cards every six hours and deploys.

## Research index illustration

![An open blank notebook with blank index cards and tags on a desk.](docs/assets/illustrations/research-index-notebook.jpg)

_Generated illustration for the public research index, not a research record._

This repo also includes illustrations alongside the Android-update, application-ID, zero-cash, and conflict-resolution research notes. They are explicitly labeled as illustrations, not product screenshots or measured evidence.

## Notes

The full list of notes is the site index, newest first and dated from the commit that added each page: <https://vanipy.com/kaji/>. This file does not keep a second copy of it.

Below that dated list the index also carries the source notes that only exist as Markdown in `docs/`, and points at the bendang site for the notes that belong there.

## AI product insights

[41 public product-feedback summaries](https://vanipy.com/kaji/ai-product-insights/) with [sanitized Markdown notes](docs/ai-product-insights.md). Requests and observations, not a roadmap; personal details and private tracking links excluded.

---

Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

## Licence

Code: AGPL-3.0, Copyright (c) 2026 Irvan Putra, in [LICENSE](LICENSE).
