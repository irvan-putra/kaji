# How to design a game that flows: mechanics, loops and decisions, applied to bendang

Markdown copy of https://vanipy.com/kaji/bendang/game-design/ . Built with AI assistance (Instinct
and others). Not everything has been reviewed by Irvan.

Kaji / Research · 2 Dec 2026

Irvan said bendang's mechanics and loop do not make a flow for him and asked to research how a game
gets designed. This note reads a handful of public sources on game design (the MDA paper, Daniel
Cook on loops and arcs, Sid Meier on interesting decisions, Joris Dormans on feedback, and two
histories of Civilization), then looks at what bendang v0.5.18 does today and ends with changes to
try.

**Proven vs not.** The design ideas come from the sources listed at the end, read on 2 Dec 2026;
they are other people's models, not laws. The reading of bendang is ours, from its public page
source (site/index.html) and Irvan's messages, and we have not run a play-test with a stopwatch.
Every number in the guidance (costs, turn counts) is a starting guess to tune, not a result. Open
items are under "Unverified".

## Three words to keep straight

The MDA paper (Hunicke, LeBlanc and Zubek) splits a game into three layers that cause each other in
order.

| Layer      | What it is                                                                                                                                   | In bendang                                                                                                       |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Mechanics  | The rules and data: what you can do, what things cost.                                                                                       | Move the settler, found a city, yields per hex, build costs, end turn.                                           |
| Dynamics   | What happens when players use the rules over time.                                                                                           | Food piles up, cities grow, you wait for a build, you end turns quickly.                                         |
| Aesthetics | What the player feels. The paper lists eight kinds: sensation, fantasy, narrative, challenge, fellowship, discovery, expression, submission. | Fantasy (leading a kingdom), discovery (the map), and ideally challenge. Today challenge and narrative are thin. |

The paper's point is that designers build the first layer but players only meet the third, so a flow
problem is felt as an aesthetic ("nothing pulls me on") and has to be traced back through dynamics
to a rule. That is the order this note follows.

## Loops, arcs and clocks

Daniel Cook (Lostgarden, 2012) describes a loop as: the player holds a mental model, applies an
action, the system responds, the player gets feedback and updates the model, then goes round again.
Loops are fractal: the same shape repeats at short and long time scales. An arc is the opposite, a
path you go through once, like a story or a tutorial. Games usually mix both, and Cook's test for
telling them apart is "what repeats and what does not?"

- **Loops build skill.** Repeated action with clear cause and effect teaches the player how the
  system behaves. Cook calls the result wisdom.
- **Arcs deliver a payload.** A scripted event or era change is an arc. It is good once, and players
  burn out on a diet of arcs only.
- **Nested loops make depth.** A game feels deep when a short loop feeds a medium loop that feeds a
  long one.

Civilization is the standard example. A Historical Games Network essay describes the 4X pattern as
linked, escalating loops: explore to expand to explore further, and exploit territory to fund more
growth. A Game Developer history of the game says the "one more turn" pull comes from there always
being something cooking: in the next move a unit, building or technology could finish. Our reading
is that Civ runs three clocks at once, and a player is never more than a turn or two from the end of
one of them.

| Clock  | Typical length in Civ | What finishes                                                  |
| ------ | --------------------- | -------------------------------------------------------------- |
| Short  | 1 to 5 turns          | A unit, a building, a city growing, a tile improved.           |
| Medium | 10 to 30 turns        | A new city is up and paying back, a technology, a border held. |
| Long   | The whole game        | An era, a wonder, the win condition.                           |

## What makes a decision interesting

Sid Meier's GDC 2012 talk, as reported by Game Developer, repeats his line that a game is a series
of interesting decisions. His tests, in plain words:

- **A tradeoff.** The option costs something. If one choice is always best, or the player always
  picks the first, or the pick is random, it is not a decision.
- **Situational.** The right answer depends on what is happening in this game, so the same menu is a
  different question each time.
- **Persistent.** The choice still matters later, and the player can see what it will cost.
- **Short against long.** A chariot now or a wonder in twenty turns. Civ always offers both.
- **Style.** A cautious player and an aggressive player should both have a way to play.
- **Informed.** He advises erring on the side of showing too much information, and says the worst
  thing a game can do after a decision is just move on, with no response.

## Feedback loops and the economy

Joris Dormans (Game Mechanics: Advanced Game Design, 2012) separates two kinds of loop inside a game
economy.

