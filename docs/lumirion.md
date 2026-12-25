# Lumirion: a 360° scanner from a used car lidar and one shared clock

Source: 9nl, "My 360° LiDAR scanner is now fully open source with a complete step-by-step build guide" (YouTube Short, 0:25, 29 November 2026), <https://youtube.com/shorts/3qgZasuXnY8>. The clip has no captions; read from eight frames and the on-screen text on 25 December 2026. Shared by Irvan.

Page: <https://vanipy.com/kaji/lumirion/>

## Short version

Lumirion is an open-source terrestrial laser scanner: a used Hesai Pandar 40P lidar from a car, mounted on its side on a tripod, turned slowly by a gimbal motor until it has swept the whole sphere around it. The sensor already spins fast, ten turns a second, so sideways it measures one vertical slice; the slow second axis turns that slice into a full scan, and a motor, a driver and a bearing are the whole cost of the second axis. What makes it work is not the sensor but the timing: the lidar points and the head angle are stamped by the same clock, so correcting the smear is an interpolation rather than a synchronisation problem. The printed parts, PCB, firmware and software are published; the hardware is CC BY-NC-SA 4.0 and the software MIT.

## What the short shows

Eight frames across the 25 seconds. There are no captions, so the only words are the ones on screen.

- 0:01. A man outdoors in a park, a black unit on a tripod beside him and an arrow pointing at it: the scanner, not a product shot.
- 0:04 and 0:07. The scanner on its tripod in woodland, with a phone screen inset labelled "SAMPLE SCAN": a timer running from 00:00:14 to 00:00:17, a red STOP button, a temperature reading of 54.5 °C rising to 55.1 °C, "2300 RPM", and a bar of segments filling as the scan runs.
- 0:10 to 0:16. Point clouds, coloured by height in blue, cyan and green: a yard with a shed, trees and a fence, seen from inside the cloud.
- 0:19 to 0:24. More of the same scan: a house wall with windows, a fence line, the ground in blue.
- The description carries the rest: built around a Hesai Pandar 40P, adaptable to any 360° spinning lidar, free design files and processing software on GitHub, and the full build guide as a longer video.

## How the scanner works

From the project's own README and the write-ups linked below:

- The Pandar 40P is a 40-channel spinning lidar. Mounted on its side, each of its ten turns per second measures one vertical slice of the room.
- A 4015 gimbal motor turns the whole head slowly on a thrust bearing, direct drive with no gearing, sweeping that slice around the vertical axis. An AS5600 magnetic encoder reports the head angle.
- A Teensy 4.0 runs closed-loop velocity control through a SimpleFOC Mini driver, reads the encoder over I2C and streams the head angle to the host 200 times a second. The builder published a small through-hole carrier board for that link in KiCad.
- A Raspberry Pi 5 with an NVMe drive runs Ubuntu 24.04 and ROS2 Jazzy, takes the lidar points over Ethernet, records scans as rosbag2 files and serves a web dashboard. A phone or laptop on the same Wi-Fi becomes the control panel.
- Everything, including a 12 V battery pack and a 2.5 A fuse, rides in the rotating head, so no cable crosses the joint. Only the base plate is fixed to the tripod.
- The enclosure is three printed parts, head top, head bottom and base, in PETG at 15 percent infill.

## The part that makes it work

A lidar on a turning platform produces a smeared cloud: the beams keep moving while the head moves, so a wall bends into a curve and edges double. Correcting it needs the head angle at the instant each point was measured.

Lumirion gets that from one clock. The Pi stamps both the points and the encoder angles with its own time, so aligning them is an interpolation rather than a synchronisation problem: no PTP, no GPS time source, no extra sync hardware. Raw scans are recorded, then deskewed offline by rotating every point back around the lidar axis by the head angle at its own timestamp. That is the design decision that lets a hobby budget stand in for survey-grade electronics, and it is the reason the project is interesting beyond this one build.

## The software

