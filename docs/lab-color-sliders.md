# LAB colour sliders: changing hue without moving the value

Source: Visign (@visignacademy), "You've Been Picking Colors the Hard Way" (YouTube, 6:03), <https://youtu.be/HST75IVkXP4>. Uploaded 20 December 2026, read on 31 December 2026 as frames and audio: the narration was transcribed and the frames were sampled at ten and thirty second steps. Shared by Irvan.

Page: <https://vanipy.com/kaji/lab-color-sliders/>

## Short version

A six minute argument for picking colours in LAB instead of HSB, made by painting: the same dark blue lightened in both models, a few simple subjects coloured without a plan, and then four versions of one landscape in palettes that should not work. The claim is narrow and useful: in LAB the hue can move while the value stays where it was, so colour variation stops dragging lightness around with it, and a scene holds together in greyscale even when its colours are strange. The video is made in Photoshop, gives no numbers, and ends by selling a subscription.

## What the two models are

- HSB, which the video opens on, is hue, saturation and brightness, the picker most painting programs show. Wikipedia's article on HSL and HSV says HSB is another name for HSV, that both are simple rearrangements of RGB, and that both are criticized for not adequately separating colour-making attributes and for their lack of perceptual uniformity.
- LAB is CIELAB, defined by the CIE in 1976. The same source gives the axes: L\* is perceptual lightness, 0 for black and 100 for white; a\* runs from green to red; b\* runs from blue to yellow. The presenter's version of that is "both sits in a warm and cool spectrum, with A having green and red, and B having blue and yellow".
- The claim behind it, in the video's words: LAB is "trying to create a model based on how humans perceive color". Wikipedia's article on CIELAB says it was intended as a perceptually uniform space, where a given numerical change corresponds to a similar perceived change in colour, and adds that it is not truly uniform but is useful for small differences.

## What the video says about HSB

The complaint is one sentence long: "Every time you change the hue slider, the value of the color changes, so you have to tweak the brightness and saturation every time you choose a new color." Then the alternative: "LAB works differently because you can change the hue on the A and B axis with the value barely being affected. This is very handy for adding hue variation."

The demonstration is a row of blue swatches, twice. Starting from a dark blue, the lightness slider is raised in LAB and the hue drifts toward cyan as the colour lightens; the same is done in HSB and the hue stays where it was while the swatch only goes pale. The presenter's word for the HSB row is flat.

## The tests it runs

1. A simple subject, coloured with LAB only, then the same kind of subject with brushes that carry colour dynamics, or colour jitter in Clip Studio Paint. The reason for a simple subject is stated: "The trick is to work with a simple subject matter so we can just focus on the colors."
2. A more elaborate scene in blues, purples, magentas, oranges and yellows, turned to greyscale to show the argument: "if we turn it into grayscale, it disappears. The color variation is high, yet it doesn't feel off because the values are solid."
3. The stress test, a landscape with trees, painted four ways from the same layout: a natural saturated day; the same day slightly desaturated; a crimson sky with a bony white tree; and saturated blue and orange with the cooler colours in the light and the warmer in the dark. In the video's words, the last one is "a dreamy effect not often seen in nature".
4. The method in those tests is stated as the opposite of planning: "We're not planning any colors, just laying out the foundation for the ground and sky and working from back to front", and later, "it's much easier to jump into colors without having to plan ahead". The defence of the odd palettes is the same each time: "it works as long as we balance the values properly".

## The costs it names

At 4:20 the video lists them itself, on coloured cards:

- LAB "is not as intuitive for beginners in color", and HSB is easier to grasp.
- You can "get lost in perpetual color experiments".
- There can be "a hyper-reliance on LAB, which can dull your senses for planning colors as the color setup does a lot of the work for you".
- You can get "obsessed with adding more color rather than less", when "not every piece has to have crazy amounts of color variation".

The pros it claims are the mirror image: colour variation from a few adjustments without moving the values, saturated colours that do not clash, and more freedom to try palettes you would not have planned.

## What a beginner would actually do in the first sitting

This is my reading of the video's own order of work, not a procedure it gives.

