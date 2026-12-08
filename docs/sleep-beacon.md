<!-- Source note for https://vanipy.com/kaji/sleep-beacon/ . AI-written (Instinct); not everything reviewed by Irvan. -->

Kaji / Research · 1 Dec 2026# A DIY "chicken egg" for Kokok: a cheap Bluetooth motion beacon so the
phone stays off the bedThe Pokémon GO Plus+ puck tracks sleep with a small Bluetooth device and no
phone on the mattress. This note asks whether Kokok could have its own equivalent (working name: the
egg, because Kokok is a rooster's crow): a coin-sized motion logger that sleeps on the bed, and
hands its night to Kokok when you wake. It compares buying a ready-made beacon with building one on
an ESP32 or nRF52840 board, with prices in rupiah where we found them, and marks what is measured,
what is arithmetic and what is a guess.Research note, not a build commitment. Written 1 Dec 2026 as
a desk review. No board was bought, flashed or tested, and nothing was run on the Galaxy A24. Prices
are listings seen on 1 Dec 2026 and move. Battery figures for our own design are arithmetic from
datasheet and blog numbers, labelled as such. Design choices are our reasoning, marked as
suggestions. Open items are under "Unverified".

## Short answer

- Yes, it is feasible, and the cheap part is cheap. An ESP32-C3 SuperMini board is listed at about
  Rp48,000 to Rp54,600 on Tokopedia, a MPU6050 motion sensor module at about Rp25,500 to Rp67,400,
  and a 300 mAh LiPo cell at about Rp22,000 to Rp30,000. That is roughly Rp100,000 to Rp150,000 for
  the main parts (a charger board, a switch, a case and shipping are extra and not priced here).
- The hard part is battery and firmware, not parts. The one ESP32-C3 power test we read measured
  about 35 mA while advertising with the CPU awake (about 8 hours on a 300 mAh cell), so an ESP32
  egg needs careful sleep code or a USB cable. An nRF52840 chip is built for this (4.8 mA peak
  transmit, 0.4 µA in its deepest off state, per Nordic's datasheet) but the friendliest board with
  a motion sensor, the Seeed XIAO nRF52840 Sense, is listed at about Rp499,000 to Rp549,000.
- Ready-made beacons with a motion sensor exist but are the wrong shape. They broadcast "I moved" or
  an acceleration reading in an advertisement. A phone would have to listen all night and would miss
  packets. Cost: about US$20 (about Rp357,000 at Rp18,360 per US dollar) plus shipping that we did
  not check.
- Our suggestion is a log-and-sync egg. It counts movement per minute on the egg while you sleep,
  and the phone downloads the log once in the morning. The Plus+ appears to work on a similar idea
  (Nintendo's page says you press and hold its button in the Sleep app; we did not confirm how it
  logs or syncs).
- What it can tell Kokok is the same as the phone-only route. Bedtime and wake estimates from
  movement, not REM or deep sleep. The win is comfort and placement, not accuracy. See the earlier
  note Sleep tracking with only a phone.

## What the Plus+ does

- It is a Bluetooth Low Energy device for the Pokémon Sleep app. Nintendo's product page says it
  "uses Bluetooth Low Energy technology to link with the Pokémon Sleep and Pokémon GO" apps
  (Nintendo).
- You put it on the mattress, near your body. The support FAQ says to place it on the mattress, use
  the included strap and clip to fix it to the pillow, and that "placing your Pokémon GO Plus +
  closer to your body may improve detection" (Pokémon Support).
- It uploads bedtime, wake-up time and time in each sleep stage when paired. It cannot be paired
  with any other sleep app (same FAQ). So the egg cannot reuse the Plus+; it has to be our own
  device.
- It has a magnet and a wireless transmitter and the FAQ warns people with pacemakers or
  defibrillators not to use it. A DIY egg would have no magnet, but a radio and a battery next to
  the body are still worth a sentence in the README (our own caution, not a medical claim).
- What we could not find: its internal protocol, sensor model and battery life. The sections below
  do not assume any of them.

## Three ways to get an egg

|

- | Route | | Parts and price (IDR) | | Battery | | Firmware effort | | Status | |
- | A. Buy a ready-made motion beacon | | Blue Charm BC021 (button and motion sensor), US$19.45,
  about Rp357,000 before shipping and duty. Blue Charm BC04P, US$20.95. Minew E9 with accelerometer,
  20.08 EUR. Alibaba listings of nRF52810 motion beacons exist but sell by minimum order. | | CR2032
  coin cell (Alibaba listing). Blue Charm publishes battery-life charts, we did not read them. | |
  None to low: configure with the vendor app. But you get what the vendor firmware broadcasts. | |
  Specs from vendor pages only. Whether the motion data is fine enough, and whether the packets
  arrive reliably through a night, is untested. |
- | B. DIY on an ESP32-C3 board | | ESP32-C3 SuperMini about Rp48,000 to Rp54,600; MPU6050 module
  about Rp25,500 to Rp67,400 (ADXL345 about Rp46,305 to Rp64,900); 300 mAh LiPo about Rp22,000 to
  Rp30,000. Main parts about Rp100,000 to Rp150,000. | | One blog test: 35.0 mA advertising at a 1
  second interval with modem sleep on, CPU awake (160 MHz); 0.35 mA in light sleep with everything
  off. Advertising plus light sleep together was not measured there. 300 mAh at 35 mA is about 8.5
  hours; at an assumed 1 mA it would be about 12 days (arithmetic only). | | Medium. Arduino or
  ESP-IDF, I2C sensor, BLE service, sleep modes. Plenty of examples, but power tuning is fiddly. | |
  Cheapest and easiest to buy locally. Battery life is the open question; a USB power bank or
  charger cable removes it. |
- | C. DIY on an nRF52840 board | | Seeed XIAO nRF52840 (no sensor) about Rp310,000; XIAO nRF52840
  Sense, with a 6-axis motion sensor built in, about Rp499,000 to Rp549,000 on Tokopedia (a Digiware
  listing shows Rp301,800 but marked pre-order). | | Nordic datasheet: 4.8 mA peak transmit, 0.4 µA
  System OFF. The XIAO manual lists about 5 µA System OFF for the board. Arithmetic only: an average
  of 50 µA would last about 180 days on a 220 mAh cell, but board parts (regulator, LEDs) will raise
  that, and the XIAO takes a LiPo, not a coin cell. | | Medium. Arduino support is listed, Bluetooth
  libraries are mature, low-power sleep is the strength of the chip. | | Best fit for a bedside
  battery device. Costs about four times route B. Note: the Sense also has a built-in microphone;
  the egg firmware would not touch it. | Exchange rate used for the one USD price: Rp18,360 per US
  dollar, the 1 Dec 2026 close reported by CNBC Indonesia. The Minew price is in euros and the
  Puck.js (about 27 GBP, a JavaScript-programmable Bluetooth button and sensor beacon, Espruino) is
  in pounds; we left both unconverted.

## Why advertising alone is the weak design

- A beacon only shouts. A motion beacon puts a flag or reading into each advertisement (BeaconZone's
  E8 lists "acceleration" among its frame types, BeaconZone). The phone must scan the whole night to
  hear it. Advertisements are fire-and-forget, so a missed packet is a gap in the night.
- Android can wake an app for a known device, but not for free. Android's guide says scans can use a
  PendingIntent or CompanionDeviceManager to wake the app when a matching device is in range,
  discourages scheduled periodic scanning, and notes that foreground services cannot always be
  started from the background on Android 12 and higher (Communicate in the background). For rotating
  (private) addresses the device must be bonded first.
- Logging on the egg avoids all of that. The egg counts movement per minute, stores the counts, and
  Kokok connects once in the morning to read them. If the phone is out of range at 3 a.m., nothing
  is lost. (Our design reasoning.)

## How it would feed Kokok

- Pair once. Use Android's companion device pairing. Its documentation says that from Android 8.0 it
  scans on the app's behalf without needing the fine location permission (Companion device pairing).
  That fits Kokok's rule of no location use.
- Bedtime. A button press on the egg, or a button in Kokok, starts a session. Either one sends the
  current time to the egg so both clocks agree. (Suggestion.)
- Overnight. The egg writes one small number per minute (how much it moved). Nothing is streamed. No
  audio, light or location is recorded.
- Sync on wake. When the egg comes back in range after the alarm, or when you press the button,
  Kokok downloads the log, turns it into sleep and wake estimates, and shows them next to the Sleep
  API estimate if that is also on.
- Keep Kokok's existing rules. An egg estimate, like any estimate, can only add earlier alarms,
  never move one later. The 30 and 15 minute backup alarms stay independent of the egg. A flat
  battery, a lost egg or a failed sync must change nothing about when the alarm rings. This is the
  same rule the sleep-tracking note ended on.
- A new option, off by default. The egg would be a separate opt-in source, paired and removed from
  Kokok's settings like the Sleep API toggle. (Suggestion.)

## What movement on a bed can honestly say

|

- | Claim | | Strength | | Source | |
- | Movement-only sensors estimate sleep versus wake, and the classic methods come from wrist-worn
  actigraphy. | | Strong that the method exists and is used for decades. Wrist-specific. | | Cole et
  al. 1992, npj Digital Medicine 2023 review of 40 years of actigraphy |
- | A sensor under or on the bed agrees well with wrist actigraphy on bedtime and wake time (minimal
  detectable change about 14 minutes for sleep start and sleep end). Wake after sleep onset was
  loose (110 minutes). | | Moderate. 30 healthy people, 14 nights each, a commercial under-mattress
  sensor (Emfit), not a coin-sized egg. | | Piantino et al. 2021 |
- | Thresholds from wrist studies carry over to a puck on a mattress. | | Unproven. We found no
  study of this exact placement. Expect to tune against a sleep diary. | | Our reading; nothing
  found either way. |
- | Actigraphy can name sleep stages (light, deep, REM). | | Weak. The review we found says accuracy
  for staging is assumed to be poor and the evidence is limited. The Plus+ lists "time in each sleep
  stage", which we treat as a game-facing estimate, not a measurement. | | Systematic review of
  actigraphy for sleep stages (2024) | So the egg would give Kokok the same kind of answer as the
  Sleep API: when you probably went to sleep and woke. It would not make "wake me in light sleep"
  more trustworthy. The earlier note rates stage-timed phone alarms as unproven, and this does not
  change that.

## Suggested way to try it

- Step 0, about Rp100,000. Buy an ESP32-C3 SuperMini and an MPU6050 or ADXL345 module. Power it from
  a USB power bank next to the bed. Log per-minute movement to the board and read it in the morning.
  This tests the idea, not the battery.
- Step 1. Wear or place it for two weeks next to a sleep diary, as the earlier note suggested for
  the phone. Compare diary bedtime and wake time with the egg's estimates. Our suggested pass mark:
  median error within 20 minutes on both. This threshold is ours, not from a study.
- Step 2. If it holds, either port to an nRF52840 board for battery life (route C) or add sleep
  modes to the ESP32 and measure the real current with a multimeter before trusting any day count.
- Step 3. Only then add pairing and sync to Kokok, behind a setting that is off by default.
- Skip for now: the ready-made beacon (route A), unless a vendor confirms it can store and replay
  motion counts. Without that it is the wrong design.

## Unverified

- Nothing was bought, flashed, measured or paired. Every battery-life figure for our own design is
  arithmetic.
- The ESP32-C3 figures come from one hobbyist test with other parts powered; the author calls some
  of his results odd. Treat them as a rough order of magnitude.
- Tokopedia prices are search-result listings on 1 Dec 2026 from different sellers; stock,
  authenticity and shipping were not checked. We did not compare against other shops.
- The Blue Charm, Minew and Alibaba beacons: we did not confirm what motion data they broadcast,
  whether any can log and replay it, or whether they ship to Indonesia.
- The XIAO nRF52840 board-level sleep figure (about 5 µA) is from a reseller manual; a forum post
  reports about 2.3 µA with a hand-tuned sketch. Neither is ours.
- We did not find the Plus+ price, battery life or internal protocol, and we did not read the
  Niantic help page for it (its text did not load).
- Whether the Galaxy A24 supports background Bluetooth pairing smoothly through Samsung's battery
  rules is untested.

## Sources

- Nintendo, Pokémon GO Plus+ (Bluetooth Low Energy link to Pokémon Sleep and GO)
- Pokémon Support, GO Plus + Connectivity FAQs (placement, uploaded data, no other sleep apps,
  magnet warning)
- Android Developers, Communicate in the background
- Android Developers, Companion device pairing (search excerpt read)
- Rob Dobson, Investigating ESP32-C3 Power Management (measurements, read)
- Khayal Incotech, ESP32 vs nRF52 battery life (round-number worked example, read)
- Nordic nRF52840 Product Specification v1.8 (4.8 mA TX peak, 0.4 µA System OFF; search excerpt)
- ShillehTek XIAO nRF52840 manual (about 5 µA System OFF, Sense adds a 6-axis IMU and PDM
  microphone; search excerpt)
- Seeed forum, 2.3 µA sleep report (search excerpt)
- Blue Charm BC021 beacon, US$19.45
- Blue Charm BC04P beacon, US$20.95
- Minew E9 beacon with accelerometer, 20.08 EUR
- Holyiot nRF52810 motion beacon listing (CR2032, minimum-order customization)
- BeaconZone E8 beacon (acceleration frames)
- Espruino Puck.js
- Tokopedia, ESP32-C3 Super Mini listings (Rp54,600 and others)
- Tokopedia, ESP32-C3 SuperMini Rp48,000
- Tokopedia, XIAO nRF52840 Sense listings
- Tokopedia, XIAO nRF52840 listings (Rp310,000)
- Digiware, XIAO nRF52840 Sense (Rp301,800, pre-order)
- Tokopedia, GY-521 MPU6050 listings (Rp25,500 and up)
- Tokopedia, accelerometer listings (ADXL345 GY-291 Rp46,305)
- Tokopedia, 602030 300 mAh LiPo, Rp30,000
- Tokopedia, 602030 300 mAh LiPo, Rp22,000
- CNBC Indonesia, rupiah close Rp18,360 per US dollar, 1 Dec 2026
- Cole et al. 1992, Automatic sleep/wake identification from wrist activity (abstract)
- 40 years of actigraphy in sleep medicine (abstract)
- Piantino et al. 2021, Emfit bed sensor vs wrist actigraphy (abstract read)
- Systematic review of actigraphy for sleep stages (abstract excerpt)
- Kaji: Sleep tracking with only a phone and Kokok README: the rules this note keeps (estimates
  never move an alarm later, independent backup alarms).Desk review, 1 Dec 2026. Not sponsored; no
  affiliate links.
