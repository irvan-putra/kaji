# pull_request_target: what the event grants, how a fork reaches it, and what the December block changed

Markdown copy of <https://vanipy.com/kaji/pull-request-target/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 22 Dec 2026

`pull_request_target` exists so that a workflow can react to a pull request from a fork with the base repository's own authority: the repository's read/write token and its secrets. In the shape GitHub ships it is safe, because the workflow that runs comes from the default branch and the fork's code is never checked out. It becomes the classic "pwn request" when the workflow also checks the fork's code out and then runs anything from it, because a stranger's build script then executes with your token in memory and your secrets in the environment. From 2 December 2026 GitHub blocks the event by default in public repositories unless a repository or organisation policy allows it. **Checked 22 Dec 2026.**

What was read for this note: GitHub's [Securely using pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target), the [2 November 2026 announcement](https://blog.github.com/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/) and the [2 December 2026 enforcement notice](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/), and GitHub Security Lab's [Preventing pwn requests](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/). Nothing was run: no repository was configured, no workflow was triggered, no policy was changed, and no attack was reproduced. The mechanics below are what those pages say, and where the Security Lab post is the only source for a detail it is named.

## What the event grants

A workflow triggered by `pull_request_target` runs in the context of the repository the pull request targets, not the fork that opened it. The docs put the grant in one sentence: the job "receives the base repository's `GITHUB_TOKEN` and access to repository and organization secrets". That is the same trust a `push` gets, and it is deliberate, because those are the permissions needed to label a pull request, comment on it, triage it, or post an authenticated status check back to it.

The event is unusual in the other direction too, and this is the part that makes it safe by default: the workflow file itself, and any `actions/checkout` call that does not name a `ref`, are taken from the base repository's default branch. Only code you already merged runs, which is why GitHub can hand it secrets at all.

## What `pull_request` does instead

`pull_request` (with `pull_request_review` and `pull_request_review_comment`) is the event that assumes the code is hostile. It runs the workflow file from the pull request's merge commit, which for a fork is written by someone with no write access, and it pays for that with three restrictions: a read-only `GITHUB_TOKEN`, no other secrets, and fork approval policies that stop a stranger from using the repository as free compute. Its checkout defaults to the merge commit, so the code that runs and the workflow that runs it are consistent.

| Aspect                              | `pull_request`                                       | `pull_request_target`                         |
| ----------------------------------- | ---------------------------------------------------- | --------------------------------------------- |
| Workflow file that runs             | the pull request's merge commit, so a fork writes it | the base repository's default branch          |
| `GITHUB_TOKEN`                      | read-only                                            | read/write, within what the repository allows |
| Repository and organisation secrets | withheld                                             | available to the job                          |
| `actions/checkout` with no `ref`    | the pull request's merge commit                      | the default branch                            |
| Fork approval policy                | applies                                              | not the same protection                       |

## How a fork's code ends up running anyway

The event is usually chosen for the wrong reason: someone wants a fork's pull request to go through CI, and that CI needs a secret, a private registry or a write token to post results. The shortcut is to keep `pull_request_target` and point the checkout at the pull request's head:

```yaml
# INSECURE. The docs publish this shape as an example only.
on:
  pull_request_target:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
        with:
          ref: ${{ github.event.pull_request.head.sha }}
      - name: Test
        run: make test
```

The checkout step alone executes nothing, and that is the detail people stop at. The docs are precise about the second half: "The vulnerability is completed by the next step that runs code checked out into the current working directory." Unless a `path` input is set, `actions/checkout` writes the tree into `$GITHUB_WORKSPACE`, which is the directory the following steps run in, so `make test` reads the fork's `Makefile`.

Execution does not need a build step to look like one. The docs list the obvious shapes and then the less obvious: checking out the head or the merge ref and then building, testing or otherwise running the result; setting `repository:` to the fork to pull its branch directly; and fetching the pull request's code outside `actions/checkout` at all, with `git fetch`, `gh pr checkout` or an artifact downloaded from a fork's `pull_request` run, and then running it. They also name what counts as running it: `npm install` and `npm run build` execute scripts the pull request can add, and configuration files and dependencies the code brings with it are code too.

## What the attack looks like

The attack needs no cleverness, which is why Security Lab has reported it to real maintainers. Someone with no write access forks the repository and edits a file the workflow will run: a `Makefile` target, a `preinstall` or `postinstall` script in `package.json`, one more test file in the suite, a Gradle task, or a config the build reads. They open a pull request. The workflow file comes from your default branch, so your code runs and the checkout writes their tree into the workspace; the next step runs, and their script runs inside a job that holds your token and your secrets.

What the script does then depends on what it can reach. It can print a secret, which matters when the repository is public and the log is too. It can post it to an endpoint outside GitHub. It can use the write token to push a commit, move a tag or publish a release, or to comment on its own pull request with what it found. Two details make this worse than it reads. The job is privileged even when the workflow references no secret at all, because the read/write token is in memory and any program in the job can use it. And `actions/checkout` writes that token to disk for later steps by default, through `persist-credentials: true`, so code that runs after it can simply read the file (Security Lab). The run can finish green, so nothing about the result prompts anyone to look.

None of this is unique to `pull_request_target`. The docs say it plainly: any event that runs with secrets can produce the same bug if it checks out, downloads and runs untrusted code, so an `issue_comment` workflow that fetches a fork's branch, or a `workflow_run` workflow that runs a binary a fork's build produced, is vulnerable in the same way.

