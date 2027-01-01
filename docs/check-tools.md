# Our five check tools: the job, the reason, the cost

Markdown copy of <https://vanipy.com/kaji/check-tools/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 25 Dec 2026

On 25 December 2026 Irvan asked where the reasoning behind our check tools is kept. Part of it was written and part of it lived only as a comment at the top of a script, so this page is the one place for it: for each tool, the job it does, why that tool rather than the alternatives, what it costs in time or money, and where the per-repo table lives. The long comparisons stay on their own pages, linked from here and not copied.

**Proven vs not.** Everything below was read from the repositories at head on 25 December 2026: the `mise.toml`, `mise.lock`, `hk.pkl`, `ci/local-checks.sh` and `docs/checks.md` of each repo named, the two `package.json` files that pin axe-core, patuh's README and `patuh.py`, and cacah's README and its three open issues. axe-core's licence was read from its own LICENSE file, and Lighthouse's from its `package.json`. Page counts are counted from the clones: 31 pages in bendang, 267 audited in kaji. The jsdom-versus-renderer split is the measurement published on [the patuh binary note](https://vanipy.com/kaji/patuh-local-binary/), not re-run here. No tool was installed to write this page, and nothing was changed in a repository except the link to it.

## The five, in one table

| Tool     | The job it does                                                                                        | Why this one, in a line                                                                        | What it costs                                                                      | Where the table lives                                                                       |
| -------- | ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| mise     | Installs and pins every tool the checks run, and runs the steps                                        | One file and one lock with a download URL and a sha256 per tool, and CI installs from the lock | One install per cold CI job, one `mise trust` per fresh clone. No money            | bendang's `mise.toml` and `docs/checks.md`                                                  |
| hk       | Installs the git hook and runs patuh's local rules over the files a commit touches                     | One binary, a step is a shell command, and it installs once per machine with mise              | About half a second per commit locally                                             | `hk.pkl` in each repo, with the rules in `ci/local-checks.sh`                               |
| axe-core | The accessibility check: every page, in a real headless browser                                        | The WCAG rule set that runs in a renderer, as one pinned dependency                            | About a minute for the whole site: one headless Chrome, one tab per page. No money | bendang's `docs/checks.md`, the Accessibility row; kaji's `package.json`, the `a11y` script |
| patuh    | The rules that only make sense across repositories                                                     | No check inside one repo can compare two repos                                                 | The weekly audit, plus the local steps through hk. No money                        | patuh's README, "What it checks", and [the live report](https://vanipy.com/patuh/)          |
| cacah    | The coverage filters: a JaCoCo that does not count the bytecode the Kotlin and Compose compilers wrote | A 100% gate cannot be met without them, and excluding by file or line hides our own code       | A fork to keep in step with upstream. No money, no change to build time            | cacah's README, "What differs from upstream"                                                |

The shape is the same in all five, and it is the shape Irvan picked on 25 December: each one does a single job, each is pinned by a version, and each exists so that patuh can stop doing something it was never the best tool for. His words were "i like the idea of axe-core, mise, hk, and everything else reducing patuh scope".

## mise: one list of tool versions

**The job.** `mise.toml` names an exact version for every tool the checks run, `mise.lock` records the download URL and the sha256 of each one, and `mise run check` runs the steps in the order CI runs them. In CI the install is `mise install --locked`, so a tool the lock does not cover fails the job instead of installing some other version.

**Why this one.** The problem it answers was measured, not imagined: on 13 December 2026 a hand-installed tool one version off a green laptop run turned into seven red pushes. The reason it is mise and not the language package managers is that most of the tools are not in one. bendang's file pins twelve entries, and only node and python come from a language; ruff, pyright, yamllint, actionlint, shellcheck, gitleaks, lychee, typos, uv and pip-audit belong to no package manifest in the repo. mise puts them in the same file as node and python, with one lock. It also stays out of the way where a manifest already pins exactly: prettier and eslint come from `package.json` through `npm ci`, and pytest and coverage come from `requirements-dev.txt`, because "a second list for one tool is how the two drift apart", as the file's own header says. He suggested it himself ("try mise", 13 December 2026 08:30), and the pinning landed the next day as bendang issue #31 with a regression test that the mise steps stay locked.

**What it costs.** One install step in each CI job and one `mise trust` on a fresh clone, which is the one step people forget. The pins have to be moved by hand when a tool moves, which is the point. No money: the repositories are public, and GitHub does not bill standard runners for public repositories. A container image would have pinned the same versions, and it is not an option here: the machines that push have neither Docker nor Podman, checked on 25 December.

**Where the table is.** The `[tools]` block of `mise.toml`, and the paragraph naming those tools at the top of bendang's `docs/checks.md`. Five of the repositories checked today carry a `mise.toml` (bendang, kaji, cetakan, daya, denyut); patuh and cacah do not, and daya's and denyut's files pin only hk so far.

## hk: the hook, and the run over changed files

**The job.** `hk.pkl` names four steps, identity, guards, pins and files, and each one is a shell string that calls `sh ci/local-checks.sh <step>`. hk selects the files a commit touches, runs the steps in parallel, and installs the hook. The rules stay patuh's; hk is the runner. The script's own header puts it that way: "This is the pilot: the rules are patuh's, the running of them is hk's."

**Why this one.** Three reasons, in the order they decided it. A step's `check` is a shell string, so a patuh rule is a line of configuration and needs no plugin or adapter. `hk install --global --mise` installs the hook once per machine, records mise's path so git does not have to find it at hook time, and exits silently in a repository with no `hk.pkl`: that is the closest anyone gets to one hook for every repo. And hk is itself pinned in `mise.toml`, so the hook and the tools it runs share one pin, with no second line to keep in step. The alternatives were measured on [the hooks and CI note](https://vanipy.com/kaji/hook-and-ci-tooling/): pre-commit wants Python on every clone and refuses to install at all where `core.hooksPath` is set, which is exactly the agent environment; lefthook pins a branch or tag rather than a sha, and when a sync fails it exits 0 and keeps running the last copy, which is the silent no-hook case; and the hand-built installer kept the hook in one place but could only install it, never run the checks. mise can generate a hook of its own (`mise generate git-pre-commit`), and its documentation points at hk when a full hook manager is wanted.

**What it costs.** About half a second for the local run, measured in the daya pilot. The global install needs Git 2.54 or newer (the CI runner reports 2.56.1); older git falls back to a per-repo install. The pilot cost five traps, all written down on [the patuh binary note](https://vanipy.com/kaji/patuh-local-binary/): hk runs the hook from outside the worktree, it stashes untracked files before the hook runs, sourcing the old shared identity file hides a deliberate identity mistake, `mise.toml` and `hk.pkl` have to sit at the repository root, and a fresh clone needs `mise trust` once. No money.

**The honest limit.** Hooks do not fire for an agent at all. The environment agents run in sets `core.hooksPath=/dev/null` on the command line, which beats whatever a clone configures, so hk is the local gate for a person at a terminal and CI is still the gate for a push an agent makes. That is why the identity check also runs in CI: a workflow calls cetakan's reusable `identity-guard` at a pinned commit, which fetches the guard and runs it over the pushed commits, so a missing or stale local hook cannot let a wrong identity through.

**Where the table is.** `hk.pkl` in each repository, one step per rule family, with the rules themselves in `ci/local-checks.sh`. Four repositories carry both today (kaji, cetakan, daya, denyut). bendang still carries the older cetakan hook installer (`ci/hooks.pin`) and has no `hk.pkl`.

## axe-core: the accessibility check

**The job.** Every page the site serves is opened in headless Chrome, axe-core is injected into the page, and the run fails on any violation, naming the rule, the page and the number of elements. In bendang that is `npm run a11y` over 31 pages; in kaji it is `npm run a11y` over 267. The browser is driven over the DevTools protocol with node's own WebSocket, so axe-core is the only dependency, and it is injected into the page rather than installed into it.

### Why axe, and not another checker

axe-core is not only a runner, it is the rule set. Its rules are written against WCAG 2.0, 2.1 and 2.2 at levels A, AA and AAA, plus best practice, and each finding carries a rule id that says what is wrong (`image-alt`, `color-contrast`, `scrollable-region-focusable`). Its own README claims it finds on average 57% of WCAG issues automatically and marks the rest "incomplete" where it cannot be certain, which is the honest shape for an automated check: a gate on the part that can be decided, and a pointer to the part that needs a person. It is MPL-2.0, and it is the engine under most of the alternatives, which is the argument against them.

| Alternative                                    | Why it is not the gate                                                                                                                                                                                                                                                                                       |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `html-validate`, already in the same check set | It reads the markup, which is the right tool for HTML correctness, and it cannot see a computed colour, a clipped label or a target that is too small to hit. It stays, for that job, next to axe and not instead of it.                                                                                     |
| pa11y                                          | A runner with two engines: HTML_CodeSniffer by default and axe as an option. Choosing pa11y means choosing axe underneath anyway, plus a second Node package that brings its own browser handling.                                                                                                           |
| Lighthouse                                     | Its accessibility category is axe-core (Lighthouse 13.9.0 depends on axe-core 4.14.1), wrapped in a full audit that also measures performance, and it answers with a score. A gate wants a rule id and a page. bendang runs Lighthouse weekly as a report that never fails, which is the right place for it. |
| WAVE, or the axe DevTools extension            | A person, one page at a time, and in WAVE's case a hosted service. At 31 pages per push in bendang and 267 in kaji, that is not a check.                                                                                                                                                                     |
| IBM Equal Access                               | Its own rule set and engine, so a second vocabulary for the same findings, and nothing here needs it. Not tried; named as the other serious open checker, not as a rejected one.                                                                                                                             |
| A screen-reader pass by hand                   | The ground truth, and the part automation cannot replace. It cannot run on every push, which is why the 57% is worth having automatically.                                                                                                                                                                   |

### Why a real browser, and not a DOM simulation

Half of what axe checks is layout. The check's own header says it in one sentence: "a label that is present but clipped, a button with no accessible name because its text is a background image, a colour that fails contrast: none of that exists in a DOM without a renderer, and a check that cannot see it would pass a page a screen reader cannot read." That is not a preference, it was measured the same day: a real page that Chrome failed on `scrollable-region-focusable` reported nothing in jsdom, low-contrast text reported no `color-contrast` in jsdom, and an image with no alt reported `image-alt` in both. The measurement and its method are on [the patuh binary note](https://vanipy.com/kaji/patuh-local-binary/), which is where the local-versus-CI split is argued.

The OS webview is not the answer either, and not because of size: every system has one, but they are different engines, and accessibility is exactly where engines disagree, so the verdict would depend on which machine ran it. Chrome is one engine everywhere, and it is not extra machinery here: the page checks, the visual regression check and the deploy already use the same headless Chrome.

### What it adds to a run

- **It reads the page the way a renderer does.** Contrast from the rendered colours, accessible names from the accessibility tree, targets too small to hit, regions that scroll and cannot be focused. None of the other checks in the set can see those, and a person checking by eye on a phone finds them by luck.
- **It turns "I looked at it" into a rule id and a page path.** A failure reads `site/page.html: color-contrast (serious) x3` and stops the run, so the fix is named and the next page cannot inherit the mistake.
- **It covers every page, not a sample.** The whole site is in the gate, including the pages nobody opens, which is where a missing label survives longest.
- **It is honest about today's state.** Both sites are clean in both engines right now: no violations across 267 pages in Chrome and 254 in jsdom in kaji, which is why the split above had to be measured with fixtures rather than with current findings. The check earns its place the day a colour drifts or a box starts scrolling, which is what the one real finding of that morning was.

**What it costs.** One headless Chrome launch per run and one tab per page, which is the run time of the accessibility step on every push and on a local `npm run a11y`. Measured on this machine while writing this page: 55 seconds for all 267 pages, no violations. No second browser to install, and no money: MPL-2.0, and public CI minutes are free. Each repository pins its own axe-core (4.14.1 in kaji, 4.11.1 in bendang), which is the one place the two checks differ today and a version to move on purpose.

**Where the table is.** bendang's `docs/checks.md`, one row: Accessibility, `npm run a11y`, axe-core in headless Chrome over every page, failing on any violation or a page the browser could not read. In kaji the table is `package.json`, the `a11y` script, with the check itself in `tools/a11y_check.js`.

## patuh: the rules that span repositories

**The job.** 53 rules over 87 projects, and every one of them is a comparison a single repository cannot make: the same version in the build file, the release tag, the APK file name, the gallery card and the icon badge; every repository's hook pin equal to cetakan's line, field for field; every repository on GitHub present in the registry, and no entry for one that is gone; the commit identity allowlist over every branch and tag; the AI declaration; the fork-name rule; idle workflows; the daily commit-day check; the icon family compared pixel by pixel against a badge drawn from a pinned font.

**Why this one.** Because nothing else can do it. A check inside a repository sees one repository; a reusable workflow still runs inside the caller, so it cannot compare the caller with its neighbours. The alternative to patuh is a person with a spreadsheet, which is what it replaced, and the checks that only watched one repository live in that repository. patuh also reads and reports only, and never changes a project, so drift shows up as a red line and the fix stays his decision. That matters most for the identity rule: a rewrite of history is not something a checker should do by itself.

**What it costs.** A weekly audit, Monday 09:00 WIB, plus on demand, on free public-repository minutes. The local half is now the four hk steps, about half a second. Its one credential is a token for the private fork (satpam), which is the only reason it holds one at all.

**Its scope is shrinking on purpose.** mise installs, hk runs, the cetakan set does format, lint, markdown, HTML and accessibility, and patuh keeps what none of them covers. The whole 53-rule split, rule id by rule id, is on [the patuh binary note](https://vanipy.com/kaji/patuh-local-binary/). What it keeps is the token half, the icon family, naming and the disclosure files, and the identity and guard rules.

**Where the table is.** patuh's README, under "What it checks", which is the rule list and what fails each one, and [the live report](https://vanipy.com/patuh/), which is every check for every project in one table.

## cacah: the coverage filters

**The job.** cacah is a fork of JaCoCo, the Java coverage library, that does not count three shapes the Kotlin and Compose compilers write: the restart-group bookkeeping Compose emits around a composable with a defaulted parameter, the generated `NoWhenBranchMatchedException` throw at the end of an exhaustive dispatch that sits inside a restart group, and the close path the compiler writes around an inlined `use` whose body cannot throw.

**Why this one.** The coverage gates ask for 100% of the code we wrote. Those three shapes are written by the compiler, no call site can reach them, and they were the difference between a gate that can be satisfied and one that cannot. Excluding them by file or by line was not acceptable, because it hides our own code when it sits on the same line, so they are excluded by the markers the compiler itself leaves in the bytecode, the same way upstream's Kotlin and Compose filters already work. The alternatives each give up something the gate exists for: lowering the threshold makes the number mean less everywhere, a file exclusion is what `tools/coverage-ratchet.py` already does by name and is the thing the mocking audit had to undo (a camera binding left out of the count because a camera needs a camera, then brought back by a mock), annotating the code is not possible because the compiler writes it, and dropping the Compose UI would drop the app. Sending it upstream is his call and he made it: "cacah still not allowed to contact upstream".

**What it costs.** A fork to keep in step with upstream JaCoCo, which is a version to track and a diff to re-apply. No money and no change to build time. Three issues are open in cacah: the filters it adds, and the ones we still need. It is also new today: no repository depends on it yet, so no gate is different this morning, and the per-repo side below is where the dependency will be named.

**Where the table is.** cacah's README, under "What differs from upstream", which is the three filters and nothing else changed. On the repository side it is each Android repo's coverage gate, the `jacoco` configuration and `tools/coverage-ratchet.py`, which is the file that will name cacah.

## Where the rest of the reasoning lives

- [One hook in one place, and CI you can run](https://vanipy.com/kaji/hook-and-ci-tooling/): mise, hk and Earthly set against each other, the one-binary question, the four local CI runners, and the hand-built installer measured in fresh clones.
- [A patuh binary an agent can run locally](https://vanipy.com/kaji/patuh-local-binary/): the 53-rule split, the local-binary routes and their prices, the jsdom-versus-renderer measurement, and the pilot's five traps.
- [Is it mocking?](https://vanipy.com/kaji/mocking-audit/): coverage and mocking reasoning repo by repo, with the bytecode that made the difference.
- [Tests and checks that pass without earning it](https://vanipy.com/kaji/test-honesty/): the cetakan findings; the bendang half lives in bendang's `docs/engineering-practice.md`.
- In the repositories: bendang's `docs/checks.md` for what each check fails on and `docs/engineering-practice.md` for the practice around them, patuh's README for the cross-repo rules, cacah's README for the filters, and each repo's `mise.toml`, `hk.pkl` and `ci/local-checks.sh` for what actually runs.

## Unverified

- No mise install, hk run or axe run was made for this page. The half second is the pilot's measurement in daya, and the jsdom-versus-Chrome split is the one published on the patuh binary note.
- Other version managers (asdf, aqua, nix) were not compared hands-on. The reason mise is here is the lock with a URL and a sha256 per tool, and one file covering the tools no language manifest owns; that is read from the repositories, not from a bake-off.
- IBM Equal Access was not tried, and WAVE and the axe DevTools extension are described from their own documentation.
- The axe-core versions (4.14.1 in kaji, 4.11.1 in bendang) are read from the two `package.json` files today and will drift.
- The rollout counts move: four repositories carry hk today, five carry mise, and bendang is still on the older hook installer.

## Sources

- [bendang's mise.toml](https://github.com/irvan-putra/bendang/blob/main/mise.toml) and `mise.lock`: read, for the twelve pinned tools and the reasons in the header.
- [bendang's docs/checks.md](https://github.com/irvan-putra/bendang/blob/main/docs/checks.md): read, for the check list, the mise paragraph, the Accessibility row, and the 13 December version-drift incident.
- [bendang's a11y_check.js](https://github.com/irvan-putra/bendang/blob/main/tools/a11y_check.js) and `a11y_browser.js`: read, for the browser reasoning and how axe is injected and run.
- [kaji's hk.pkl](https://github.com/irvan-putra/kaji/blob/main/hk.pkl) and `ci/local-checks.sh`: read, for the four steps and the rules they call.
- [kaji's package.json](https://github.com/irvan-putra/kaji/blob/main/package.json) and bendang's: read, for the pinned axe-core versions and the `a11y` script.
- [axe-core](https://github.com/dequelabs/axe-core): its README read for the rule set and the 57% claim, its LICENSE for MPL-2.0.
- [Lighthouse](https://github.com/GoogleChrome/lighthouse): `package.json` read for its axe-core dependency.
- [pa11y](https://github.com/pa11y/pa11y): README read for the two engines and the default.
- [patuh](https://github.com/irvan-putra/patuh): README read for the rule list, `patuh.py` for the 53 rules and the offline branch.
- [cacah](https://github.com/irvan-putra/cacah): README read for the three filters and the reason, and its three open issues.
- [hk](https://hk.jdx.dev): its install and configuration documentation read for the global install, the mise integration, Git 2.54, and a step's `check` being a shell command.