1. Pick one simple object and one light direction, and write three values down, a dark, a mid and a light, before touching a colour.
2. Switch the picker to LAB. Photoshop's own reference for the model gives L from 0 to 100 and a and b from -128 to 127, so a value written down has a number to match.
3. Block the shape in with the mid value, then place the dark and the light. Change hue by moving a and b, and check that L has not moved.
4. Turn the layer to greyscale, or look at it through a greyscale view, and see whether the three values still separate. The video does this once, on a finished scene, and it is the cheapest check in the whole clip.
5. Only then add variation, with a brush that carries colour dynamics.

## What the video does not cover

- No numbers. No slider positions, no brush settings, no document size, no colour count per scene.
- It is Photoshop, and the picker on screen is Photoshop's. Whether another program's LAB sliders behave the same is not discussed. Krita, which is free, lets you choose the colour space in its specific colour selector, and the manual says the sliders change per colour space, but no version of the test in the video was run in it for this note.
- The companion PDF, "Understanding LAB Color Sliders", is behind a subscription: its own page lists it as included with the Core or Complete plan. So the written version of the method is not readable for free, and this note works from the video alone.
- Colour management is not mentioned: no working space, no bit depth, no gamut, and no word on what happens when a LAB colour is converted back to RGB for painting.
- The claim that the value "barely" moves is shown on the presenter's own swatches and is not measured.
- The last stretch is a sales pitch for the channel's subscription, which is content rather than instruction.

## Where it sits in Craft

Sanggup's Craft path has no stage about choosing a colour, and three of its existing runs touch paint without touching that question. Digital facades paints one object into a photograph, where the colours come from the photograph. The 3D modelling stages are about shape and fit. Post-processing is about a printed surface. Colour choice sits under all of them, which is why it became a sub-skill of its own, Drawing, rather than a fourth stage inside digital facades.

The exercises: Sanggup's Craft path has "Change the hue without changing the value", <https://vanipy.com/sanggup/#hardware/change-the-hue-without-changing-the-value>, "Paint a scene in colours you did not plan", <https://vanipy.com/sanggup/#hardware/paint-a-scene-in-colours-you-did-not-plan>, and "Choose the palette before you open the picker", <https://vanipy.com/sanggup/#hardware/choose-the-palette-before-you-open-the-picker>.

## Unverified

- Nothing here was painted. The two pickers were not compared by hand for this note, so the drift in the video's blue row is reported as the video shows it.
- The video's audio was heard this time, unlike the facades note: the quotes above come from a transcript of the narration, so wording is reliable but punctuation and filler words are the transcriber's.
- The chapter titles come from the video's own description; the times come from the same description and were not checked frame by frame.
- Whether Photoshop's LAB sliders behave identically across versions, and how its picker rounds 8-bit values, was not tested.
- The claim that HSB keeps hue flat while LAB drifts is true of the presenter's demonstration. It is also what the two models predict, since HSV is a rearrangement of RGB and CIELAB was designed around perceived lightness, but neither prediction was measured here.

## Sources

- Visign (@visignacademy), "You've Been Picking Colors the Hard Way", YouTube, 6:03, uploaded 20 December 2026, <https://youtu.be/HST75IVkXP4>. Frames and audio read 31 December 2026.
- Visign, "Understanding LAB Color Sliders", the companion PDF, listed as included with the Core or Complete plan, <https://visign.com/exclusive-resources/lab-color-sliders-photoshop>. Read 31 December 2026; not downloaded.
- Wikipedia, "CIELAB color space": the 1976 definition, L\* 0 to 100, a\* green to red, b\* blue to yellow, the perceptual-uniformity intention and its limit, <https://en.wikipedia.org/wiki/CIELAB_color_space>.
- Wikipedia, "HSL and HSV": HSB as another name for HSV, the RGB rearrangement, and the criticism for not separating attributes or being perceptually uniform, <https://en.wikipedia.org/wiki/HSL_and_HSV>.
- Adobe, Photoshop UXP reference, LabColor: l 0 to 100, a and b from -128 to 127, <https://developer.adobe.com/photoshop/uxp/2022/ps-reference/colors/labcolor>.
- Krita manual, Specific Color Selector: the colour space chooser, and the sliders that change per colour space, <https://docs.krita.org/en/reference_manual/dockers/specific_color_selector.html>.
- Krita, a free painting program for Windows, macOS and Linux, <https://krita.org/>.

Hands-on version: Sanggup's Craft path, Drawing sub-skill, three stages, <https://vanipy.com/sanggup/#hardware>.
