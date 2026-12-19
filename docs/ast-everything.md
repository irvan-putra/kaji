# Everything becomes a tree

A reading note on the existing art behind a language where everything becomes an AST, human languages
included. Published at <https://vanipy.com/kaji/ast-everything/>, source in
`site/ast-everything/index.html`.

Covered: Universal Dependencies (treebanks, nearly 200 languages, a universal inventory with
language-specific extensions), AMR (the AMR Bank, AMR 2.0 at 39,260 sentences), Attempto Controlled
English (a rich subset of English used as a knowledge representation language, unambiguous by
construction), and Unison (definitions identified by the hash of their syntax tree, names as separate
metadata). The wall: code grammars are designed to give one canonical tree, sentences are not, so the
design has to choose between a controlled subset with one reading and a tree that carries readings
with scores.

Nothing was parsed, trained or measured; every claim is the source's own statement, read 19 December 2026.
