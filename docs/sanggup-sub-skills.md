# Sanggup's sub-skills: three ways to model them

Markdown copy of <https://vanipy.com/kaji/sanggup-sub-skills/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Review · 13 Dec 2026

**Short version.** Merging Public speaking and Presentation kept every stage, and it put the slides behind the talk, because a stage opens only when every earlier stage in its path is done. Irvan does not accept that gate. Three shapes for sub-skills are compared, and the finding is that the gate is an unlocking rule, not a grouping problem: **A** (children of one tile, each with its own progress) and **B** (a second level of the grid) both remove it but bring back the chooser he rejected in November, and **C** (tags with no separate progress) removes nothing. **D**, tags plus per-tag unlocking, is the recommendation: one field in `data.js`, one function in `app.js`, one tile, two independent sequences. Read from `data.js` and `app.js` at `e06b292`, 13 December 2026: 25 tracks, 305 stages, Speaking at 12.

## Why this came up

Sanggup has one unlocking rule, in `stageState()`: a stage is open when `track.stages.slice(0, idx).every((s) => state.done[s.id])`. Nothing in the data can say "this stage belongs to a different run", so merging two six-stage paths joined two sequences end to end.

## What the app does today

- **One sequence per path.** `stageState()` is the only place that decides locked, open, awaiting or done, and it looks at earlier stages of the same track.
- **Progress is one map keyed by stage id.** `state.done[stage.id]` knows nothing about tracks, which is why moving a stage between paths keeps its done state.
- **A children mechanism exists and is retired.** `renderTracks()` skips tracks with `parent`, and `applyRoute()` calls `renderGroup(track)` when a track has `children`. It was retired at "i don't want sub chooser like this, just merge them", 20 November.

## This is not only about Speaking

Thirteen of 25 paths already hold more than one run of stages, by stage id prefix: Home (`t` 6, `hm` 3), Decisions and priorities (`p` 4, `d` 5), Focus and habits (`f` 3, `h` 12), Projects and business (`j` 5, `bu` 5, `bs` 2, `pb` 1), Safety and emergencies (`s` 14, `a` 5), Network and community (`n` 5, `cb` 9, `nt` 9), Money and FIRE (`b` 8, `r` 3), Writing and journalism (`w` 9, `jr` 5), Branding and creator (`br` 4, `cr` 5, `mk` 14), Self care and calm (`sc` 4, `m` 3, `ex` 3), Public speaking and presentation (`sp` 6, `pr` 6), Career (`ca` 17, `cs` 4, `fr` 11), 3D modelling (`dm` 8, `j` 1). Prefixes are a proxy for two ideas, not proof.

## A. Sub-skills as children of one tile, each with its own progress

A parent track with no stages and two children with `parent: "speaking"`, each keeping the stages it has now. Unlocking becomes independent per child, so the slides no longer wait for the talk. Saved progress is untouched because the stage ids do not change. The grid stays at 25 tiles, the parent counts once, and the tile opens a list of sub-paths, which is the chooser he rejected. Cost: two new track objects, the retired group view returns, per-child counts in the checks, and one more level of naming in every cross-link. **It fixes the order and brings back the thing he rejected to avoid it.**

## B. Sub-skills as a second level of the grid

The same data as A, presented as a smaller copy of the same grid inside the tile, with two-part deep links such as `#speaking/talk`. Unlocking, progress and the grid are the same as A. It costs everything A costs plus a second grid to keep consistent: tile sizes (5 across is 65 px wide at a 390 px viewport today), labels, icons, back behaviour, and a nesting limit. **It fixes the order and costs the most, because it is a new screen rather than a restored one.**

## C. Stages tagged by sub-skill, no separate progress

A `sub` field on stages, `"talk"` and `"slides"`. Unlocking is unchanged, so the slides still wait for the talk and its milestone. Progress, the grid and the ids are unchanged. The path page gains a tag on each stage and a line saying the path has two sub-skills. Cost: one field and one chip, the smallest change on the page. **It does not fix the order. It labels the two halves and leaves the gate where it is.**

## D. Tags plus per-tag unlocking, the recommendation

C's data, and `stageState()` unlocks a stage when every earlier stage **with the same `sub`** is done. A path with no `sub` fields behaves exactly as today, so the other 24 paths do not change. Progress stays one map keyed by stage id, and a learner mid-way through the talk finds the slides open. The grid does not change. The path page keeps one list with the sub-skill named once per group and a count. Cost: one field, one function, and two decisions, what a study group plan covers when a path has two sub-skills, and whether a path is still done when every stage is done (it is). **It fixes the order without a chooser or a second grid, and it makes the next merge cheap.**

## Side by side

| Measure                 | A children        | B second grid | C tags only | D tags + unlock |
| ----------------------- | ----------------- | ------------- | ----------- | --------------- |
| Top-level tiles         | 25                | 25            | 25          | 25              |
| New screens             | 1, a list         | 1, a grid     | 0           | 0               |
| data.js change          | 2 tracks + parent | same as A     | 1 field     | 1 field         |
| Unlocking change        | none              | none          | none        | one function    |
| Saved progress          | kept              | kept          | kept        | kept            |
| Slides without the talk | yes               | yes           | no          | yes             |
| Chooser he rejected     | returns           | returns       | no          | no              |
| Cost to build           | medium            | highest       | lowest      | low             |

## Where this recommendation stops being trustworthy

- No learner has used any of these. The judgment comes from reading `stageState()` and the data, not from watching anyone work through a path.
- D changes the rule every path uses. A path with no `sub` fields behaves exactly as today, but the edit sits in the one function all 25 paths call.
- With D the pedagogy order stops being enforced: someone can finish the slides half without ever speaking, which is what he asked for, and a mentor's milestone no longer sequences the two halves.
- The id-prefix list is a proxy for two ideas, not proof.
- D makes future merges cheap, which may change his answer to the grid question later. That is a side effect, not a reason.
- Nothing is changed in sanggup for this page.

## The review box

The page carries a pick between A, B, C, D and leaving the Speaking path as it is, a note field under each shape, a note for the whole page, and a button that copies the ruling as text. Choices stay in the browser; nothing is sent.