- **Positive feedback** makes more of the same: interest on savings, a city that pays for the
  settler that founds the next one. It produces exponential growth, amplifies small early
  differences, and ends games quickly if left alone.
- **Negative feedback** pushes back toward balance: upkeep, raiders that come for the richest city,
  unrest in a big empire. It stabilizes the game and keeps choices alive.

A game that flows usually has both: growth that feels good, and a brake that makes the player stop
and choose. A game with only positive feedback is a button to press. Dormans also warns that
mutually dependent positive loops can deadlock (his example is StarCraft, where minerals need
workers and workers need minerals).

## What bendang does today (our reading)

From the public page source of bendang v0.5.18, 2 Dec 2026. Unverified by play, as noted above.

1. **The loop.** Pick a kingdom, move the settler, found the capital, press end turn. Each turn the
   city's hex yields food, production and gold into three global stockpiles. A city grows by itself
   when food reaches 6 plus 4 times its size. You can spend production on a granary (8), market (8),
   palisade (8) or settler (12). From turn 8 a random event may fire.
2. **Goals.** None are shown. The game layer plan of 2 Dec described eras, a tech ladder and event
   cards, but the build has no science, era or end state yet, so the only long clock is missing.
3. **Decisions.** Where to found the capital is a real one. After that, the three buildings are all
   good, cost the same and unlock in one order, so the player buys them in turn. The settler is the
   only option with a tradeoff, and only because it competes with the others for production.
4. **Feedback.** The bar shows a stockpile line and a "Next up" line. Irvan could not tell which
   text showed turns left (his message, 2 Dec 10:37 WIB), which is Meier's informed-choice problem
   in a plain form.
5. **Brakes.** There is almost no negative feedback. Raiders take gold only if there is no palisade,
   and events are random rather than set up by anything the player did.
6. **Map.** After the first city the map matters little, because each city is worth the yield of one
   hex plus a flat bonus, so nothing differs between a good second site and a bad one except one
   hex.

Seen through the vocabulary above: the short clock (a build, a growth) exists but is hard to read,
the medium clock (a second city paying back) is weak, and the long clock (an era) does not exist.
That matches "it does not flow": there is nothing to want in ten turns and nothing to decide this
turn.

## Guidance for bendang

Ten changes, grouped by the loop (clocks, decisions, readability, teaching). See the open questions
for a suggested build order. All numbers are starting guesses to tune in play.

1. **Write the loop in one sentence and name its three clocks.** For example: "Each turn, I spend my
   city's output on what the kingdom needs next, to reach the next era before raiders or famine stop
   me." Short clock: a build or growth finishes (1 to 4 turns). Medium: a new city is paying back,
   or a tech lands (10 to 20 turns). Long: the next era (40 or more turns). If a clock has nothing
   on it, build that first.
2. **Add the long clock: eras with a visible meter.** Use the era ladder already chosen in the plan
   (early kingdoms, classical empires, sultanates, colonial, independence). Put a bar at the top:
   "Early kingdoms, 12 of 30 culture to Classical empires". Culture or science comes from buildings
   and from sites, so every build decision feeds it. Reaching an era is an arc: show a short card
   about the real period and unlock something visible (a unit, a building, a bigger map reveal).
3. **Make every build a tradeoff, not a checklist.** Give each option a different cost and a
   different clock. For example, a granary is cheap and speeds growth, a market is mid-priced and
   pays later, a palisade is cheap but only matters if raiders are coming, a candi or temple is
   expensive and feeds the era meter, a settler is the most expensive and costs the city population.
   Meier's tests apply: the answer should depend on the situation (low food, raiders warned, era
   meter behind).
4. **Show turns left on every timer, in the same place, in the same words.** A "Cooking" panel with
   one row per active item: name, a progress bar, and a large "3 turns". Growth, the current build,
   and the era meter all use it. Put the number last and bigger than the label, and use the same
   wording everywhere. This is the direct fix for Irvan's question.
5. **Always keep something about to finish.** The Civ pull is that the next turn may complete
   something. If the nearest finish is more than about 3 turns away, offer a quick one (a small free
   action, a cheap build, a short event choice). This 3-turn figure is our guess.
6. **Make where you settle matter.** Give each hex a clear role: coast gives gold, river plain gives
   food, hills give production and defence, and the historical sites highlighted on the map give
   culture. Then the second and third settler are decisions with a map in them, and the highlight
   Irvan asked for has a reason to exist. Block settling on an existing city (already requested).
