<!-- Source note for https://vanipy.com/kaji/mark-ferrari-color-cycling/ . AI-written (Instinct); not everything reviewed by Irvan. -->

# Colour cycling: Mark Ferrari's still images that move

[Kaji](../) / Colour cycling

Irvan sent the Short on 18 Dec 2026 with "Kaji this". The video was watched with its captions on, sampled frame by frame, and its on-screen numbers were then checked against the scene data the artwork ships with. Nothing was rendered or rebuilt here: no scene was played end to end, no palette edited, no demo built.

## The video

- **Who and when.** "The mind-blowing animations of Mark Ferrari", 63 seconds, on the channel @dreamwieber, which is Gregory Wieber (designer and creative engineer; Polychord for iPad in 2010, eight years as a creative engineer at Google, now the studio Apposite, whose Metaballs was a 2026 Apple Design Award nominee). Published 17 Dec 2026 at 22:19 PST, which is 18 Dec at 13:19 in Jakarta. At 21:37 WIB on 18 Dec, about eight hours after upload, it showed 7,435 views, 1.6K likes and 51 comments. No description, category Science & Technology.
- **What is on screen.** Wieber opens on camera at a desk in a dark room with the artwork playing on a monitor behind him, then cuts to full-screen scenes: a night waterfall in purple and blue with orange-lit windows, the same scene again in daylight, a snowbound winter forest. Captions stay on throughout. Two overlays are his own graphics, not part of the artwork: a "256-COLOR PALETTE" grid, and range panels reading "WATERFALL RANGE · SLOTS 196–202" and "SNOWFLAKE TRACK · SLOTS 168–169 (9× base + 1× snow)". At about 33 seconds the whole palette is cycled at once and the scene dissolves into a rainbow smear; the rest of the video cycles one range at a time.
- **What is said.** The 63 seconds are one argument: none of these animations is moving; it is Mark Ferrari's work from the golden age of point-and-click adventure games; waterfalls, snowstorms, ocean waves, and not a single pixel ever changes position; the technique is color cycling; a 256-colour palette means every pixel stores a number pointing at a colour slot; cycle the whole palette and you get a psychedelic effect, but design the order and cycle one planned range and a still image comes alive; look closely at the snow and you can see the hidden tracks every flake follows; and it is wild what people came up with when faced with constraints.

## The technique

An 8-bit image is a grid of indices, not colours: every pixel holds a number from 0 to 255, and a separate 256-entry palette says what colour each number is. Redrawing the grid is expensive; rewriting one palette entry repaints every pixel that points at it, instantly and for free. Rotate a run of palette entries and every pixel using that run appears to move, while the grid never changes. Ferrari's own comparison is a theatre marquee: the bulbs never move, they only switch on and off in a sequence that looks like motion. The art is in which pixels point at the run, and in how the colours inside it are ordered.

## What the video gets right

- **Nothing moves.** True by construction, and visible in the scene files: one 640×480 index image plus one palette, with a list of cycle rows. No frames.
- **The psychedelic failure.** This is not Wieber's invention. Joseph Huckaby, who built the HTML5 demo the scenes became famous through, wrote that most games' colour cycling "looked more like a bad acid trip", and Ferrari's answer to a Q&A says you cannot take the open-source engine, point it at any 8-bit image, and expect anything but "a simulated acid trip". Cycling the whole palette to show why it fails is the honest demonstration.
- **The hidden tracks.** Real. In the snow scene the flakes are diagonal streaks of pixels painted into the image, and the palette run makes a bright entry travel along each streak. Zooming in exposes the tracks, exactly as the video says.
- **The constraint framing.** Ferrari's Living Worlds scenes exist because animation had to cost almost nothing: the organizer they shipped in, Seize the Day, went out on floppy disks.

## What the overlays claim, and what the scene data says

Checked against the two scene files Huckaby publishes with the Canvas Cycle demo (V08PM.LBM.json, the night waterfall, and V26SNOW.LBM.json, the winter forest): each is a 640×480 image with a 256-colour palette and a list of cycle rows.

