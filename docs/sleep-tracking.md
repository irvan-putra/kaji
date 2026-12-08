# Sleep tracking with only a phone: what a Galaxy A24 can and cannot tell Kokok

Kokok 0.2.0 can, if switched on, ask Google Play services for sleep estimates. This note asks what a
phone on its own can know about sleep (no wearable, no microphone), how the Play services Sleep API
compares with the other routes, and what the research says about "smart alarms" that try to wake you
at a good moment. Every evidence claim carries a strength label.

**Proven vs not.** This is a desk review on 1 Dec 2026. Nothing was run on the Samsung Galaxy A24
and no night of real data was read for this note. Facts about the Sleep API come from Google's own
pages, the research claims come from the papers and pages linked at the bottom, and the advice for
Kokok is our own reasoning from them, marked as such. Open items are listed under "Unverified".

## Short answer

- **A phone can estimate when you slept, roughly.** The A24 has an accelerometer and an ambient
  light sensor, which is what the Sleep API uses. That gives a bedtime and wake time estimate, not
  sleep stages.
- **It cannot see REM or deep sleep.** In the one polysomnography study of phone apps we read, none
  of four apps could score REM (strength: moderate, small study).
- **"Wake me in light sleep" has no good evidence for a phone.** We found no controlled trial of a
  phone alarm timed to sleep stages. The stage link to grogginess is itself mixed in the research
  (strength: the absence is weak evidence that it fails, it only means unproven).
- **What does help is boring:** enough sleep and a steady wake time, and not being late. That
  matches how Kokok is built: estimates never move an alarm later, and early backup alarms run on
  their own.

## What the A24 gives you

