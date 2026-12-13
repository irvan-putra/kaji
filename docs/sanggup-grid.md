# Sanggup's 26 tracks: three grid arrangements

Markdown copy of <https://vanipy.com/kaji/sanggup-grid/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Review · 13 Dec 2026

**Short version.** Sanggup's grid held 25 skills in a 5 by 5 square. A 3D modelling path was added on 13 December and the grid now holds 26, which leaves a sixth row with one tile. Three arrangements are put side by side, all of them keeping the 305 stages and their ids: **A** merges Public speaking and Presentation to return to 25 tiles, **B** folds the 3D path into Projects and business to return to 25 tiles, **C** splits four paths that are already two ideas each and lands on 30 tiles in 5 across and 6 rows. C is the recommendation, A is the fallback if the grid must stay 5 by 5, and B is the one to avoid because it buries the path that was just asked for. Nothing in sanggup changes until Irvan picks.

Counts read from `data.js` at `0d5db1b` on 13 December 2026.

**Ruling, 13 December 2026: A, with one addition.** The two talk paths are one, the grid is 25 tiles in 5 by 5 again, and the 3D printing stage moved out of Projects and business into the 3D path, after the stage that checks a part can be made and before the milestone that asks for a printed replacement. Built at `e06b292`; the duplicate `nt20` stage id was fixed in the same change. B and C were not built.

## The 26 tracks as they stand

| #   | Tile        | Path                     | Stages | Milestones |
| --- | ----------- | ------------------------ | ------ | ---------- |
| 1   | Cooking     | Cooking                  | 7      | 2          |
| 2   | Home        | Home                     | 9      | 1          |
| 3   | Decisions   | Decisions and priorities | 9      | 0          |
| 4   | Focus       | Focus and habits         | 15     | 0          |
| 5   | Projects    | Projects and business    | 14     | 1          |
| 6   | Safety      | Safety and emergencies   | 19     | 1          |
| 7   | Security    | Security basics          | 9      | 1          |
| 8   | Network     | Network and community    | 23     | 1          |
| 9   | Money       | Money and FIRE           | 11     | 0          |
| 10  | Writing     | Writing and journalism   | 14     | 1          |
| 11  | Swimming    | Swimming                 | 5      | 1          |
| 12  | Driving     | Driving                  | 5      | 1          |
| 13  | Languages   | Languages                | 6      | 1          |
| 14  | Music       | Music                    | 6      | 1          |
| 15  | Math        | Math                     | 7      | 1          |
| 16  | Chess       | Chess                    | 6      | 0          |
| 17  | Branding    | Branding and creator     | 23     | 1          |
| 18  | Self care   | Self care and calm       | 10     | 0          |
| 19  | Speaking    | Public speaking          | 6      | 1          |
| 20  | Presenting  | Presentation             | 6      | 1          |
| 21  | Surveying   | Surveying people         | 9      | 1          |
| 22  | Teaching    | Teaching and mentoring   | 7      | 1          |
| 23  | Negotiation | Negotiation              | 6      | 1          |
| 24  | Coding      | Coding                   | 33     | 1          |
| 25  | Career      | Career                   | 32     | 3          |
| 26  | 3D          | 3D modelling             | 8      | 2          |

Two paths are much larger than the rest: Coding at 33 stages and Career at 32. Everything else sits between 5 and 23.

## A. 5 by 5, 25 tiles: merge the two talk paths

Public speaking (`sp1` to `sp6`) and Presentation (`pr1` to `pr6`) are both six stages, both about one act. Together they make a 12-stage path with two milestones, one for the talk and one for the slides. The other 24 paths are untouched, and 3D modelling keeps its own tile.

**Cost to the learner.** The two halves cannot be done in either order any more. Stages unlock in sequence, so the presentation half sits behind the speaking half. That is defensible, since you cannot present nothing, but it is a rule the learner never agreed to.

**Cost in code.** A new track object built from the two stage lists, an alias so `#presenting` still opens it, and the tile and per-path counts in the tests move to 25 and 12.

|          |             |           |          |           |
| -------- | ----------- | --------- | -------- | --------- |
| Cooking  | Home        | Decisions | Focus    | Projects  |
| Safety   | Security    | Network   | Money    | Writing   |
| Swimming | Driving     | Languages | Music    | Math      |
| Chess    | Branding    | Self care | Speaking | Surveying |
| Teaching | Negotiation | Coding    | Career   | 3D        |

## B. 5 by 5, 25 tiles: fold 3D modelling into Projects

The eight 3D stages (`dm1` to `dm8`) join Projects and business, which already teaches 3D printing as one of its stages and already owns the printing safety and material guidance. The result is a 22-stage path with three milestones. The grid returns to exactly the 25 tiles it had before 13 December.

**Cost to the learner.** The most expensive of the three. Stages unlock in sequence, so the first modelling stage sits behind all 14 Projects stages: someone who wants to model a replacement part has to finish a path about Kanban, OKRs, RACI and continuity first. The tile says Projects, so nobody scanning the grid knows 3D is in there.

**Cost in code.** The smallest: append the eight stages, delete the 3D track object, move the tests back to 25 tiles and 22 stages for Projects. No alias is needed because no URL is retired.

|           |          |             |          |            |
| --------- | -------- | ----------- | -------- | ---------- |
| Cooking   | Home     | Decisions   | Focus    | Projects   |
| Safety    | Security | Network     | Money    | Writing    |
| Swimming  | Driving  | Languages   | Music    | Math       |
| Chess     | Branding | Self care   | Speaking | Presenting |
| Surveying | Teaching | Negotiation | Coding   | Career     |

