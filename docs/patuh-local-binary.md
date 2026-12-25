# A patuh binary an agent can run locally: what it would give, and what it would cost

Markdown copy of <https://vanipy.com/kaji/patuh-local-binary/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 25 Dec 2026

The question came out of the note on hooks and CI: if an agent's environment disables git hooks and only CI catches its mistakes, should patuh ship a binary that an agent or a person can run locally and get the same verdict CI gives? This note checks patuh's actual checks against the three groups that decide the answer, costs two ways to build it, and says which part of what he wants is not a binary question at all.

**Proven vs not.** Everything about patuh here is read from its code on main today: `patuh.py` (2,346 lines), its tests (2,314 lines), `conventions.json`, `projects.json` (87 projects) and its release-gate workflow. I ran `python3 patuh.py --help` and read the offline branch of `main()` line by line; I did not run a full audit, and I built no binary. The sizes and effort below are estimates, marked where they are.

## What patuh checks, and what each check needs

The right split is not "needs node" against "does not", because node can be carried inside a binary. It is pure JavaScript, against a browser, against a token. And for patuh's own checks the boundary in the code is not what a check does but where it reads from: patuh audits _other_ repositories, so it reads them through the GitHub API unless it is given a clone.

| Group                            | Checks in it                                                                                                                                                                                                                                              | What it needs                                                                                                                                                                                                                                                                                      |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Local, file reads only           | The source-tree pass over one app: repository hygiene (README, licence, AI declaration and the other disclosure files), naming, module and package names, test paths, and the icon family                                                                 | A clone of the app, and Pillow, but only for the icon checks and only at exactly 12.3.0: `pil()` returns "missing" or "bad-version" rather than crashing, so the rest runs without it. The release gate adds the candidate's commit identity and push guard, read from the checkout it already has |
| Pure JavaScript                  | prettier, markdownlint and html-validate. **Not in patuh**: they live in each repo's own `npm run check`, which is the cetakan setup                                                                                                                      | Node, and Node can be carried: a single executable application has existed since 19.7, and 25.5 added `--build-sea` so one can be built without a separate tool. The price is the size of the node binary itself                                                                                   |
| Needs a renderer, for part of it | axe, the accessibility check in the same cetakan set                                                                                                                                                                                                      | A renderer for part of it and nothing for the rest. axe-core runs in jsdom, so the structural rules can be judged with no browser at all; contrast and layout need a real one. Measured below                                                                                                      |
| Network and a token              | Registry coverage, default branch, fork names, the AI declaration read through the API, idle workflows, commit identity across repositories, push-guard copies, hook pins, branch drift, the daily commit-day check, release assets and the gallery cards | The GitHub API and a token for anything private or rate-limited; some of it also clones, so it needs git. This is the larger half of the rule list                                                                                                                                                 |

That split is why the answer does not turn on the interpreter. A local run can only ever cover the first group, and it covers it today: `--offline` is defined as "skip GitHub API/release/gallery checks; source checks only".

## What axe can judge without a browser, measured

The webview idea does not survive either, and not because of size: every OS has one, but each is a different engine, and accessibility is exactly where engines disagree, so the local verdict would stop matching CI. The useful split is inside axe itself, and I measured it with the same axe-core build the site uses, run in jsdom on three inputs:

- **A real page from this morning.** Headless Chrome failed it on `scrollable-region-focusable`, a serious rule. In jsdom the same page reports nothing, because the rule measures whether a region actually overflows, which needs layout.
- **Low-contrast text.** jsdom reports the fixture's own missing title and landmark, and not `color-contrast`: the rule needs a rendered colour, which jsdom cannot compute.
- **An image with no alt.** jsdom reports `image-alt`, so the structural rules do work there.

So a local run covers the structural half of accessibility and not the visual half. Today the whole site passes both: 254 pages in jsdom and 266 in Chrome, no violations in either, so there is no current finding to sort into the two sides. The split shows up the moment a page scrolls inside a box or a colour drifts, which is what the one real finding this morning was.