The processing side is a separate desktop application, DeskewStudio, published on 27 November 2026. It opens a recording, lets you tune the rotation axis, direction, angle offset and time offset against a live frame, and shows whether consecutive sweeps land on top of each other, which is the real test of a calibration. It can split a scan into its two 180-degree halves and use the mismatch between them as a calibration signal, feeding an iterative closest point alignment into a solver that reports the mount offset in millimetres. It also does slice merging, outlier filtering, ground levelling, Poisson meshing, OBJ and PLY export, and it opens PCD, PLY, LAS, LAZ and NPZ files generally, not only Lumirion's own.

## What it costs, and what it is not

- No total build price is published anywhere in the material, and the used Pandar 40P is the dominant line, so the total moves with whatever that sensor costs you.
- It is not a rival to the sub-500-dollar structured-light and photogrammetry scanners. It measures by time of flight, so it does not care about light and will map a cave or a yard at night; the trade is 40 channels rather than millions of points, and a multi-position tripod workflow rather than a handheld sweep.
- The licences are split by folder: software MIT, hardware (CAD, PCB, bill of materials, build guide) CC BY-NC-SA 4.0. A printed head or a board you sell is what the non-commercial clause rules out.
- A smaller, cheaper "Lumirion Lite" kit is described in the README as in development, with no price and no preorder.

## What none of them settle

- Accuracy, precision and range against a commercial scanner. No figure is published, and nothing was built or measured for this note.
- The real total, since the lidar is bought used and its price is the market's.
- Whether a PETG head holds its alignment as it warms. The phone panel in the clip reads 54.5 °C and rising during a scan, and no source discusses thermal drift, so that is a question, not a finding.
- The clip itself teaches nothing: it is a teaser with no captions, and every technical claim here comes from the repository, the two write-ups and the separate build video.

## What to try

Price the build before thinking about buying it: open the repository's bill of materials, list every line, and put the used Pandar 40P on its own line, since it dominates the total. Then, with no lidar at all, download DeskewStudio and open a point cloud you can get hold of, a public PCD, PLY, LAS or NPZ file or a scan from a phone app, and measure one doorway in it. Measure the same doorway with a tape and write the two numbers side by side.

## Related

- [Relativty: the $200 open-source DIY VR headset](../relativty-vr/): another open-hardware build read from its repository, with a price on the table.
- [3D printer shops and print services in Jakarta](../jakarta-3d-print-shops/): where the three PETG parts of this build could be printed without owning a printer.
- [A clear 3D print](../clear-3d-prints/): the other side of printing a part that has to do an optical job.

## Sources

- 9nl, "My 360° LiDAR scanner is now fully open source with a complete step-by-step build guide", YouTube Short, 0:25, published 29 November 2026, <https://youtube.com/shorts/3qgZasuXnY8>. Eight frames read 25 December 2026; no captions available.
- Tyler, "Lumirion", GitHub, MIT software and CC BY-NC-SA 4.0 hardware, <https://github.com/tthom289/Lumirion>. README read 25 December 2026: the hardware, the system diagram notes, the deskew script and the licence table.
- "A Used Automotive Lidar, Three Printed Parts and a Shared Clock: Lumirion Is an Open Terrestrial Scanner", Fast3DPrinters, 1 December 2026, <https://fast3dprinters.com/article/lumirion-open-source-lidar-terrestrial-scanner-dec-2026>. The 4015 motor, the 200 Hz angle stream, DeskewStudio's features and the licence split.
- "Maker Turns a Used Hesai Car Lidar on Its Side Into a DIY 3D Scanner That Sees in the Dark", Circuit Digest, 2 December 2026, <https://circuitdigest.com/news/maker-turns-a-used-hesai-car-lidar-on-its-side-into-a-diy-3d-scanner-that-sees-in-the-dark>. The access-point control panel and the comparison with earlier rotating-lidar scanners.
- 9nl, "How to Build a 3D Scanner That Sees in Total Darkness", the full build video the clip points at, <https://www.youtube.com/watch?v=ViL8DdrDuQI>. Not watched for this note; listed because it is the build guide the short is advertising.
