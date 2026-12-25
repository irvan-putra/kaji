# Open models: harness, model, and the server in between

Source: <https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0> ("Getting started with open models", owner abalashov, created 21 December 2026, 25 comments and 30 forks when read). Irvan sent it on 25 December 2026 with "Kaji this ane add it into Denyut/Daya roadmap".

Page: <https://vanipy.com/kaji/open-models-primer/>

## Short version

An opinionated beginner's primer, written as footsteps to follow rather than a survey: pick a harness, pick a model, run it locally or pay someone to run it. Its one structural idea is worth keeping whatever happens to the model names: an agent is a harness, a model and an inference API server, and the server in the middle is where logging and guardrails happen. Open weights therefore do not make a request private; the hosting does.

## What it is

A long gist in Markdown, aimed at someone starting from nothing, with sections in the order a beginner meets them: harnesses, hosted models through OpenRouter, local models on a Mac or a GPU, rented GPUs, remote use, other modalities, then privacy and security. He says plainly what it is: "opinionated, quick-and-dirty", "less reading, more doing". The header carries 25 comments and 30 forks at read; the comments are where corrections landed (one killed a section on Reasonix, below).

The author's own framing of his position: US-based, an 18-year-old Hacker News account, writing for friends and colleagues mostly in the SIP and telecom world, and "100.0% by human keystrokes".

## The argument, in three layers

- **A harness** runs the agentic loop, exposes tool calls to the model, and manages context: prompt stuffing, injected scaffolding such as skills, and compaction. Claude Code, Codex, Grok Build (formerly Cursor) and the chat panel in an IDE are all harnesses; Goose runs headless as a backend for other services.
- **A model** is the weights. He names the closed ones he is comparing against (Opus, Fable, Sol) and a crowd of open-weight families.
- **An inference API server** sits between them, and this is his sharpest point: it is "the part where all the surveillance, logging, guardrails and prompt theft happens". A commercial turn is not one model call but several, mostly LLM-as-judge and classifier passes, and the decision to flag or refuse is usually made there rather than by the model or the harness.

The three are interchangeable, he argues, with capable open-source alternatives for each, and every common inference backend speaks an OpenAI-compatible API, so any harness can be pointed at any of them.

The consequence is the sentence the page should keep: open weights do not make a request private. "If you're doing something truly sensitive, then it doesn't go on a public Internet wire and it doesn't touch someone else's completions API." Local is a property of where the model runs, not of which weights it is.

## What he tells you to do

- **Hosted.** An OpenRouter account with $10 to $20 on it, optionally restricted to US-based providers and to zero-data-retention providers, with his own warning that ZDR is not to be trusted complacently. Try `moonshotai/kimi-k3` to see the state of the art, keep the flash models (`deepseek-v4.1-flash`, `z-ai/glm-5.3-flash`) for everyday work, and expect cache hits to make them cheap.
- **Harness.** Start with OpenCode if you come from Claude Code, look at Pi and Maki, use an IDE's agent if you prefer, and take Goose for general desktop questions and browser driving.
- **Local.** LM Studio on a Mac with the MLX build, or llama.cpp and GGUF elsewhere; a 64 to 128 GB unified-memory Mac for MoE models around 35B, a consumer RTX card for something like Qwen3.8-27B through vLLM, and quantisation when the full model does not fit. Go past LM Studio only when there is a reason: vLLM, TensorFold, Unsloth.
- **Rented.** Runpod or Vast.ai with a prebuilt image for batch jobs, privacy or compliance, at a premium.
- **Remote.** Screen sharing, an inference server on a machine at home consumed elsewhere, or driving the harness itself through ACP.
- **Other modalities.** Kokoro for speech, Whisper and Cohere for transcription, YOLO and Winnow for classifiers, ComfyUI with Flux, Qwen Image or Pruna for images, WAN or MiniMax for video, and Zeta2 from Zed for the fill-in-the-middle autocomplete he misses.
- **Security.** `.safetensors` holds weights only and cannot execute code; the risk is the harness that acts on them, so read a harness's default tool-call permissions before using it.

