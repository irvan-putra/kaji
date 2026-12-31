# Digital facades: painting what the camera never sees

Source: Joey Toro (@JoeyToroArt), "I Love Digital Facades !!!" (YouTube Short, 0:58), <https://youtube.com/shorts/hi4sDfCcaLY>. Read on 31 December 2026 as frames with the burned-in captions, sampled at one or two second steps. The audio could not be downloaded or played, so every line quoted below is a caption read off the screen, and the timing of each is approximate. Shared by Irvan.

Page: <https://vanipy.com/kaji/digital-facades/>

## Short version

A scene only has to work from the camera. So build the front of things and nothing behind them: a painted car on a flat plane, a shark on a card, buildings and trees that stop being solid the moment the camera turns. Joey Toro's own version of it goes like this. Find a real street in a photograph, paint the thing that does not exist in a program that simulates paint, cut it out, put it on a subdivided plane in Blender, and render. Fifty-eight seconds, and what it teaches is the idea and his shortcut through it, not a workflow you can copy step for step.

## What the video shows

- The opening claim, at about two seconds: "Make facades of objects that you won't see from behind."
- His first example is from a game: "the shark from the original Ocarina of Time", which he calls "one of my favourite examples of a shark on a plane, since you know exactly what you're looking at". The caption for the next line is cut off at "what you're looking at".
- Then the general case: it is "super common for things in the distance, like buildings, mountains, and trees", to be built this way, and he thinks "it just adds to the atmosphere". The verb in that sentence is lost between two frames; the visible words are "to model" on one and the rest on the next.
- Why it happens: "It's often done out of necessity, especially in games, and it's still done all the time."
- Then his own scene: "Being inspired by this method, I used it for a car."
- The painting tool is named: "There's this awesome program called Verve that simulates real painting pretty well, and I used it to paint".
- The setting comes from a photograph: "The setting is actually based on a location in Mexico that I found while". The caption stops there, so where he found it is not said.
- Because nothing has to hold up from another angle, the scene can be loose: "And because it's just a render", he was free "to just sketch it out".
- The assembly: "So I just painted the car", then it goes on a "plane in Blender", with "subdivisions as well".
- He ends on the reason he keeps doing it: "And now I've got" a scene "which is pretty easy to do. But I always find this method so charming, since it's very minimal."

What the frames add to the captions:

- The shark example is a dark enclosure with vertical bars and a shape behind them, which matches a flat cut-out seen through something.
- One frame shows a brick wall from behind and below, and another a dark green ridge, which is the failure case the whole idea is built to avoid: a backdrop with nothing behind it.
- The comparison frames are ordinary photographs, a hillside town with a lawn and a residential street, shown next to the rendered scene.
- His painting happens on a flat grey canvas with a painter's interface around it, and the cut-out is a car on a transparent background beside a layer timeline.
- The Blender frames show a node graph, not a modelling session, which is where the shading and the cut-out edges would be handled.

## The older version of the same trick

The video's own example is worth keeping, because it is the trick at its smallest. In the original Ocarina of Time there is a shark at the bottom of the pool in the Lakeside Laboratory, behind bars, that a player only reaches with the Iron Boots and the Zora Tunic. Zelda Universe describes it as a stock image, flat rather than modelled, and says the 3DS remake gave it depth so it reads as a 3D element while still only showing its head. That is the whole argument for a facade: the player sees one side, so one side is what the game made, and the reward for looking closely is a painted card, not a shark.

## The named craft it belongs to

This has a name and a long history outside games: matte painting. Wikipedia describes it as a painted representation of a landscape, set or distant location that lets a film create an environment that is not at the filming location, starting with painted glass in 1907, moving to digital work in the mid-1980s, and now usually combining photographs, painting and 3D so the camera can move. The same article says matte painting techniques are used often in games. The video's own word, facade, is the level-design word for the same thing: the face of a building or a set that is finished because that is the face the camera sees.

So the technique is not new and Joey Toro does not claim it is. What is his is the shortcut: a photograph for the setting, a painting program for the one object that has to be invented, and a plane in Blender to hold it.

## Why it works

This part is my reading, not the video's.