7. **Add a brake that the player can read in advance.** Raiders arrive when a city's gold passes a
   stated number and it has no palisade, and the game says so a few turns before ("scouts report
   raiders near Palembang"). That turns a random loss into a decision. Add upkeep (each city costs a
   little gold) so that expansion has a price, which is negative feedback against runaway growth.
8. **Say what changed after every action.** A one-line result under the action: "Palisade built.
   Raiders will turn back." or "Founded Palembang: +2 food, +1 gold a turn." Meier's rule is that
   the worst thing a game can do is move on after a choice.
9. **Teach by the first ten turns, not by text.** Script the opening as an arc, then let the loop
   run. Turn 1: found the capital. By turn 3: the first build finishes. By turn 8: a second settler
   is possible. The Kaji note on [World 1-1](https://vanipy.com/kaji/mario-1-1/) describes the same
   idea, a level that teaches by being played.
10. **Pick an end.** A session needs a finish line so the arc closes: for example, reach the
    Classical era with three cities in 60 turns, then show a score card (cities, culture, years
    survived). This is a choice for Irvan, not a default; see open questions.
11. **Play-test with three numbers.** Play ten turns with a stopwatch and count: (a) decisions per
    turn where the options really differ, (b) turns between finishes of any timer, (c) the share of
    turns where you just pressed end turn. Our targets to try: one real decision on most turns, a
    finish at least every 3 turns, and at most a quarter of turns ending with no choice made.

## Open questions for Irvan

- **End condition.** A timed target (era reached by turn N), an open sandbox with a score, or no end
  for now?
- **Era meter source.** Culture from buildings and sites (our suggestion), science from a separate
  tech list as in the plan, or both?
- **Colonial pressure.** The plan has scripted pressure rather than a playable colonial phase. Does
  the brake in item 7 stay generic raiders until then?
- **Order of work.** Our suggestion is items 4 and 8 first (readability), then 3 and 2 (decisions
  and the era clock), then 6 and 7.

## Unverified

- That bendang's flow problem comes from the causes listed above. We read the code and Irvan's
  messages but did not run a play-test.
- All numbers in the guidance (costs, 3-turn gap, test targets). They are starting values.
- Civilization's actual clock lengths in the clock table are our summary of typical play, not a
  figure from a source.
- The sources were read as web pages and one PDF on 2 Dec 2026. We did not read the full MDA paper
  figures, Dormans's book beyond the free sample chapter, or Meier's slides, only the article about
  the talk.
- The Game Developer history was read for its "one more turn" description only.

## Sources

- Robin Hunicke, Marc LeBlanc, Robert Zubek. MDA: A Formal Approach to Game Design and Game
  Research.
  [users.cs.northwestern.edu/~hunicke/pubs/MDA.pdf](https://users.cs.northwestern.edu/~hunicke/pubs/MDA.pdf)
- Daniel Cook. Loops and Arcs, Lostgarden, 30 Apr 2012.
  [lostgarden.com/2012/04/30/loops-and-arcs/](https://lostgarden.com/2012/04/30/loops-and-arcs/)
- Leigh Alexander. GDC 2012: Sid Meier on how to see games as sets of interesting decisions, Game
  Developer, 7 Mar 2012.
  [gamedeveloper.com](https://www.gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions)
- Joris Dormans. Game Mechanics: Advanced Game Design, sample chapter (positive and negative
  feedback).
  [ptgmedia.pearsoncmg.com](https://ptgmedia.pearsoncmg.com/images/9780321820273/samplepages/0321820274.pdf)
- The History of Civilization (Game Developer, 2007), the "one more turn" section.
  [gamedeveloper.com/design/the-history-of-civilization](https://www.gamedeveloper.com/design/the-history-of-civilization)
- Gameplay loops and other politics: Musings on Civilization, ideology and game development,
  Historical Games Network, 29 Oct 2021, for the 4X loop description.
  [historicalgames.net](https://www.historicalgames.net/gameplay-loops-and-other-politics-musings-on-civilization-ideology-and-game-development/)
- bendang v0.5.18 page source:
  [github.com/irvan-putra/bendang](https://github.com/irvan-putra/bendang/blob/main/site/index.html).
  Live: [vanipy.com/bendang/](https://vanipy.com/bendang/)
- Related Kaji notes:
  [terrain data sources](https://vanipy.com/kaji/bendang/map-views-interface/#m-data-sources),
  [usaciv](https://vanipy.com/kaji/bendang/usaciv/),
  [Super Mario Bros. World 1-1](https://vanipy.com/kaji/mario-1-1/).
