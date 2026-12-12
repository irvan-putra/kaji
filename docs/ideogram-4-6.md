# Ideogram 4.6 dev: an open-weight image editor, and what it takes to run it

Markdown copy of <https://vanipy.com/kaji/ideogram-4-6/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 12 Dec 2026

Irvan sent <https://github.com/ideogram-oss/ideogram4.6> on 12 Dec 2026 and asked for a note on it plus one Daya roadmap entry. The facts below come from the repository (README, docs, source, the model licence file), the Hugging Face model cards and Ideogram's own 4.6 page. Each claim is marked verified (we read it there) or unverified (not checked by us). Nothing was downloaded or run: no weights, no GPU, no generated image.

## What it is

**Verified (repo and GitHub API):** the open-weight release of Ideogram's 4.6 image model, published as "Ideogram 4.6 dev". Ideogram's own site dates the hosted 4.6 to 19 Nov 2026; the repository was created on 2 Dec 2026 and last pushed on 9 Dec 2026. It holds 14 commits on `main`, one contributor account (`JinLiIdeogram`), no releases, 281 stars, 24 forks and 18 open items, of which 3 are open pull requests, so 15 are open issues. Python only, 9.5 MB without weights.

**Verified (model cards):** 9.3B parameters, published gated in three precisions on Hugging Face in the `ideogram-ai` org: bf16 (38 GB download), fp8 (21 GB) and nf4 (14 GB). The code in the repository is Apache-2.0; the weights are under a separate Ideogram non-commercial licence. Downloads include the text encoder, the VAE and a 2.9 GB magic-prompt LoRA.

**Authenticity, partly unverified:** what ties the repo to Ideogram is the org name, the README and model cards pointing at ideogram.ai and developer.ideogram.ai, the weights sitting in the `ideogram-ai` Hugging Face org, and a licence that names Ideogram, Inc. We found no link from ideogram.ai back to this repository on the 4.6 models page, so that direction is unverified. The repo is ten days old and carries no announcement we read.

## What it does

**Verified (README and docs):** editing is the main job. You pass one or more reference images and a prompt that describes one change; the model changes that and keeps the rest, and the result goes back in as the next reference, so a sequence of edits builds up one image. Several references can be combined in one prompt ("put the jacket from image 1 on the model from image 2"). With no reference image the same model does text-to-image, and there the best prompts are structured JSON captions with a required `compositional_deconstruction`, bounding boxes per element and a hex `color_palette`.

**Verified (source):** the trick that keeps a chain of edits from drifting is "snapback", on by default. After sampling, it diffs the output against the first reference image (mean absolute difference, a 15/255 threshold, an 8 px blur and a 60 px feather, with a shade match on the seam), and copies back the pixels the edit did not touch. The docs say it can partly revert a subtle whole-image restyle, and that `--no-snapback` gives the raw output.

**Verified (README and docs):** a single-stream diffusion transformer, 34 layers, flow matching, with Qwen3-VL-8B-Instruct as the text encoder (hidden states from 13 intermediate layers, concatenated). Sampling is 12 steps with no classifier-free guidance, one transformer pass per step. Output is up to 4K (both sides multiples of 16, at most 4096x4096 in total, aspect up to 6:1); the prompt is capped at 2048 text tokens and all references together at 20480 reference tokens.

**Verified (README and docs):** a plain prompt is rewritten into a caption by a "magic prompt" first, because the model reads captions better than prose. Three ways to run it: a LoRA on the Qwen3-VL text encoder the pipeline already loads (no API key, nothing leaves the machine, slow); the same LoRA on a vLLM server (faster, a second copy of the LLM in GPU memory); or a hosted model through OpenRouter (Claude Opus 5.5 or Gemini 3.8 Flash, with an API key, prompt and references sent out). The system prompts ship in the repo (26 KB and 28 KB) and can be used with any LLM. A `CaptionVerifier` checks every JSON prompt, including the order of its keys, and raises unless you pass `--warn-on-caption-issues`.

**Verified (docs/safety.md):** prompt, reference images and output are screened through Hive's moderation APIs when keys are set. Without keys the check is skipped with a warning, and the docs say that is not a supported deployment configuration.

## What it is genuinely good for

