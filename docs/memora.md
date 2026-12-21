# Memora: a memory vault your agents read over MCP

Markdown copy of <https://vanipy.com/kaji/memora/>. Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 21 Dec 2026

Memora is a self-hosted memory vault for AI agents: a folder of Markdown notes, one Rust binary that serves them over the Model Context Protocol and a web UI, and an optional notes agent called Mnemo that works the vault with your own model key. It is the shape that keeps coming up in this project: notes as files a person can open and an agent can read, with the history and the permissions around them. Read at version 3.4.0 on 21 December 2026. **Checked 21 Dec 2026.**

The vault is the part worth reading: plain markdown, a git commit per change, a Trash instead of a delete, and a list of the notes that changed outside the app. The agent surface is the other half: 89 tools over one HTTP endpoint, a key per agent, scopes and privacy rules that decide what each one may see. This note separates what the code and the documentation show from what the README claims, and then says where it stops.

**Proven vs not.** Read for this note on 21 December 2026: the README, `docs/ARCHITECTURE.md`, `docs/MCP.md`, `docs/MNEMO.md`, `docs/KANBAN.md`, `docs/INSTALL.md`, `docs/DEPLOYMENT.md`, `SECURITY.md`, `NOTICE`, `TRADEMARK.md`, `CHANGELOG.md`, `Cargo.toml`, the CI workflow and the tool catalog in `crates/mcp/src/`. Nothing was installed or run: no instance, no MCP client, no Mnemo chat, no model. The tool count below was counted in the source rather than taken from the README. Star counts, release dates and the contributor count are GitHub's own, read the same day.

## What it is

One server, one folder, one database, and a browser for the person. The whole thing is a Cargo workspace of six crates, which is the cleanest part of the design to describe because each crate owns one job:

| Piece        | What it is                                                                                                                                                                                                          |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `memora`     | The server binary. The HTTP API, the MCP endpoint, the web UI and the WebSocket all share port 8400; the SQLite database has no network port at all.                                                                |
| `memora-cli` | The operator console: setup codes, keys, tools, sessions, config, backups, and one-shot commands such as `reset-password` and `vault`.                                                                              |
| The vault    | A folder of `.md` notes with optional frontmatter and `[[wikilinks]]`. Nothing is locked in a database; the index is rebuilt in memory from the files and checked against each file's mtime and size on every call. |
| `memora.db`  | The state, not the notes: owner, settings, keys, sessions, privacy rules, activity, OAuth, retention. SQLite in WAL mode.                                                                                           |
| The web UI   | TypeScript built with Vite and served by the same binary. Overview, notes, boards, tags, brain, graph, canvas, agents, activity and settings, and installable as a PWA.                                             |

The crates point one way, which is worth a sentence because it is what keeps the vault testable: `core` owns the vault, search, the graph, git and the privacy views; `gateway` owns auth primitives; `state` owns every line of SQL; and `mcp`, `http` and `cli` sit on top of those three.

## The notes are the files

This is the part that transfers to anything else. Four decisions, each of which a person can check without the app:

- **Every note is a markdown file.** Frontmatter is optional, tags live inline or in the frontmatter, and links are wikilinks. The graph resolves a wikilink by path, so two notes with the same name in different folders stay two notes.
- **Every change is a commit.** When the vault is a git repository, changes commit with a prefix that says what happened: `create:`, `edit:`, `rename:`, `move:`, `delete:`, `folder:`, `kanban:`. History, diff, restore and snapshot read from that history, so the record is an ordinary repository somebody can clone, and rolling back a bad edit is a git operation rather than an app feature.
- **Delete is a move.** A note goes to `.Trash`, where `list_trash` shows it and `restore_trash` brings it back to where it was. Deleting for good needs an admin key and erases every earlier version too, which is the only place in the design where an agent can destroy history.
- **Changes from outside are listed, not merged.** A note added, deleted, moved or renamed by hand, by a sync tool or by a script shows under **New changes from outside Memora** until the person marks it seen; agents and Mnemo get the same list through `list_outside` and `mark_seen`. What Memora itself writes is never listed. That is a small idea with a large effect: the app admits that the folder has other writers.

