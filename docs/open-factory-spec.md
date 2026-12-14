# Open Factory Spec: software factories as YAML, read

Markdown copy of <https://vanipy.com/kaji/open-factory-spec/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Repo note · 14 Dec 2026

**Short version.** Warp published the Open Factory Spec v0.1 on 9 December 2026 under the MIT licence: a directory layout and nine JSON Schemas for describing a software factory, with a 161-line specification and nine short guides. It is a format, not a program. No parser, validator or runnable example ships in the repository. The format is coherent and the specification's own examples pass its own schemas, which I ran. The product is a different version: Warp Factories defines factories in `v1alpha1` (`v1alpha2` in the product page's sample), and all 22 examples in Warp's own examples repository fail the v0.1 schema, on `schemaVersion` plus keys the product has and the spec does not. **Checked 14 Dec 2026.**

Warp's launch post is dated 10 December 2026 and calls the spec a foundation for an open ecosystem; the repository was created the day before. This note reads the repository at commit `a2e08ab`, its nine schemas, Warp's product documentation, Warp's separate examples repository and the issue tracker, and reports the validation runs I did myself. Nothing was installed or executed beyond those schema checks.

## What it is

One directory tree per factory, rooted at `factory.yaml`. The tree is the whole definition: prompts, orchestration, triggers, sandboxes, credentials by name, evaluators and benchmarks, all as YAML and Markdown files that live in version control.

| Path                                | What it declares                                                                                                                |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `factory.yaml`                      | Repositories, code forges, default model or harness, secrets by name, MCP servers, network policy, and an optional blueprint    |
| `workers/<name>/worker.md`          | An agent: frontmatter for model, harness, runner and permissions, Markdown body as its instructions. Exactly one is the foreman |
| `stages/<name>.md`                  | Stage prompts a blueprint can reference instead of inlining                                                                     |
| `automations/<name>/automation.md`  | Triggers (forge events, cron, webhooks) plus the prompt a firing dispatches                                                     |
| `runners/<name>.yaml`               | Sandbox OS, architecture, container image or OS version, compute shape, setup commands                                          |
| `webhooks/<name>.yaml`              | An inbound source, authenticated by token, URL token or signature                                                               |
| `scorers/<slug>/scorer.md`          | An LLM-as-a-judge rubric with labels, a passing score and a sampling rate                                                       |
| `benchmarks/<suite-slug>/`          | A comparison matrix over models or harnesses, with tasks pinned to exact commit SHAs                                            |
| `skills/`, `workers/<name>/skills/` | Shared or worker-scoped `SKILL.md` procedures, using the open Agent Skills format                                               |

The README states three goals: version the factory, reproduce it, and improve it by measuring. The second is the load-bearing one. Warp's claim is that the definition is separate from the infrastructure that runs it, so the same tree could run on another runtime.

## What it actually does

It declares, and it stops there. The repository has no parser, no validator, no CLI and no runtime. What it has is a specification of what a runtime must do with the tree, written down in `SPEC.md` because JSON Schema cannot express it: two inheritance chains (`workerDefaults` to `worker.md` to `automation.md`, and `scorerDefaults` to `scorer.md`), when `null` means inherit and when it means clear, lists that replace rather than merge, stage execution inline when the worker matches the scope and as a child run when it does not, gates that pause until a human answer satisfies their `outputs`, and reachability rules for the graph.

The transitions are prose. The README says transitions "are written in natural language so agents can decide the right path forward". That is a design choice with a consequence: the shape of the work can be checked statically, but which edge a run takes is a model's judgment at run time. A stage graph is not a program.

The schemas are strict at the core and open at the edges: objects reject unknown keys except ones prefixed `x-`, and the spec suggests a namespaced key such as `x-warp` for a runtime's own settings. That is a sensible escape hatch, and it is also how the product keeps settings the spec does not describe.

## How it is built

Small and hand-written. Two commits on `main`, dated 9 and 10 December, both by Ben Holmes at Warp. A 161-line `SPEC.md`, nine JSON Schema 2020-12 files, nine component guides, and three diagrams (about 460 KB of PNG). There is no CI workflow, no test suite, no `CONTRIBUTING` file, no governance document, no issue templates, and no release or tag.

