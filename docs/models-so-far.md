# Models so far

Checked 21 November 2026. Public generic reference only. No model calls or downloads, no private test inputs/results or device details. Daya links only.

## MobileBERT uncased MNLI

Xenova ONNX model_quantized.onnx, int8, 26,967,165 bytes

No license declared on the exact Xenova or typeform model-card metadata checked. Do not infer one from the MobileBERT architecture or a runtime license.

Ranks candidate labels. It does not write JSON or code; a separate extractor and validator must handle the details.

<https://huggingface.co/Xenova/mobilebert-uncased-mnli> <https://huggingface.co/typeform/mobilebert-uncased-mnli>

## SmolLM2-135M-Instruct

bartowski GGUF Q4_K_M, 105,454,432 bytes. Other quants differ.

Apache 2.0 base model. Preserve applicable notices and check conversion provenance.

Compact instruction model, mainly English. Small size does not establish recipe accuracy, multilingual quality or phone speed.

<https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct> <https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF>

## SmolLM2-360M-Instruct

bartowski GGUF Q2_K, 218,674,080 bytes. Q3_K_M is 234.7 MB; Q4_K_M is 270.6 MB.

Apache 2.0 base model. Quantization quality varies; a smaller file is a different configuration.

The optional Daya in-page route currently references Q2_K. Availability in a route is not proof of reliable interpretation or physical-phone performance.

<https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct> <https://huggingface.co/bartowski/SmolLM2-360M-Instruct-GGUF>

## Gemma 3 270M IT

Unsloth GGUF Q2_K, 237,079,584 bytes. Q4_K_M is 253.1 MB. These are current artifacts, not all possible conversions.

Gemma terms, not Apache 2.0. Check the exact model terms, access conditions and conversion notices before use or redistribution.

The 270M size takes text, not image input; do not transfer the larger Gemma family vision claims to this model. Public card lists a 32K context. No integration or suitability claim.

<https://huggingface.co/google/gemma-3-270m-it> <https://huggingface.co/unsloth/gemma-3-270m-it-GGUF>

## Qwen2.5-0.5B-Instruct

Official Qwen GGUF q4_k_m, 491,400,032 bytes. That is 468.6 MiB in binary units, explaining an approximately 469-size label. Sizes here use decimal MB consistently.

Apache 2.0 model-card declaration. Check notices for the chosen conversion and runtime.

Multilingual instruction model. Its exact card lists 32,768 context tokens and up to 8,192 generated tokens, not the larger family headline of 128K. No model is loaded by this catalog.

<https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct> <https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF>

## Inkling 2 Mini

Unsloth 1-bit: 7.76 GB; 2-bit: 8.49 GB; recommended 4-bit: 17.63 GB. Official mixed NVFP4/MXFP8 checkpoint: about 20 GB. ggml-org 4-bit: 17.6 GB. Vision projectors add separate downloads.

Apache 2.0 open weights. Released 20 Nov 2026. Runtime and conversion support still need checking for the exact artifact.

Desktop/local-server class, not a lightweight Daya in-page replacement. Official guidance supports Apple silicon with 32GB+ memory and recommends 32GB+ VRAM on other GPUs. Unsloth gives lower quant-dependent combined-memory estimates, starting around 9GB for 1-bit; these are not conflicting requirements for the same configuration. No phone/browser or current Daya WASM compatibility established.

<https://huggingface.co/thinkingmachines/Inkling-2-Mini> <https://unsloth.ai/docs/models/inkling-2-mini> <https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF>

## Qwen3-1.7B

Official Qwen GGUF, single file Qwen3-1.7B-Q8_0.gguf, about 1.8 GB. Checked 16 Nov 2026 via the Hugging Face API.

Apache 2.0; the repository is public and not gated. A smaller quantization from another publisher may fit a mid-range phone better; that needs a test, not an assumption.

Compact multilingual instruction model. No speed or memory measurements were made on any phone.

<https://huggingface.co/Qwen/Qwen3-1.7B-GGUF>

## Whisper "base" (faster-whisper)

CTranslate2 conversion: model.bin 145,217,532 bytes (145.2 MB, 138.5 MiB); all listed files 147,882,941 bytes (147.9 MB, 141.0 MiB). Re-read 16 Nov 2026, unchanged from 26 Oct 2026.

OpenAI's Whisper README lists tiny at 39 M and base at 74 M parameters, and about 1 GB of GPU memory for both unquantized.

Speech-to-text, not a text generator. Download size is not memory use and not speed; neither was measured.

<https://huggingface.co/Systran/faster-whisper-base> <https://github.com/openai/whisper/blob/main/README.md>

## Whisper "tiny", quantized ONNX for the browser

onnx-community conversion for transformers.js: encoder 10,124,990 bytes plus merged decoder 30,719,241 bytes, 40,844,231 bytes (40.8 MB, 38.95 MiB) for the two model files, plus tokenizer and config files not included in that total. Re-read 16 Nov 2026.

Browser WebAssembly route. Whether it runs well on a particular phone was not tested.

<https://huggingface.co/onnx-community/whisper-tiny>

## YOLOv8n-pose

Ultralytics v8.2.0 release file yolov8n-pose.pt: 6,832,633 bytes (6.83 MB, 6.52 MiB), measured 26 Oct 2026 and not re-measured.

Ultralytics' pose table listed about 3.3 M parameters when read 26 Oct 2026; the docs page has since moved to a newer model, so that figure is dated.

Pose detection for one narrow job (for example finding raised hands), not a general vision-language model.

<https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8n-pose.pt>

## On-device detectors and system models

Checked 16 Nov 2026. No measurements on any phone.

- Two kinds of job: a small model for one narrow job (detecting objects from a fixed list), and a
  general vision-language model for open questions about an image. Size and speed depend on the model, quantization and phone; measure both on the target phone before choosing.
- Ultralytics lists YOLO11n at 2.6M parameters and 6.5 GFLOPs at 640 px input, with CPU ONNX speed
  on its reference hardware. Vendor figures on that hardware, not a phone result. <https://docs.ultralytics.com/models/yolo11/>
- Models trained on COCO cover its 80 classes, and the COCO page recommends fine-tuning for
  domain-specific or unseen objects. <https://docs.ultralytics.com/datasets/detect/coco/>
- Android documents Gemini Nano through AICore and ML Kit GenAI APIs, with limits on tokens,
  hardware and capability, and says the model is not available on every device. Cloud fallback is described as one option; in an app it should be an explicit opt-in, off by default. <https://developer.android.com/ai/gemini-nano>

## Engine and provider cost controls

Checked 16 Nov 2026 where a URL is given.

- llama.cpp ships an HTTP server with an OpenAI-compatible API, so an app that already speaks that
  API can point to localhost. Running it inside an Android app is a design option that was not tested. LiteRT-LM was noted as a later alternative (not re-checked). <https://github.com/ggml-org/llama.cpp/tree/master/tools/server>
- Groq: moving from the free tier to a paid tier needs a payment method. Spend limits exist only on
  paid plans, and spend tracking lags by 10-15 minutes, so a small overage is possible. <https://console.groq.com/docs/billing-faqs> , <https://console.groq.com/docs/spend-limits>
- OpenRouter: prepaid credits and purchase fee details were read 12 Nov 2026 and not re-checked;
  treat as unverified.
- A hard spending cap is best enforced by the provider side, not by an app's own estimate.