Kanban boards show the same discipline at a smaller scale. A note in the Obsidian Kanban format opens as a board, and the parser keeps each card's raw lines, so a board renders back byte for byte, an edit rewrites only the lines it changes, and the note still opens in Obsidian afterwards. A note can embed as many boards as it likes with `![[Board]]`.

Search is the honest limit of the same philosophy: `search()` blends word matching over the note's name and body with `tag:` and `#tag` filters, scored by hits, name hits, phrase and position. There is no embedding model and no vector store anywhere in the repository. For a vault of hundreds of notes that is enough and needs no service; for a vault of tens of thousands it is not, and nothing here pretends otherwise.

## What an agent gets

The agent surface is one endpoint, not a plugin per tool. MCP over Streamable HTTP at `POST /mcp`, JSON-RPC 2.0, protocol `2025-06-18` preferred and `2025-03-26` or `2024-11-05` accepted, a public discovery card at `/.well-known/mcp.json` and a readable catalog at `GET /tools`. There is no stdio transport, so a client that can only launch local stdio servers needs a bridge such as `mcp-remote`.

The catalog is 89 tools plus 5 admin tools, and this is the one number in the README I counted: 72 tools are declared in `crates/mcp/src/tools.rs`, 17 in the base catalog in `lib.rs`, and 5 of those 22 are the admin ones, which comes to 94 and matches the documented 89 plus 5. The tools cover notes, folders, search, tags, graph traversal, history, locks, activity, pins, Kanban boards, changes from outside, and import and export.

The permission model is the part worth copying:

- **A key per agent.** A raw key (`memora_live_...`) is shown once and stored only as a SHA-256 hash; passwords are argon2id. OAuth 2.1 with PKCE S256 is the other door, and it ends in an ordinary API key after the owner approves the client in the browser, so revocation and the activity log apply either way.
- **Scopes and a tool list.** `mcp`, `read`, `write`, `admin`, plus a per-key list of tools and server-wide switches, so one agent can be given search and another the whole vault.
- **Privacy rules.** A note, a folder or a picture can be hidden from chosen agents, Mnemo included. The hiding is not cosmetic: a hidden path resolves as not found, listings skip it, and a folder operation that would carry a hidden item along is refused. Renames and moves are followed, so a rule keeps protecting the note it was written for.
- **An activity log.** Every agent call shows live in the UI, which is the difference between a vault an agent uses and a vault an agent is trusted with.

## Mnemo, and the model it needs

Mnemo is the built-in notes agent, in the browser or in the console. You add a provider in settings: OpenAI, Anthropic, or any OpenAI-compatible server, which the documentation names as OpenRouter, a local Ollama or LM Studio, or a router of your own. The key is sealed on the server and never sent back to the browser. That last point matters: a local endpoint is supported, so a vault that never leaves the machine is possible, but the model runs on the server next to the vault, not in the page.

What Mnemo may do is deliberately narrower than what the tools allow. It finds, reads, writes, tags, links, moves and tidies notes with the vault's own tools and shows every step; it has no web access and no shell, cannot delete anything for good or empty the Trash, cannot delete folders, import or export, read keys or change settings. Every change it makes is undoable from history. It can hand work to sub-agents that run at the same time or in the background and be messaged, stopped, finished or removed by id; it keeps its plan for the chat as a checklist on the message box; and it can use separate models for reading images, making images, reading aloud and listening. It also keeps short notes on how you like answers, which you can see and edit.

The honest reading: the vault needs no model at all. Mnemo is the optional layer that needs one, and its quality is the model's quality, not the vault's.

## How it runs, and what it needs

| Route                       | What it covers                                                                                                                                                   |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `npm i -g @codrihub/memora` | Linux x86_64 and arm64, Windows 10/11 x64, Node.js 22 or newer. Prebuilt binaries inside the package, nothing downloaded at install time.                        |
| Docker                      | `ghcr.io/codrihub/memora`, linux/amd64 and linux/arm64, two volumes for the vault and the state.                                                                 |
| Native installer            | Linux x86_64 or aarch64 with systemd; verifies the release against its `SHA256SUMS`, creates a system user, installs a hardened unit, data in `/var/lib/memora`. |
| From source                 | `cargo build --release`, and the UI from `web/`.                                                                                                                 |

