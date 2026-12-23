# A clear 3D print: glossy tape under the first layer, wider lines

Source: Play Conveyor, "We Built Infinite Storage - Part 42" (YouTube Short, 1:05, 7 October 2026), <https://youtube.com/shorts/OYGgnQDBm8U>. Read as its transcript on 22 December 2026; no frame-by-frame viewing. Shared by Irvan.

Page: <https://vanipy.com/kaji/clear-3d-prints/>

## Short version

A printed window is only as clear as the surface it was printed on. Every build plate they owned had a micro-texture to help parts release, and that texture was copied onto the bottom of the print as hundreds of tiny bumps, scattering light like privacy glass. The fix in the video is two changes: stick glossy high-temperature tape on the smoothest plate so the first layer sits on something glassy, and print wider layer lines. Their clearest window so far, readable from almost any angle. Next test: a different material.

## What the storage is

Infinite Storage is Play Conveyor's 3D-printable storage wall: containers in several sizes that link to each other and hang on Cargo Connect rails, with attachments such as hooks, shelves and pots. Their Patreon post of 14 November 2025 marks one year since Part 1 of the video series, so the wall and the videos start around November 2024, and this clip is part 42.

The containers take interchangeable front panels, which the makers call QuickSwap Panels: clear acrylic, a dry-wipe board or a sheet of paper. The window in the short is that front panel, printed instead of bought, so you can see what is inside without opening the box.

Replacing the acrylic has been a side quest of its own. A Thangs post titled "Mesh Panel Upgrade!" says that after not quite cracking a completely clear window with clear PETG they went to a mesh panel, and this clip is a later attempt at the clear one. The designs are not free downloads: the Patreon post says the only way to get them is through their Thangs membership.

## What the video shows

- The goal is a completely clear window for the inserts of their storage containers, and they had been trying for over a year.
- Every attempt so far "goes frosty" when it is peeled off the printer, which is exactly the problem: you can no longer see through the window from the side.
- This time they printed on every surface they had, and compared the results.
- Their explanation: plastic squashed into the plate takes a mirrored copy of that surface, so the bottom of the part is a cast of the plate.
- All their plates carry some micro-texture to make parts easier to remove. That texture becomes hundreds of tiny bumps on the window, and the bumps distort light "similar to privacy glass".
- The smoothest plate they had was "way better", but the surface was still matte.
- Losing the texture completely would need something as smooth as real glass. Rather than build a glass plate, they stuck glossy high-temperature tape onto the smoothest plate, which they say gives "almost the exact same effect as printing on glass".
- Combined with wider layer lines, which they had already used in an earlier part, this gave "easily our clearest window so far", see-through from pretty much any angle.
- The next test named in the video is a change of material.

## Why the tape works

Light scatters where the surface bends. A matte plate bends it at every micro-bump, so the window looks milky even though the plastic itself is clear. A glossy tape presents a flat surface to the first layer, so the bottom of the print comes out flat and light passes straight through instead of being scattered in every direction.

The video does not measure this; it is the mechanism its own explanation implies.

## Why wider layer lines help

A window printed with narrow extrusion lines has more boundaries between neighbouring lines, and every boundary is a chance for a gap or a ridge that bends light. Wider lines mean fewer of them across the same window, so there is less to scatter from. That is my reading of the change, not a claim the video makes: the video says they widened the lines "like we did last time" and that the result was clearer, and it does not explain why.

## What to try, if you want to repeat it

From the video's two changes, plus ordinary printing practice. None of this was tested for this note.

1. Start from the flattest plate you have. A smooth PEI sheet or a glass bed is the reference; the tape is the shortcut.
2. Apply glossy high-temperature tape (the video does not name a brand) as flat as you can, working out bubbles from one edge. A bubble is a dent in your window.
3. Print the window as a flat piece with the face you want clear against the plate, in clear PETG, slowly on the first layer.
4. Widen the extrusion lines: a wider nozzle or a line width above the nozzle diameter, so fewer lines cover the same area.
5. Give the window enough walls or solid layers that it is one piece of plastic, not a shell with air inside, because internal surfaces scatter too.
6. Expect the top face to stay matte unless it is ironed or printed against another smooth surface. If both faces must be clear, print the window flat and accept the top, or print two halves and join them.

## Unverified

- Nothing was printed for this note. There are no measurements of clarity, transmission or haze in the video, only "clearest so far" and "see through from pretty much any angle".
- The tape is described only as "glossy high temperature tape"; no product, thickness or adhesive is named.
- The earlier part where they widened the layer lines was not read, so the exact setting is unknown.
- Print settings (temperature, speed, extrusion multiplier, layer height) are not given.
- The material test is announced as the next step and was not part of this clip.
- Other routes to a clear print, such as a glass plate, flame polishing or vapour smoothing, are outside the video and were not tested here.
- The clip does not say whether the window insert is one of the files on their Thangs page, or which container sizes it fits.

## Sources

- Play Conveyor, "We Built Infinite Storage - Part 42", YouTube Short, 1:05, published 7 October 2026, <https://youtube.com/shorts/OYGgnQDBm8U>. Transcript read 22 December 2026.
- The video's own credits: Bambu Lab P1S printer, Bambu Lab PETG Clear filament, models on their Thangs page.
- Play Conveyor's Thangs page, which carries the containers and the posts cited here: <https://thangs.com/designer/Play%20Conveyor>.
- "Cargo Containers - QuickSwap Panels", Thangs post on the interchangeable fronts: <https://thangs.com/designer/Play%20Conveyor/post/Cargo%20Containers%20-%20QuickSwap%20Panels-150817>.
- "Cargo Containers - New Size!", Patreon, 14 November 2025: the one-year mark for the series, the 2x2 container, and the note that the designs come through their Thangs membership, <https://www.patreon.com/playconveyor/posts/cargo-containers-143555543>.

Hands-on version: Sanggup's Hardware path has the exercise "Print a window that stays clear", <https://vanipy.com/sanggup/#hardware/print-a-window-that-stays-clear>.