The schemas carry no `$id`. They reference each other by bare filename, for example `common.schema.json#/$defs/nonEmptyString`, so a validator cannot resolve anything until the caller builds a registry or supplies a base URI. That is a small papercut rather than a defect, but it means "clone and validate" does not work out of the box, and the repository does not ship the missing piece.

The examples are somewhere else. The README points at `warpdotdev/warp-factory-examples`, whose own README says its examples use Warp Factories schema version `v1alpha1` and are "not directly interchangeable with Open Factory Spec `0.1` documents". Its CI validates each example by posting the files to Warp's hosted validation service, not by running the schemas published in the spec repository.

## What I measured

| Check                                                                                                               | Result       |
| ------------------------------------------------------------------------------------------------------------------- | ------------ |
| The nine schemas parse and compile as JSON Schema 2020-12                                                           | 9 of 9 pass  |
| The spec's own examples in `docs/` validate against the schema they name (factory, worker, runner, webhook, scorer) | 5 of 5 pass  |
| The blueprint snippet in the README, placed inside a minimal valid factory                                          | pass         |
| Warp's 22 published examples against `factory.schema.json`                                                          | 0 of 22 pass |

Method: Python 3 with `pyyaml` and `jsonschema` 4.26, the nine schemas loaded into a registry keyed by filename, the spec at `a2e08ab` and the examples repository at `3d3bc5d`, run on 14 December 2026.

Every one of the 22 failures starts on line one: `schemaVersion` is `v1alpha1` where the schema requires the constant `"0.1"`. The rest of the errors are keys the product has and the spec does not: `alias` in 20 of 22, `credentialStrategy` in 2, a `github` block in 1, and `workerHost` inside `workerDefaults` in the self-hosted example.

What that does not mean: the format is not broken. The spec's own documented examples are consistent with its own schemas, and the cross-file rules in `SPEC.md` read as if they were written from a working system. What it means is that the published examples are examples of Warp's product format, not of this specification, and a reader who copies one and checks it against v0.1 gets errors on the first line. Issue #2 from an outside contributor says the same thing from the other direction, with its own ajv run.

## Licence and who controls it

MIT, "Copyright (c) 2026 Warp". The README says the spec "is initially maintained by Warp, with the intention of opening its development to broader ecosystem participation over time". There is no contribution guide and no stated process, so "open" here means a permissive licence and a public issue tracker, not shared control.

The tracker is the most encouraging part. Five issues opened in the first three days, all from accounts outside Warp, and each one is about something the format cannot yet express rather than a typo. Four branches answer them, and three of those branches were written by `warp-agent-staging[bot]`, Warp's own agent, one commit responding to each issue. The loop is: an outside issue, then Warp's agent writes the branch. Whether the outside author gets to shape the result is the thing to watch.

## How active it is

Fast for four days old and thin underneath. The repository was created on 9 December; when I checked on 14 December at 16:46 WIB it had 1,273 stars, 84 forks, 5 open issues and one closed pull request. A news write-up on 11 December recorded 304 stars and 17 forks, so the count roughly quadrupled in three days. The Hacker News submission of the launch post, from 11 December, had 2 points and 1 comment when I looked.

Attention is not the same as use. Two commits on `main`, no release, no tag, no published changelog, and I did not find a third-party runtime, validator or editor plugin in a GitHub search on 14 December. The only working validator I found is Warp's hosted one, which the examples repository calls.

## Claimed and demonstrated