The server binds `127.0.0.1:8400` by default, which assumes a reverse proxy on the same host; `install.sh --behind-proxy` does the same. `MEMORA_DOMAIN` makes requests for any other hostname return 404, trusted proxies are listed explicitly, and a loopback address in a forwarded header is ignored so nobody can pass as local.

First run is guarded properly: an instance with no owner cannot be taken over by whoever finds the port, because the operator console opens a short setup window (`memora-cli setup --minutes 15`) and the person finishes in the browser with a one-time code. It is designed as a single-owner service, which is stated in `SECURITY.md`: one account, a key per agent, not a multi-user product.

The project's own age is part of the assessment. First commit 18 October 2026, 45 changelog releases, 3.4.0 on 5 December 2026, 19 stars, no forks, one contributor in the GitHub list, and CI that runs a dependency audit (`cargo audit` and `npm audit`) next to a build and test job. Seven weeks from first commit to a 3.4.0 with nine documents and a contracts folder is unusually documented for that age, and that documentation is why this note can be specific about internals at all.

## The licence decides what can be reused

Memora is AGPL-3.0-or-later today. Versions 1.3.8 and earlier were MIT, and the `NOTICE` says that licence still applies to copies of those versions, so a reader who wants permissive code has to check which version a file came from rather than the repository's current licence.

The `NOTICE` also adds terms under section 7: any copy, modified version or work based on Memora must keep the notice file and show _Based on Memora by Codrihub Tech_ in its user interface and its README. `TRADEMARK.md` keeps the name and the logo outside the licence, so a modified version offered to others needs its own name.

For anything that is not itself AGPL, that settles the question: the ideas are readable and the code is not reusable. Reading the vault, the permission model and the kanban writer to design a different implementation is what a licence cannot stop. Copying a file into an MIT or Apache project is what the AGPL and the section 7 terms are for.

## Where it stops

- **No semantic search.** Word and tag matching only. There is no embedding step, no vector store, and no plan for one in the documents read.
- **A server, not a phone.** There is no Android or iOS app; on a phone it is the PWA over the network. The vault needs a host that stays on, which for a person means a small server or a VPS, not the device in their pocket.
- **History depends on git.** The versioning is described as active when the vault is a git repository, so a vault that is not one gets the notes and not the record.
- **Single owner.** One account with keys per agent. Two people sharing a vault share a login, and nothing in the design separates their writes.
- **Mnemo is another bill and another key**, and a hosted model sends note text to that provider. The local option exists but has to be set up deliberately.

## Unverified, and open

- Everything behavioural here comes from the repository's documentation and source, not from an instance. No note was written, no agent was connected, no board was dragged.
- How the 89 tools behave under a small local model, and whether Mnemo is usable with a 1B to 3B parameter model rather than a hosted one. The documentation lists the local endpoints; it says nothing about quality.
- Whether the git commits stay clean when two agents write at once. There is a lock tool family; its implementation was not read for this note.
- How the PWA behaves day to day on a phone for editing, and how the brain, graph and canvas views hold up on a vault of thousands of notes.
- What happens when the vault folder sits on a sync service that rewrites files underneath it. The outside-changes list suggests the authors thought about it; nothing read here says what it does to a note edited in two places at once.
- No performance figures: no vault size, latency or memory numbers were measured, and the repository publishes none.

## Sources

- Repository: [Codrihub/memora](https://github.com/Codrihub/memora), read at 3.4.0 on 21 December 2026: the README, `docs/ARCHITECTURE.md`, `docs/MCP.md`, `docs/MNEMO.md`, `docs/KANBAN.md`, `docs/INSTALL.md`, `docs/DEPLOYMENT.md`, `SECURITY.md`, `NOTICE`, `TRADEMARK.md`, `CHANGELOG.md`, `Cargo.toml`, `.github/workflows/ci.yml` and the tool catalog in `crates/mcp/src/`.
- Project site: [memora.codrihub.tech](https://memora.codrihub.tech).
- Package: [@codrihub/memora](https://www.npmjs.com/package/@codrihub/memora) on npm; container images at `ghcr.io/codrihub/memora`.
