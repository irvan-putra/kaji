# Dust3D and Blender: what a "lazy 3D artist" video actually says

Markdown copy of <https://vanipy.com/kaji/dust3d-and-blender/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Video · 13 Dec 2026

**Short version.** Blender appears in this video in three roles, and only the last is a handoff between the two tools. First, a 2013 BlenderSushi blog post about building creatures by combining parts is what the author of Dust3D says turned his idea into a project. Second, Dust3D's modelling method is Blender's Skin modifier grown into a whole application, which the video says outright. Third, the video keeps Blender for edge loops, bevels and cleanup, and never claims Dust3D replaces it. **Checked 13 Dec 2026:** the 2023 interview, the 2019 Epic grant, the April 2018 preview, the December 2018 beta, the rigging removal and its return all hold. One name in the transcript is wrong, and one platform caveat is missing.

InspirationTuts published "Free 3D Software For Lazy 3D Artists" on 6 Dec 2026: 8:22, about Dust3D, a free low-poly modelling tool by Jeremy Hu, MIT licensed. At the time of reading it had 115,000 views and 1,700 likes. This note reads the video's narration with its timestamps and checks what it says against Hu's own interview, the project's manual and changelog, and the repository. Nothing was installed or run, so every judgment about how the tool feels is the video's.

The exercise that goes with this note is the Sanggup stage [Block out before detail](https://vanipy.com/sanggup/#hardware/block-out-before-detail), the stage in Craft that practises it.

## What the video covers

| Time | What happens                                                                                                                                                                     |
| ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0:00 | The problem, in game terms: a creature that only has to read correctly from the game camera is still a modelling job, a UV job, a rigging job and an animation job.              |
| 0:47 | Where Dust3D came from: Australia, a 2023 interview, a Blender blog post, and the name (dust is small, so the name is small).                                                    |
| 1:22 | The record: coverage in April 2018, a beta later that year, an Epic MegaGrant in 2019, MIT, three platforms, and a stale build on itch.io.                                       |
| 2:01 | How you model: front and side reference photos, points and edges on a 2D canvas, a live 3D preview, per-point radius, X mirroring, a custom cross section, PBR materials.        |
| 3:24 | Rigging and animation: bones assigned to edges, a generated skeleton with skin weights, generated walk, run, idle and attack, GLB and FBX export, and keeping the editable file. |
| 5:03 | The Blender comparison: the skin modifier, and when to stay in Blender instead.                                                                                                  |
| 5:41 | The other comparisons: sculpting in ZBrush, character setup in Maya, and the cleanup that lands back in Blender, Max or Maya.                                                    |
| 6:23 | The development story and who the tool suits: solo developers, game jams, beginners, and Blender users who want a quick proportion blockout.                                     |

## The Blender thread the video names

[1:02](https://youtu.be/JwrtpiaRfdY?t=62) The thing that got him moving was a Blender blog posted by Jeremy Gonawan about building creatures by combining parts. Jeremy already had an idea for Dust3D, but seeing that approach in action actually gave him a reason to start.

The name in the captions is wrong. The interview the video is drawing on (Console #165, 9 Jul 2023) says **Jimmy Gunawan**, and gives the post: "INSPIRATION / Pixar Monster Factory Part One" on BlenderSushi, from June 2013. In his own words there: "I had the thought of making Dust3D before that, but reading his blog post was a turning point that made me really start it." The captions most likely carried the name Jeremy over from the two sentences before, where Hu is the subject.

One caveat on this section: the BlenderSushi page would not load for me, and only its title came back, so what that post actually argues is Hu's description of it rather than something I read.

## Where the resemblance is real: the Skin modifier

[5:03](https://youtu.be/JwrtpiaRfdY?t=303) If you already use Blender, the closest comparison is probably a skin modifier. In Blender, you can take a set of vertices and edges, give those vertices different radii, and generate a surface around the structure. It can even generate an armature from these edges.

That is a fair reading of the Blender manual. The Skin modifier "uses vertices and edges to create a skinned surface, using a per-vertex radius", and its Create Armature option makes a bone for every edge, adds weight groups to the mesh and puts an Armature modifier underneath. The manual also documents the controls the video does not mention: Mark Root, Mark Loose, Branch Smoothing, Equalize Radii and a per-axis Symmetry.

| Element          | Blender Skin modifier                                                | Dust3D                                                                                                   |
| ---------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Input            | Mesh vertices and edges, with radii set per vertex (Skin Resize)     | Points and edges drawn on a 2D canvas over front and side photos                                         |
| Surface          | Generated skinned surface, mostly quads, triangles at intersections  | Mesh generated from the drawn structure, with a live 3D preview                                          |
| Bones            | Create Armature: one bone per edge, weights written to vertex groups | Name the bones on edges; the skeleton and skin weights are computed                                      |
| Motion           | You animate the rig yourself                                         | Generated walk, run, idle, attack and death cycles per rig type, with parameters to tweak                |
| UV and texture   | You unwrap and paint                                                 | Automatic unwrap, texture painted in the app                                                             |
| Topology control | Full: edge loops, bevels, any edit after applying                    | Little: the video calls the result oversimplified, and says specific edge layout means cleanup elsewhere |

The Blender column is the manual's, read 13 Dec 2026. The Dust3D column comes from the project's own manual, README and changelog plus the video's frames, not from using the app.

## Where the video is only comparing

Most of the Blender talk in the second half is not about a relationship at all. It is about which tool to reach for on a given day:

- [5:29](https://youtu.be/JwrtpiaRfdY?t=329) So I would happily stay in Blender for a part that needs carefully placed edge loops or precise bevels. And for trying several creature proportions in one setting, I can see why someone would reach for Dust3D.
- [5:41](https://youtu.be/JwrtpiaRfdY?t=341) The same thing comes up if your casual workflow is sculpting in ZBrush or building characters in Maya. A sculpting workflow lets you work directly on the surface, which is where you want to be if the shape of an eyelid or the fold around the joint kind of matters.
- [6:12](https://youtu.be/JwrtpiaRfdY?t=372) And to be honest, it is oversimplified. So if the generated surface needs a specific edge layout around the mouth or the shoulders, you're going to have to do a lot of cleanup in your 3D software like Blender, Max, or Maya.

So the video's own position is narrower than the thumbnail suggests. It does not say Dust3D replaces Blender, and it does not describe a workflow that moves a file between them. It says the two do different jobs: one gets a rough creature out of a drawing quickly, the other does the parts that need precision.

## Where the two actually connect

The connection that exists is the file format, and the video only half says it. Dust3D exports GLB and FBX (its README), which is how a mesh leaves for Blender or for an engine. The video's advice at 4:29 is to keep the editable file next to the export, so proportions can be changed in the original construction instead of in the exported mesh.

The other direction became possible in 1.1.0 (24 May 2026), which added ".glb file import support" according to the changelog. That makes a rough round trip: block out or refine in Blender, import the GLB, then let Dust3D unwrap, rig and animate it. The video does not mention the import, and I have not tried it.

The pipeline the sources support, drawn for this note: a sketch of points and edges goes into Dust3D, which produces a mesh, UVs, a rig and generated animation, then exports GLB or FBX; Blender takes that export for edge loops, bevels and cleanup, and the Dust3D project file is kept so proportions can be changed and a GLB can come back in.

The frames are worth reading too, because they say where the footage came from. At 2:26 the screen is a Dust3D window whose title bar reads "Dust3D 1.0.0-beta.24" with a `dog-2.ds3` path, the two dog photos as guides and the generated low-poly dog beside them. At 3:52 it is the rigging side of the same app: a bone list with Root, Spine and Head entries, an "Assign Selected Edges (Enter)" button and a Mammal or Bird template. At 5:10 it is Blender with the Skin modifier panel open, showing Branch Smoothing, Symmetry, Smooth Shading, Create Armature, Mark Loose and Equalize Radii.

Both clips carry a watermark naming a different source: "Youtube: Dust3D" on the Dust3D screens, "Youtube: Deepak Graphics Hindi" on the Blender one. So the video is narrating other people's screen recordings rather than a session of its own, and the Dust3D screens are from a beta build that predates the 1.0 release.

## Checking the video's claims

| Claim                                                                               | What the sources say                                                                                                                                                                                                                                                                       | Verdict                               |
| ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------- |
| Hu started the project while living in Australia (0:47)                             | The interview: he lives in Sydney and spent a couple of years in the Northern Territory, where the project started.                                                                                                                                                                        | Holds                                 |
| A 2023 interview says he wanted to make a game (0:52)                               | Console #165, 9 Jul 2023: "I started this software because I wanted to make a game. Given that there are lots of resources needed for a game, it was impossible for me to model everything in a normal 3D modeling software within a reasonable time."                                     | Holds                                 |
| The Blender blog post was by "Jeremy Gonawan" (1:04)                                | Jimmy Gunawan, BlenderSushi, "INSPIRATION / Pixar Monster Factory Part One", June 2013, per the same interview.                                                                                                                                                                            | Name wrong in the captions            |
| Public coverage in April 2018, a beta later that year (1:22)                        | Hu's own Show HN post in May 2026: "I posted a preview version here in April 2018 and a beta in December 2018." GameFromScratch's July 2020 write-up also says it first looked at Dust3D in April 2018.                                                                                    | Holds                                 |
| Epic named Dust3D a MegaGrant recipient in 2019 (1:27)                              | Epic's own blog post of 23 Dec 2019 lists "TOOLS AND OPEN-SOURCE: Dust3D by Jeremy HU" among its first 200 recipients. Hu announced the grant on LinkedIn in July 2019.                                                                                                                    | Holds                                 |
| Free, open source, MIT, builds for Windows, macOS and Linux (1:46)                  | GitHub reports the MIT licence. The download page offers a Windows zip, a macOS dmg and a Linux AppImage, and adds that the macOS binary requires Apple Silicon and does not support Intel Macs.                                                                                           | Holds, minus the Intel caveat         |
| The itch.io page has an older release candidate (1:53)                              | itch.io still offers 1.0.0-rc.6 builds; the newest GitHub release is 1.1.6.                                                                                                                                                                                                                | Holds                                 |
| A custom cross section is possible (2:51)                                           | The reference manual lists "Convert to Cut Face: use as custom cross-section", and the changelog has cut-face work from 1.0.0-beta.17 onward, including customising the cut face per node in beta.21.                                                                                      | Holds                                 |
| PBR materials are supported (2:55)                                                  | PBR material support is in the project's own itch.io description and in Epic's 2019 listing. The current site describes texture painting instead and does not use the term.                                                                                                                | Holds, as the project's older wording |
| Rigging was removed in 2023 and is back now (3:24)                                  | Issue #140, March 2023: features not mature enough were removed, and the app would focus on modelling and texturing. The 1.0.0 changelog of 4 May 2026 adds a rig generator with seven rig templates and procedural animation for all of them; 1.1.6 adds a cape rig and cloth simulation. | Holds                                 |
| Bones are assigned to edges, then the skeleton and skin weights are computed (3:41) | The manual's rigging screen shows Assign Selected Edges and a bone list; the changelog for 1.0.0 lists skeleton hierarchy, inverse bind matrices and vertex skin weights.                                                                                                                  | Holds                                 |
| Export to GLB or FBX, and keep the DS3 file (4:22)                                  | The README: "export to GLB and FBX formats". The manual has export entries for both, with per-bone WAV files.                                                                                                                                                                              | Holds                                 |

## What the video leaves out

The video calls the rigging features "back in the current version" without saying how recent that version is. Dust3D 1.0 shipped on 4 May 2026, which its author described as "about 10 years after the first commit in December 2016", and said he finally finished it with GitHub Copilot and Claude models. The repository was created on 15 Dec 2016, so the gap is real.

The rest of the state, read 13 Dec 2026:

- Newest release 1.1.6, published 9 Jun 2026 in Jakarta time. The changelog already carries an unreleased 1.1.7 with hair parts, a built-in human head, a paint part role and document import.
- 3,745 stars, 287 forks, 10 open issues, last push on 8 Dec 2026. The project is still being worked on.
- The screens in the video are a 1.0.0-beta.24 build, so the UI shown is older than what a viewer would download today.

## What I could not verify

- The BlenderSushi post itself. The page would not load and only its title came back, so "building creatures by combining parts" is the interview's description of the post, not the post's own words.
- Whether the rigging in 1.1.6 is the same approach Hu removed in 2023 or a rewrite. The changelog describes a new rig generator; I found no statement from him comparing it with the old code.
- How any of it actually feels. Nothing was installed or run, no model was made and no timing was measured. The verdicts on where each tool fits are the video's, and the comparison table is read from manuals.
- The quality of the generated motion and the exported mesh in Blender. The video's claim that a generated walk is enough for a creature in the distance is plausible and untested here.
- Whether the GLB import round trip works well enough to plan around. The changelog entry is the only evidence I have.

## Sources

- <https://youtu.be/JwrtpiaRfdY> - "Free 3D Software For Lazy 3D Artists", InspirationTuts, 8:22, published 6 Dec 2026. Read as its auto-generated caption track with timestamps on 13 Dec 2026, and watched at 2:26, 3:52 and 5:10 for the frames described above.
- <https://console.substack.com/p/console-165> - Console #165, interview with Jeremy Hu, 9 Jul 2023. Source for the Australia detail, the game motive, the name, the BlenderSushi post and the removal of rigging.
- <https://dust3d.org/> - the project site: features, downloads, the Apple Silicon note, the MIT licence.
- <https://github.com/huxingyi/dust3d> - README, CHANGELOGS, releases and repository facts.
- <https://dust3d.org/model-complete/index.html> - the reference manual: shortcut table, the cut face as custom cross-section, the export entries.
- <https://github.com/huxingyi/dust3d/issues/140> - Hu on why features were removed in 2023.
- <https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/skin.html> - Blender 5.3 manual, Skin modifier.
- <https://www.unrealengine.com/blog/epic-megagrants-reaches-13-million-milestone-in-2019> - Epic's 23 Dec 2019 list, with Dust3D under tools and open source.
- <https://www.blender.org/press/epic-games-supports-blender-foundation-with-1-2-million-epic-megagrant/> - the Blender Foundation's $1.2 million Epic MegaGrant, 15 Jul 2019, which is the reason the video's aside about Epic and Blender lands.
- <https://huxingyi.itch.io/dust3d> - the older release candidate the video mentions, and the PBR wording.
- <https://hn.algolia.com/api/v1/items/48015639> - Hu's Show HN post of 4 May 2026, source for the April 2018 preview, the December 2018 beta and the 1.0 date.
- <https://gamefromscratch.com/dust3d-modeling-application/> - a July 2020 write-up that also dates its first look to April 2018.

Desk note, 13 Dec 2026. Written from the video's caption track and the project's own pages; nothing was installed or run, and no model was made. The video's judgments about where each tool fits are left as the video's. Not sponsored; no affiliate links.
