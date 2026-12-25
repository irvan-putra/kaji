# A patuh binary an agent can run locally: what it would give, and what it would cost

Markdown copy of <https://vanipy.com/kaji/patuh-local-binary/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 25 Dec 2026

The question came out of the note on hooks and CI: if an agent's environment disables git hooks and only CI catches its mistakes, should patuh ship a binary that an agent or a person can run locally and get the same verdict CI gives? This note checks patuh's actual checks against the three groups that decide the answer, costs two ways to build it, and says which part of what he wants is not a binary question at all.

**Proven vs not.** Everything about patuh here is read from its code on main today: `patuh.py` (2,346 lines), its tests (2,314 lines), `conventions.json`, `projects.json` (87 projects) and its release-gate workflow. I ran `python3 patuh.py --help` and read the offline branch of `main()` line by line; I did not run a full audit, and I built no binary. The sizes and effort below are estimates, marked where they are.

## What patuh checks, and what each check needs

The three groups are the right frame, and one of them is empty. The boundary in the code is not "what a check does" but where it reads from: patuh audits _other_ repositories, so it reads them through the GitHub API unless it is given a clone.

| Group                  | Checks in it                                                                                                                                                                                                                                              | What it needs                                                                                                                                                                                                                                                                                      |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Local, file reads only | The source-tree pass over one app: repository hygiene (README, licence, AI declaration and the other disclosure files), naming, module and package names, test paths, and the icon family                                                                 | A clone of the app, and Pillow, but only for the icon checks and only at exactly 12.3.0: `pil()` returns "missing" or "bad-version" rather than crashing, so the rest runs without it. The release gate adds the candidate's commit identity and push guard, read from the checkout it already has |
| Needs Node             | **None.** patuh does not run prettier, markdownlint, html-validate or axe                                                                                                                                                                                 | Those live in each repo's own `npm run check`, which is the cetakan setup, not patuh. So this group is not a patuh question, and a patuh binary would not carry it                                                                                                                                 |
| Network and a token    | Registry coverage, default branch, fork names, the AI declaration read through the API, idle workflows, commit identity across repositories, push-guard copies, hook pins, branch drift, the daily commit-day check, release assets and the gallery cards | The GitHub API and a token for anything private or rate-limited; some of it also clones, so it needs git. This is the larger half of the rule list                                                                                                                                                 |

That split is why the answer does not turn on the interpreter. A local run can only ever cover the first group, and it covers it today: `--offline` is defined as "skip GitHub API/release/gallery checks; source checks only".

## The gap is a coverage line, not a runtime

He wants three things from the command: the same verdict as CI on the local group, one command, and an explicit statement that the rest was not checked. The first two hold today. The third is the part that does not.

- **What an offline run reports.** One skip line is written on purpose, `registry-coverage: offline: current owner repositories not verified`. The family checks that only run online, commit identity, push guard, hook pins, branch drift, releases and the gallery, write nothing at all in an offline run, so their absence reads the same as a pass.
- **What would fix it.** A skip row for each family check the run did not perform, in the same shape as the one above, and a last line that counts them. The report already ends with a sentence for the other direction, `skips/reviews above mean parts were not verified`, so the vocabulary is there. That is a few lines in `main()` and a test, not a port.
- **What one command costs.** `python3 patuh.py --only app --offline --workdir clones` needs the clone to exist first. A four-line shell wrapper that clones the one repo and then runs that is the whole of it, and it is what an agent would call.

On the machines in question, the interpreter is not the obstacle either. The agent sandbox here has Python 3.10.12 and no Pillow; CI installs Python 3.12 and `pillow==12.3.0` per job. A human's laptop is the only place where "install Python" is a real step.

## Route 1: one file carrying its own interpreter

- **What it weighs.** The CPython runtime plus Pillow plus patuh, compressed into one file: roughly 25 to 35 MB, estimated, since nothing was built. It is one file per platform, not one file.
- **What breaks, by platform.** It has to be built on each target: a Linux build will not run on macOS or Windows, and a Linux build made on a new distribution refuses to start on an older one because of glibc. macOS blocks an unsigned, un-notarized binary downloaded from the internet until the quarantine attribute is removed, so a human would meet Gatekeeper on first run. Windows is the one platform where the gain is largest, because it is the one with no Python by default, and it is also the one patuh has never been run on.
- **The version pin is a build constraint.** `pil()` refuses any Pillow but 12.3.0, so the bundled wheel is fixed to that release on every platform, and a bump means rebuilding and re-releasing all of them.
- **What it cannot do.** Any online check, which is the larger half, and it does not widen the offline group by a single rule.

## Route 2: a rewrite in Go or Rust

- **What survives.** The data: `conventions.json`, `projects.json` with its 87 projects, the rule ids and the messages. And the specification: 2,314 lines of tests that say what each rule means, which is the most valuable thing to port and the reason a rewrite is thinkable at all.
- **What does not port mechanically.** The icon pipeline. The family badge is rendered through Pillow with a pinned font and compared by pixel distance, so a different rasterizer gives different pixels and every icon check changes verdict. That one check is where a rewrite would spend its risk, not its lines.
- **How much work.** 2,346 lines of implementation and 20 check functions across 87 projects, plus a GitHub client, git plumbing and the report format. Weeks rather than days, and the icon pipeline is the part that cannot be estimated from line counts.
- **Maintenance per check added later.** If the binary replaces `patuh.py` and CI runs the binary, one implementation and the same cost as today. If both stay, every new check is written twice, and that is the expensive option nobody names.

## What I would do

**Neither route yet. The thing he actually wants is smaller than either.** An agent that runs one command, gets CI's verdict on the local group and is told what was skipped is: the offline run, a skip row for each family check it did not perform, and a wrapper that clones the one repo first. Hours of work, no new artefact, and it makes the local verdict honest, which is the part that matters. A binary on top of a run that still says nothing about what it skipped would be a faster way to get a misleading pass.

**If one artefact is still wanted, take route 1 first.** A zipapp or a frozen build keeps one implementation, so CI and the laptop cannot disagree, and it removes the Python step on Windows, where that step is real. Its price is 25 to 35 MB per platform, a build and a signature per platform, and a rebuild whenever Pillow moves. Route 2 is the one to take only if the goal is to stop shipping Python at all, and then it should replace `patuh.py` outright rather than sit beside it.

**What neither route changes.** The identity check that catches an agent's mistake already runs in two places without any of this: the repo's own `ci/push.sh` before a push, and the patuh gate in CI on every push. A local patuh binary adds the audit of the family, not the guard on the commit.

## Unverified

- **No binary was built.** The sizes are arithmetic on a CPython runtime and Pillow, not measurements, and PyInstaller and the zipapp route were not tried.
- **No full offline audit was run.** The boundary above is read from `main()`; running one app offline would confirm which rows appear and which stay silent.
- **patuh has never been run on Windows.** Whether it works there at all is a separate question from how it would be packaged.

## Sources

- <https://github.com/irvan-putra/patuh/blob/main/patuh.py> on main, read in full for the offline branch, the check list and `pil()`; `python3 patuh.py --help` run.
- <https://github.com/irvan-putra/patuh/blob/main/.github/workflows/release-gate.yml>: read, for Python 3.12 and `pillow==12.3.0`.
- <https://github.com/irvan-putra/patuh/tree/main/tests> and <https://github.com/irvan-putra/patuh/blob/main/projects.json>: read, for the 2,314 lines and the 87 projects.