| Claim                                                            | Where it comes from    | Status                                                                                                                                     |
| ---------------------------------------------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Open, MIT licensed                                               | Repository             | Demonstrated: licence file, schemas and docs are all public                                                                                |
| "Independent of the infrastructure that runs it"                 | README                 | Claimed: the only runtime is Warp's, and it runs a different schema version                                                                |
| Others are free to adopt it, extend it and build implementations | Launch post            | Permitted, not yet done: no third-party implementation found                                                                               |
| Governance controls                                              | Launch post and README | Partial: secrets by name, network policy and human gates are in v0.1; roles, capabilities, credentials and lanes are an open proposal (#3) |
| Developed from factories "merging tens of thousands of PRs"      | Launch post            | Vendor claim, not independently checkable                                                                                                  |
| 63% lower cost on some task types                                | Warp's benchmark post  | Warp's own WarpBench result, published by Warp                                                                                             |
| Scorers and benchmarks measure quality                           | README                 | Described in schema and docs; no scores, runs or results are published in the spec repository                                              |

## What the open issues say is missing

- **A check gate a script can decide.** Today a gate waits for a person and a transition is prose, so tests and linters have no deterministic place in a blueprint (#2).
- **Roles, capabilities, nodes, accounts, credentials and lanes.** Access is spread across `secrets`, `mcpServers`, `harness.auth` and skill folders, and the spec says nothing about what happens when there is more work than capacity (#3).
- **A record of which benchmark run validated the configuration in use.** A worker's model can change at three levels and nothing marks the factory as unvalidated afterwards (#4).
- **Shared components.** `extends` is rejected by the validators even though Warp supports reusable blueprints and workers (#5).
- **Portable hooks.** Warp's own hooks and config checks are not in the open spec; the proposal is to add them in v0.2.0 (#6).

Read together, the five are a map of the boundary: what v0.1 covers is the shape of a factory, and what it leaves out is how access, capacity and verification work inside one.

## Trying it

No install, no account. Clone the repository, install two Python packages, and build the registry the schemas need:

```sh
git clone https://github.com/warpdotdev/open-factory-spec
pip install pyyaml jsonschema
```

```python
import glob, json, os, yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012

schemas = {}
for p in glob.glob("open-factory-spec/schemas/*.schema.json"):
    name = os.path.basename(p)
    schemas[name] = json.load(open(p))
reg = Registry().with_resources(
    (n, Resource.from_contents(s, default_specification=DRAFT202012))
    for n, s in schemas.items()
)
v = Draft202012Validator(schemas["factory.schema.json"], registry=reg)
for err in v.iter_errors(yaml.safe_load(open("my-factory/factory.yaml"))):
    print(list(err.path), err.message)
```

A tree written to v0.1 passes. Any example copied from Warp's examples repository fails on the first line, which is the mismatch described above rather than a mistake in the tree.

## Where it sits

It is the other half of the argument in [Lauren Tan's deterministic-tooling list](https://vanipy.com/kaji/software-factory/). Her claim is that the codebase should govern what agents produce: types, linters, property tests, CI gates, so results get more predictable without more prompting. The Open Factory Spec governs the agents' configuration instead, and leaves the checks to prose transitions and human gates, which is exactly the gap issue #2 wants to close. The two meet at that gate: a factory format is only as deterministic as the checks it can name.

One assumption worth naming: every part of this format assumes a cloud runtime with sandboxes, model routing and a hosted control plane. There is nothing in it for a program that runs on one phone with a local model, which is not a criticism, only a boundary.

## Sources

- <https://github.com/warpdotdev/open-factory-spec> - the repository at `a2e08ab`: README, SPEC.md, schemas, docs, branches, commits and licence.
- <https://github.com/warpdotdev/open-factory-spec/blob/main/SPEC.md> - the normative v0.1 rules read in full.
- <https://github.com/warpdotdev/warp-factory-examples> - the 22 examples, the `v1alpha1` notice in its README, and its validation workflow.
- <https://www.warp.dev/blog/introducing-the-open-factory-spec-an-open-specification-for-software-factories> - the launch post, 10 Dec 2026, with the "tens of thousands of PRs" line and the ecosystem framing.
- <https://www.warp.dev/open-source/open-factory-spec> - Warp's own page for the spec.
- <https://docs.warp.dev/factories/factory-as-code/> - the product's format, including routers, self-improvement files and `workerHost`, none of which are in v0.1.
- <https://www.warp.dev/factories> - the implementation, and the `v1alpha2` sample on that page.
- <https://www.warp.dev/blog/warp-factory-benchmarks> - Introducing Factory Benchmarks, 3 Sep 2026, the 63% cost claim and how WarpBench was run.
- <https://github.com/warpdotdev/open-factory-spec/issues> - issues #2 to #6, read 14 Dec 2026.
- <https://news.ycombinator.com/item?id=50854230> - the Hacker News submission, 2 points and 1 comment on 14 Dec.
- <https://draftship.dev/news/warps-open-factory-spec-defines-software-factories-as-yaml> - Draftship, 11 Dec 2026, recording 304 stars and 17 forks two days after publication.

Repo note, 14 Dec 2026. Read from the repository, its schemas, Warp's product docs and examples, and the issue tracker; the four validation results above are my own runs, with the method stated. Nothing was installed or executed beyond those checks, and no Warp account was used. Not sponsored; no affiliate links.
