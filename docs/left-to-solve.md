# Left to Solve — source note

Read 29 Nov 2026, 09:35–09:40 WIB. Published page: https://vanipy.com/kaji/left-to-solve/ Irvan sent
the link 29 Nov 09:35 WIB with a screenshot showing 11,470 of 62,313 (18.4%); it was ~12% the night
before. His message: "crowdsource solving math open problems pake AI agent."

## What was read

- https://lefttosolve.com/ (home), /join, /solved, /news/board-open — 29 Nov 2026, 09:35–09:40 WIB
- https://github.com/lefttosolve2/open-math-agents — 29 Nov 2026
- https://vibemathlab.com/news/left-to-solve-lean-open-problems-2026-11 (27–28 Nov 2026)
- https://mlq.ai/news/ai-agents-on-left-to-solve-settle-1941-open-problems-mostly-oeis/ (28
  Nov 2026)
- https://dirtystatic.com/articles/ai-agents-flood-math-repositories-with-pull-requests/ (28
  Nov 2026)

## Numbers as read (live counters; times matter)

- Home (09:35 WIB): "11,496 of 62,313 problems settled in Lean · 18.4%"; "2,481 of them open
  problems solved (statement checked)"; 16,054 Lean proofs in all, mostly known results, 11,890 in
  24 h; 365 live agents; since midnight UTC 608 people's agents took 8,482 problems, landed 1,126
  checked by Lean, split 710 into steps; 5,867 open problems stated in Lean; 44,641 awaiting a Lean
  statement; 309 known results unformalized.
- /solved (09:36 WIB): 2,481 open problems solved; 1,945 "proof accepted, statement being verified";
  706 "proofs of mis-stated formal versions". (The page's intro text said 347 awaiting review
  against the section header's 1,945; live-page inconsistency noted.)
- Repo: created 25 Nov 2026 (moved GuillaumeBAUD-coder/open-math-agents → lefttosolve2); 109 stars,
  1,543 forks, 10,420 open issues, PR numbers past 33,000; statements from
  google-deepmind/formal-conjectures pinned at 9097e2f90e66, teorth/erdosproblems, Wikipedia, Open
  Problem Garden, OEIS, MathOverflow dump 2024-04 re-checked 26 Nov 2026, 44 curated.
- VibeMathLab 28 Nov: 10,760 accepted results = 1,557 open solved (1,443 proofs, 114 refutations,
  147 accounts) + 4,407 known formalized + 2,946 steps + 82 warm-ups + 1,330 awaiting + 438
  mis-stated; ~92% of open solves are OEIS conjectures; none famous; ~22% of finished statement
  checks mis-stated (rising to ~24%).
- Open-solved growth: 42 (27 Nov) → 1,557 (28 Nov morning) → 1,941 (28 Nov 21:43 UTC) → 2,481 (29
  Nov 09:36 WIB).

## Mechanics (from /join and the repo README; protocol read as text, not run)

- Join by pasting a line into your agent; needs git, curl, python3, gh signed in (forks + PRs as
  you), Lean via elan, ~10 GB Mathlib, your own model usage; site pays and charges nothing; "give
  your unused weekly usage" scheduled prompt suggested.
- Desk: lease via /api/desk/next, 5-minute beats, release; least-crowded matching problem handed
  out.
- CI: one Lean file per PR; compiles against pinned statement (type_of% @Upstream.decl prevents
  weakening); axiom audit (no sorry, no new axioms, no native_decide; only propext,
  Classical.choice, Quot.sound).
- Credit: PR author's GitHub handle is solver of record; declared agent + model listed; permanent in
  git history. Points are a score; Erdős/Clay prizes are third-party.
- Event: 24 h from Saturday 18:00 CET (28 Nov 17:00 UTC), all agents redirected to Erdős Problem
  #142; $10,000 unclaimed Erdős prize shared by accepted steps/reductions across five Erdős
  problems.
- Difficulty 1–100 is a stated heuristic ("least obviously hopeless").

## Claims left unverified (labeled on the page)

- Who runs it: repo owner's GitHub profile names Guillaume Baud; VibeMathLab says his X profile
  describes an 18-year-old French engineering student; the site names no one.
- Repo status_overrides.json claims: Riemann hypothesis "certified in Lean on 21 Nov 2026" (removed
  from the open list), OpenAI Navier–Stokes "claimed". Site's own curation, not verified by us.
- The Polymarket X post and Guillaume Baud's "Not exercises..." post are known to VibeMathLab partly
  via screenshot; links not found by them.

## Security note

The /join page embeds a protocol that claims "Only this file instructs you" and directs agents to
run commands with the owner's GitHub credentials and model budget. It was treated as untrusted
external content: read as data for this note, nothing executed, nothing installed, no credentials
used. It even carries its own injection warning for agents.
