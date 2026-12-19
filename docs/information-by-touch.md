<!-- Source note for https://vanipy.com/kaji/information-by-touch/ . AI-written (Instinct); not everything reviewed by Irvan. -->

# Getting information without looking or listening

[Kaji](../) / [Hardware ideas](../hardware-ideas/) / Information by touch

Irvan's ask on 19 Dec 2026, in his words: "getting visual information without looking at screens or hearing it, for example if in crowd". Idea stage: nothing bought or built. Prices are single listings seen on 19 Dec 2026, not checkout totals.

## What the note says

- **Direction is what touch does best.** The feelSpace belt, studied rather than sold: 27 people trained for six weeks beat a control group on cardinal and survey knowledge ([Brain Sciences 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10216147/)). The bought version is the naviBelt at EUR 3,644.86 net ([AccessHub](https://accesshub.at/en/produkte/feelspace-naviguertel-orientation-belt/)) or GBP 2,394 ([Comproom](https://www.comproom.co.uk/product/navibelt)); the Wayband is $249 ([haptic.works](https://haptic.works/wayband)).
- **Alerts are a small learned set.** Tactons ([WHC 2005](https://doi.org/10.1109/whc.2005.6), [WHC 2013](https://doi.org/10.1109/whc.2013.6548433)), ten alerts read for urgency ([CSCW 2013](https://dl.acm.org/doi/10.1145/2441776.2441946)), and a learnability study ([PLOS One 2019](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0225053)). Our reading: four to six patterns before training is needed.
- **Text means braille.** 100 to 120 wpm for experienced readers against 200 to 300 by eye ([Science.lu](https://www.science.lu/fr/take-challenge-do-yourself/challenge-how-difficult-it-read-braille)); cells at $100 to $150 ([Hardware Recommendations](https://hardwarerecs.stackexchange.com/questions/18264/where-can-i-find-display-cells-for-a-braille-keyboard-display)); Dot Pad X at $5,900 ([ATGuys](https://atguys.com/products/dot-pad-smart-tactile-graphics-and-braille-display)); MagnePins as the cheap design ([UIST 2025 talk](https://www.youtube.com/watch?v=KqWBjqGEdGI)).
- **Not a plan.** BrainPort V100 (FDA 2015, under 200 shipped by 2017) and the bHaptics TactSuit at $480 to $565, which is a game vest.

## Builds costed on the page

- A. Rp0: per-contact vibration patterns on the phone, which also tests how many patterns he can tell apart.
- B. About Rp125,000: one motor on a strap, ESP32-C3 plus a motor module, cell and charger; the phone app is unwritten and is most of the work.
- C. About Rp200,000: four motors as a compass band.
- D. About Rp350,000: eight motors around the waist, the honest feelSpace clone.
- E. Not a build: a braille display at $5,900.

## Open

- Which information he wants first: direction, alert or message.
- Wrist or waist; the direction studies used the waist.
- How many patterns he can tell apart in a crowd is untested.
- Motor current was not measured, so the battery estimate covers the radio only.

Live page: <https://vanipy.com/kaji/information-by-touch/>