## The gap is a coverage line, not a runtime

He wants three things from the command: the same verdict as CI on the local group, one command, and an explicit statement that the rest was not checked. The first two hold today. The third is the part that does not.

- **What an offline run reports.** One skip line is written on purpose, `registry-coverage: offline: current owner repositories not verified`. The family checks that only run online, commit identity, push guard, hook pins, branch drift, releases and the gallery, write nothing at all in an offline run, so their absence reads the same as a pass.
- **What would fix it.** A skip row for each family check the run did not perform, in the same shape as the one above, and a last line that counts them. The report already ends with a sentence for the other direction, `skips/reviews above mean parts were not verified`, so the vocabulary is there. That is a few lines in `main()` and a test, not a port.
- **What one command costs.** `python3 patuh.py --only app --offline --workdir clones` needs the clone to exist first. A four-line shell wrapper that clones the one repo and then runs that is the whole of it, and it is what an agent would call.

On the machines in question, the interpreter is not the obstacle either. The agent sandbox here has Python 3.10.12 and no Pillow; CI installs Python 3.12 and `pillow==12.3.0` per job. A human's laptop is the only place where "install Python" is a real step.

## Route 0: mise and hk, which is the leading option

This is the route that fits, and it is not a patuh binary at all. hk is one Rust binary that installs git hooks and runs checks over changed files, and it has a mise integration that removes the second installer.

- **What it needs on the machine.** The hk binary and, for the global launcher, mise on `PATH` at install time. `hk install --global --mise` writes into the user's global git config, records mise's path so git does not need to find it at hook time, and runs `mise x` to prepare each project's environment. Repositories without an `hk.pkl` exit silently. A Pkl CLI is not needed: the evaluator is built in.
- **The Git version.** The global install needs Git 2.54 or newer, because it uses git's own config-based hooks rather than files in `.git/hooks`. Older git falls back to `hk install --mise` per repository, which works on any supported version. The CI runner here reports git 2.56.1.
- **Windows.** Prebuilt binaries exist for Windows on x86_64 and arm64, so it is a supported target in a way patuh is not. The global launcher is the part I would check first on Windows, since it depends on how that git reads global config.
- **Can a check be a command patuh owns.** Yes, and this is the decisive detail: a step's `check` takes either a shell string or a structured command, so a patuh check is a line like `check = "python3 patuh.py --only app --offline"`. No plugin, no adapter. Builtins configure commands but do not install the tools they run, which is what the mise side is for.
- **What it does for the drift problem.** More than the hook installer does today, in one respect: hk itself is pinned per repo in `mise.toml`, the same file that already pins the toolchains, and the checks are pinned in `hk.pkl` beside it. There is no second pin line to keep in step.

**What patuh stops doing if this wins.** It stops being the thing anyone installs or wraps. There is no patuh binary, no wrapper script and no installer: hk is the installer and the runner, and patuh becomes a step in `hk.pkl` plus the CI auditor it already is. What patuh keeps is the half that needs a token, and the source-tree rules it owns, still in Python, still called by the step.

## Route 1: one file carrying its own runtime

- **What it weighs.** For patuh alone: the CPython runtime plus Pillow plus `patuh.py`, compressed into one file, roughly 25 to 35 MB, estimated, since nothing was built. Add node and the JS checks and it is the node binary plus the bundled scripts, which is over 100 MB before anything else. It is one file per platform, not one file.
- **What breaks, by platform.** It has to be built on each target: a Linux build will not run on macOS or Windows, and a Linux build made on a new distribution refuses to start on an older one because of glibc. macOS blocks an unsigned, un-notarized binary downloaded from the internet until the quarantine attribute is removed, so a human would meet Gatekeeper on first run. Windows is the one platform where the gain is largest, because it is the one with no Python by default, and it is also the one patuh has never been run on.
- **The version pin is a build constraint.** `pil()` refuses any Pillow but 12.3.0, so the bundled wheel is fixed to that release on every platform, and a bump means rebuilding and re-releasing all of them.
- **What it cannot do.** Any online check, which is the larger half, and it does not widen the offline group by a single rule.