## The default block, and what it changed

GitHub now ships a default Actions event policy that blocks `pull_request_target` in public repositories. The dates are worth keeping straight, because the change was announced twice and the second notice only moved the clock:

- **2 November 2026**: the rule is announced through workflow execution protections. It starts in _evaluate mode_, so a repository can see which runs it would block without anything being blocked. Enforcement is announced for that same day, then moved.
- **9 and 16 November 2026, 16:00-18:00 UTC**: two brownouts. Inside each window, a `pull_request_target` run blocked by the default rule fails with an error annotation and does not execute; outside it, the rule returns to evaluate mode and the run goes ahead with a warning.
- **2 December 2026**: permanent enforcement. From that Wednesday the event is blocked by default in affected public repositories "unless an applicable GitHub Actions event policy explicitly allows" it.

What "affected" means is narrower than "every public repository". Private and internal repositories are not covered, and neither is GitHub Enterprise Server. The change applies to public repositories on GitHub Free, GitHub Team and GitHub Enterprise Cloud. A policy that a repository or organisation already configured still applies, so a repository that had deliberately allowed the event sees no change on 2 December; one that never configured anything loses the event. The policy can name specific workflow files rather than the whole repository, and Policy insights is where blocked runs show up.

Alongside the policy there is a second, separate protection inside `actions/checkout`: checking out a fork's pull request head refs now needs `allow-unsafe-pr-checkout: true`. The input is named that way on purpose, so it is visible in review and in static analysis. It covers fork pull request refs and nothing else: fetching other untrusted code with `git fetch` or `gh pr checkout`, or running a downloaded artifact, is outside what it checks.

## Who has to do something

A public repository with a workflow that uses the event and no policy allowing it: the workflow stops running, and Policy insights says which runs were blocked. A repository that already allowed the event by policy: nothing changes, including the vulnerability, if the workflow still runs fork code. A private or internal repository, or anything on Enterprise Server: the default does not reach it, and the risk is exactly what it was before December. A fork of a public repository is itself a public repository, so the default applies to it too.

## What to do instead

**Use `pull_request` if no secret is needed.** The docs start here, because most workflows that reach for the target event only wanted to react to a pull request and can do it with a read-only token. Labelling, triage, comments and ordinary tests do not need the privileged context.

**Split the workflow when secrets are needed.** The pattern GitHub documents, and the one Security Lab walks through, is two workflows: an unprivileged `pull_request` workflow that builds or tests the fork's code, writes its result as an artifact and stops; and a `workflow_run` workflow that starts when the first finishes, holds the write token and the secrets, and only reads that artifact. The second workflow is privileged, so the artifact is data and never a program: Security Lab's example downloads it into `${{ runner.temp }}/pr` with the comment "do not extract in the workspace dir that may contain executable scripts", and says directly that running a binary built from an untrusted pull request in the privileged workflow would be the same vulnerability again.

**If the event is genuinely needed, keep the code as data.** The docs allow for workflows that check out a fork's code with elevated trust, for example to produce a coverage report against a private registry, and they set the bar at never executing it. In practice that means a `path` outside `$GITHUB_WORKSPACE` and no build, test or install command run against it; `persist-credentials: false` so the token is not left on disk; the least `permissions` the job can work with and only the secrets it actually uses; and an isolated, ephemeral runner when the job runs on your own hardware.

**Watch the cache.** Workflows triggered by the event get read-only access to the default branch's cache scope: they can restore entries but not create or overwrite them, so they cannot poison what another workflow later restores. A save attempt fails, the step and the job carry on, and the failure is a warning in the log. Declaring a write-capable `cache-mode` on such a workflow turns the risk back on, so a cache that needs filling should be filled from a `push` workflow instead.

**Turn the event back on deliberately.** Allowing it takes an event policy scoped as narrowly as the workflow file, and checking fork heads out takes `allow-unsafe-pr-checkout: true` in the checkout step. The docs' order is: confirm the workflow does not execute the checked-out code, then opt out. Doing it the other way round restores the vulnerability and hides it behind a setting that reads like a fix.

**Gate on a label only as a stopgap.** Security Lab describes the `types: [labeled]` pattern, where a workflow runs only after someone with write access labels the pull request "safe to test", and then names its flaw: the attacker can push a new commit after the label and before the run starts. It is a temporary measure, not a fix.

**Remember that a fix does not reach pull requests already open.** Security Lab's gotcha: a pull request keeps using the workflow file as it existed when the pull request was opened, so a pending pull request can still run the vulnerable version after the workflow is repaired. Closing or rebasing those pull requests is part of the fix.

## Sources

All read on 22 December 2026.

- GitHub Docs, [Securely using pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target), for the grant, the contrast with `pull_request`, the insecure checkout shape, the vulnerable patterns, the default policy, the hardening list, the cache rule and the `allow-unsafe-pr-checkout` input.

- GitHub Changelog, [pull_request_target blocked by default December 2](https://blog.github.com/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/), 2 November 2026, for evaluate mode, the two brownout windows, the original date and the products covered.

- GitHub Changelog, [pull_request_target enforcement begins December 2](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/), 2 December 2026, for the enforcement date, the unchanged scope, the existing-policy carve-out, Policy insights and workflow-file scoping.

- GitHub Security Lab, [Keeping your GitHub Actions and workflows secure, Part 1: Preventing pwn requests](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/), for the attack in maintainers' own words, `persist-credentials`, the two-workflow example, the label race and the open-pull-request gotcha.
