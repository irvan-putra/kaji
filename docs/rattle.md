# Rattle

A reading note on Anthropic's Rattle language, published 17 December 2026, read on 19 December 2026.
The page is <https://vanipy.com/kaji/rattle/> and the source is `site/rattle/index.html`.

What it covers: what a verified build guarantees (three statements from the threat model), what is
still trusted (the repository's own list, including AnTT's kernel and the unverified executable),
the known holes (resource aborts, a stack overflow at any call, no claims about time or memory,
foreign-code axioms, unproved builds), what it costs to try (four to six hours to bootstrap, x86-64
Linux only), and whether it is an AI-first language (no: the AI part is one sentence about smarter
models mechanising proofs).

Nothing was built or run. Every claim on the page is the repository's own statement about itself,
and the sources section says so.
