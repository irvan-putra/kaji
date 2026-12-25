# One hook in one place, and CI you can run: the tools that exist, and what is worth adopting

Markdown copy of <https://vanipy.com/kaji/hook-and-ci-tooling/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 25 Dec 2026

Two problems came up on 25 December 2026 while fixing commit identities across 85 public repositories: how to keep one git hook in one place and stop copies drifting, and how to run the same checks locally that CI runs. This note sets out what was built by hand, what mature tools do the same job, and what I would do next, with the cost in repos and work.

**Proven vs not.** Two of the tools were installed in a throwaway directory and their failure modes observed: pre-commit 4.6.2 and lefthook 2.3.3. Our own installer was run in fresh clones of kembang. The four CI runners were _not_ run at all, because this machine has no Docker and no Podman (`docker --version` and `podman --version` both report the command is not found), so everything said about act, wrkflw, local CI and rehearse comes from their own README and documentation. Star counts, creation dates and the repo counts below come from the GitHub API on 25 December 2026. Nothing was installed into any of the 85 repos.

## The constraints this has to fit

- **85 public repositories, 6 of them forks.** By GitHub's primary language: 32 Python, 16 HTML, 13 JavaScript, 11 Java, 7 Kotlin, 3 TypeScript, 2 Go, 1 Rust. There is no single language to pick a toolchain for.
- **All public, so CI minutes are free.** GitHub does not bill standard runners for public repositories, so a tool that promises to save CI minutes saves money here only if it saves nothing.
- **Agents do most of the pushing.** Whatever guards a push has to work when the pusher is an agent with no human watching the terminal.
- **The hard fact from today: hooks do not fire for agents.** The environment agents run commands in sets `core.hooksPath=/dev/null` on the command line, which beats whatever a clone configures. `git config --list --show-origin` lists it as `command line: core.hookspath=/dev/null`. So a hook installed in a clone never runs there, and only the CI check catches an agent's mistake. This is why the identity guard was built to run in CI as well as in a hook.
- **There are already two pin-and-drift patterns in use.** The hook pin line (part 1), and reusable workflows pinned by commit sha (part 2): 36 of the 85 repos call `irvan-putra/patuh/.github/workflows/release-gate.yml@<sha>` today.

## Part 1. What was built by hand

The hook body lives only in cetakan, as `ci/hooks/pre-commit` and `ci/hooks/pre-push`. Each repository carries `ci/install-hooks.sh` (3,368 bytes of POSIX shell) and a one-line `ci/hooks.pin`:

```text
REF=3c4ea725ebc96e3043f377973ec4c48448e1d861 PRE_COMMIT=09a7519a...44caa3 PRE_PUSH=aa5748d7...c1e40
```

The installer fetches both files at that full sha from raw.githubusercontent, checks each sha256 against the line, installs them into `.git/cetakan-hooks`, and points `core.hooksPath` there. It needs `sh`, and either `curl` or `wget`, and either `sha256sum` or `shasum`. Nothing else.

**Measured today, in fresh clones of kembang:**

- A correct pin installs two hooks and prints that git resolves `core.hooksPath` to `/dev/null` in an agent environment, so they will not run there. It says so rather than pretending.
- One digest changed: exit 1, nothing written, and the message `THIS CLONE HAS NO HOOK.` in capitals.
- A ref that does not exist: the fetch 404s, exit 1, and the message says the pin needs moving if cetakan was rewritten.

**Where the rollout stands** (GitHub contents API, 11:10 WIB on 25 Dec 2026, and still moving: it was 38 of 85 twenty minutes earlier): 79 of 85 repos carry the pinned installer, 1 still carries only a copied hook body, the older in-tree kind, and 5 have neither. All 6 left are forks, which is where upstream's own commits carry other people's addresses. patuh checks the pins now (commit c687db5): it hashes cetakan's hooks at the commit its own line names, so a hand-edited digest or a cetakan commit that moved without a pin bump fails, and it requires every other repo's line to equal cetakan's field for field. It passed for all 78 public non-fork repos when it landed. Forks are outside that check, and all six still to do are forks.