A camera at one position sees one side of everything. Any geometry behind that side costs modelling, texturing and render time and returns nothing, so the cheapest scene that passes the camera is the scene with only the visible faces. Games did this first because they had to: a fixed camera and a small memory budget made it the only affordable option, which is the necessity the video names.

The photograph does the hard part for free. A real street already carries the light, the colour, the wear and the clutter that make a place look lived in, and no amount of hand modelling gets there as quickly. Painting only the invented object means the artist's work goes where the invention is.

A painted object also sits in a photograph better than a clean 3D one. Photographs are noisy and imperfect, and a painting program that smears and mixes pigment produces the same kind of imperfection, so the cut edge is less obvious than a sharp render would be. The video says Verve "simulates real painting pretty well" and that this is why the method is charming. That it blends better is my inference from the frames, not his claim.

## What to try, if you want to repeat it

From the video's steps, plus the ordinary practice of the tools it names. None of this was tested for this note.

1. Choose a photograph with one clear view down a street, a yard or a room, and decide the camera position first. A facade is only correct from one place, so the photograph is the camera.
2. Sketch what you will add and what you will leave as it is, on a copy of the photograph, before painting anything. The video's line about being free to "just sketch it out" is the licence to keep this rough.
3. Paint the invented object on its own layer with a transparent background. Anything that simulates paint will do: Verve is the one he uses, and it is a fluid-simulation painter for Windows.
4. Keep the object's light consistent with the photograph: same direction, same softness, and a shadow under it if it sits on the ground. This is where a painted object gives itself away.
5. Bring the cut-out into Blender on a plane, subdivide the plane so it can bend and catch light, and place it at the depth the photograph implies.
6. Point one camera at it and render from that position only. If you want to prove the method to yourself, render from the side too and look at how little is there.

## Unverified

- The audio was never heard. Everything quoted is a burned-in caption read from paused frames, some lines were partly covered by the speaker's overlay, and at least three sentences have a word missing where the caption changed between frames. The verbs in "to model" and in "what you're looking at" are the clearest gaps.
- Where the setting photograph came from is not said. The caption ends at "that I found while".
- Whether the car in the final scene is the painted cut-out, a low-poly model, or both is not clear from the frames: one frame shows a low-poly car in the scene, and a later one shows a painted car cut-out beside a layer timeline.
- The clip gives no resolution, no lighting setup, no layer settings, and no project files.
- Verve is described by its own download page as a Windows program needing OpenGL 3.2 or higher, with a free version dated 29 June 2023. Whether the version on that page still installs on a current machine was not tested here, and the video does not say which version he uses.
- The Ocarina of Time shark being a flat image is from a fan article, not from the game. The video only names it.

## Sources

- Joey Toro (@JoeyToroArt), "I Love Digital Facades !!!", YouTube Short, 0:58, <https://youtube.com/shorts/hi4sDfCcaLY>. Frames and captions read 31 December 2026.
- Stephanie Cusumano, "Zelda's Study: The secret shark of the Lakeside Laboratory", Zelda Universe, 28 July 2019: the shark as a flat image in the original, and the 3DS remake giving it depth, <https://zeldauniverse.net/2019/07/28/zeldas-study-the-secret-shark-of-the-lakeside-laboratory/>.
- Wikipedia, "Matte painting": the definition, the 1907 glass painting, the move to digital in the 1980s, and the note that the techniques are used often in games, <https://en.wikipedia.org/wiki/Matte_painting>.
- Taron, Verve Painter download page: the program described as a Windows, OpenGL driven fluid dynamics painter, free version v0.99z dated 29 June 2023, <http://www.taron.de/verve/verve_download.html>.
- Blender manual, Modeling: the section the Craft stages use for planes, subdivision and modifiers, <https://docs.blender.org/manual/en/latest/modeling/index.html>.
- Krita, a free painting program that runs on Windows, macOS and Linux, as an alternative if Verve will not run, <https://krita.org/>.

Hands-on version: Sanggup's Craft path has the exercise "Paint a facade only one camera sees", <https://vanipy.com/sanggup/#hardware/paint-a-facade-only-one-camera-sees>, then "Put the painting on a plane", <https://vanipy.com/sanggup/#hardware/put-the-painting-on-a-plane>.
