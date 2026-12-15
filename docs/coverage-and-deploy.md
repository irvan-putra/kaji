# Three bendang decisions: coverage, a silent deploy, and lines that only run when broken

Page: <https://vanipy.com/kaji/coverage-and-deploy/>

Asked for on 16 Dec 2026, after a day of work on issue #2 and the Pages deploy. Three decisions were waiting, all of them about the project measuring and reporting itself, not about the game. The third was added the same morning, once the coverage work had narrowed what is left to lines that can only run when something is already broken.

This note records what was read and what the page leaves open. The page is the review he picks from.

## Decision 1: site/view-3d.js and issue #2

- Issue #2, "Code checks", <https://github.com/irvan-putra/bendang/issues/2>: the goal is 100% statements, branches, functions and lines on every JavaScript file the report measures, in one merged report, no ignore comments and nothing excluded. The site counts. The 14 Dec attempt to narrow the issue to the tools and move the site to issue #33 was rejected and #33 is closed.
- His 12 Dec call, recorded in the issue: drawing and page code is measured in jsdom, and there is no browser harness and none is wanted.
- `site/view-3d.js`: 1,766 lines, 45 functions, 46.92% of statements, 90 open branch arms. It is loaded by the game (`site/page.js` starts it as a script), so it is live code.
- Issue #34, comment 7695508668, <https://github.com/irvan-putra/bendang/issues/34#issuecomment-7695508668>: the dive view paints a grey wall mid-morph (98.4% land-grey). The hunt narrowed it to the shared `ctx.fill()` at `view-3d.js:819`, which paints whatever path the context holds. The issue stays open as a question because the harness has a stub canvas.
- The conflict: the working rules put the file out of bounds on purpose; the closing condition says nothing is out. Both cannot hold, so the issue cannot close as written.
- Standing rule it runs into: "check everything, no exclusions" (8 Dec), "i hope no more exception in test" (11 Dec).

## Decision 2: the deploy that concluded success and published nothing

Read on 16 Dec 2026 from the repository API and the run pages:

- Deploy run 49450593686, created 15 Dec 2026 02:54:03 UTC (09:54 WIB), event `workflow_run`, conclusion `success`. Its jobs: checkout success, "Only the tip of main is deployed" success, then the rules tests, configure Pages, upload artifact and both deploy attempts all skipped.
- The run was triggered by the Code checks run for `c08ea6b`; the checkout names `github.event.workflow_run.head_sha`, so that is the commit it checked out. Main was already at `5e43e62`, so the guard set `deploy=false` with a notice naming both commits.
- Run 49449688502 (for `c08ea6b`, 09:47 WIB) was stopped by the same guard. Run 49451330547 (for `5e43e62`, 09:59 WIB) published.
- Deployment record 8555669296 (for the skipped run): statuses `in_progress` 02:54:07, `success` 02:54:13, then `inactive` 03:00:47. Its sha is `5e43e62`, the run's commit, not the commit the run checked out.
- The guard exists because on 14 Dec an older run published a tree from before a deletion over the newer one; he asked for the guard on 11 Dec.
- The crawl (`crawl-live.yml`) runs after a deploy run concludes success and asks the live site for every page the tree carries and every internal reference, with a cache-busting query. It is report-only, so it can report the consequence but not fail, and it cannot say a deploy skipped.

## Decision 3: lines that can only run when something is already broken

Added 16 Dec 2026, after the sittings that took the suite from 95.52 to 95.92 branches. What is left in the two checker files is mostly the side of a check that says the check failed.

- `site/events-serve.js` 760-761: the two defaults for a diplomatic "no" answer. Every card that can be answered defines both of its costs, so no input reaches the default.
- `site/events-hints.js` 75: a guard on a map layer that is a module constant, so the guard's false side cannot happen.
- `tools/page_harness.js` 2555: the fallback that runs `data-regency.js` by hand when the harness did not run the tag; boot always runs the tags it finds.
- The class it stands for: most of the 37 arms left in `tools/page_smoke_check.js` are the failure side of the checker's own assertions and the complaint sentences in its fakes block, which print only if a fake misbehaves.

The three answers on the page: delete them; restructure so a test can reach each one (recommended, and already done once for the copy-link drive on 16 Dec, with the site's output byte for byte identical); or leave them and count them with a deliberately broken run under `|| true`, which is the only option that changes what CI ignores and carries no recommendation.

## What the page offers

Three answers for each of the three decisions, each with what it means, what it costs and what stays unmeasured, and a note field per option. The copy-as-text control returns all three picks and the notes. A recommendation is marked on decision 3, option B only; the picks are his.

## Unverified

- Whether GitHub flips a deployment record's status to failed when the deploy job fails. One run would show it; none was made.
- Whether moving the `environment:` declaration to a second job, so a skipped deploy creates no deployment record, works as expected here. It is how the records in the runs above appear, but it was not tried.
- The cost estimates for covering the 90 arms and for the split are estimates from the file's size and the state each arm needs, not from a measured attempt.
- Nothing in the bendang repository was changed for this page, and no workflow was run.