Two exercises go with this list, both in the Coding path of Sanggup and both immediately before the stage that enters PAN: [Run a small model on your own machine](https://vanipy.com/sanggup/#coding/run-a-small-model-on-your-own-machine) takes the local route as far as one served model with its own tokens-per-second number, and [Price the free route before you subscribe](https://vanipy.com/sanggup/#coding/price-the-free-route-before-you-subscribe) prices the hosted, rented and subscribed routes against each other with the data terms beside the price.

## What I could check

Checked on 25 December 2026:

- **NVIDIA and Hugging Face.** NVIDIA announced an agreement to acquire Hugging Face on 3 September 2026 for $12,930,300,000. His aside about not being sure how open the platform stays is a real acquisition, not a rumour.
- **OpenRouter's zero-retention caveat.** OpenRouter's own announcement of 27 October 2026 says every inference request is screened in flight for CSAM, and that flagged content may be retained for human review. That is the substance behind his footnote: a ZDR flag does not mean nothing is inspected or kept.
- **Cursor is now Grok Build.** Grok's announcement of 30 November 2026 says Cursor became the Grok Build desktop app after SpaceX's August acquisition of Cursor. His parenthetical is correct.
- **Reasonix is archived.** The repository `esengine/DeepSeek-Reasonix` reports status ARCHIVED (35.9k stars at read). A commenter told him so and he removed the section, keeping it quoted for posterity. The commenter's 12 November 2026 date was not checked.
- **The model names exist.** `moonshotai/kimi-k3` and `z-ai/glm-5.3-flash` are both listed on OpenRouter under those identifiers, described as an open-weight 2.8T reasoning model and a native multimodal model respectively.

## What I could not check

- **Every price and speed figure.** 8 tokens per second for a dense Qwen3.8-27B on an M4 Max, about $6,000 for that machine a year ago, $1,500 to $2,000 street for a used 3090, $4,000 to $6,000 for a two-card build, $20,000 for an RTX Pro 6000 and $25,000 to $30,000 for a system around it. No vendor or marketplace page was read for any of them; they are his quotes, in a market he himself says is being repriced by a memory shortage.
- **The one measurement he offers.** Footnote 3 is a single refactor handed to a local Qwen MoE and checked by Kimi, with no artefact, prompt or output published.
- **"About 90% as good", for flash models.** He labels it an unscientific made-up number in the same sentence.
- **Goose's default tool-call permissions being "pretty wide open".** He says he forgets the particulars; nothing was installed to look.
- **The privacy argument for OpenRouter's routing.** He calls it evidence-free himself, closer to "faith-based initiative" than to a measurement.
- **Which open model is best.** Kimi over GLM or DeepSeek is stated as taste, with "N=1 anecdata" attached.

## Where it is opinion rather than fact

- The dismissal of benchmarks ("what are you doing that's going to suffer from a model that's like 3% worse?") is a judgment about how to work, not a finding.
- API pricing as a skill worth learning now, and as a hedge against flat subscriptions being repriced, is an argument about the future.
- "I'd rather have a good harness with a mediocre model than a bad harness with a great model" is his experience stated without numbers. The numbers behind that claim live in a different source, the Freehand paper, which measured the reversal on smaller models.
- The afterword on Chinese open weights, Western labs entering the field, and regulation bought to suffocate it is politics, clearly labelled as his view.
- The whole "so what" list at the end, that this is a great time to learn, is enthusiasm rather than evidence.

## What a reader should take away

1. **Three layers, and you choose two.** Harness and model are yours; the inference API belongs to whoever hosts, and its defaults are not yours.
2. **Open weights are not privacy.** A local model is private; the same weights behind someone else's API are not, whatever the retention flag says.
3. **At small sizes the harness carries the quality.** That is the part under your control on hardware you own, and it is where the effort pays.
4. **Weights are inert; harnesses are not.** Tool-call permissions are the security setting that matters, and they are on by default in more places than people expect.
5. **The model list is a December 2026 snapshot.** He says it will age worst of anything in the piece, and he is right: treat the names as examples of a class, not a shopping list.

## What it does not cover

- **Licences.** Open weights are not one licence, and nothing here discusses terms, gating, redistribution or commercial use. The models page in this repo keeps that per model for exactly this reason.
- **Phones.** There is no Android or small-device path at all; the local section assumes a desktop or a GPU.
- **Indonesia, or anywhere outside the US.** Every price is in dollars, every provider is named without a regional availability or payment check, and no data-residency rule is mentioned.
- **Measurement.** No benchmark is run by him, and the two numbers in the piece are labelled anecdotes.
- **What a harness costs in tokens.** He argues that tokenomics matter and that harness efficiency varies a lot, but gives no per-harness numbers.

## Sources

- <https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0>, read 25 December 2026, with its comment thread.
- <https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/>, 3 September 2026.
- <https://openrouter.ai/blog/announcements/csam-screening/>, 27 October 2026.
- <https://grok.com/news/cursor-is-now-grok-build>, 30 November 2026.
- <https://github.com/esengine/DeepSeek-Reasonix>, repository status at read.
- <https://openrouter.ai/z-ai/glm-5.3-flash> and <https://openrouter.ai/moonshotai/kimi-k3>, model pages at read.
- His message, Instinct app, 25 December 2026.
