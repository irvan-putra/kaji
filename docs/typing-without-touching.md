<!-- Source note for https://vanipy.com/kaji/typing-without-touching/ . AI-written (Instinct); not everything reviewed by Irvan. -->

# Typing without touching a keyboard or a screen

[Kaji](../) / [Hardware ideas](../hardware-ideas/) / Typing without touch

Irvan's ask on 19 Dec 2026, in his words: "typing in something without touching keyboards or tapping screens, for example if my hand on my sockets". Idea stage: nothing bought or built. Prices are single listings seen on 19 Dec 2026, not checkout totals.

## What the note says

- **Three free ways are already on the phone.** Gboard's Morse code layout (dot and dash keys, English (United States), Android 5.0 and up, [Google help](https://support.google.com/gboard/answer/9011881)); Gboard's voice key, with the Stanford comparison as the speed evidence (English median 52.8 wpm typing against 163.4 wpm speaking, [study table](https://hci.stanford.edu/research/speech/ddply_measures.html)); and Camera Switches, Android 12's facial-gesture control ([Google help](https://support.google.com/accessibility/android/answer/11150722)). Switch Access takes any external switch, including a foot pedal ([help](https://support.google.com/accessibility/android/answer/6122836)).
- **Keyboards you wear.** TapXR $149, maker's claim of 70+ wpm, reviewed as a closed ecosystem ([tapwithus](https://www.tapwithus.com/tapxr-2/), [kbd.news](https://kbd.news/TapXR-review-2352.html)); Twiddler3 $199 with measured numbers, 47 wpm for novices and one at 67 ([Lyons et al. 2005](http://wearables.cc.gatech.edu/publications/twiddler-novice-abstract.html)); CharaChorder at a maker's 250 wpm; ARTSEY as a free eight-key layout ([artsey.io](https://artsey.io/)).
- **Still research.** AlterEgo's silent speech at 92% median word accuracy ([IUI 2018](https://www.media.mit.edu/publications/alterego-IUI/)); Meta's wrist sEMG work, the Nature paper and the public emg2qwerty dataset ([arXiv](https://arxiv.org/abs/2410.20081)); one-channel MyoWare at Rp2,430,000, which is not enough channels for letters.
- **Projection keyboards.** WIRED's 3/10 review of the Celluon Magic Cube (2011) is why they are not on the build ladder.

## Builds costed on the page

- A. Rp0: the three software routes.
- B. About Rp55,000: ESP32-C3 plus a TTP223 pad or a Sanwa button, USB powered, Morse over BLE HID.
- C. About Rp115,000: the same with a 500 mAh cell and a TP4056.
- D. About Rp140,000: eight pads in the ARTSEY layout.
- E. About Rp150,000: IMU ring (Rp780,000 with a BNO085).
- F. About Rp2.5M: MyoWare EMG.

## Open

- Morse speed for his own hands is unmeasured, and no DIY gesture build was made.
- The 14 hours of battery is arithmetic on the Kokok egg's 35 mA measurement, not a test.
- Gloves break capacitive pads; a mechanical button is the glove answer.
- Safety: nothing electronic on a hand working on live mains, and a metal ring is a short circuit waiting for a conductor. Our reading, not a qualified electrical sign-off.

Live page: <https://vanipy.com/kaji/typing-without-touching/>
