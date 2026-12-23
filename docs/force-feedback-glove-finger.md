# A force-feedback glove finger for $5.28

Source: MinikPide, "Feeling an Object That Doesn't Exist ($5 VR Glove)", 5:34, posted 23 December 2026, <https://www.youtube.com/watch?v=eax7zgx3JAM>. Read on 23 December 2026 as YouTube's transcript panel, three frames sampled at 2:30, 3:52 and 4:52, the description, the video details and the pinned comment.

Page: <https://vanipy.com/kaji/force-feedback-glove-finger/>

## Short version

A one-finger force-feedback rig: a printed four-bar linkage over the index finger that stops it in mid-air or pushes and pulls it, two potentiometers for tracking, an N20 geared motor and a DRV8833 driver for force, and an ESP32 reading it. Parts for one finger came to $5.28. The design idea is to lock the distance from the MCP knuckle to the fingertip rather than every joint; the linkage that does it is 5 g and 6 cents. The money is the motor.

## What the video says

- Three systems: sensors, a force generator, and linkages to carry force to the fingertip while holding the sensors.
- The linkage: a four-bar linkage has four free bars, so locking every joint is the hard way. The distance from the MCP knuckle to the fingertip changes as a finger curls, so locking that distance stops the finger. An existing low-profile design slid; two to three weeks of downloaded designs were too large; the fix was attaching the linkage straight to the tip.
- Tracking: potentiometers. He expected one to be enough because tendons move the finger together; it needed at least two. 23 cents each.
- Force: N20 motor at $3.83, DRV8833 driver at $1.32, one driver for two fingers. Finger at $5.02 before cables.
- Results: an unmovable object, a moving object pushing or pulling the finger, pushing movable objects and feeling their weight, a string, a button, a heartbeat.
- Total $5.28 including cables, 28 cents over the $5 goal, after four months of work.
- The pinned comment from @minikengineer: the $5.28 covers cables, printing material (failed prints not counted), sensors, motor and driver for one finger, and excludes the ESP32 because he had one and its cost would be split across five fingers. He claims a motorless glove would be about $5.

## Checked outside the video

- SenseGlove FAQ, 23 Dec 2026: Nova €4,499 excl VAT a pair, Nova 2 €5,999; four fingers tracked with one sensor each, pinky linked to the ring finger, cable-extension sensing, vibration for roughness on index and thumb; no skin deformation, no telling materials apart.
- HaptX Gloves G1: hundreds of microfluidic actuators, up to 40 lb resistive force per hand (about 178 N), price not published.
- N20 6V 100 RPM: 48.9 N·mm stall torque, 210 mA stall current, 10 x 12 mm body.
- Our arithmetic: $0.06 + $0.46 + $3.83 + $0.66 = $5.01, a cent under his $5.02 from rounding; at a 10 mm lever the motor's stall torque is about 4.9 N at the fingertip, and the video gives no lever length.
- Five-finger arithmetic: $0.30 linkage, $2.30 potentiometers, $19.15 motors, $3.96 drivers, about $27 with cables, plus a board (ESP32-C3 at Rp49,500 in Jakarta on 19 Dec 2026, our own costing).

## Unverified

- Nothing built, bought, printed or measured. All costs are his.
- The lira to dollar conversions on screen were not checked.
- Actual fingertip force, tracking accuracy and latency, and whether it works with a headset (the demo is on a laptop).
- What the AI agents in his tool list did.
- The posting date: the page says 23 December 2026, an earlier metadata read said 22 December, the same moment in two time zones.
