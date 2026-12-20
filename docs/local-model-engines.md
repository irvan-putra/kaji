# Three ways to run a model bigger than your memory

Sources: magnitudedev/magnitude at commit f951716 (19 December 2026): `README.md`, `docs/faq.mdx`, `docs/hardware.mdx`, `docs/models.mdx`, `inference/catalog/models.json`, `LICENSE`. JustVugg/colibri at commit 3f367b9 (6 December 2026): `README.md`, `docs/api.md`, `GPU_BACKENDS.md`, `docs/metal.md`, `docs/vulkan.md`, `LICENSE`. niko1221/strata at commit 1503ce9 (19 December 2026): `README.md`, `docs/HOW_IT_WORKS.md`, `docs/CAPABILITIES.md`, `docs/CLOSING.md`, `LICENSE`. The GitHub API for stars, forks, open issues and creation dates, and `git ls-remote --tags` for tag counts, both read on 20 December 2026. Irvan sent the three links on 20 December 2026 with "Kaji these into 1 page".

Page: <https://vanipy.com/kaji/local-model-engines/>

## Short version

All three run a sparse mixture-of-experts model too large for the machine by tiering experts: the few a token needs in VRAM, the dense part in RAM, the rest on an SSD behind a cache that learns your work. Magnitude is the product (installers, eight agent integrations, Rust, Apache 2.0, 22,940 stars). Colibri is the readable engine (plain C, thirteen engines, honest per-machine tables, 57,222 stars). Strata is the Windows-first desktop with tuned packs and a capability table that admits what is untested (C++, MIT, 66,383 stars, 3,051 open issues).

The thread that justifies one page: same bet, same three-tier placement, same OpenAI-compatible surface, all first released in the second half of 2026. What differs is language, backends, install path and how much is measured.

## The shared bet

A dense 100B model has to be in fast memory. A sparse MoE does not: each token touches a few experts. Colibri's README on GLM-5.2: 744B parameters, about 40B active per token, about 11 GB changing between tokens. Strata: 24,576 experts, ten used per word, plus a 28.8 GB n-gram table on disk. Magnitude: active share about 5% (`docs/faq.mdx`).

## Per project

|                      | Magnitude                                                                 | Colibri                                                                       | Strata                                                                      |
| -------------------- | ------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| Language             | Rust engine in a TypeScript/bun monorepo                                  | C, one file per model family                                                  | C++ with CMake                                                              |
| Backends             | Metal, CUDA (Ampere+), Vulkan 1.3, CPU; docs say no ROCm                  | CPU, Vulkan, CUDA, HIP/ROCm from the same source file, Metal                  | CUDA 12/13, HIP from RDNA2, Intel Arc via SYCL on Linux, Metal              |
| Models               | 10 families, 18 models in `inference/catalog/models.json`                 | 13 engines: 10 language, 1 image, 2 decision                                  | Tuned packs on Hugging Face, ISTA-DASLab quants first                       |
| Client surface       | OpenAI-compatible API, one-click for 8 agents                             | OpenAI + Anthropic shapes, tool calling, images, `/v1/systemone`, 16 KV slots | Desktop app, terminal, `strata serve` profiles                              |
| Licence              | Apache 2.0                                                                | Apache 2.0                                                                    | MIT                                                                         |
| GitHub (20 Dec 2026) | created 12 Jun 2026, 22,940 stars, 1,906 forks, 128 open issues, 136 tags | created 1 Jul 2026, 57,222 stars, 6,910 forks, 321 open issues, 42 tags       | created 24 Sep 2026, 66,383 stars, 7,398 forks, 3,051 open issues, 151 tags |

What is not usable yet, per each project's own docs: Magnitude lists models it cannot run under "Doesn't run in Magnitude yet", and its speed figures are "estimates for a long agent conversation, not a benchmark" (`docs/models.mdx`). Colibri calls grammar-forced drafts and the embedding ABIs experimental, and its image model's licence is non-commercial; the DeepSeek V4 Flash REAP 150B cut has no measurement. Strata's capability table marks Qwen3.6 as not running on Intel Arc or Apple silicon, the Intel Arc Windows package as untested, and records a macOS 15 prompt-reading regression of about 10x on the Qwen engine.

## What this leaves out

Nothing was installed, downloaded or run. Every speed number is the project's own, on machines they name, and they are not comparable across projects. Stars are not usage. A package existing is not a documented run. No judgement on answer quality.
