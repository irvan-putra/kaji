<!-- Source note for https://vanipy.com/kaji/standup-ball/ . AI-written (Instinct); not everything reviewed by Irvan. -->

[Kaji](../) / [Hardware ideas](../hardware-ideas/) / Idea · 6 Dec 2026

# The standup ball: a soft throwable for presentations and daily standups

Idea from 24 Oct 2026, inspired by Big Hero 6 (a DIY Baymax): a physical, soft and safe body for
Instinct. Whoever holds the ball has the floor, and it can optionally listen and turn updates into
notes. This page collects what we know. It sits in the [hardware ideas overview](../hardware-ideas/)
next to the [Kokok egg](../sleep-beacon/).

Idea only, not a build commitment. Nothing has been bought, built or tested. Parked since 17 Nov.
The electronics prices are 24 Oct estimates from Tokopedia listings; a few were rechecked on 6 Dec
(below). Prices move, and shipping and padding are not included.

## Short answer

- Cheapest first try: a plain soft ball at Rp35,000 to Rp50,000, with a phone or laptop doing any
  listening. It tests turn-taking, which a plain ball already does.
- Electronics version: about Rp300,000 to Rp450,000 in parts (ESP32 board, INMP441 microphone,
  motion sensor, battery, speaker). Its hard core is not safe to throw, so it would need padding.
- The hard part is people, not parts. A microphone in a ball shared by a room needs everyone's
  informed agreement, a visible mic-on signal and an off switch.
- Whether to start is Irvan's call.

## The idea

Idea from 24 Oct 2026, inspired by Big Hero 6: a physical, soft and safe body for Instinct. Settled
shape: a throwable soft ball for presentations and daily standups. Whoever holds it has the floor,
and it can also listen and turn updates into notes (Irvan wanted both). The goals are kept apart:

- Turn-taking. A plain soft ball already does this. Passing the ball passes the turn.
- Listening and notes. Optional. The ball would only signal who has the floor; a phone or laptop
  would do any recording, announced beforehand, with a visible mic-on signal, an off switch and a
  rule for who can see or keep the notes. Silent ambient recording is not part of the idea.

### Options

- Plain ball, no electronics. The baseline and the recommended first try.
- Phone-only version. Tap the screen to pass the turn.
- Ball with a microcontroller and motion sensor that reports each pass to a phone. The ESP32 board,
  a microphone and a speaker are the Rp300,000 to Rp450,000 version. The hard core is not safe to
  throw, so it would need padding, and nobody has checked throw safety or how well a ball like this
  could detect a pass.

### Prices rechecked on 6 Dec

- A set of six small (5.5 cm) textured sensory balls: Rp45,000
  ([Tokopedia listing](https://www.tokopedia.com/serlotee/mainan-baby-sensory-training-ball-bola-tekstur-sensori-bayi-edukasi-1734037272270767322)).
  These are baby toys, too small to be a standup ball, so this only shows the price range. The
  earlier Tokopedia reference was a
  [touch ball set](https://www.tokopedia.com/1sthouse/touch-ball-anak-anak-multifungsi-soft-ball-set-bayi-sensory-bola-karet);
  its price could not be reread on 6 Dec.
- ESP32 DevKit V1 boards: about Rp83,000 to Rp97,500
  ([one listing](https://www.tokopedia.com/atomation/esp32-esp-32-development-board-devkit-v1-usb-type-c-atomation-1730195352955880496-1735556108700976176),
  [another](https://www.tokopedia.com/elektroniksurabaya-946/esp32-devkit-v1-development-board-wiffi-bluetooth-1736440848795534743)).
- INMP441 I2S microphone modules: about Rp45,500 to Rp94,350
  ([one listing](https://www.tokopedia.com/elca-studio/inmp441-mems-omnidirectional-microphone-module-i2s-high-precision-1738499604827375469),
  [another](https://www.tokopedia.com/aifrobotic/inmp441-omnidirectional-microphone-module-mems-i2s-interface-1735996912834152225)).
- Not rechecked: the motion sensor, battery, speaker and padding. These are our figures from 24 Oct.
  They are not new prices.

### Reference

The CMU Robotics Institute's [Build Baymax](https://www.cs.cmu.edu/~cga/build-baymax/) page was the
reference shared on 24 Oct. It was still online on 6 Dec; we did not reread it for this page.

## Unverified and open

- Nothing was bought, built or thrown. Every safety and accuracy point is untested.
- Whether electronics beat the plain ball at all, and whether a padded throwable case can be made
  safely. No foam or padded shell supplier was checked.
- The 6 Dec rechecks are single listings, not shop comparisons. Stock, shipping and seller trust
  were not checked.
- Which idea to build, if any, is Irvan's choice.

## The 17 Nov idea note (moved from kemas)

This note was first written 17 Nov 2026 in the [kemas](https://github.com/irvan-putra/kemas) repo
and moved here on 8 Dec 2026, so the page's source is internal to Kaji. The kemas repo keeps only a
link. Original text:

> A soft, throwable ball used in a talk or workshop. Whoever holds it speaks, and passing it passes
> the turn. Any recording or note-taking should only happen with the informed agreement of everyone
> taking part, announced beforehand, with a clear off switch and a plan for who can see or keep the
> notes; silent ambient recording is not part of the idea.
>
> Two goals, kept separate: turn-taking, which a plain soft ball already does with no electronics;
> and listening and notes, where the ball only signals who has the floor and any recording is
> optional, done by a phone or laptop only with participants' informed agreement and privacy
> safeguards.
>
> Options to compare: a plain ball with no electronics (baseline); a ball with a small
> microcontroller and motion sensor that reports each pass to a phone; a phone-only version (tap the
> screen to pass the turn).
>
> Open questions: whether the electronics add anything over the baseline; parts cost and safety of a
> throwable device, which need a dated price check before any figures are given.

## Sources

- Irvan's WhatsApp messages with Instinct, 24 Oct (ball idea and cost request), 1 to 2 Dec (egg), 6
  Dec (this page request).
- The 17 Nov idea note, moved from kemas into
  [the section above](#the-17-nov-idea-note-moved-from-kemas); the kemas repo keeps a link.
- [Kaji: Irvan's hardware ideas overview](../hardware-ideas/)
- [CMU, Build Baymax](https://www.cs.cmu.edu/~cga/build-baymax/)
- The Tokopedia listings linked above, read on 6 Dec 2026. Desk notes, 6 Dec 2026. Not sponsored; no
  affiliate links.