## Part 1. What the tools do

Two mature tools solve the same problem. pre-commit is the one asked about, and lefthook is the one worth knowing about for repositories like these, because it is a single Go binary and its `remotes` feature is, in shape, exactly what was hand-built.

| Question                          | Our installer                                                            | pre-commit                                                                                                                                                  | lefthook remotes                                                                                                                          |
| --------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| What a pin is                     | A full 40-hex commit sha plus a sha256 for each hook file                | `rev`: a tag or a commit sha, cloned with git. It warns that a tag is a mutable reference and says mutable references are never updated after first install | `ref`: a branch or tag name, per its docs. A full sha did not sync in our test                                                            |
| Are the bytes checked             | Yes. A mismatch installs nothing                                         | No, it trusts git to check out the rev                                                                                                                      | No                                                                                                                                        |
| What it needs on every clone      | `sh`, curl or wget, sha256sum or shasum                                  | Python 3 on the machine. Installing it here pulled 8 packages                                                                                               | The lefthook binary: npm, brew, apt, pipx or a Go install                                                                                 |
| When the source repo is rewritten | Fetch 404s, exit 1, and the message says the pin needs moving (measured) | `CalledProcessError` from `git checkout`, `fatal: reference is not a tree`, exit non-zero, a log path and no explanation of the fix (measured)              | Sync fails, the install exits 0, and the next commit runs the last copy it had, or no hook at all, depending on what is cached (measured) |
| Where hooks cannot be installed   | Installs anyway and prints that the hooks will not run (measured)        | Refuses: `Cowardly refusing to install hooks with core.hooksPath set` (measured)                                                                            | Fails with `stat /dev/null/pre-commit: not a directory` (measured)                                                                        |
| Updating                          | Move the pin line, one commit per repo                                   | `pre-commit autoupdate`, or `--freeze` to write shas; pre-commit.ci can open the pull request                                                               | Edit the ref, or let it refetch on a schedule                                                                                             |
| Many hooks, many languages        | No. It installs exactly the two hooks we wrote                           | Yes. Around 20 languages, a separate environment per hook, parallel runs, and meta hooks that check the config itself                                       | Yes. Jobs, parallel runs, glob and regex filters, and any command you can name                                                            |
| Offline after setup               | Yes, the hooks are local files                                           | Yes, environments are cached in `~/.cache/pre-commit`                                                                                                       | Yes, with a fallback to the last synced copy, which is also how it hides a broken pin                                                     |

## Part 1. What I would do

**Keep the installer.** The deciding points are the ones measured above. It verifies the bytes rather than a name, it fails with a sentence that says what to do, and it needs nothing on a clone that a POSIX shell does not already have. For one hook across 85 repos of four different languages, a Python dependency on every clone, or a second binary to keep current, buys management of hooks we do not have.

**pre-commit is the right tool for the next problem, not this one.** If the repos ever get a shared set of linters (ESLint, ruff, ktlint, markdownlint) pinned in one place and updated in one command, pre-commit is the mature answer and its multi-language environments are the reason. Two things to remember from today if that happens: it will not install itself where `core.hooksPath` is set, so the useful form in CI is `pre-commit run --all-files` with no install step; and its revs should be frozen to shas, because a tag is a moving name and it says so itself.

**lefthook is the better fit of the two for these repos, and still not worth switching for one hook.** A single binary, npm-installable in the Node repos, parallel jobs, and a remote config that is the same idea as ours. But its pin is a ref name, a sha did not work in our test, and when the ref cannot be synced it exits 0 and keeps using the last copy. That last behaviour is precisely the silent-no-hook case the digest check exists to prevent.

## Part 2. Two different problems

"Run the same checks locally that CI runs" is two problems wearing one sentence, and only one of them needs a new tool.