**Our reading:** the demos are also the honest scope. One focused change at a time on an image that already exists: recolor, swap a material, restyle a product shot, fix or extend lettering, keep a character on model across expressions, clean up a messy scene. Chained edits with the pixels outside the change held in place is the thing most image models are bad at, and it is what this release is built around. Text-to-image with a caption gives real layout control (boxes, palette, exact wording), which is the part useful for diagrams and poster-like images.

**Not this:** not a vector tool (that is [Unlimited-SVG](https://vanipy.com/kaji/unlimited-svg/)'s job), not a stroke or handwriting model (that is [pengpt](https://vanipy.com/kaji/pengpt/) and Daya's pen-and-ink section), not a phone-sized model, and not something the licence lets you run as a service for other people.

## What it costs in hardware and effort

| Weights | Download | Vendor's stated hardware             | Diffusers support          |
| ------- | -------- | ------------------------------------ | -------------------------- |
| bf16    | 38 GB    | All (CUDA, ROCm, Apple Silicon, CPU) | Yes, from diffusers `main` |
| fp8     | 21 GB    | All                                  | No                         |
| nf4     | 14 GB    | CUDA, ROCm                           | No                         |

**Verified (README):** with fp8 or nf4 the whole model fits on a single 24 GB GPU. The fp8 and nf4 weights trade quality for memory; the README says so without saying how much. Diffusers support is only for bf16, and needs diffusers from source and `transformers>=5.18`.

**Verified (pyproject and docs):** Python 3.10 or newer, `torch>=2.11`, `transformers>=5.7,<5.40`, bitsandbytes, peft, opencv-python-headless; several GB of CUDA wheels. You must accept the gate on the weights page and log in with a Hugging Face token or the download fails. The tests run on tiny randomly initialised components, so they need no weights and no GPU, only network for a small test tokenizer. Training your own LoRA is documented against diffusers' DreamBooth trainer with 8 GPUs, batch 48 and 2500 steps as the recommended starting point.

**Unverified:** speed. The repository publishes no seconds per image or per step, and we ran nothing. The one speed statement in the docs is relative: the local magic prompt generates a caption token by token and is the slow path next to a vLLM server.

**On Irvan's own setup:** nothing in our notes shows a machine with a 24 GB GPU. The last time that number came up, for YuE in the Denting work on 19 Nov 2026, it was the reason not to wire the tool in. So the honest options are the hosted service or a rented GPU, not this laptop.

**Verified (ideogram.ai, read 12 Dec 2026):** the hosted 4.6 API "starts at $0.008 per image in Very low quality at up to 2K", with prices varying by quality, resolution and whether you generate or edit. A paid subscription's price was not checked.

## How it compares with what it would replace

**Against Ideogram's own hosted 4.6:** same family, different code. The README says the hosted API behaves differently and the same prompt and references can give different results, and that the magic prompt shipped here is not the one production uses. Hosted is pay per image, no GPU, and includes a mask option in Precise Edit; this repo is free for non-commercial use, keeps your images on your machine, and makes you the operator. For occasional use the hosted price is far below the cost of the hardware.

**Against the hosted image tools already used for Kaji:** the illustrations and diagrams on these pages come from hosted generators (the 16m-servers diagrams are marked Gemini-generated). Swapping that for this model changes a per-image bill into a GPU, and changes the terms from a service's to a non-commercial model licence. What it buys is precise, repeatable edits of one image, which is a different job from drawing a new illustration from a description.

**Against its neighbours in Kaji:** [Unlimited-SVG](https://vanipy.com/kaji/unlimited-svg/) redraws an image as editable vector paths; this one stays raster. [Models so far](https://vanipy.com/kaji/models/) lists the smaller artifacts Daya's routes use; at 9.3B this is three orders of magnitude past those and needs a GPU.

## What to read with care

- **Two different leaderboard numbers.** The repo's chart shows Ideogram 4.6 at 1,818 ±29 on 9 Dec 2026 (Ideogram 4.5 1,799, Seedream 5.5 1,729, FLUX 3 Image 1,648, Nano Banana 3 1,517, FLUX 3.1 1,439, Muse Image 1,367). Ideogram's own 4.6 page shows 1,892 ±32 from a 17 Nov 2026 snapshot. Both say first place; both are the vendor's chosen configuration (Precise Edit, High Quality). We did not open the Rapidata leaderboard itself, so the scores are the vendor's claims.
- **No speed numbers at all** in the repo, and no VRAM figures per resolution beyond "fits on a single 24 GB GPU" for the quantized weights.
- **Ten days old, one contributor account, no release.** Most of the open items are the maintainer's own fix PRs, which reads as active development rather than outside reports. One real bug we saw: [issue #24](https://github.com/ideogram-oss/ideogram4.6/issues/24), an Apple Silicon crash in the schedule (float64 not supported on MPS), open since 11 Dec 2026. Another, [#8](https://github.com/ideogram-oss/ideogram4.6/issues/8), asks how snapback decides what to keep.
- **Snapback can undo part of a subtle edit.** The docs say a whole-image restyle that changes everything slightly can be partly reverted; the LoRA guide turns it off for that reason.
- **The weights are not open source.** Non-commercial, gated, and a hosted service for others needs Ideogram's separate agreement. The Apache-2.0 covers the code, not the model.
- **Unverified by us:** every quality claim, the benchmark, the "fits on 24 GB" claim, whether the fp8/nf4 quants hold up, the moderation path with real keys, and the Apple Silicon claim in the model zoo against the open MPS bug.

## The licences

**Verified (LICENSE.md, model_licenses/):** the code and the magic-prompt system prompts are Apache-2.0. The weights are under the "Ideogram Non-Commercial Model Agreement", last updated 9 Dec 2026: non-commercial use is free; commercial use is allowed while your annual revenue and your affiliates' stays under US$1M; offering the model to others as an API, a hosted service or a white-label product needs a separate agreement; redistribution must carry the same terms and a notice; outputs are not model derivatives. Use restrictions include no military or surveillance use, no biometric processing, no high-risk domains such as finance, legal, employment, healthcare or housing, and no circumventing its safety measures.

**Our reading:** the code is compatible with Irvan's AGPL-3.0 repos, but the weights are not, so no app of his can ship the model or offer it to its users as a feature. A generated Daya page certainly cannot carry it. Free for his own research and illustrations; not a building block for a product. Not legal advice.

## What Daya could take

**Context:** Daya compiles a small validated recipe into a self-contained page, and its text-to-recipe routes already include a small in-page model and a copy-paste prompt.

**Our judgment, worth borrowing as ideas:**

- **The caption is the recipe.** A required core, per-element boxes, a hex palette and exact text is a schema a model fills and a program checks. That is Daya's own thesis with images instead of pages.
- **One verifier for both paths.** The same check runs on a hand-written caption and on one the magic prompt produced, and the pipeline refuses to generate on a failure unless told to warn. Daya already validates every route against one schema; the strictness default is the part worth copying.
- **Two tiers for the same model.** A LoRA on an encoder that is already loaded is cheap and slow; a server is fast and costs memory. Daya's in-page model versus a copy-paste prompt has the same shape.
- **Not transferable:** the model. 9.3B, a GPU and non-commercial weights cannot live inside a generated page, so an image domain would need a local service and a documented exception to Daya's no-network rule. That is the roadmap entry.

## Next step (needs Irvan's yes)

Nothing was downloaded. The cheapest real check is the hosted one, not the GPU: take one Kaji illustration and run one edit chain on it at ideogram.ai, then compare with the same edit asked of the tool that made it. That needs a yes to spend on the service, and it answers the only question that matters here: does a chained edit hold the rest of the image well enough to be worth changing how these pages are illustrated? The local route only makes sense later, on a rented 24 GB GPU, with seconds per edit measured.

## Sources and scope

- <https://github.com/ideogram-oss/ideogram4.6>: README, docs/inference.md, docs/prompting.md, docs/model_architecture.md, docs/pipeline.md, docs/safety.md, docs/development.md, model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL, LICENSE.md, pyproject.toml, run_inference.py, src/ideogram4/snapback.py, src/ideogram4/magic_prompt.py, src/ideogram4/caption_verifier.py, examples/lora_training/ and the tests, read 12 December 2026.
- The GitHub API for repository metadata, contributors, issues, pull requests and releases, read 12 December 2026.
- The Hugging Face model cards for ideogram-ai/Ideogram-4.6-dev and Ideogram-4.6-dev-nf4, read 12 December 2026.
- <https://ideogram.ai/models/4.6>, read 12 December 2026: the 19 Nov 2026 release date, the leaderboard snapshot of 17 Nov 2026 and the API price floor.
- Not opened: the Rapidata leaderboard itself (benchmark.ai's multi-step edit page returned nothing readable), the weight files, the diffusers pipeline documentation, and Ideogram's terms beyond the model licence. Nothing was downloaded, installed or run.