- **Sensors.** Spec listings for the Galaxy A24 show an accelerometer, gyroscope, compass, ambient
  light sensor and proximity sensor, and list no heart-rate sensor. Three different spec sites agree
  on the first four ([PhoneArena](https://www.phonearena.com/phones/Samsung-Galaxy-A24-4G_id12336),
  [Three UK device support](https://devicesupport.three.co.uk/guides/device/Samsung/GalaxyA24),
  [Gadgets 360](https://www.gadgets360.com/samsung-galaxy-a24-price-in-india-117052)). These are
  third-party listings, not Samsung's own page.
- **What a phone on a mattress sees.** Movement felt through the bed (only if the phone is on it),
  room brightness, and whether the phone is being used. It does not see breathing, heart rate or
  body temperature.
- **Why that limits the answer.** Light and motion tell you when the room went dark and still. They
  do not tell you someone is asleep: a still phone in the dark with a person awake looks the same.
  Kokok's README already says this, and the page keeps that wording.

## The Play services Sleep API, as documented

- **What it is.** An Activity Recognition API in Google Play services. With the user's permission it
  infers when the user falls asleep and wakes up from surrounding brightness, device movement and
  more ([Google's Sleep API guide](https://developers.google.com/location-context/sleep)). Google's
  2021 launch post says it uses an on-device model with the phone's light and motion sensors
  ([Android Developers Blog](https://android-developers.googleblog.com/2021/02/low-power-sleep-tracking-on-android.html)).
- **Two outputs.** A sleep confidence reported at a regular interval, up to every 10 minutes, and a
  daily sleep segment (start and end) delivered after a wake-up is detected (same blog post). So a
  wake time arrives after the fact, not as a live signal at 06:40.
- **Status codes.** A segment is `STATUS_SUCCESSFUL`, `STATUS_MISSING_DATA` or
  `STATUS_NOT_DETECTED`. Google lists reasons for not detected: too much missing data, sleeping with
  the light on, using the phone often, or a device without the needed sensors
  ([SleepSegmentEvent reference](https://developers.google.com/android/reference/com/google/android/gms/location/SleepSegmentEvent)).
  Missing data can come from the phone being off or a delayed unlock after a reboot or system
  update.
- **What the app needs.** Android 10 (API 29) or newer, the Physical activity permission
  (`ACTIVITY_RECOGNITION`), and Google Play services. The A24 shipped with Android 13 per the spec
  listings above, so the platform side fits; whether the Sleep API actually delivers on this phone
  is not proven (see Unverified).
- **Status of the API.** Google's guide is still live, but the official Sleep API codelab is marked
  deprecated and "will be removed soon"
  ([codelab](https://developer.android.com/codelabs/android-sleep-api)). We did not find a notice
  that the API itself is retired. Treat it as a feature that could change without a replacement.
- **Known friction.** A 2021 Stack Overflow question reports `ApiException: 16` on some phones while
  the sample app worked on OnePlus, Pixel and Nokia
  ([thread](https://stackoverflow.com/questions/67485109/android-sleep-api-exception-com-google-android-gms-common-api-apiexception-16)).
  That is one user report from 2021 and says nothing about the A24. Kokok's README also records a
  dependency version conflict between Google's guide (25.0.0) and what Google's Maven repository
  serves.
- **Privacy.** Sensor data goes through Play services, not through Kokok. Kokok keeps at most 30
  estimated windows on the phone and adds no upload or telemetry (Kokok README).

## The other routes, compared

| Route                                                   | What it gives                                              | Cost for Kokok                                                                                                                    | Evidence strength                                                                                                                                                                                                       |
| ------------------------------------------------------- | ---------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Play services Sleep API (Kokok 0.2.0)                   | Bedtime and wake estimate, confidence every few minutes    | Low battery, one permission, depends on Google Play services                                                                      | Google's documentation only. No independent accuracy study found for it.                                                                                                                                                |
| Own accelerometer and light logging                     | Raw movement, finer than the API, could feed a stage guess | A foreground service running all night, battery and Samsung background limits, code to maintain and trust                         | Movement-to-stage mappings exist in the literature but are noisy (see the vendor study below).                                                                                                                          |
| Microphone or sonar apps (for example Sleep as Android) | Breathing and snoring style signals, stage guesses         | Records audio in the bedroom. Kokok's rule is no microphone.                                                                      | Phone-app polysomnography study: no app scored REM; the one app with epoch-level data did best on total sleep time and light sleep, but underestimated wake and overestimated deep sleep. 21 adults, 2 nights, iPhones. |
| Health Connect sleep sessions                           | A shared store of sleep sessions with optional stages      | Needs another app to write the sessions, then `READ_SLEEP` permission to read them. Adds an app and a permission, no new sensing. | Only as good as the writing app ([Android docs](https://developer.android.com/health-and-fitness/health-connect/features/sleep-sessions)).                                                                              |
| Typing in a bedtime                                     | Honest, exact for what he intends                          | A button press                                                                                                                    | Not a measurement.                                                                                                                                                                                                      |

## How accurate are phones at this? (evidence)

- **Phone sleep apps against polysomnography.** Fino et al., Journal of Sleep Research, 2020: 21
  healthy adults, two nights at home, four iPhone apps (Sleep Cycle accelerometer and microphone
  modes, Sense, Smart Alarm) against portable polysomnography. All apps correlated with time in bed.
  Only Smart Alarm correlated with sleep efficiency. None could detect REM. The authors conclude the
  apps are not reliable enough for sleep-wake detection except Smart Alarm, which still had limits
  on wake and deep sleep ([PubMed](https://pubmed.ncbi.nlm.nih.gov/31674096/)). **Strength: moderate
  for "phones are rough", weak for any single app** (small sample, iPhone apps from 2019, none of
  them the Sleep API).
- **Review of phone-app validation.** A review cited by a sleep-medicine paper found only 3 of 73
  sleep apps had been validated against polysomnography
  ([PMC8157780](https://pmc.ncbi.nlm.nih.gov/articles/PMC8157780/)). We read that as "most claims
  are untested". We read only the quoted sentence, not the full review.
- **A vendor's own check.** Urbandroid, the maker of Sleep as Android, simulated its smart alarm on
  a public dataset of 31 nights recorded with a smartwatch (not a phone) and expert-scored
  polysomnography. Its result: the alarm would ring in the deepest stage 4% of the time and in a
  light stage or awake 60% of the time, with the rest in stage 2
  ([Urbandroid](https://sleep.urbandroid.org/sleep-lab-comparison/)). **Strength: weak.** The vendor
  ran its own test, the data came from a watch, it was a simulation, and it did not measure whether
  anyone felt better.

## "Smart alarm" wake timing: what the evidence says

Sleep inertia is the groggy, slowed state after waking. The idea behind a smart alarm is to wake you
in lighter sleep so it is milder. The claims are split below by how well they hold.

| Claim                                                        | What we found                                                                                                                                                                                                                                                                                                                                                | Strength                                                |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------- |
| Sleep inertia is real and lasts a while                      | Impairment is worst right after waking and generally returns to baseline within 15 to 60 minutes ([Hilditch, Dorrian and Banks 2016, review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5136610/)). The 2019 review puts the strongest effects within about 30 minutes ([Hilditch and McHill 2019](https://www.tandfonline.com/doi/full/10.2147/NSS.S188911)). | Strong (two reviews)                                    |
| Waking from deep sleep makes it worse                        | Long-cited evidence says yes (a study of 2-hour naps during 54 hours of sleep deprivation, the most cited). The 2019 review says the link "may not be as robust as initially thought" and that many studies found no association between stage at waking and later performance.                                                                              | Mixed                                                   |
| Sleep loss and waking at the body's night matter             | Both worsen sleep inertia (both reviews above). Short naps of 30 minutes or less avoid most of it.                                                                                                                                                                                                                                                           | Strong                                                  |
| A stage-timed phone alarm reduces grogginess                 | We found no controlled trial of a phone or wrist alarm that times itself to sleep stages. Two vendor-run blog posts say the same ([RISE](https://www.risescience.com/blog/smart-alarm), [Ease](https://www.cortisolscore.com/blog/do-smart-alarms-work)); they are secondary and sell related products.                                                      | Unproven (absence of a found trial, not proof it fails) |
| A room-based "smart" alarm (light, sound, temperature) helps | Lab study, 2024, four nights: little overall effect on sleep inertia, with differences by chronotype and by how long the light ran. Authors have company affiliations ([Campanella et al. 2024](https://www.mdpi.com/2624-5175/6/1/13)). Not a phone, and no stage detection from a phone.                                                                   | Weak (small, one study, industry-linked)                |
| Light, sound or caffeine after waking                        | The 2016 review found no convincing evidence base for any reactive countermeasure, with promise for subjective alertness from light and temperature. Caffeine works best taken before sleep.                                                                                                                                                                 | Weak to mixed                                           |
| Waking up with a window instead of one minute                | Rests on the stage claims above.                                                                                                                                                                                                                                                                                                                             | Unproven                                                |

## What this means for Kokok (our reasoning)

- **Keep Kokok's two design rules.** Sleep estimates never move an alarm later, and the backup
  alarms 30 and 15 minutes before the original stay independent of any estimate. The research above
  gives no reason to loosen either: the stage-timing benefit is unproven, and the cost of being late
  is real.
- **If a "smart" feature is ever added, make it earlier only.** Example: an optional extra alarm
  inside a window before the real one, never replacing it. This is a design suggestion from us, not
  something the evidence tests.
- **Do not label anything REM or deep sleep.** Neither the Sleep API nor the phone studies support
  it. Kokok's current wording (estimates only, cannot prove sleep, REM, stages, attention or health)
  matches the evidence.
- **Treat wake estimates as a diary, not a trigger.** Daily segments arrive after waking, so they
  can show last night's pattern but cannot drive this morning's alarm in time.
- **A cheap honest test on the A24.** Two weeks with estimates on and no changes to alarms. Each
  morning note the real bedtime and wake time (one tap). Compare the estimate with that note and
  count nights with no segment, `STATUS_MISSING_DATA` or `STATUS_NOT_DETECTED`. If more than a few
  nights come back empty or off by 30 minutes or more, the feature is not worth showing. The
  thresholds are our suggestion.
- **Samsung-specific risk.** Battery optimisation or background limits could stop updates. Kokok's
  README already warns that power-saving may affect them. Whether One UI on the A24 affects the
  Sleep API was not tested.

## Unverified

- Whether the Sleep API delivers confidence events and segments on his A24 under One UI, and how
  often nights come back empty. Nothing was read from the phone for this note.
- Independent accuracy of the Play services Sleep API itself. We found Google's documentation and no
  third-party validation study.
- Whether Google plans to retire or replace the Sleep API. Only the codelab deprecation was seen.
- A blog (Tavo Sleep) mentions a 2025 randomized nap study showing waking at an "optimal" stage did
  not help performance. We could not find that paper, so it is not used above. The 2025 nap study we
  did find (Chronobiology International, 17 athletes) tested nap length, not stage, and found about
  an hour was needed for sleep inertia to clear after both 25 and 90 minute naps.
- The full text of the "3 of 73 apps" review and the Fino study beyond its abstract.
- Whether the vendor figures from Urbandroid hold for phones lying on a mattress rather than a watch
  on a wrist.

## Sources

- [Sleep API guide, Google for Developers](https://developers.google.com/location-context/sleep) -
  permissions, outputs, requirements. Read 1 Dec 2026.
- [SleepSegmentEvent reference](https://developers.google.com/android/reference/com/google/android/gms/location/SleepSegmentEvent) -
  status codes and why detection fails.
- [Low-Power Sleep Tracking on Android, Android Developers Blog, 25 Feb 2021](https://android-developers.googleblog.com/2021/02/low-power-sleep-tracking-on-android.html) -
  confidence interval, daily segment, light and motion model.
- [Android Sleep API Codelab (deprecated)](https://developer.android.com/codelabs/android-sleep-api) -
  deprecation notice.
- [Health Connect: track sleep sessions](https://developer.android.com/health-and-fitness/health-connect/features/sleep-sessions) -
  `READ_SLEEP` and `WRITE_SLEEP`.
- [Fino et al., J Sleep Res 2020](https://pubmed.ncbi.nlm.nih.gov/31674096/) - four phone apps
  against polysomnography (abstract read).
- [Sleep apps: current limitations and challenges (PMC8157780)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8157780/) -
  the 3 of 73 validation count (search excerpt).
- [Hilditch and McHill 2019, Sleep inertia: current insights](https://www.tandfonline.com/doi/full/10.2147/NSS.S188911) -
  stage at waking, contributing factors, countermeasures (read).
- [Hilditch, Dorrian and Banks 2016, Time to wake up](https://pmc.ncbi.nlm.nih.gov/articles/PMC5136610/) -
  duration of sleep inertia, reactive countermeasures (abstract and opening read).
- [Campanella et al. 2024, Clocks and Sleep](https://www.mdpi.com/2624-5175/6/1/13) - multimodal
  bedroom alarm (abstract read).
- [Urbandroid, how Sleep as Android compares to the sleep lab](https://sleep.urbandroid.org/sleep-lab-comparison/) -
  vendor simulation (read).
- [Chronobiology International 2025 nap study](https://doi.org/10.1080/07420528.2025.2597953) -
  sleep inertia after 25 and 90 minute naps (abstract read).
- [RISE smart alarm article](https://www.risescience.com/blog/smart-alarm) and
  [Ease article](https://www.cortisolscore.com/blog/do-smart-alarms-work) - secondary,
  product-company blogs.
- Galaxy A24 sensor listings:
  [PhoneArena](https://www.phonearena.com/phones/Samsung-Galaxy-A24-4G_id12336),
  [Three UK](https://devicesupport.three.co.uk/guides/device/Samsung/GalaxyA24),
  [Gadgets 360](https://www.gadgets360.com/samsung-galaxy-a24-price-in-india-117052).
- [Kokok README, Optional estimated sleep](https://github.com/irvan-putra/kokok#optional-estimated-sleep-020-experiment) -
  what the app does and states.

Related Kaji note: [Long-running work on a phone](https://vanipy.com/kaji/long-running-work/).

Desk review, 1 Dec 2026. Not sponsored; no affiliate links.

---

Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.
