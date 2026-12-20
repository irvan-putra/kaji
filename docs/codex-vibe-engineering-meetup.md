# The Codex meetup on vibe engineering, summarised from its own captions

Sources: the event page on Luma (<https://luma.com/e8k42d81>), the recording on YouTube (<https://www.youtube.com/watch?v=-JtyPowKVcI>), and that recording's auto-generated Indonesian captions, pulled on 20 December 2026 at 10:04 WIB. Irvan sent the recording on 19 December 2026.

Page: <https://vanipy.com/kaji/codex-vibe-engineering-meetup/>

## What changed on 20 December

The page was written on the evening of 19 December as a record of the event only, because the recording had no transcript and writing a summary of a talk nobody had heard would have been invention. YouTube generated an Indonesian auto-caption track overnight. The page now carries the real summary, written from that transcript, and the "no transcript" callout is replaced by one that says the transcript is machine-made and that names and numbers in auto-captions are the least reliable part.

## The transcript, as evidence

791 caption segments over 102 minutes, in Indonesian, pulled through the recording's own transcript panel. It is not a translation and the page does not pretend to be one: the summary is in English, keeps the speaker's hedges, and drops product and people names where the captions garbled them. Every claim on the page carries a timestamp into the recording so a reader can check it.

## The talk's shape

Doni Rubiagatra, a partner at Zero One Group, framed the hour as a reflection rather than a workflow demo, and said he has not hand-written code for about a year and a half. His question was "If Codex writes the code, what does the engineer do?", and his answer is that the engineer supplies the problem broken down, the constraints, and the evidence that the result is right.

The evidence he brought:

- A client mobile app of about 60,000 lines of Flutter translated to Kotlin Multiplatform and Compose Multiplatform, 95% or more holding up to handover, which he attributes to the codebase's existing integration-to-end-to-end tests rather than to the model.
- An Angular to React migration behind iframes, about 700 to 1,000 test cases per release, not reviewed line by line.
- A table-tennis scorecard with a game-ending bug at 11-10, used to show spec-first work: write the spec, stop at the first failing case.

His ladder of checks is linters, then tests, then property-based testing (fast-check, Hypothesis), then formal verification (TLA+ and its model checker) only for payments, ledgers, message queues and other things where a bug costs a lot. He says it is slow and that applying it everywhere is a pose.

## What the page deliberately leaves out

- Any claim about what the speaker thinks beyond what the transcript records, including on next year's prices and on what AI will be able to do.
- Names that the auto-captions garbled. The page describes the thing instead of guessing at a person or a product.
- A transcript dump. The captions are his words with machine errors; the page is a summary and the recording is the source.

## Relation to the existing page

It stays its own page rather than an extension of <https://vanipy.com/kaji/software-factory/>, which is a link note on Lauren Tan's post: her seven groups of deterministic techniques, her plugins, and a trial of them. This page links that one as background, since it is the same argument with different evidence.

## Checks

`check_size` with the page's own budget row, `check_section_permalinks`, `check_descriptions`, `check_titles`, `check_links`, prettier, markdownlint, html-validate and the accessibility audit all pass on the applied patch.
