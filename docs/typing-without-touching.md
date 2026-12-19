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
- G. About Rp147,000: IMU glove (glove Rp2,500, ESP32-C3 Rp49,500, MPU-6050 Rp31,208, 500 mAh cell Rp58,000, TP4056 Rp6,000); Rp780,000 with the BNO085.
- H. About Rp860,000: flex glove, five 2.2 inch flex sensors at Rp149,000 each (Famosastudio; Rp200,000 Khurs Labs, Rp348,000 Digiware), plus board, cell, charger and resistors. About Rp330,000 with the 4.5 inch sensor at Rp43,000 (Khurs Labs, pre-order). Pinch variant with contact pads instead of flex sensors: about Rp67,000 USB-powered, Rp131,000 with a cell.

## Glove section (added 19 Dec 2026, at his "i thought you are going to recommend DIY glove for me")

- **IMU glove, build G.** ESP32-C3 with five ADC1 channels (GPIO0 to GPIO4) plus ADC2 on GPIO5, so five analog sensors fit with nothing spare. Recognition is the hard half: KIT Airwriting (3 gyros and 3 accelerometers on the back of the hand, HMMs) reports 94.8% average character accuracy writer-dependent, 81.9% writer-independent over 10 writers, 97.5% word accuracy on 652 words for one writer ([2010](https://doi.org/10.1145/1785455.1785465), [journal 2014](https://link.springer.com/article/10.1007/s00779-013-0637-3)). DFKI's finger IMU (2020) tested readability, not speed. No published wpm for a glove like this; the closest measured inertial typing is TapType at 19 wpm after 30 minutes, >25 wpm for experts, 0.6% character error ([CHI 2022](https://dl.acm.org/doi/10.1145/3491102.3501878)).
- **Flex glove, build H.** Rosenberg's chording glove: 8.9 wpm after the tutorial at 27% errors, 16.8 wpm after ten sessions at 17.4% errors, and a subject retained her speed after three and six months ([thesis chapter](https://www.obscure.org/rosenberg/chapter4.pdf), [1999 paper](https://doi.org/10.1109/5326.760563)). H4-TEG pinch glove: 14.0 wpm at under 1% errors, only 0.4 wpm slower with no visual feedback ([ISWC 2012](https://www.yorku.ca/mack/iswc2012.pdf)). Cornell keyboard gloves (8 flex sensors and fingertip buttons, QWERTY layout): 9.5 wpm against 96.2 wpm on a keyboard, 87.4% accuracy, about four hours of practice.
- **Open-source gloves, licences checked 19 Dec 2026.** michaeltranxd/KeyGlove (MIT, 0 stars; two FireBeetle ESP32, five 2.2 inch flex sensors, MPU-6050, PCB) is the closest start for build H. LucasYanzy/Magic-Glove (MIT, 2 stars; XIAO ESP32-S3, MPU-6050, copper-tape pads, BLE keyboard and mouse, gestures not text) is the closest start for build G. beyarkay/vvim (GPLv3, 10 stars; eight flex sensors, 3D-printed, Arduino Uno, trained classifier; two fingers and seven keys at 0.813 test accuracy) is the model to read for finger-to-key learning. xjjak/LapCal (CC BY-NC-SA 4.0, 3 stars; six IMUs, 34-key layout) documents why one ESP32 could only read six IMUs at about 10 Hz. jrowberg/keyglove (source MIT, hardware CC BY-SA, 92 stars) is the most complete chord glove design, an AT90USB build from 2011.
- **Glove limits stated on the page.** A glove that taps a capacitive screen is the weak version; a battery on the back of the hand and wires down five fingers come off before live mains; knuckle wires and foam sensors are what fail first; the glove is not washable (buy cotton gloves by the dozen, Rp27,500 a dozen at Safety Warehouse, or Rp2,500 each at Sahara Safety Indonesia).

## Demo section (added 19 Dec 2026, at his "you are too focus on how quick the information flow while i just think how cool it could be as a demo" then "yes")

- **The build.** About Rp194,000 for the pinch glove with a screen: black dotted cotton glove (Rp45,000 for twelve pairs, Royal Safety, about Rp3,750 a pair), ESP32-C3 SuperMini (Rp49,500), 0.96 inch OLED (Rp30,830, Albakist; 1.3 inch is Rp55,000 at Hobi Elektronika), 500 mAh cell (Rp58,000), TP4056 (Rp6,000), aluminium foil tape (Rp32,800, Etecch), velcro (Rp4,999), 7x5x2.5 cm box (Rp8,500), plus a Rp17,500 mini tripod for the phone camera. About Rp212,000 with the tripod, about Rp130,000 wired without the cell and charger.
- **Two choices that differ from the display section.** The screen goes on the wrist, not the back of the hand, because he cannot see the back of his own hand while typing. The cell sits under the wrist strap so the weight is on the wrist.
- **What the screen shows, beat by beat.** READY and battery; PAIRING then CONNECTED; five finger squares filling with the letter the chord maps to; the last sixteen characters while typing; DEL when a mistake is deleted on purpose; READY at the end. The OLED is for him and the camera, because 0.96 inch is unreadable past the second row; the room watches a mirrored phone.
- **The script.** A table of eight beats over two minutes, the exact words he says, what the hand does and what both screens show. One short sentence, rehearsed, with the measured 14 wpm from H4-TEG stated honestly as the after-practice number.
- **What fails live and the fallback.** Keyboard Setup Assistant on macOS and Windows installing the device; a notification stealing focus; dry skin or a lifted pad; a wrong chord (the delete is scripted); the tiny screen; battery or pairing dying (spare paired glove, power bank); the glove moving; and the rule that a demo only has to work once, so rehearse twenty times and keep a fifteen-second recording to play if it dies.

## Open

- Morse speed for his own hands is unmeasured, and no DIY gesture build was made.
- The 14 hours of battery is arithmetic on the Kokok egg's 35 mA measurement, not a test.
- Gloves break capacitive pads; a mechanical button or a chord of contact pads is the glove answer.
- Which glove he wants (air-writing IMU or chorded flex), and whether he would wear it while working; no DIY glove has a measured typing speed anywhere we found.
- Safety: nothing electronic on a hand working on live mains, and a metal ring is a short circuit waiting for a conductor. Our reading, not a qualified electrical sign-off.

Live page: <https://vanipy.com/kaji/typing-without-touching/>