## C. 5 across, 6 rows, 30 tiles: split four crowded paths

Nothing merges and nothing folds. Four paths that are already two ideas each become two tiles, and each half keeps its own stage ids.

| Path today                 | Split into                        | Stages  | Why this line                                                                                                                                           |
| -------------------------- | --------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Career, 32 stages          | Career moves, Client work         | 17 + 15 | `ca1` to `ca17` is career moves; `cs1` to `cs4` and `fr1` to `fr11` are consulting and freelancing, which were their own paths before they were merged. |
| Network and community, 23  | Network, Community building       | 13 + 9  | `n1` to `n5` and `nt14` to `nt21` are the people and negotiation half; `cb1` to `cb9` are the community half, ending in its own milestone.              |
| Branding and creator, 23   | Branding and creator, Marketing   | 9 + 14  | `br1` to `br4` and `cr1` to `cr5` are you and your work; `mk1` to `mk14` is marketing, a fourteen-stage block that already reads as its own course.     |
| Safety and emergencies, 19 | Safety and emergencies, First aid | 14 + 5  | `s1` to `s14` is preparedness; `a1` to `a5` is first aid awareness, which was its own path before the merge. Both keep their own milestone.             |

**Cost to the learner.** Six rows instead of five, and 30 tiles to scan instead of 25. That is the whole cost: no skill is hidden, no skill is forced behind another, and both halves of each split can be done in any order. It also shortens Career from 32 stages to 17 and 15. Coding stays at 33; it is one skill and was not split.

**Cost in code.** The most: four new track objects, four retired ids with aliases (`work`, `network`, `branding`, `disaster`), tile and per-path counts in the tests, and the Android widget test's tile count. The stage ids do not move, so saved progress and pending sign-off requests keep working.

|             |           |              |             |           |
| ----------- | --------- | ------------ | ----------- | --------- |
| Cooking     | Home      | Decisions    | Focus       | Projects  |
| Safety      | First aid | Security     | Network     | Community |
| Money       | Writing   | Swimming     | Driving     | Languages |
| Music       | Math      | Chess        | Branding    | Marketing |
| Self care   | Speaking  | Presenting   | Surveying   | Teaching  |
| Negotiation | Coding    | Career moves | Client work | 3D        |

## Side by side

| Measure                 | A                      | B                      | C         | Today            |
| ----------------------- | ---------------------- | ---------------------- | --------- | ---------------- |
| Tiles                   | 25                     | 25                     | 30        | 26               |
| Shape                   | 5 by 5                 | 5 by 5                 | 5 by 6    | 5 by 5, plus one |
| Merges                  | 1                      | 0                      | 0         | 0                |
| Folds                   | 0                      | 1                      | 0         | 0                |
| Splits                  | 0                      | 0                      | 4         | 0                |
| Longest path            | 33 stages              | 33 stages              | 33 stages | 33 stages        |
| Skills with no tile     | 0                      | 1, 3D modelling        | 0         | 0                |
| Order forced by a merge | Yes, slides after talk | Yes, 3D after Projects | No        | No               |
| Retired URLs to alias   | 1                      | 1                      | 4         | 0                |

## What every arrangement costs, and one fix they all need

- **The web checks count tiles and stages.** `tests/browser.cjs` asserts the tile count, then walks every path expecting a fixed number of stages. Any arrangement edits those numbers; A also needs the merged path's 12 stages added to both per-path loops.
- **The Android test counts tiles too.** `WidgetHostTest.kt` waits for the bundled grid to render by counting `.track-card` nodes.
- **The phone ships the old grid until a new APK is built.** The APK bundles `data.js` at build time.
- **Direct links need aliases.** `#presenting`, `#work`, `#network`, `#branding` and `#disaster` are shareable today. The app already redirects four retired ids through an alias map.
- **A duplicate stage id in Network should be fixed before any split there.** Two stages in that path both carry the id `nt20`, so finishing one marks both done, and the cross-link from Decisions to `#network/nt20` only reaches the first. This is true today, before any arrangement.

## Where this recommendation stops being trustworthy

- No learner has tried any of these. The costs are read from the code and from the paths' own text: sequential unlocking, stage ids, the alias map, the tile label sizes. How long anyone takes to find a skill on 25 tiles against 30 was not measured.
- The split lines are a reading of which stages belong together, not Irvan's. They follow the stage id prefixes and the milestones, but a stage can reasonably belong to either side.
- Merging forces an order that a learner cannot choose around. That is a property of the app, and it is the main reason A is second rather than first.
- Six rows on a phone is taller than five. The tiles stay the same size: 5 across measures 65 px wide at a 390 px viewport and 51 px at 320 px, which is why every arrangement keeps 5 across. A 6-across grid would be 53 px and 41 px, and the stylesheet fixes 5 columns at every width.
- The pick is C with A as the fallback, which is two answers, not one. As a single rule: keep 5 by 5 only if you are willing to hide a skill or force an order; otherwise let the grid grow a row.
- Nothing is changed in sanggup for this page. The work starts after the ruling.

## The review box

The page carries a pick between A, B, C and leaving the grid at 26, a note field under each arrangement, a note for the whole page, and a button that copies the whole ruling as text. Choices stay in the browser; nothing is sent.
