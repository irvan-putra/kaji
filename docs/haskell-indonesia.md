# Haskell Indonesia: CIS 194 in Indonesian, and what may be copied

Page: <https://vanipy.com/kaji/haskell-indonesia/>

The exercise that goes with this note is the Sanggup stage [Write the type before the function](https://vanipy.com/sanggup/#coding/write-the-type-before-the-function), the stage that opens the Haskell run in Coding.

Irvan sent <https://haskell.web.id> in the app on 24 Dec 2026, asking what is on
it, what may be copied from it, and where it could be used. The page answers the
first two questions. Whether any of his own projects should link to it is not
the page's subject.

## What the site is

- Haskell Indonesia, at haskell.web.id, built with Hakyll. Source is
  `github.com/haskell-id/website`, BSD 3-Clause, the only public repository in
  the `haskell-id` organisation. Repository created 21 May 2014; last commit
  20 June 2023, "new CI badge". Footer reads "Haskell Indonesia © 2014-2023";
  page metadata names the author as `kusut`.
- Three pages, confirmed against the repository tree: `provider/index.html`,
  `provider/install.md`, `provider/lectures.md`, and twelve `.lhs` files under
  `provider/lectures`.
- Every page loads a Matomo tracker (`kusut.containers.piwik.pro`) and Google
  Analytics (`G-LC6EKVHR9B`); no page carries a cookie notice.
- No robots.txt and no sitemap.xml (both 404 on 24 Dec 2026).
- The site links to no community from its home page. The Telegram group
  `@haskell_id` showed 37 subscribers on 24 Dec 2026, found from outside the
  site.

## The lectures

- A translation of Brent Yorgey's _CIS 194: Introduction to Haskell_, spring
  2013, University of Pennsylvania. Twelve chapters, each as HTML and as a
  literate Haskell file, plus a 74-page PDF built from all twelve (XeTeX,
  25 Oct 2017).
- Chapter order follows the course: introduction, algebraic data types,
  recursion patterns and polymorphism, higher-order programming and type
  inference, type classes, laziness, folds and monoids, IO, functors,
  applicative functors in two parts, monads.
- Chapter one is 647 lines and chapter twelve 282; both are teaching text with
  the code in `>` blocks, including how to read a long GHC type error.
- The homework is not included. The lectures page says the original material
  with its assignments is on the course site, and the repository holds only the
  twelve lecture files. That link still resolves: on 24 Dec 2026
  `seas.upenn.edu/~cis194/spring13/lectures.html` redirected to
  `engineering.upenn.edu/~cis1940/spring13/lectures.html` with a 200.

## The slide decks

- Two decks by Erik Dominikus, both 2015: _Haskell Pragmatis_ (8 pages, created
  19 Sep 2015), an argument from cognitive load with a C/Java/Haskell
  comparison; and _Membuat Dunia Sendiri_ (dated 31 Oct 2015), procedural
  against functional languages, then the basics with examples.
- Neither states a licence, and neither does the home page listing them. Their
  text was searched for "licence", "license", "Creative Commons", "copyright"
  and "hak cipta" on 24 Dec 2026 with no hit.
- These are not the decks in `irvan-putra/haskell-intro`, which preserves two
  other Dominikus decks after his original repository went away.

## The licence answer, part by part

| Part                                     | Licence                                                                 | What a copy may do                                                                                                                                             |
| ---------------------------------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Site code (templates, CSS, Hakyll build) | BSD 3-Clause, "Copyright (c) 2014, haskell-id"                          | Copy and modify with the notice, the conditions and the disclaimer kept, and without implying the organisation endorses the copy                               |
| The twelve chapters                      | CC BY 3.0 Unported, copyright Brent Yorgey, stated on the lectures page | Copy, translate, adapt, use commercially, with credit and the licence link; a derivative must go out under CC BY 3.0, a later version, or a compatible licence |
| The two slide decks                      | None stated                                                             | Link and describe only                                                                                                                                         |
| Install page and home page text          | None stated; BSD covers code, not prose                                 | Link only                                                                                                                                                      |

- The credit CC BY 3.0 asks for: author, title, URI, licence with its link, and
  for a derivative a note of what changed. The Indonesian text is itself a
  translation, so a copy of a copy should say so.
- The site does not name its translator. The combined PDF's metadata names Erik
  Dominikus as author, which is a fact about the file rather than a credit the
  site gives.
- The lectures page passes on Yorgey's request that readers not publish
  solutions to his homework online. That is a request, not a licence term; it
  does not restrict what CC BY allows.

## What is broken or dated, checked 24 Dec 2026

- Chapter 12's two links are written `href="(/lectures/12-monads.html)"` and the
  same for `.lhs`, with a stray leading bracket, so both 404. The files exist at
  the bracket-free addresses, both 200.
- The lectures page's "github" link is `https://github.com/haskell-id/website%22`,
  a stray quote encoded into the path, and returns 404.
- The install page pins Cabal 3.10.1 and GHC 9.6.2, the pair the repository
  README says it was tested with. `downloads.haskell.org/~ghc/latest/` named GHC
  9.14.2 on 24 Dec 2026. Nothing on the page explains the pin.

## Not checked

- No one at Haskell Indonesia or Erik Dominikus was asked anything. "No licence"
  is read as "no permission", which is the safe reading, not proof of what the
  author would say if asked.
- Subscriber, star and commit figures are snapshots and say nothing about
  whether the community is active now.
- The licence readings are the site's own statements plus the CC BY 3.0 and BSD
  3-Clause texts, not a lawyer's opinion.

## Sources

- Haskell Indonesia: home, install and lectures pages, and the page source, read
  24 Dec 2026. <https://haskell.web.id/>
- The twelve chapter pages and `.lhs` files under <https://haskell.web.id/lectures/>
- <https://haskell.web.id/static/dasar-haskell.pdf>
- <https://haskell.web.id/static/slides/haskell-pragmatis.pdf> and
  <https://haskell.web.id/static/slides/membuat-dunia-sendiri.pdf>
- <https://github.com/haskell-id/website>: LICENSE, README, provider tree, commit
  list.
- <https://creativecommons.org/licenses/by/3.0/>, including section 4(b).
- <https://opensource.org/license/bsd-3-clause>
- <https://www.haskell.org/downloads/> and
  <https://downloads.haskell.org/~ghc/latest/>
- <https://www.engineering.upenn.edu/~cis1940/spring13/lectures.html>
