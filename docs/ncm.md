# NCM (Next-Concept Modeling): writing text a level at a time instead of a token at a time, read

Markdown copy of https://vanipy.com/kaji/ncm/ . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 1 Dec 2026

The question: what does "NCM" mean in an AI-coding chat, and does the explanation the group gave match the research behind it? Short answer: NCM is **Next-Concept Modeling**, a Stanford (Hazy Research) text-generation method from October 2026. The group's explanation gets the main idea right (far fewer trips than one per token) and loosens two details.

<div class="callout">

**Proven vs not.** This is a desk review. Nothing was installed or run, and no number was repeated. Everything comes from the paper (arXiv 2610.14162, v1 of 9 Oct 2026, HTML version) and the GitHub repo page, read on 1 Dec 2026. Speed and quality numbers are the authors' own, on about 100M-parameter models. The group's explanation is quoted as the group's, not verified by us. Our own reasoning is marked as ours. Open items are under "Unverified".

## What NCM is

  - **The name.** The paper's title is "Next-Concept Modeling: Fast, Parallel Coarse-to-Fine Text Generation". The repo is HazyResearch/ncm (MIT license, created 11 Oct 2026, about 2,088 stars and 291 forks when fetched on 1 Dec 2026). The authors write from Stanford (correspondence addresses are at stanford.edu).
  - **The pitch.** A usual LLM writes one token per step, left to right. NCM first learns a coarse-to-fine "sketch" of a text, then writes the sketch level by level. Each level is predicted in one go, so the number of steps is the number of levels, not the number of tokens.
  - **Not a new kind of thing next to the transformer.** The generator is still a transformer. What changes is the order of writing and what the units are. The paper positions NCM against diffusion language models (the other family that writes many tokens at once), and also lists autoregressive baselines in its translation, summarization and Sudoku tables.

## How it works

  - **Stage 1, a tokenizer that makes a hierarchy.** A multiscale residual VQ-VAE turns a text of L tokens into K levels of discrete codes. Level 1 is very short and holds the rough gist; each later level is longer and encodes what the earlier levels missed (the "residual"); the last level has L codes. Training uses "nested dropout" so that the early levels alone still carry useful meaning. The paper uses "concept" for the information the coarse levels hold.
  - **Stage 2, a transformer that writes the levels in order.** With the tokenizer frozen, the generator predicts all the codes of level k at the same time, given a reconstruction from levels 1 to k-1. After the last level, the tokenizer's decoder turns the reconstruction into the text. K is much smaller than L, so the sequential path is short.
  - **Why early steps are cheap.** The coarse levels have few positions, so the first steps process very little. The paper says this is why its cost per step is lower than diffusion models that process the whole sequence at every step.
  - **Borrowed from images.** The idea follows "next-scale prediction" from image generation (VAR): draw the blurry whole picture first, then sharpen. The paper's example shows a German-to-English translation where early levels fix the idea and later levels fix words.
  - **Related ideas it lists.** Meta's Large Concept Models (predict sentence representations), ConceptLM, Dynamic Large Concept Models, HDLM, MEGABYTE and H-Net. NCM is a different design from these, and "concept" in its name is not the same as Meta's "concept".

## The authors' own numbers

All from the paper, not repeated by us. Timing was measured generating 1,024 sequences at batch size 16 on one NVIDIA H100 80 GB GPU. Models are about 100M parameters, trained separately for each dataset. "Strongest diffusion baseline" is the paper's phrase.

| Task                    | Compared with             | Steps (NFE)                                          | Speed                       | Quality, per the paper                              |
| ----------------------- | ------------------------- | ---------------------------------------------------- | --------------------------- | --------------------------------------------------- |
| LM1B text               | DUO (diffusion)           | 11 times fewer                                       | 21 times faster             | better generative perplexity                        |
| OpenWebText             | strongest diffusion model | about 4 to 11 times fewer across the three text sets | 10 times faster             | competitive                                         |
| XSum summaries          | AURORA-LM (diffusion)     | 16 times fewer                                       | 31 times faster             | comparable ROUGE; best ROUGE-1/2/L without guidance |
| WMT14 German to English | E2D2 (diffusion)          | 5.8 times fewer                                      | not stated in the text read | trails only E2D2 among non-autoregressive baselines |

Sudoku (completely solved boards, easy / medium / hard), Table 3:

