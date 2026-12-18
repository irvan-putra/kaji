<!-- Source note for https://vanipy.com/kaji/flito/ . AI-written (Instinct); not everything reviewed by Irvan. -->

# FLiTo: a photo to a 3D object in one step

[Kaji](../) / [Dust3D and Blender](../dust3d-and-blender/) / FLiTo

Irvan sent Caleb Fahlgren's post on 18 Dec 2026 and asked for a note on it plus a roadmap line in Denyut and Daya. Nothing was run: no install, no image, no splat, no timing on any machine. Every number is the source's own measurement, and the paper is not published.

## What the note says

- **The post.** Caleb Fahlgren (@calebfahlgren), a software and product engineer at Hugging Face, posted on 17 Dec 2026 at 17:23 UTC (18 Dec, 00:23 WIB): Apple just released FLiTo, it turns one image into 3D in a single step, anyone who liked Idol will like it, and his M3 Max generated and saved a duck's 882,112 splats in 10.17 s. The link goes to [apple/FLiTo](https://huggingface.co/apple/FLiTo). In the replies he says he has not compared it with Tripo and that it is easy to run and fast on Macs, and one other person reports trying for a couple of hours and never reproducing his output, and gets no answer.
- **What the model is.** FLiTo is Apple's one-step image-to-3D model, from six authors at Apple and UC Riverside. It distils LiTo (Surface Light Field Tokenization, ICLR 2026), a flow-matching teacher sampled in 25 Heun steps at CFG 3.0, into a student that produces the same latent tokens in one pass. The tokens decode into 3D Gaussians with view-dependent appearance, and into meshes. The paper's method is a variational objective that unifies reconstructing the conditioning image with distribution matching against the teacher, plus 2D supervision: feature-distribution matching, semantic consistency and human preference. The project page reports a 47% FID reduction against "the strongest baseline" among single-step generators.
- **The numbers disagree between two Apple pages.** The project page says 67.5 ms on a B200 and 2.5 s on an M5 Max MacBook. The model card and repository say 0.2 s on a B200 and 3.2 s on an M5 Max, defined as input image to 3D Gaussians, tokens plus decoding, averaged over 50 Objaverse objects, excluding background removal and saving. Our reading is that the project page times token generation and the card times the path to a viewable object; Apple does not say. The teacher, for scale, is 5.1 s on a B200 and 188 s on an M5 Max. Caleb's 10.17 s is a third data point on older hardware with the save included.
- **The quality claim cannot be checked.** The paper is not on arXiv as of 18 Dec 2026: the repository's arXiv badge is a placeholder and the model card's BibTeX entry is a TODO. Nobody outside Apple can name the baseline. Fast image-to-3D is crowded: [Spe3DUp](https://arxiv.org/abs/2611.34141) (25 Nov 2026) distils the same kind of teacher with trajectory supervision and reports a 7.7x end-to-end speedup on its own pipeline.
- **What comes out.** A 3D Gaussian splat with view-dependent colour, plus a mesh from a voxel decoder fine-tuned on mesh occupancy. The PBR mesh is a preview, off by default, and Apple's README warns to expect triangle soups in complex geometry. Inputs are 518 x 518 and the default background remover is BRIA RMBG-2.0, non-commercial. It is one object per photo, not a scene: Apple's room demo calls the model once per object.
- **What it takes to run.** macOS 14 or later on Apple silicon for the demo through MLX, setup in a few minutes; Linux with an NVIDIA A100, H100 or B200 for training and the demo, tested on a B200, CUDA 12.8 and driver R570 or newer, about 25 minutes for the demo environment or about 2.5 hours with training, most of it compiling CUDA extensions. pixi pins Python 3.11 and PyTorch 2.9.1. The one-step checkpoint is 4.1 GB and includes the tokenizer. No Android build and no arm64 Linux path.
- **The licence is the gate.** Checkpoints are under the Apple Machine Learning Research Model licence. The LICENSE grants a personal, non-exclusive right to use, reproduce, modify and redistribute, requires the notice, forbids using Apple's name or marks to endorse anything, and grants no patent rights. It does not contain the word "commercial". Two independent write-ups read it as research only, barring use in commercial products or services. Our reading is the cautious one: try it, do not ship it. The background remover is non-commercial and DINOv2, downloaded at runtime, is Apache-2.0.
- **Why a chatbot cares.** Apple's project page includes "FLiTo as a 3D generation tool for LLMs": seven photos of a break room, Claude writing a coarse three.js scene and then calling FLiTo once per object, all on a Mac. Speed is what makes a model usable inside an agent loop, and 3.2 s per object is inside a conversation's patience where 188 s is not. The agent still does the planning and the assembly.

## Open

- No run, no install, no timing here.
- The 67.5 ms versus 0.2 s difference is our reading of two Apple pages.
- The 47% FID claim and its baseline are unverifiable until the paper lands.
- The licence reading is ours; only a lawyer settles whether the weights can be used commercially.
- Caleb's result is one object on one machine, with one reported failure to reproduce in the same thread.
- Whether a phone can render a 900,000-Gaussian splat interactively is untested, and moot for FLiTo, which has no mobile path.

Live page: <https://vanipy.com/kaji/flito/>