## Route 2: a rewrite in Go or Rust

- **What survives.** The data: `conventions.json`, `projects.json` with its 87 projects, the rule ids and the messages. And the specification: 2,314 lines of tests that say what each rule means, which is the most valuable thing to port and the reason a rewrite is thinkable at all.
- **What does not port mechanically.** The icon pipeline. The family badge is rendered through Pillow with a pinned font and compared by pixel distance, so a different rasterizer gives different pixels and every icon check changes verdict. That one check is where a rewrite would spend its risk, not its lines.
- **How much work.** 2,346 lines of implementation and 20 check functions across 87 projects, plus a GitHub client, git plumbing and the report format. Weeks rather than days, and the icon pipeline is the part that cannot be estimated from line counts.
- **Maintenance per check added later.** If the binary replaces `patuh.py` and CI runs the binary, one implementation and the same cost as today. If both stay, every new check is written twice, and that is the expensive option nobody names.

## What I would do

**Route 0 wins, and the patuh binary should not be built.** One command for an agent is `hk run check` after `hk install --global --mise` once per machine: hk runs the pure-JS checks and a patuh step over the files that changed, mise supplies the pinned versions, and no second installer exists to drift. A patuh binary would be a worse version of that, because it would have to reimplement the runner, the file selection and the tool installation that hk already does, and it would still be Python inside.

**And the binary would still overclaim on accessibility.** With axe in jsdom it would run the structural rules and miss contrast and layout, so it would report a clean accessibility pass on a page that Chrome fails. A check that cannot see the failing half has to say so, which is the same coverage line again, in the place where it matters most.

**What is left for patuh, and it is not nothing.** The coverage line: an offline run that names every family check it did not perform, so an agent reading the output cannot mistake silence for a pass. That is the one part of his ask that no tool supplies, and it is a few lines in `main()` and a test. With it, `hk run check` plus that line gives exactly what he asked for: the same verdict as CI on the local group, one command, and a statement of what was not checked.

**If he wants one artefact anyway, route 1 is the cheap one.** A frozen build keeps one implementation, and it removes the Python step on Windows, where that step is real. Its price is 25 to 35 MB per platform for patuh alone, over 100 MB if node comes along for the JS checks, plus a build and a signature per platform. Route 2 only if the goal is to stop shipping Python at all, and then it should replace `patuh.py` outright rather than sit beside it.

## Unverified

- **No binary was built.** The sizes are arithmetic on a CPython runtime and Pillow, not measurements, and PyInstaller and the zipapp route were not tried.
- **No full offline audit was run.** The boundary above is read from `main()`; running one app offline would confirm which rows appear and which stay silent.
- **patuh has never been run on Windows.** Whether it works there at all is a separate question from how it would be packaged.

## Sources

- <https://github.com/dequelabs/axe-core>: read, and run in jsdom against three inputs with the same build the site's accessibility check uses, for the split above.
- <https://github.com/irvan-putra/patuh/blob/main/patuh.py> on main, read in full for the offline branch, the check list and `pil()`; `python3 patuh.py --help` run.
- <https://hk.jdx.dev/mise_integration.html>, <https://hk.jdx.dev/cli/install.html> and <https://hk.jdx.dev/configuration.html>: read, for the global launcher, Git 2.54, and a step's check being a shell command.
- <https://nodejs.org/api/single-executable-applications.html>: read, for 19.7 and the `--build-sea` flag added in 25.5.
- <https://github.com/irvan-putra/patuh/blob/main/.github/workflows/release-gate.yml>: read, for Python 3.12 and `pillow==12.3.0`.
- <https://github.com/irvan-putra/patuh/tree/main/tests> and <https://github.com/irvan-putra/patuh/blob/main/projects.json>: read, for the 2,314 lines and the 87 projects.
