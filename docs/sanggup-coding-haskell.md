# Sanggup's Coding tile: twelve stages from a Haskell course

Page: <https://vanipy.com/kaji/sanggup-coding-haskell/>

Irvan sent <https://haskell.web.id> on 24 Dec 2026 and asked whether it could go
into Sanggup's Coding skill. This page is the record of what went in, with the
wording as it stands in `data.js`, the chapter each stage leans on and what each
stage costs. It is not a gate: the stages are in the app.

## The correction that decided the shape

The first answer was no, on the ground that Sanggup does not run your code. He
corrected it: the learner runs the code, exactly as the cooking tile has him
cook. So the course belongs in the tile as practice stages rather than as a
course link or a single stage.

That leaves the split the tile already uses: practice is language-agnostic, the
reading is not. Every exercise is doable in Java, Python, TypeScript, Go or
Haskell; the chapter is optional Indonesian reading linked from the stage.

## What changed

- `data.js`: twelve stages `cd77` to `cd88` appended to the Coding tile, which
  goes from 76 stages to 88; the app goes from 387 stages to 399.
- `data.js`, tile note: one sentence saying the last twelve follow a course and
  its chapters are optional reading.
- `data.js`, tile sources: the Kaji note on Haskell Indonesia as the tile's
  source line.
- `landscape-edges.js`: regenerated, because the map measures each tile's label
  from its stage text.
- `README.md`, `ROADMAP.md`: 387 becomes 399 in the three places the count is
  written.
- `SOURCES.md`: two lines dated 24 December 2026, the site and the Kaji note.

Commit `40a565c` on `main`, authored and committed by `irvan-putra`.

## Checks before the commit

- `npm test` green: the map check (25 skills, 22 shared steps, 54 wires clear of
  every tile and label) and the browser suite (ordered gates, code lookup,
  retry, notes, persistence, 320/390/1280 widths).
- `tools/check_css_sheet.py` ok.

## The twelve stages, in the app's order

| #   | Stage                                        | Chapter                                        | Cost                                                                       |
| --- | -------------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------------- |
| 1   | Write the type before the function           | 1, Pengenalan Haskell                          | One stage, nothing runs                                                    |
| 2   | Make the illegal state unrepresentable       | 2, Algebraic Data Types                        | One stage, nothing runs                                                    |
| 3   | Name the pattern your loop is                | 3, Pola rekursi, polimorfisme, dan Prelude     | One stage, nothing runs                                                    |
| 4   | Pass the function, not the copy              | 4, Higher-order programming dan type inference | One stage; needs their own compiler to check a type                        |
| 5   | Name the capability, not the type            | 5, Polimorfisme lanjutan dan type classes      | One stage, nothing runs                                                    |
| 6   | Defer the work that may never run            | 6, Evaluasi lazy                               | One stage, the only one asking for a measurement                           |
| 7   | Fold it, don't accumulate it                 | 7, Fold dan monoid                             | One stage, laws checked on paper                                           |
| 8   | Keep the effect at the edge                  | 8, IO                                          | One stage and a small refactor, the largest of the twelve                  |
| 9   | Transform inside the box                     | 9, Functor                                     | One stage, nothing runs                                                    |
| 10  | Combine two contexts without unwrapping      | 10, Applicative functor I                      | One stage; depends on the learner's language having something to reach for |
| 11  | Collect every error, not the first           | 11, Applicative functor II                     | One stage, nothing runs                                                    |
| 12  | Sequence the steps that depend on each other | 12, Monad                                      | One stage, nothing runs                                                    |

The page carries each stage's lesson and practice in full, copied from
`data.js` rather than retyped.

## Where it is least sure

Stage 6, "Defer the work that may never run", asks for a before-and-after
measurement of a call path, which is more work than the other eleven and may
show nothing on a small codebase. Stage 10 depends on the language; stage 8 is
the largest in effort. Those three are named on the page as the places to look
first.

## Not checked

- The twelve were not tried on a learner, and no one has read them in the app
  besides the author.
- Nothing was copied from the site: the chapters are linked as optional reading,
  which their CC BY 3.0 licence allows with credit, and the two slide decks
  state no licence so nothing comes from them. The licence reading is in the
  Kaji note on Haskell Indonesia.

## Sources

- <https://github.com/irvan-putra/sanggup/blob/main/data.js> at `40a565c`.
- <https://haskell.web.id/lectures.html> and its twelve chapter pages.
- <https://vanipy.com/kaji/haskell-indonesia/>
- <https://github.com/irvan-putra/sanggup/blob/main/README.md>