- **Reusing one workflow across repos.** Already solved by GitHub itself: a workflow with `on: workflow_call` is called from another repo as `uses: owner/repo/.github/workflows/file.yml@ref`. This is in use here: 36 of 85 repos call patuh's `release-gate.yml` at a pinned commit sha. The only open question is the same one as the hook pin, that a sha has to be moved by hand when the shared workflow changes.
- **Running a workflow on this machine.** That is what act, wrkflw, local CI and rehearse do. It matters when you are editing the workflow file itself, because there is no other way to try a change without pushing it.

For the checks themselves, the repos already have a local command that runs them: `npm run check` in kaji and cetakan runs the whole group (lint, format, HTML, CSS, markdown, YAML, links, Python, types, tests with a coverage gate). A local runner would re-run that inside a simulated GitHub job, which is slower and no more true.

## Part 2. The runners

What each runner does, from its own documentation. None was run here.

| Tool                                              | How it runs a workflow                                                                                                                                                                                                                                                                               | What you need                                                       | Maturity                                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [act](https://github.com/nektos/act)              | Reads `.github/workflows`, builds or pulls a container per job and runs the steps in it. Event payloads have to be supplied for some events. The artifact server is not started unless you pass `--artifact-server-path`, and artifacts cannot be fetched from another run.                          | Docker (or a Docker-compatible engine)                              | 72,885 stars, MIT, created 2019. The default choice, and the one every other tool compares itself to                                                                                                                                                                                                                                                                                              |
| [wrkflw](https://github.com/bahdotsh/wrkflw)      | Rust runner with a `gate` command meant for a pre-push hook. Every run ends with a verdict: `verified`, `partial` with what was not checked, or `nothing_checked`. `compare <run URL>` checks the tool itself against a finished GitHub run, job by job, and the README publishes the disagreements. | Docker or Podman; Kubernetes and a no-container mode also           | 3,369 stars, MIT, created March 2025. Honest conformance tables, including 53 differing jobs out of 115 on repos it had not seen before it was fixed against them                                                                                                                                                                                                                                 |
| [local CI](https://github.com/redwoodjs/local-ci) | Replaces the GitHub API that the official runner talks to, so the same runner binary executes the job locally. Pauses on failure with the container alive so a failed step can be retried, and runs against the working tree rather than a commit.                                                   | Docker (OrbStack or Docker Desktop on macOS)                        | 818 stars, created February 2026. Aimed at AI agents as much as at people                                                                                                                                                                                                                                                                                                                         |
| [rehearse](https://github.com/plsft/rehearse)     | `rh run` executes the workflow as host subprocesses or in a container, with 18 built-in action shims, and can also offload to a paid VM. Its README lists remote reusable workflows, OIDC and concurrency cancellation as gaps.                                                                      | Node, and optionally a container backend. Host mode needs no Docker | 3 stars, created May 2026. Its speed claims are its own benchmark against act                                                                                                                                                                                                                                                                                                                     |
| earthly                                           | Does not run a GitHub Actions workflow at all: it runs Earthfile targets, each in a container, on a laptop or in CI                                                                                                                                                                                  | Docker or Podman                                                    | 12,054 stars, MPL-2.0, created March 2020. **Unmaintained:** Earthly Technologies ended active maintenance of the open source project and shut down Earthly Cloud, Satellites included, on 16 July 2025. The last release is v0.8.16 of that date, and the only commits since are the unmaintained notice itself; the company now sells Earthly Lunar. A community fork, EarthBuild, continues it |

## Part 2. One binary, no container runtime

The question here is narrower than "is there a CI tool": which open source runners ship as a single binary and can run a check on a repo with no container runtime underneath. The dependency is the whole point, because the machines that push here have none.

What each one needs besides its own binary, read from its own repository and docs:

| Tool            | What it is                                                  | What you need besides the binary                                                                                                                                                                                                                                                          |
| --------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| act             | Reads `.github/workflows` and runs each job in a container  | Docker, or an engine that speaks its API. No runtime, no act                                                                                                                                                                                                                              |
| wrkflw          | Reads `.github/workflows`; one Rust binary                  | Nothing, if you pick the right mode: auto prefers Docker, then Podman, and falls back to emulation, and `--runtime emulation` or secure emulation runs the steps as host processes with no container at all. It is the only workflow runner here that will run on a machine like this one |
| dagger          | Pipelines written as code, executed as container operations | An engine, which is itself a container: Docker or Podman on the machine, or Dagger Cloud                                                                                                                                                                                                  |
| earthly         | Earthfile targets, executed in containers                   | Docker or Podman, plus the project being maintained, which it is not: see above                                                                                                                                                                                                           |
| woodpecker      | A CI server with agents; pipelines are its own format       | A server, an agent, and containers for the steps. `woodpecker-cli exec` runs a pipeline locally, and the docs assume containers throughout                                                                                                                                                |
| act_runner      | The runner for Gitea Actions                                | A Gitea instance to register with, and Docker for container jobs; host jobs run on the machine itself                                                                                                                                                                                     |
| lefthook        | A git hook manager, one Go binary                           | Nothing. It runs whatever commands its config names, and it does not read `.github/workflows`                                                                                                                                                                                             |
| pre-commit      | A hook manager with per-language environments               | Python 3                                                                                                                                                                                                                                                                                  |
| `npm run check` | What these repos already carry: the same checks CI runs     | Node. No runner, no workflow, no daemon, and it is what the repos use today                                                                                                                                                                                                               |

**For running a workflow with no container runtime, one tool qualifies, and only in a mode it does not default to:** wrkflw's emulation, which its own docs put behind Docker and Podman for the answer closest to GitHub. Everything else either needs a runtime, a server, or a pipeline format of its own.

**For running a check on a repo with no daemon, it already exists and it is not a CI runner:** `npm run check` in these repos, or lefthook as a single binary if the same check should also be a git hook. A runner adds the workflow layer on top, which is the part that costs.

**What building one would cost.** Reading `.github/workflows` means implementing the expression evaluator, the matrix expansion, the step and job contexts, the artifact protocol and the cache API: act has had seven years and 73,000 stars to get there, and wrkflw, nine months old, still differed on 53 of 115 jobs in its own sweep of repositories it had not been fixed against. A binary that runs a type check, a lint and a test without reading the workflow is small, and it is `npm run check`. And neither version would touch the drift problem this note is about: drift is a pin, and the pin is checked in patuh, not by anything that runs locally.

## Part 2. What I would do

**Do not add a local runner to the 85 repos.** Three reasons, in order of weight:

1. **The thing it would catch is already caught, or cannot be.** The failures that cost time this month were wrong commit identities and stale pins, and those are checked in CI on every push. A runner on the agent's machine would not help, because the agent machine has no container runtime: `docker` and `podman` are both absent here, checked today.
2. **The checks already run locally without a runner.** `npm run check` is the same set CI runs. Adding a runner adds a second way to run them, not the first.
3. **The minutes are free.** The usual argument for running CI locally is cost, and for public repos there is none.

**Where a runner does pay: editing a workflow file.** That is the one case with no local substitute. Install act on a machine that has Docker and use it there, ad hoc, when a workflow changes. It needs no repo changes and no pin to maintain.

**Earthly is the cautionary case, not a candidate.** It is a build tool with its own Earthfile format, so it would not run the workflows this page is about, and it would not touch drift: a repo would still need its pin, and Earthly would add an Earthfile to keep in step with the check it duplicates. Its cost per repo is an Earthfile, a container runtime on every machine, and a community fork to track, for a project whose company stopped maintaining it in July 2025. That last part is the headline: 12,000 stars and a hosted service are not a promise, and the same is true of anything in the tables above.

**Watch wrkflw rather than adopt it.** It is the only one of the four that treats an agent as the user: JSON output on every command, a recorded run history, and an MCP server. Its verdict language is the right shape for a pre-push gate. If agent machines ever get a container runtime, it is the one to try first, with its own conformance data as the reason to trust a `verified` and to distrust a `partial`.

## What the options cost

Repos touched and work, for each option, counted on 25 December 2026.

| Option                                 | Repos touched                                                                    | Work                                                                                                                                                                                                                                                                                                                      |
| -------------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keep the installer, finish the rollout | 6 (1 carrying a copied hook, 5 with none; all 6 are forks and may be left alone) | One commit each: add the installer and the pin line, delete the copied hook body. patuh's pin check already exists, added the same morning, so a repo left on an older cetakan fails a check instead of quietly installing an older hook.                                                                                 |
| Switch to pre-commit                   | 85 plus cetakan                                                                  | A `.pre-commit-config.yaml` per repo, a hook manifest in cetakan, the identity hook rewritten to pre-commit's interface, Python on every machine that commits, patuh's drift check turned into a rev comparison, and a CI step that runs `pre-commit run --all-files`. It also will not install in the agent environment. |
| Switch to lefthook                     | 85 plus cetakan                                                                  | A `lefthook.yml` per repo pointing at one remote config, a binary on every machine, and a rule that the ref it names never moves. The identity check becomes a job in the shared config.                                                                                                                                  |
| Add a local runner                     | 0 to 85                                                                          | act for workflow edits: one install, no repo changes. A runner wired into every repo as a pre-push gate: 85 repos plus a container runtime on each machine that pushes, which the agent machines do not have.                                                                                                             |

## Unverified, and what would settle it

- **The four runners were not run.** Everything about act, wrkflw, local CI and rehearse is from their README and docs. Their speed numbers are their own benchmarks. Settling it means running one workflow from a real repo through each on a machine with Docker, and comparing the verdict with the GitHub run.
- **Whether lefthook can pin a commit sha.** Its docs say a branch or tag name, and a full sha failed to sync in our test with `exit status 128`. That may be a limitation or our usage; its issue tracker would settle it.
- **pre-commit against a moved tag on a remote repo.** It warns that a mutable ref is never updated after first install, which is the right behaviour. We tested the warning on a local path clone only.
- **Earthly's fork was not looked at.** The README points to EarthBuild as the community continuation; its release cadence and what it changed were not checked, because Earthly does not fit the job either way.
- **Windows.** The installer is POSIX shell. None of the 85 repos is developed on Windows, and it has not been tried there.
- **Forks are outside the pin check.** patuh skips forks, and all six repos still without the installer are forks, so a fork left behind would be noticed by a person reading, not by a check.

## Sources

- <https://pre-commit.com/>: read, and pre-commit 4.6.2 installed and run in a throwaway repo.
- <https://lefthook.dev/configuration/remotes/> and <https://lefthook.dev/configuration/ref/>: read, and lefthook 2.3.3 installed and run in a throwaway repo.
- <https://github.com/nektos/act> and <https://nektosact.com/usage/index.html>: read only.
- <https://github.com/bahdotsh/wrkflw>: read only, including its conformance tables and its list of what is not yet supported.
- <https://github.com/redwoodjs/local-ci>: read only.
- <https://github.com/plsft/rehearse>: read only, including its own list of gaps.
- <https://github.com/earthly/earthly>: read, including the notice at the top of its README that the project is no longer maintained and that Earthly Cloud was shut down on 16 July 2025, and its releases and commit dates through the GitHub API.
- <https://github.com/dagger/dagger>, <https://github.com/woodpecker-ci/woodpecker> and <https://gitea.com/gitea/runner>: read only.
- <https://github.com/bahdotsh/wrkflw/blob/main/docs/runtimes.md>: read, for what emulation and secure emulation run without a container.
- <https://docs.github.com/en/actions/sharing-automations/reusing-workflows>: read, for the `workflow_call` form and how a caller pins a ref.
- <https://github.com/irvan-putra/cetakan/tree/main/ci>, including `install-hooks.sh` and `hooks.pin`: read, and the installer run in fresh clones of kembang.
