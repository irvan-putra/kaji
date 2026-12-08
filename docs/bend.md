# Bend 2: a language that proves its code and runs it in parallel, read

Markdown copy of https://vanipy.com/kaji/bend/ . Built with AI assistance (Instinct and others). Not
everything has been reviewed by Irvan.

Kaji / Research · 30 Nov 2026

Bend (bendlang/bend, the repo that github.com/HigherOrderCO/Bend now leads to) is a programming
language from Higher Order Company. The question behind this note: what is it, how does it run code
in parallel, and how much of the pitch is checked? Not to be confused with bendang, your map game.

**Proven vs not.** This is a desk review. Bend was not installed or run, and no benchmark was
repeated. Everything comes from the repo's README, GUIDE.md, WONTFIX.txt and CHANGELOG.md, the
project website, the GitHub API, and the two papers in the repo's paper/ folder, read on 30
Nov 2026. Speed numbers are the authors' own. Our reasoning is marked as ours. Open items are under
"Unverified".

## What it is

- **Bend 2, not the Bend you may remember.** The repo's description is "Bend 2: a fast language that
  blocks AI mistakes via proof". Its README says: "Bend 1 programs and HVM do not carry over." So
  this is a new language that reuses the name.
- **Python-shaped syntax, Lean-like semantics.** The guide describes Python-shaped syntax with
  Haskell/Lean-like meaning. It is pure, has dependent types (types can mention values, so a type
  can state a rule), and does effects (print, files, TCP, UDP, time, channels) through an IO block.
- **The pitch has three legs.** Fast on CPU, parallel on GPU, and a checker that doubles as a proof
  checker. The headline idea is a file named LAWS.bend: you declare rules the app must never break,
  and the compiler demands a proof for each whenever code changes. The README calls it "AGENTS.md
  backed by proof", so it is aimed at people who let AI write the code.
- **Project facts (GitHub API, 30 Nov 2026).** Apache-2.0, created Aug 2023, about 26.1k stars, 832
  forks, 246 open issues, last push 24 Nov 2026. Latest release v2.0.40 (6 Nov 2026); the API lists
  33 releases, the oldest being v2.0.8 (18 Sep 2026). Targets: C, Metal, CUDA and JavaScript. Runs
  on Linux and macOS; no Windows (WSL works).

## How it works

- **Affine values.** By default a variable may be used at most once (affine, close to Rust's
  ownership). A datatype declared `is Data` can be copied, using a `+` mark on the variable;
  `is Type` cannot. Closures and arrays are not copyable. The type theory paper (BendTT) argues that
  this rule is what keeps the logic consistent even though types are allowed to contain themselves.
- **Termination is mandatory.** Recursive calls must use smaller parts of their inputs, found by
  pattern matching. Mutual recursion is not allowed. `@unsafe` switches the check off and the proof
  guarantee with it.
- **Compiled to one C file.** The runtime paper (BendRT) says the compiler emits one C file per
  program, and that same file runs on one thread, on CPU threads, or on the GPU (Metal or CUDA) over
  one heap. There is no garbage collector: because every value has one owner, a `match` frees the
  node it consumed. A native build needs clang 14 or newer.
