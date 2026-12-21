# External link audit — source note

Audited 21 Dec 2026, 20:22–20:35 WIB; corrected, re-derived and updated the
same evening. Published page: <https://vanipy.com/kaji/external-link-audit/>

Irvan asked at 20:21 WIB: "do let me know if i have external links we haven't
put in Kaji, past present future".

## What was counted

- 7,189 WhatsApp messages (24 Oct – 11 Dec 2026) and 1,493 app-chat messages
  (11 Dec – 21 Dec 20:21), 8,682 in all. The first version said 11,119 WhatsApp
  messages by counting 3,930 reaction rows, which carry no link.
- 404 messages carry a link; 447 unique links after stripping punctuation, a
  trailing slash and repeats.
- Matched against the 218 pages published here when the audit ran, and all 82
  public repositories, cloned and searched in full.

## How each bucket was counted

One rule per row, applied in this order; the first match wins. Each link was
searched as a single exact string, not through a bulk pattern list.

1. **Own, 135.** Host is vanipy.com or files.instinct.com; github.com under
   irvan-putra, the buat-club organisation or the python-docs-id fork; or one of
   his own surfaces elsewhere (i.delta.chat invites, claude.ai artifacts, the
   naung docs, the Build Club brand kit, chatgpt plugins, canva designs).
2. **Event, booking and transactional, 48.** Named hosts: luma,
   maps.app.goo.gl, t.me, iise-expo, gdg.community.dev, aiupgrade.live,
   oni.lio.id, docs.google.com, upwork, the bank API docs, meetup, zoom, tiptip,
   iosda, lablab, city-lead-hub, chat.whatsapp.com, drive.google.com, flywire,
   recharge.
3. **Social and video, 40.** youtube.com, youtu.be, instagram.com, x.com,
   threads.com, linkedin.com, lnkd.in.
4. **Kutai and Nusantara, 28.** Sent on 2 Dec 2026, the day the research table
   arrived.
5. **Rapi's economics citations, 26.** Sent on 24 or 25 Nov 2026, or hosted at
   files.rapi.work, ojk.go.id, bps, phei or bri.
6. **Recorded, 166.** What none of the above caught, and whose exact URL appears
   in a page here or in a repository (158), or whose distinctive name is on a
   named page (8: Jev, the C4 image, Synthesia, inkling-2-mini, Midtrans, the
   poteto talk, freellmapi, strata).
7. **Not recorded, 4.** arxiv 2605.29359, gnoviawan/troupe, the Stack Overflow
   JSON question, GNU Taler.

Total 447.

The URL search strips the scheme, a leading `www.`, the query string and
a trailing slash, then looks for the rest as one exact string with `rg -F`. The
first version instead used one large pattern list, which contained one-character
entries from path segments; in a fixed-string multi-pattern search the leftmost
match wins, so those single letters matched first and long URLs never did. That
is why gotong's Span line was reported missing when it is at
`gotong/README.md:103`.

## Numbers that changed

- The first version's own counts (149 / 182 / 42 / 35 / 22 / 17) could not be
  reproduced from any rule and are replaced, not adjusted. The 149 in particular
  does not follow from the hosts it claimed to cover; the rule above produces 135.
- The shortlist is now four links, not zero. The earlier "nothing is left
  unrecorded" rested on a count that could not be reproduced.
- Every item the page calls recorded is named with its repository and line in
  the section below.

## Where each shortlist item is recorded

| Item                        | Recorded in                                              |
| --------------------------- | -------------------------------------------------------- |
| Decoupled DiLoCo            | `gotong/README.md:80`                                    |
| INTELLECT-2                 | `gotong/README.md:82`                                    |
| Span, space data centres    | `gotong/README.md:103`                                   |
| Endless Paper               | `bedah/docs/research/diataxis-c4-endless-paper.md:49,82` |
| EdgePrompt DOI              | `tapak/README.md:13`, `semestanya/index.html:293`        |
| FitRAG DOI                  | `semestanya/index.html:294`, IEEE document 11664928      |
| Ax write-up                 | `site/ax/` (new), list entry keeps ax.dev                |
| sam2, fg-data-profiling     | `site/sam2-and-fg-data-profiling/` (new)                 |
| katnis.my.id                | `site/diy-ai-pet-care/` (new source line)                |
| Rex                         | `site/rex/` (new)                                        |
| AI-entryism video           | `site/ai-entryism/` (new)                                |
| Software-factory livestream | `site/software-factory/` (new section)                   |

The ten the shortlist work had found: `bakat/postings.json:141`,
`masak/docs/chocolate-chart.md:104`, `skills/anime/index.html:59`,
`buat/python/index.html` (cherrypy, manim-slides, scientific-python, rclpy,
pyexcel), `bendang/tools/link_record.json:342`, `skills/buffett/index.html:74`.

## Links fetched (4)

Rex, Endless Paper, INTELLECT-2, and the two DOIs, which refused. No other site
was contacted; re-reading other people's pages is only done when the answer
decides something (his rule, 10 Dec 2026).

## Limits

- The record starts 24 Oct 2026.
- The own bucket is 135 by the rule above; the first version's 149 could not be
  reproduced.
- Matching by URL can count a page that discusses a link without citing it, and
  the eight name matches were read by hand.
- Counts are links, not ideas.

## State

Published 21 Dec 2026, corrected and re-derived the same evening.