| The video says                                             | The scene data says                                                                                                             | Verdict                                                                                                                    |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Waterfall range, slots 196–202                             | One cycle row is low 196, high 202, rate 2841                                                                                   | Matches                                                                                                                    |
| Snowflake track, slots 168–169, "9× base + 1× snow"        | The snow cycles in ten-slot bands: 160–169, 170–179, 180–189, 190–199, 200–209, 210–219, all at rate 4914                       | Right idea, tidied: 168–169 is the tail of the 160–169 band, and "nine base plus one snow" is our reading of his shorthand |
| Not a single pixel changes position                        | One index image, one palette, cycle rows only                                                                                   | Matches                                                                                                                    |
| Limited to 256 colours because computers had little memory | 256 is the palette size of an 8-bit display mode; the constraint that made this worth doing was storage (floppies) and CPU time | Simplification                                                                                                             |

The night waterfall carries sixteen cycle rows. Six of them are seven-slot bands running at the same rate, from 175–181 through 210–216; the row the video highlights is one of those six. That stacked-band construction is what Ferrari describes in his GDC talk: the same gradient poured into segments of different lengths, short at the lip and long down the face, so the water appears to speed up as it falls even though every band cycles at one rate.

## Where it simplifies

- **Memory is not the constraint being shown.** A 256-colour mode is a display format. What colour cycling bought was animation with no extra art on disk and no redraw per frame, which mattered on floppies and 1993 CPUs, not in RAM.
- **The palettes do more than animate.** In Living Worlds the same single image carries a day and a night: light angle, lit windows, storms, footprints and chimney smoke all come from swapping or fading whole palettes. The video shows the day and night waterfall but explains only the cycling.
- **The overlays are the video's, not the artwork's.** The slot numbers are correct, but the panels are explainer graphics Wieber built; the original scene data has no such UI.

## Mark Ferrari, briefly

Backgrounds at Lucasfilm Games from the late 1980s: Zak McKracken and the Alien Mindbenders, then the dithered EGA backgrounds of Loom, and backgrounds for The Secret of Monkey Island. The dithering was his: programmers told him it could not be compressed, he kept doing it, and within two months it could be. In the early 1990s he painted the Living Worlds scenes for Seize the Day, an illustrated personal organizer by Ian Gilman, with code from Joseph Huckaby; Huckaby later turned the art into the Canvas Cycle HTML5 demo, and Gilman rebuilt all twelve scenes as the Living Worlds app in 2018. Ferrari spoke about the whole technique at GDC 2016 in "8 Bit & '8 Bitish' Graphics-Outside the Box", and did the backgrounds for Thimbleweed Park.

## What it is worth

- **It is buildable in an afternoon.** Cycle8 is an MIT-licensed editor in the browser that takes a 640×480 8-bit PNG, lets you shape cycle ranges with a low and a high slot, and exports JSON that its player script animates on a canvas. No build step, no dependency.
- **The transferable idea is animation as data.** One asset plus a table of entries, and the table decides what the picture does. The same shape shows up in theming (one asset, many palettes), in shaders, and in any UI where a small table beats a pile of frames.
- **For an Android app it is nearly free.** Living Worlds ships as a live wallpaper on Android for exactly this reason: a static asset that moves without a video decoder or a frame budget.
- **A candidate for the web examples page, not started.** A palette-cycling demo would sit beside the other examples at vanipy.com/kaji/web/; nothing has been built, and it is not on any roadmap.

## Open

- The scenes were read as JSON, not played: no render, no rebuild, no measurement of frame cost.
- The "nine base plus one snow" reading is ours; the video's overlay is a shorthand and the data has ten-slot bands.
- View, like and comment counts are a snapshot at 21:37 WIB on 18 Dec 2026 and will move.
- The Living Worlds app itself was not opened or bought; the pages describing it were read, not the app.
- The day version of the waterfall in the video is assumed to be the same artwork on a daylight palette, as Ferrari describes, rather than a second painting; the video does not say and we did not diff the images.

Live page: <https://vanipy.com/kaji/mark-ferrari-color-cycling/>