- **Parallelism is one notation.** Writing `a b = f(x) g(y)` means: run these two calls in parallel.
  They must be independent (always true in a pure, affine language) and take about the same time
  (the programmer's job). A `!` after a call, as in `pow2!(20n)`, hands that call and everything
  under it to the GPU. Nothing else creates parallelism: no threads, locks or kernels.
- **The scheduler is a fixed grid.** Tasks live in a 128 by 128 grid of ring buffers. It forks
  outward along rows, then drains along columns, with no shared queue, no lock and no work stealing.
  The paper states the price: an uneven split is not corrected at run time, so balance is the
  program's job, and a skewed program silently loses its parallelism.
- **Interaction nets are gone.** HVM, the earlier runtime, evaluated interaction combinators.
  BendRT's related-work section says it "keeps the goals and drops the mechanism": the paper says
  there are none in the new runtime, and that optimal reduction of shared work is lost in exchange
  for native-speed sequential code. Anything you read about Bend running on interaction nets
  describes Bend 1.

## How fast, by the authors' own numbers

These are from BendRT's Table 1: one Apple M4 Max, pin of 2026-08-31, seconds per run, with a
hand-written C version of each program for comparison. Not repeated by us.

| Benchmark           | 1 thread | 16 threads | GPU (Metal) | C    |
| ------------------- | -------- | ---------- | ----------- | ---- |
| game of life        | 5.46     | 0.48       | 0.08        | 6.82 |
| mandelbrot          | 4.78     | 0.40       | 0.08        | 3.79 |
| n-body              | 4.89     | 0.43       | 0.08        | 4.99 |
| tree bitonic sort   | 6.18     | 0.62       | 0.43        | 5.48 |
| n-queens            | 5.51     | 0.46       | 1.24        | 4.61 |
| symbolic regression | 3.31     | 0.29       | 0.54        | 2.22 |

The paper reads them three ways: one thread runs within 0.8 to 1.5 times the C time, sixteen threads
give 8.8 to 12.1 times over one, and the GPU is bimodal. Uniform work (game of life, n-body,
mandelbrot, merkle tree) reaches 52 to 67 times over one thread, while divergent work such as
n-queens loses to sixteen CPU threads. Only the Metal (Apple GPU) lane was measured; the paper says
the CUDA lane "is in the source and not measured here".

## Status and caveats

- **Young and moving fast.** The changelog lists many releases in under three months and says "Bend
  is young. Expect bugs and report them." Many contributors send small performance and checker
  fixes.
- **The compiler is mostly AI-written.** The README limitations say the compiler (not the kernel) is
  "99% AI-written and not yet fully audited". Both papers carry an AI disclosure: the designs are by
  the human author and the papers were written by an AI from his code and notes, with a human paper
  promised later.
- **Unproven pieces are admitted.** The README says the checker "has no proof and may have bugs";
  the `--verdict` option uses a separate kernel with proofs written in Lean. The BendTT paper's
  theorems cover that calculus, not the C runtime, and the runtime paper calls the C runtime
  "unverified". A proof also covers Bend's meaning, not every backend: float results can differ
  across targets (see WONTFIX.txt).
- **Language limits (README).** Everything is annotated and little is inferred, so code is verbose.
  No type classes, traits or macros, and no if-then-else (use `match` on True and False). Numbers
  are Nat, U32 and F32 only. Strings are linked lists, so text work is slow. No TLS, HTTP library,
  JSON or regex yet. One GPU per program, no multi-machine runs, and compiling to native is slow
  (the guide suggests the JavaScript target for fast development, which runs on one core).
- **Tooling gaps.** No debugger, profiler or REPL; terse error messages; no test framework. A
  community language server exists.
- **Install is a pipe to shell.** The documented install is
  `curl -fsSL https://bend-lang.com/install.sh | sh`. We did not read that script. Our suggestion:
  read it first, or use the release tarballs on the GitHub releases page.
- **The site and README ask you to edit your AGENTS.md.** They suggest adding Bend rules (run
  `bend guide`, keep LAWS.bend, run `bend PROOF.bend` before committing, parallelize) to a project's
  agent instructions. We did not do that anywhere. It is the project's advice to its users, not
  ours.

## What it could mean for your projects (our reasoning)

- **Server-side and compute work, not phone apps.** The authors say Bend works best on the back end,
  on Linux and macOS. Nothing in the sources mentions Android or a mobile target. Your Android apps
  would not use it directly.
- **A natural test is a small CPU-bound job.** One equal-halves fork (a tree or grid computation) is
  the pattern the scheduler rewards. Anything with uneven branches, text handling or HTTP is the
  pattern it is weakest at today.
- **LAWS.bend as an idea travels.** Writing the rules an app must never break in a machine-checked
  file is interesting for AI-written code in general. Whether it works well on real programs here is
  untested by us.
- **GPU needs the right machine.** The `!` mark needs Metal or CUDA 12; on a plain VPS it runs on
  the CPU. Your Sumopod server probably has no GPU (unknown).

## Unverified

- Whether `bend` installs and runs as the README says, on Linux, macOS or WSL. Nothing was
  installed.
- Every benchmark figure. They are the authors', on one Apple machine, and no CUDA number exists.
- How reliable the checker is on real proofs, and how often the AI-written compiler produces wrong
  code. The 246 open issues were counted, not read.
- The contents of install.sh, the hub (package) system, and the demos/ and evals/ folders. Only
  their names were seen.
- Anything about Bend 1 or HVM beyond what Bend 2's own README and paper say about them.
- Whether the project is stable enough to depend on. Our only evidence is the release pace and the
  authors' own "young" warnings.

## Sources

- https://github.com/bendlang/bend - README (limitations list, credits, install), repo metadata,
  releases, commits, license, from the GitHub API.
- https://github.com/bendlang/bend/blob/main/guide/GUIDE.md - the language guide (affine values,
  termination, parallel calls, arrays).
- https://github.com/bendlang/bend/blob/main/paper/BendRT.pdf - BendRT: A Parallel Runtime for CPUs
  and GPUs (task grid, GPU, results table, related work, limitations).
- https://github.com/bendlang/bend/blob/main/paper/BendTT.pdf - BendTT: An Affine Dependent Type
  Theory (abstract and introduction only).
- https://github.com/bendlang/bend/blob/main/WONTFIX.txt and CHANGELOG.md - design choices, known
  limits, release notes up to 2.0.40.
- https://bend-lang.com - the project site (the three claims, LAWS.bend demo, install steps).

Related Kaji notes: [Neko](https://vanipy.com/kaji/neko/) (another server-side tool note from
today).

Desk review, 30 Nov 2026. Not sponsored; no affiliate links.
