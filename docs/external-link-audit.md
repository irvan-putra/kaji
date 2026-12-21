# External link audit — source note

Audited 21 Dec 2026, 20:22–20:35 WIB; corrected and updated the same evening.
Published page: <https://vanipy.com/kaji/external-link-audit/>

Irvan asked at 20:21 WIB on 21 Dec 2026: "do let me know if i have external
links we haven't put in Kaji, past present future". This note is the method and
the raw counts behind the page.

## What was counted

- Messages: every message he sent, both channels, from the conversation record.
  7,189 WhatsApp messages (24 Oct 09:16 – 11 Dec 20:18 WIB) and 1,493 app-chat
  messages (11 Dec 20:11 – 21 Dec 20:21 WIB), 8,682 in all.
- Messages carrying at least one link: 404.
- Unique links after lowercasing the host, stripping trailing punctuation and a
  trailing slash, and dropping repeats: 447.
- Matched against: the 218 pages published in this repository when the audit
  ran, and all 82 public repositories on the account, cloned and searched in
  full. The Pages sites are built from those repositories, so they were searched
  as their sources.

The first version searched this repository and eight other repositories (buat,
skills, bakat, masak, bendang, daya, denyut, sapi) and counted everything else
as unrecorded. That is how it reported gotong's distributed-training research as
missing; he caught it at 20:35 WIB with "didn't we have gotong for that
distributed training?". He caught the second one himself too, the Span article,
which is in gotong's source list.

It also counted 11,119 WhatsApp "messages" by including the 3,930 reaction rows
in the same table, which cannot carry a link. The corrected count is 7,189
messages.

## Counts by category

| Category                                    | Links |
| ------------------------------------------- | ----- |
| His own pages, repositories and accounts    | 149   |
| Recorded in a Kaji page or a repository     | 182   |
| Event, booking and transactional            | 42    |
| Social and video                            | 35    |
| Kutai and Nusantara history sources (2 Dec) | 22    |
| Rapi's economics citations (25 Nov)         | 17    |
| Not recorded anywhere                       | 0     |

How the recorded count moved: 165 in the first pass; minus 4 the first pass
counted as recorded but which appear nowhere (Ax's write-up, sam2,
fg-data-profiling, the Span article); plus 10 that reading the 17 leftovers found
in a repository; plus 3 found by the wider search (Decoupled DiLoCo and
INTELLECT-2 in gotong, Endless Paper in bedah); plus 3 written up at his ask (the
AI-entryism page, the livestream section on the software-factory page, the Rex
note); plus 4 more written up the same evening (Ax, sam2 with fg-data-profiling,
and the katnis source on the pet-care page); plus the Span article, which was in
gotong's sources all along. 165 − 4 + 10 + 3 + 3 + 4 + 1 = 182.

## Nothing left unrecorded

Each link this audit once listed now has a page, a section, a line in a
repository, or a source line. The page names where for every one of them.

## Verified by exact URL

The repository match was first run as an automated pass over a pattern list, then
re-run by exact URL substring for every item on the shortlist. The automated pass
missed gotong's Span line; the exact search found it at `gotong/README.md:103`.
Each item and its match:

| Item                        | Recorded in                                           |
| --------------------------- | ----------------------------------------------------- |
| Decoupled DiLoCo            | `gotong/README.md:80`                                 |
| INTELLECT-2                 | `gotong/README.md:82`                                 |
| Span, space data centres    | `gotong/README.md:103`                                |
| Endless Paper               | `bedah/docs/research/diataxis-c4-endless-paper.md:49` |
| EdgePrompt DOI              | `tapak/README.md:13`, `semestanya/index.html:293`     |
| FitRAG DOI                  | `semestanya/index.html:294`                           |
| Ax write-up                 | `kaji/site/ax/` (new), list entry keeps ax.dev        |
| sam2, fg-data-profiling     | `kaji/site/sam2-and-fg-data-profiling/` (new)         |
| katnis.my.id                | `kaji/site/diy-ai-pet-care/` (new source line)        |
| Rex                         | `kaji/site/rex/` (new)                                |
| AI-entryism video           | `kaji/site/ai-entryism/` (new)                        |
| Software-factory livestream | `kaji/site/software-factory/` (new section)           |

The ten links the shortlist work found in a repository were re-checked the same
way: careers.scopely in `bakat/postings.json:141`, the chocolate chart in
`masak/docs/chocolate-chart.md:104`, mcpmarket in `skills/anime/index.html:59`,
cherrypy, manim-slides, scientific-python, rclpy and pyexcel in
`buat/python/index.html`, redblobgames in `bendang/tools/link_record.json:342`,
and hft.md in `skills/buffett/index.html:74`.

## Links fetched (4)

- <https://www.superlogical.com/rex> — Rex, a terminal for macOS, iOS, Windows,
  Linux and FreeBSD.
- <https://www.endlesspaper.app> — Endless Paper, an infinite-canvas handwriting
  app.
- <https://www.primeintellect.ai/blog/intellect-2> — INTELLECT-2, 32B
  distributed RL training, April 2025.
- <https://doi.org/10.1145/3701716.3717810> and
  <https://doi.org/10.1109/SSE72781.2026.00022> — both refused automated
  fetching. They are his own papers, EdgePrompt and FitRAG, and are recorded in
  tapak and semestanya; they did not need fetching.

No other site was contacted. Re-reading other people's pages is only done when
the answer decides something (his rule, 10 Dec 2026).

## Limits stated on the page

- The record starts 24 Oct 2026; earlier links are outside it.
- Matching by URL or distinctive name can count a page that discusses a link
  without citing it, and can miss a link cited only in a footnote.
- The counts are links, not ideas.

## State

Published as the page above on 21 Dec 2026, corrected and updated the same
evening after a second pass over all 82 repositories and after the notes he
asked for that evening were written.
