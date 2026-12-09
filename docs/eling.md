# Eling: a local memory engine for coding agents, read

Markdown copy of <https://vanipy.com/kaji/eling/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 9 Dec 2026

Irvan pointed at <https://github.com/withabdul/eling> on 9 Dec 2026 and asked for a note on it plus a roadmap entry for Denyut and one for Daya. The facts below come from the repository itself: README, docs, source tree, releases, CI receipts and the GitHub API. Each claim is marked verified (we read it there) or unverified (not checked by us). Nothing was installed or run: no build, no benchmark, no binary.

## What it is

**Verified (repo and GitHub API):** a memory engine for AI coding agents, written in Rust, backed by one local SQLite file, with no cloud account in the default path. It plugs into Antigravity, Codex CLI, Cursor and OpenCode through lifecycle hooks, and into any MCP client through a server the README now marks deprecated. The author is Shohih Abdul ([withabdul](https://withabdul.com/), Bandung). The repository was created on 6 Dec 2026 and last pushed on 9 Dec 2026: 84 commits, 12 releases (v0.1.0 on 6 Dec to v0.5.4 on 9 Dec), 63 stars, 2 forks, 0 open issues and 4 closed bug reports. "Eling" is Javanese for to remember.

**Unverified:** the name is not free. <https://eling.io/> is a different product with the same name, and a search for the project finds the repo, the author's site and auto-generated directory listings, not a review or a discussion.

## How it works

**Verified (README and docs):** the design splits memory into three planes. Every turn and verified tool receipt is stored verbatim in SQLite in WAL mode, with an ISO-8601 timestamp, a SHA-256 hash and a scope URI, and no LLM call on the write path. Standing rules and preferences are rendered into a small static file (`rules/AGENTS.md`, under 180 lines and 20 KB) at the top of the prompt, kept byte-identical so the prompt cache still hits. Curated items sit on top with lineage: source event ids, a supersedes chain, and a status.

Recall fuses three channels: full-text BM25 through SQLite FTS5, local dense embeddings (Ollama or any OpenAI-compatible endpoint, or optional local ONNX through fastembed), and a one-to-two-hop entity graph, joined with reciprocal rank fusion, query expansion and an exact literal grep fallback for error codes and symbols. A one-shot background pass called sleep consolidates off the request path under a PID-plus-TTL lease: it anchors relative dates, clusters repeated tool failures, folds same-day notes, decays unused items and backfills vectors. "Forget X" is one transaction over the event, the dependent items, the FTS rows, the vectors, the graph links and the rules file.

**Verified (README and docs):** spaces scope every row by a scope URI with write-single and read-merge, keep a per-author trust score with a 30-day half-life, and mark two tied claims as contested instead of letting the last write win. A separate decision layer takes a question plus a closed set of answers (`noul`, `choice`, `score`) with a confidence, and has four providers: an offline heuristic, Gemini, the hosted TypeSafe Jev API, and a generic HTTP endpoint. Every provider fails open to the heuristic on a timeout.

## What is real

**Verified (we read the tree and the runs):** 27,101 lines of Rust across `src/`, `tests/` and two benchmark harnesses, and the module map in the README matches the files. CI runs formatting, clippy and the test suite on Ubuntu, Windows and macOS. Releases carry real binaries for x86_64 Linux, x86_64 Windows, x86_64 macOS and aarch64 macOS, plus install scripts for both platforms, and the newest release adds a self-updater that checks a SHA-256 sums file before swapping the binary.

**Verified (CI receipts):** the benchmark numbers are receipts from their own CI, each linked to a workflow run and a commit, not slides. On LongMemEval-S, all 500 questions: coverage@5 97.7%, any@5 99.6%, strict_all@5 94.6%, NDCG@10 0.966, and no misses@50. With embeddings off (FTS5 only): coverage@5 92.9%, any@5 98.0%, and the whole 500 in 47.2 s with no GPU and no API key. On LoCoMo, blind and untuned: coverage@5 87.9%, any@5 93.4%. End-to-end QA 92.2% (461 of 500) with Deepseek V4.1 Flash answering and an LLM judge, 83.0% with thinking turned off. Latency from the committed JSONL: 10 ms p50 for pure recall with FTS only, 51 ms with the embedding channel, 96 and 150 ms for cold ingest plus recall.

## What to read with care

- **The 99.6% badge is any@5**, meaning at least one gold session landed in the top five. The same run's own table puts coverage@5 at 97.7% and strict_all@5 at 94.6%. Three numbers, one run: pick the one that matches the question you are asking.
- **Competitor rows are the vendors' own published numbers**, with different answering models and judges. The README says so itself; it is a comparison of claims, not a single harness.
- **Four days old, one author, twelve releases.** v0.1.0 shipped on 6 Dec. Breaking changes before 1.0 are likely, and nothing here has been through a year of other people's projects.
- **MCP is deprecated** in favour of the CLI, the hooks and a skill file. Anything built on `eling mcp` is on a legacy path.
- **`install.sh` does not verify a checksum** when it downloads the release archive; only `eling update` checks the sums file.
- **No Android and no arm64 Linux build.** The release matrix is x86_64 Linux, x86_64 Windows and both Mac architectures, so a phone and a Raspberry Pi have nothing to download today.
- **Planned, not built:** a Hermes Agent integration (ROADMAP) and a centralized multi-user server mode (docs/PLAN.md, "Later").
- **Unverified by us:** the benchmarks themselves, the latency numbers, the claim of sub-5 ms writes, and whether the hooks behave as described in a live session. We ran nothing.

## The license

**Verified:** the badge and `Cargo.toml` say Apache-2.0, and a `NOTICE` file is present. The `LICENSE` file is not the standard text: diffed against the canonical Apache License 2.0 from apache.org it is 51 lines apart, with wording changed in clauses 4, 5, 7 and 9 and the appendix replaced by a filled-in copyright line for the author. GitHub's own license detector reports `NOASSERTION`, not Apache-2.0. The project was relicensed from MIT on 8 Dec 2026.

**Our reading:** the intent is plainly permissive, and unlike the source-available It license that the Denyut and Daya roadmaps already cite, this one would allow code to be reused inside a product with the notices kept. But the modified text is the license you would be relying on, so read the file rather than the badge. Not legal advice.

## What Denyut could take

**Context:** Denyut keeps notes and reminders as plain JSON and maps messages to commands with hand-written rules. There is no index and no consolidation pass, so recall is a scan.

**Our judgment:** the code does not drop in. Eling is built for desktop coding agents and their lifecycle hooks, ships no Android build, and Denyut is not an MCP client. The design does transfer:

- **Verbatim first, summary second.** Store every message as it arrived and let a background pass curate it, instead of deciding at write time what is worth keeping.
- **Standing rules in one small file** at the top of the prompt, held stable, instead of re-deriving preferences every turn.
- **Forget as a transaction.** A user's "forget this" has to reach the notes, the index and any derived summary together, or the fact comes back through the summary.
- **A closed-set decision layer for intent**, which is the Jev-shaped route Denyut's roadmap already lists; eling has a working adapter.

**Not worth taking:** the LLM folding in the sleep pass (cloud), the team-space trust model (Denyut has one user), and the harness hooks (nothing to hook).

## What Daya could take

**Context:** Daya's roadmap already wants a Jev-style typed-decision route next to rules, grammar, the Bayes classifier and the in-page model.

**Our judgment, worth borrowing as ideas:**

- **A working decision schema.** A question plus a closed set of answers with a calibrated confidence, four providers, and a fail-open timeout that always returns the offline answer. That is the shape Daya would need, with the adapter and its tests already written.
- **The command surface as the contract.** ingest, recall, grep, forget and timeline, each with fixed JSON output, is what a chatbot without code needs to use memory. Daya's recipes are the same idea applied to pages.
- **Fixed render order.** Eling fixes the order of its prompt blocks (rules, evidence, contested, recent, guardrail). A recipe that fixes its output order the same way is easier to test.

**The stack does not match:** a Rust binary against Daya's Python generator and static pages, so this is a reference to read against, not a dependency.

## Next step (needs Irvan's yes)

Nothing was installed. The cheapest real check is on a laptop, not the phone: run the FTS-only build with no embedding server and no API key, ingest a week of notes, and ask the three questions that matter to Denyut. Does recall find the right note? Does forget actually remove it, including from the summary? What does one sleep pass change? That needs a yes to install a third-party binary and to feed it real notes.

## Sources and scope

- <https://github.com/withabdul/eling>: README, ROADMAP.md, docs/PLAN.md, docs/retrieval-and-sleep.md, CHANGELOG.md, LICENSE, NOTICE, Cargo.toml, install.sh, the src/ tree, .github/workflows/release.yml, docs/benchmarks/longmemeval/RESULTS.md, docs/benchmarks/locomo/RESULTS.md and the committed receipts, read 9 December 2026.
- The GitHub API for repository metadata, releases, workflow runs and issues, read 9 December 2026.
- The canonical Apache License 2.0 text from <https://www.apache.org/licenses/LICENSE-2.0.txt>, diffed against the repository's LICENSE on 9 December 2026.
- Not opened: the LongMemEval and LoCoMo datasets, the embedding model card, the harness docs for Antigravity, Codex, Cursor and OpenCode. Nothing was installed or run.