| Method                       | Size | Steps (NFE) | Easy | Medium | Hard |
| ---------------------------- | ---- | ----------- | ---- | ------ | ---- |
| Autoregressive (greedy)      | 25M  | 128         | 14.6 | 5.1    | 1.0  |
| DUO (diffusion)              | 29M  | 128         | 96.3 | 84.7   | 58.4 |
| FMLM+ (diffusion, strongest) | 29M  | 16          | 97.7 | 92.8   | 81.3 |
| NCM                          | 25M  | 12          | 99.5 | 96.5   | 86.1 |

  - **Also reported.** About 4 to 5 times fewer training tokens than the diffusion baselines on LM1B and OpenWebText (13.36B against 66B on LM1B). Early scaling check on LM1B: 97M, 317M and 725M generators improve with size. Picking the best of several candidates (MBR decoding) added about 7% ROUGE-L on XSum at the same time budget.
  - **How the paper explains Sudoku.** Refining the whole board level by level lets later levels fix earlier mistakes, while left-to-right writing commits to each token.

## The group's explanation, checked against the paper

Irvan's group (the buildclub.ai Jakarta chat) described NCM like this, in Indonesian, paraphrased here: a new method besides LLMs; more efficient in round trips between memory and the GPU; instead of one trip per token it collects many answers at once per trip; the GPU works harder on each trip. Irvan added that he was surprised LLMs really run one token at a time, "streaming, not batching". The message is the group's own; the person who wrote it is not named here.

| What the group said             | What the paper says                                                                                                                                                                                        | Verdict                                                                                                        |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| A new method besides LLMs       | A new way to generate text with a transformer, compared mostly with diffusion language models. Still a language model; trained at about 100M parameters, not at frontier LLM size.                         | Roughly right, with "besides LLMs" read as "besides token-by-token decoding".                                  |
| Fewer trips than one per token  | Generation takes one forward pass per level, K steps for L tokens, K much smaller than L. The paper counts these as function evaluations.                                                                  | Matches.                                                                                                       |
| Many answers per trip           | Many *positions of one text* per trip (all codes in a level), coarse to fine. Not many separate answers.                                                                                                   | Loosened: it is many tokens-worth of one answer, not many answers.                                             |
| Saves memory-to-GPU round trips | The paper measures steps and wall-clock time on an H100. It does not discuss memory traffic.                                                                                                               | Not in the paper. See our reasoning below. Unverified.                                                         |
| GPU works harder per trip       | Each step covers many positions, but coarse levels are short, and the paper says the average cost per step is lower than diffusion models. It does not compare per-step cost with token-by-token decoding. | Partly. Unverified against token-by-token models.                                                              |
| LLMs write one token per step   | The paper's own figure caption: "Next-token prediction generates one token per step."                                                                                                                      | Matches. Note that serving systems still batch many users together; the one-token rule is about a single text. |

## Our reasoning (not from the paper)

  - **Why the memory framing is plausible.** In ordinary decoding, each new token needs a pass through the model, and for one text this is usually limited by how fast weights and cached attention data can be read from GPU memory, not by arithmetic. Fewer passes should mean fewer reads. This is general background knowledge, not something this paper tests, so treat it as a plausible reading of why the speedup exists.
  - **The catch we would watch.** The speed comparison is with diffusion models at small size. Whether the same gain holds against a well-tuned token-by-token model with a KV cache and speculative decoding, at billions of parameters, is not shown in what we read.
  - **"Kaka" and agent environments.** The chat linked NCM to a thread about agent-driven development environments. Nothing in the paper or repo mentions coding agents or IDEs. Any link between them is the chat's own inference.

## Unverified

  - Every number above. They are the authors' and nothing was run. The repo lists released weights (XSum, WMT14, Sudoku, LM1B small) on Hugging Face; we did not open or try them.
  - Whether NCM works at large scale. The largest generator in what we read is 725M parameters, on LM1B only.
  - Quality of long, open-ended answers such as chat or code. The tasks are short text sets, summaries, translation and Sudoku.
  - The appendices (tokenizer error analysis, ablations, extra baselines). Only the main text, tables and repo README were read.
  - The group's memory-traffic explanation, and who in the group first called it "a new method besides LLM".
  - Peer review status. The paper is an arXiv preprint; we did not look for a published version.

## Sources

  - <https://arxiv.org/abs/2610.14162> - Next-Concept Modeling: Fast, Parallel Coarse-to-Fine Text Generation, abstract page (v1, 9 Oct 2026).
  - <https://arxiv.org/html/2610.14162> - the same paper in HTML: method (sections 3.1 to 3.4), experiments (4.1 to 4.6), Tables 2 and 3, conclusion.
  - <https://github.com/HazyResearch/ncm> - repo README and metadata: description, license, released models, star and fork counts as fetched on 1 Dec 2026.
  - The group's explanation: a message Irvan relayed from a buildclub.ai Jakarta group chat on 1 Dec 2026. Kept to the description itself, with no names.

Related Kaji notes: [Bend 2](https://vanipy.com/kaji/bend/) (another parallelism-on-GPU read) and [models](https://vanipy.com/kaji/models/).
