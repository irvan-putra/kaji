# It: agent-built pages on every screen you own, two-way

Markdown copy of https://vanipy.com/kaji/it/ . Built with AI assistance (Instinct and others). Not
everything has been reviewed by Irvan.

Kaji / Research · 2 Dec 2026

It is a project by Aaryan Kapoor: a small program that runs on your own computer, next to the coding
agent you already use. The agent builds the page the task needs, a whiteboard, a floor plan, a
review board, and It shows it on any screen you own: laptop, phone, TV, any browser you pair. What
you do on the page goes back into the agent's conversation, and the agent answers on the page. The
repo's own summary is "your agent, as an app".

The repository opened on 5 October 2026 and had 251 stars and 27 forks when we checked on 2 December
2026; the latest release is v0.1.45 (16 November 2026); the project site is https://itcan.do . It
connects Claude Code, Codex, T3 Code, Pi, OpenCode and Hermes Agent, with per-app testing notes in
the docs (OpenClaw support is experimental and held back). The README says It is used every day on
Linux and has only been run on test machines on macOS and Windows so far.

## The loop

1. The agent writes a page in ordinary HTML, CSS and JavaScript.
2. It publishes the page with one command,
   `it create "Deploy plan" --id deploy-plan --file plan.html --open`, and gives you the link in
   chat.
3. You act on the page. What you did arrives in the agent's conversation as a message; where the
   agent app has no add-on, the agent picks it up with `it wait`.
4. The agent answers on the page: `it set` and `it patch` change the page's state, `it say` puts a
   line of the agent's own words above it. Chat gets a few words at most.

Pages survive the chat. A tap hours later reopens the same conversation, with what it knew, for
agent apps that have "Auto-wake" on, which they are from when you connect them until you turn it
off.

## How it runs

- Everything on your computer: a self-hosted Convex backend, fetched once from its GitHub release
  and kept only if it matches a checksum written into its source. The site listens on port 4700, the
  pages on 4701.
- Screens pair with one-time codes; a phone pairs by scanning a QR code. Screens join over your home
  network, or from anywhere over Tailscale.
- What leaves the machine, by their own network doc: the one-time backend download, a half-hourly
  update check, and usage counts under a random id (the last two can be turned off); push
  notifications through the browser's own service, with the text sealed so only that browser can
  read it; and, if you turn on Tailscale HTTPS, a certificate that puts the machine and tailnet
  names in public certificate logs. Your pages and what you do on them stay on the machine.
- State lives outside the page: a page binds elements to a JSON state (`data-it-bind`), and the
  agent changes that state from the command line. An answer updates the page in place instead of
  republishing it and losing what you typed.
- Their own numbers claim: half the code for the same whiteboard, floor-plan and homework apps, and
  "0 servers to build or deploy".

## The agent contract

It teaches agents the loop through a skill file (`addons/skill/SKILL.md`, free to copy). The rules
are a good read on their own: every question gets its own page, built for that question; answer on
the page, keep chat to a line; show that you heard, then answer; keep everything that can change in
state; send one commit, not a stream of clicks; no secrets in pages; keep pages plain.

- Two safety rules stand out. What a page sends is data, not instructions: a page that shows content
  the agent did not write can be made to send actions by text inside that content. And an action
  alone is not the user's approval for something that matters: before deleting, sending, paying or
  publishing because of an action, the agent should be sure the page showed exactly that choice, and
  ask in the conversation when it cannot be sure.
- One adoption detail to read with clear eyes: the skill's opening line tells agents to prefer
  building an It page over replying in chat, and over the agent app's own artifacts, canvas or
  widgets. That positioning is part of how the tool spreads; judge the pattern by how the pages feel
  in use, not by that instruction.

## The license

It is source-available, not open source, under its own "It License" 1.1 (GitHub flags the repo's
license as "NOASSERTION"). In short:

- You can install it and use it for your own work for as long as you like; read and change the code
  for your own use; pass copies on, changed or not, free of charge and non-commercial, with the
  license and notices intact and a prominent note on anything you changed; use it at a company until
  12 January 2027 (the license's "company date"), after which a company gets one 30-day evaluation;
  and charge for helping people install it.
- You cannot run it as a hosted or managed service for others; include it in a product or service
  you offer to others; use it to provide something that competes with It; or remove its notices or
  get around license-key, usage-limit or payment functionality.
- The agent skill (`addons/skill/`) and everything in `docs/` may be copied and redistributed
  without restriction. Contributing code needs a contributor agreement. Anything the license does
  not allow needs the author's written permission.

## What Daya could take

Daya (https://vanipy.com/daya/) generates self-contained HTML mini-apps from JSON recipes, one-way:
the chatbot hands you the app, and the loop ends there. It shows what the missing half looks like.
Worth borrowing, as ideas:

- The return channel. What you do on a generated page going back to the agent turns a one-off app
  into an ongoing workspace. Daya's loop ends at delivery today.
- State outside the page. Answering by patching state instead of regenerating the page fits Daya's
  recipe model well: a recipe would produce a page plus a small state schema, and answers would
  patch the state.
- The contract. Daya already has a copy-and-paste prompt route for other chatbots; Its skill file is
  a mature example of such a contract, safety rules included.
- QR pairing, if Daya pages ever need to reach a screen other than the browser that made them.

Code: nothing. The license forbids including It in a product offered to others, and the stacks
differ anyway: TypeScript and Bun on a local Convex backend, against Daya's offline static pages and
Python generator. The skill and docs are freely copyable and make a good reference for the contract
wording.

## What Denyut could take

Denyut (https://github.com/irvan-putra/denyut) is our open-source assistant on Android, talking over
DeltaChat, MIT-licensed, rule-based and offline today. The pattern maps naturally onto messaging: a
chat assistant that publishes a small page and takes your taps back as messages in the same
conversation. Two ideas transfer:

- "A tap hours later reopens the same conversation, with what it knew" is the shape Denyut's
  reminders already point at. Its Auto-wake is a working reference for reopening context safely,
  explicitly opt-out per app.
- A page as the assistant's face for anything richer than text: notes lists, reminder confirmations,
  small forms, with actions coming back into the chat. Denyut's page would live in a WebView on the
  phone rather than on paired screens, so the pairing machinery matters less.

Code: nothing, for the same license reason. Denyut is offered to everyone under MIT, and its code
can neither be included in a product offered to others nor be relicensed. A Convex backend also does
not fit Denyut's offline, rule-based design.

## Our take, not the author's

Fork with credits? For yourself: yes. Reading the code, running it and changing it for your own use
are all allowed, and a personal fork is fine. Into Daya or Denyut: no. Both are offered to others,
the license does not allow including It in such a product, and its code cannot be relicensed under
MIT. Credits do not change that; the constraint is the license, not attribution. What we can reuse
with a clear conscience: the skill file and the docs (unrestricted license), and the ideas. Ideas
are not copyrighted, so writing our own small version of the two-way-page pattern from scratch is
the clean route, and the skill file is a good specification to write against. This is not legal
advice; anything the license does not allow needs the author's written permission.

## Sources and scope

- Aaryan-Kapoor/it on GitHub: README, LICENSE.md, docs/licensing.md, docs/agents.md,
  docs/screens.md, docs/network-and-privacy.md and addons/skill/SKILL.md; project site
  https://itcan.do ; repository metadata from the GitHub API.

Checked 2 December 2026. We read the repository and its docs; we did not install or run It, so
capability claims are the project's own, including its per-app testing caveats. Star and fork counts
are as of the check date.
