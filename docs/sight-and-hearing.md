# Blind and deaf: giving a text-only model eyes and ears

Markdown copy of <https://vanipy.com/kaji/sight-and-hearing/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 17 Dec 2026

A text-only model has no eyes and no ears. It cannot see a screen, a photo or a video, and it cannot hear a voice note or a room. The question is what has to sit between the model and the world before it can answer a question about either. This note sets out the routes that exist, how each one works, what it costs, where it breaks, and which of them fit a phone with 8 GB of memory and no cloud fallback. **Checked 17 Dec 2026.**

**Proven vs not.** Read for this note: the computer-use documentation for Claude, OpenAI and Gemini; Claude's vision page for image token costs; the Gemini image-understanding page; Android's references for `AccessibilityService`, `SpeechRecognizer`, `TextToSpeech` and `Voice`; the ML Kit pages for text recognition, GenAI image description and GenAI speech recognition; the MediaPipe audio classifier pages; the LiteRT-LM overview; the multimodal page in llama.cpp's repository; and the README or model card of whisper.cpp, Tesseract, Piper, Kokoro-82M, SmolVLM and Moondream. The file sizes below are read from the GGUF repositories through the Hugging Face API, not estimated. The Denyut and Daya trees were read for what they do today. Not done: nothing was installed or run, no model was downloaded, no screenshot was taken, no audio was transcribed and no phone was measured. Every speed figure below belongs to the device it was published for, never to a Galaxy A24.

## What the problem actually is

Three jobs are hiding in "make it see". Something has to capture the world (a screenshot, a microphone buffer, the tree of elements on screen), something has to turn that into text the model can read, and something has to turn the model's answer back into an action. Only the middle job needs a model, and it does not have to be the same model that is doing the talking.

| Job     | What comes out                                                                    | Where it usually runs  |
| ------- | --------------------------------------------------------------------------------- | ---------------------- |
| Capture | a screenshot, a short audio clip, or the accessibility tree of the current screen | the app, on the phone  |
| Convert | a description, a transcript, or a list of labelled elements with positions        | the phone, or a server |
| Act     | a tap on an element, a tap at a point, a spoken sentence                          | the app, on the phone  |

The four sight routes below are four answers to the middle job. They are ordered from the most general and most expensive to the narrowest and cheapest, and the cheap end is the one that needs no model at all.

## Sight, route one: a screenshot into a vision model

The screenshot is the whole interface, and it works on anything that draws pixels: an app, a game, a PDF viewer, a phone's own settings screen. All three big vendors now sell this as a tool rather than a product, so the loop is yours to run: send the screen, get an action, perform it, send the next screen.

| Vendor | What you add to the request                                                                                                                         | What comes back                                                                                                                               |
| ------ | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Claude | one `computer_toolset_20260801` entry in `tools`, which gives the model 17 member tools such as `screenshot`, `left_click`, `type` and `zoom`       | `tool_use` blocks naming the member, sometimes several in one turn as a batch action                                                          |
| OpenAI | the computer tool on the Responses API; the documentation's own examples run a page at 1024x768 or a desktop at 1440x900                            | screenshot and action items, with the screenshot returned as a `computer_screenshot` image                                                    |
| Gemini | `{"type": "computer_use", "environment": ...}` with browser, mobile or desktop; the mobile environment adds `long_press` and Android-shaped actions | a function call with coordinates on a 0 to 999 scale, plus an `intent` field saying why, and a `safety_decision` that can demand confirmation |

**What a look costs.** Claude's vision page prints the tokens per image, and the numbers matter more than the marketing: a 1000x1000 image is 1,296 tokens, a 1092x1092 image is 1,521, and a 1920x1080 screenshot is downscaled to 1456x819 and costs 1,560. Anything larger is scaled down until it fits the model's long edge and visual-token limits, so the cost per look plateaus rather than growing with the screen. A phone screenshot at 1080x2400 is about 2.6 megapixels, twice the 1092x1092 row, so it lands near that plateau; the page's table is where the exact number for a given size lives. Gemini prices differently: 258 tokens if both sides are 384 pixels or less, and otherwise the image is cut into 768 pixel tiles at 258 tokens each, which by that rule makes a 1080x2400 screenshot eight tiles, about 2,064 tokens. OpenAI's page says plainly that screenshots count as image input, without a table.

**Where it breaks.** Every look is a round trip, so a task that needs ten looks is ten requests and ten waits. Small text is lost at phone resolution: Claude has a `zoom` member for exactly this, and its prompting guide says the model uses it to read file names, tab titles and button labels. And a screenshot is an input channel for an attacker, because instructions can be drawn on a page and photographed like anything else. Both vendors say so: Claude's documentation says classifiers scan what the tool returns and steer the model to check whether an instruction came from the user, and Gemini's prompt-injection detection for screenshots is opt-in on its newer models. Claude's own advice is to run the whole thing in a dedicated virtual machine with an allowlist, which is a fair description of how much it trusts the screen.

## Sight, route two: a small vision model on the phone

The same loop, with the model on the device and the network removed. llama.cpp now carries multimodal input in `libmtmd`, and its server exposes it through the same OpenAI-compatible `/chat/completions` endpoint a text model already uses, so an app that talks to a local model today can send an image tomorrow by changing the model and the message shape rather than the transport.

| Model                            | Weights on disk                   | What it is for                                                       |
| -------------------------------- | --------------------------------- | -------------------------------------------------------------------- |
| SmolVLM-256M, Q8_0               | 167 MiB plus a 99 MiB projector   | the smallest thing that answers questions about an image; Apache 2.0 |
| SmolVLM-500M, Q8_0               | 417 MiB plus a 104 MiB projector  | the same, with the accuracy the extra parameters buy                 |
| Qwen2.5-VL-3B, Q4_K_M            | 1.8 GiB plus an 806 MiB projector | dense screens, charts and small text                                 |
| Moondream2, f16 in its GGUF repo | 2.6 GiB plus an 868 MiB projector | general image understanding, with a much bigger footprint            |

The SmolVLM card is worth reading for the shape of the thing: a 93 million parameter vision encoder feeding a small language model, a claim that one image runs in under 1 GB of GPU memory, and a default input of 2048x2048 pixels that the card says can be lowered to save memory. The card's own table also shows the honest gap between the two sizes: 256M scores below 500M on every column it prints.

Google's answer on Android is LiteRT-LM, a runtime rather than a model zoo: Android, iOS, web, desktop and IoT, with vision and audio input and GPU or NPU acceleration. Its own benchmark page is the most useful number here because it is measured on phones. Gemma-4-E2B is 2.58 GB on disk; on a Galaxy S26 Ultra it reports 1,733 MB peak CPU memory, 1.8 seconds to first token and 47 tokens a second on CPU, and on a Raspberry Pi 5 with 16 GB it drops to 8 tokens a second. That is the class of device this route needs, and it is not the class of a Galaxy A24.

ML Kit takes a narrower approach: an Image Description API that returns one short sentence about a bitmap, on-device, through Gemini Nano and the AICore system service. It needs API 26 or higher, it is in beta, and the device list on Google's own page is Pixel 9, 10 and 11 families plus Galaxy S25, S26, Tab S12, Z Flip7 and 8 and Fold7 and 8. AICore also enforces a per-app inference quota and throws an exception carrying a retry delay when an app exceeds it.

**Where it breaks.** A 256M model describes a photo; it does not read a settings screen reliably, and nothing in this note proves otherwise because nothing was run. Memory is real: a 3B vision model with its projector is about 2.6 GiB of weights before the runtime's own overhead, on a phone that also has to keep an app, a chat client and an Android system alive. And the Gemini Nano routes are a device list, not an API you can assume.

## Sight, route three: read the UI, not the pixels

An Android app does not have to look at the screen at all. The system already knows what is on it, because it has to, in order to drive a screen reader. An `AccessibilityService` declares the capability to retrieve window content in its XML configuration, and then reads the active window as a tree of `AccessibilityNodeInfo` objects through `getRootInActiveWindow()`, `getWindows()` or `findFocus()`. Each node carries its text, its content description, its class, whether it is clickable, and its bounds. The service can also act on a node, and it can take a screenshot.

UiAutomator is the same tree seen from outside the app's process, which is why Google's own testing documentation builds on it: it can drive release builds and other apps, and the modern API talks about "accessibility window nodes" directly.

On the web the equivalent is the accessibility tree over the DevTools protocol: the `Accessibility` domain returns `AXNode` objects with roles, names and states, which is what a page-reading agent should use instead of a screenshot of the page.

**Why this is usually the right first answer.** The output is text with structure, so a small model handles it well and a rule-based assistant handles it at all. It is deterministic, so a test can assert on it. It costs no tokens to capture and no network to send. And the click target comes with the text, so acting does not need coordinates.

**Where it breaks.** Anything drawn on a canvas, in a game, in a video or in an image is one opaque node, and that is where a screenshot earns its place. The tree is also incomplete by design: apps can mark content as not important for accessibility, and a node's text is whatever the developer wrote. And there is a policy sentence attached to this route, in Android's own reference: "Accessibility services should only be used to assist users with disabilities in using Android devices and apps." An assistant that reads the screen for its own purposes is not that, and the risk is a distribution problem rather than a technical one.

## Sight, route four: OCR, when all you need is the words

ML Kit's text recognition runs on the device, needs API 23 or higher, and comes in two shapes that are worth knowing about before choosing: bundled, which adds about 4 MB per script per architecture to the app and is available immediately, and unbundled, which adds about 260 KB and downloads the model through Google Play services on first use. Google's page says the Latin script model is real time on most devices and slower for the others.

Tesseract is the other end of the same job: Apache-2.0, an LSTM engine since version 4, and more than 100 languages out of the box, with the language data as separate files. It runs on the phone as a library, with no Google Play services and no model download from anyone.

**Where it breaks.** OCR gives strings, not structure. A screen of text becomes a list of lines with no idea which one is a button, which is a heading and which is a price, and reading order is whatever the detector decided. Rotated text, low contrast, handwriting and dense tables all degrade it. On a receipt it is often enough; on a settings screen it is a worse answer than the tree.

## Acting on what it saw

Seeing is half of it. There are three ways to act, and they fail differently. Acting on a node survives a changed layout, because the action names the element rather than a place. Acting at a point does not: it depends on the screen being exactly where the model thought it was. A shell command is the third, and it is the one that needs a debugging bridge, which is fine for tests and wrong for a phone in someone's pocket.

Coordinates need mapping and every vendor maps them differently. Gemini returns 0 to 999 and expects the client to scale to its own screen. Claude works in the pixel space of the screenshots you return, and its documentation warns that if you scale screenshots down before sending them you must scale the coordinates back up before applying them.

The boundary matters more than the mechanism: a tap can send a message, delete a note or pay for something. A yes/no rule for consequential actions has to cover taps as well as commands, or the assistant will eventually confirm its own intention instead of the person's.

## Hearing, route one: speech to text

Android ships a recognizer, and since API 31 it can be asked for an on-device one specifically. `isOnDeviceRecognitionAvailable()` says whether the device has one, `createOnDeviceSpeechRecognizer()` creates it, `checkRecognitionSupport()` asks whether a given intent, including its language, is supported, and `triggerModelDownload()` fetches the model for a language that is supported but not installed. The app needs the `RECORD_AUDIO` permission either way. The lesson in that API list is that support is per device and per language, so an app should ask rather than promise.

ML Kit's GenAI speech recognition is the newer route and it comes in two modes. Basic uses the traditional on-device model and needs API 31 or higher; Advanced uses Gemini Nano and covers more languages. The two language lists on Google's page are the interesting part: the Basic list does not include Indonesian at all, and the Advanced list does, in beta, as `id-ID`. Advanced also needs a Gemini Nano device, and the list is Pixel 10 and 11 plus devices with Gemini Nano on named chipsets, with the Galaxy S26, Z Flip8 and Z Fold8 called out. Neither list read here includes a Galaxy A24.

whisper.cpp is the route that does not care what the phone is. It runs Whisper's models as a small C++ program with no runtime dependencies and no network, it ships an Android example in its own tree, and its README prints the memory each model needs:

| Model | File    | Runtime memory |
| ----- | ------- | -------------- |
| tiny  | 75 MiB  | about 273 MB   |
| base  | 142 MiB | about 388 MB   |
| small | 466 MiB | about 852 MB   |

On a phone with 8 GB of memory, tiny and base are unremarkable residents, and small is plausible if nothing else is running. Whisper is multilingual, which is the reason to prefer it over a per-language system model when the person speaks Indonesian and English in the same sentence.

**Where it breaks.** Transcription is not understanding: a transcript of a rambling voice note is a long text, and the model still has to be told what to do with it. On-device recognizers are worse than cloud ones on names, numbers and mixed languages, and the fix is usually to show the transcript and let the person correct it before anything acts on it.

## Hearing, route two: sound that is not speech

Most of what a phone hears is not a sentence. MediaPipe's audio classifier runs YAMNet, which sorts a short clip into 521 categories such as a doorbell, a siren, a guitar or a bird, and Google's own page measures it at 12.29 ms per clip on a Pixel 6 CPU. That is cheap enough to run continuously, and it answers a different question from a transcript: not what was said, but what happened.

The newer alternative is an audio model that both transcribes and answers. llama.cpp's multimodal page lists Voxtral-Mini-3B (2.3 GiB at Q4_K_M plus a 683 MiB projector), Qwen3-ASR at 0.6B and 1.7B (the 0.6B at Q8_0 is 768 MiB plus a 204 MiB projector), Qwen3-Omni, and Gemma 4 with audio input. The trade is the usual one: a single model that does more is bigger and slower than a small model that does one thing.

## Talking back

Android's `TextToSpeech` is the route with nothing to download: the system engine speaks, `getVoices()` lists what is installed, each `Voice` reports `isNetworkConnectionRequired()`, and a voice whose data was never fetched shows up as `ERROR_NOT_INSTALLED_YET`. Offline speech on a stock phone is therefore a matter of picking a voice that does not ask for the network, which the API lets an app check.

For a better voice there are two local engines worth naming. Piper is a fast local neural engine that embeds espeak-ng for phonemes, is GPL-3.0-or-later, and treats voices as separate downloads with their own licensing; NVDA and Home Assistant are among the projects using it. Kokoro-82M is 82 million parameters under Apache-2.0 weights, which is a much lighter footprint at the cost of a Python-ish serving stack rather than a C library.

Daya already lists Piper as a reference only, with the note that the voice model needs its own review before use. That is the right posture: the engine's licence and the voice's licence are two different questions.

## What fits on the phone

| Route                            | Network                                | Footprint on the phone                 | How it was checked          |
| -------------------------------- | -------------------------------------- | -------------------------------------- | --------------------------- |
| UI tree                          | none                                   | nothing beyond the app                 | Android reference           |
| OCR, ML Kit bundled              | none after install                     | about 4 MB per script per architecture | ML Kit page                 |
| OCR, Tesseract                   | none                                   | library plus language files            | repository                  |
| Speech, whisper.cpp tiny or base | none                                   | about 273 MB or 388 MB at runtime      | whisper.cpp README          |
| Sound events, YAMNet             | none                                   | a small tflite model                   | MediaPipe page              |
| Vision, SmolVLM-256M             | none                                   | 266 MiB of weights                     | GGUF file sizes             |
| Vision, Qwen2.5-VL-3B            | none                                   | about 2.6 GiB of weights               | GGUF file sizes             |
| Vision, Gemma-4-E2B on LiteRT-LM | none                                   | 2.58 GB, 1,733 MB peak on an S26 Ultra | LiteRT-LM overview          |
| Image description, ML Kit        | none, but Gemini Nano only             | the system model                       | ML Kit page and device list |
| Speech recognition, ML Kit       | none, but Gemini Nano only in Advanced | the system model                       | ML Kit page and device list |
| Cloud computer use               | required                               | nothing                                | vendor documentation        |

The two Gemini Nano rows are the ones that look free and are not: they are a device list, and a Galaxy A24 is not on the lists read here. On that phone the local routes are the accessibility tree, OCR, whisper.cpp, YAMNet, Android's own TTS, and a vision model small enough to leave room for everything else.

## Where the whole idea breaks

**The screen is an input channel for strangers.** A web page, a notification or a message can carry instructions written for the model, and a screenshot photographs them the same as everything else. Both vendors that sell this admit it and ship defenses; neither claims the defenses are complete.

**What it cannot see, it fills in.** A screenshot at phone resolution loses small text, and a model that cannot read a label will often describe one anyway. The honest fixes are mechanical: zoom into a region, crop, or read the tree instead of the pixels.

**The microphone and the screen are the two most sensitive sensors on a phone.** Running the model locally makes that data local; it does not make the feature safe. A screen reader for an assistant sees banking apps, messages and photos of documents, and that is a decision for the person holding the phone, not a default.

**Cost is per look, not per task.** An agent that needs twenty screenshots pays for twenty images and twenty round trips, and a slow loop feels broken long before it is wrong.

## What this means for Denyut

Denyut's rules are a local model, no cloud fallback, accepted contacts only, a yes/no before consequential actions, and no new account or cost without approval. Its Android manifest asks for internet, a foreground service, a data-sync foreground service and notifications: no microphone, no camera. Its model backends take a system prompt, a history and a user text, and both adapters read a message's text and return early when there is none, so a voice note or a photo with no caption is dropped today.

The order that respects its own rules is also the cheap order. The accessibility tree and OCR come first because they are deterministic, local, and work with no model at all, which means they work in the default build that has no model configured. whisper.cpp with tiny or base comes next, because a voice note with no caption is a message the assistant currently throws away. Android's own text to speech comes third, for a reminder that can be heard rather than read. A small vision model comes last, because it is the only route where the assistant can be confidently wrong about something it never actually read.

## What this means for Daya

Daya compiles a validated recipe into a page, and its three domains (web, webxdc, tindak-view) are all that shape. The web domain says plainly that it takes no images and no custom code. So the question is not which of these capabilities Daya should have, but which half of one it should own.

The half that fits is the deterministic half: capture and extract, as a recipe domain that takes a screenshot or a UI dump and produces a fixed JSON record, with a field path on every problem the way the other domains report, and a page that shows what was read so the person can correct it before anything uses it. That is the same split Daya's image-editing idea already makes: the pixels come from a model outside the page, the structure and the record stay inside the recipe. What does not fit is the inference itself, because Daya does not guess, and a description of a screen is a guess until a person confirms it.

## Unverified, and what would settle it

- Whether a 256M or 500M vision model can read an Android app screen well enough to answer a question about it. Nothing was run.
- How fast any of this is on a Galaxy A24. Every figure above is from another device, and the slowest published device in the sources here is a Raspberry Pi 5.
- Whether Android's on-device recognizer supports Indonesian on that phone. The API to ask exists, and nobody asked it for this note.
- Whether any Galaxy A24 variant appears on a Gemini Nano device list. The lists read here stop at the S25 and S26 families.
- Whether Tesseract's Indonesian is good enough for receipts, and whether ML Kit's is better in practice.
- Whether Piper's voices are licensed for the use intended. Daya's own note says to check the model card of the exact voice copy.
- What a phone screenshot actually costs in tokens at each vendor's current pricing. The token counts here are from the vision pages; the prices are not.

## Sources

- Claude: [the computer use tool](https://docs.claude.com/en/docs/agents-and-tools/tool-use/computer-use-tool) and [vision, resolution and token cost](https://docs.claude.com/en/docs/build-with-claude/vision).
- OpenAI: [computer use](https://platform.openai.com/docs/guides/tools-computer-use).
- Gemini: [computer use](https://ai.google.dev/gemini-api/docs/computer-use) and [image understanding](https://ai.google.dev/gemini-api/docs/image-understanding).
- Android: [`AccessibilityService`](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService), [UI Automator](https://developer.android.com/training/testing/other-components/ui-automator), [`SpeechRecognizer`](https://developer.android.com/reference/android/speech/SpeechRecognizer), [`TextToSpeech`](https://developer.android.com/reference/android/speech/tts/TextToSpeech) and [`Voice`](https://developer.android.com/reference/android/speech/tts/Voice).
- ML Kit: [text recognition](https://developers.google.com/ml-kit/vision/text-recognition/v2/android), [the GenAI APIs](https://developers.google.com/ml-kit/genai), [image description](https://developers.google.com/ml-kit/genai/image-description/android) and [speech recognition](https://developers.google.com/ml-kit/genai/speech-recognition/android).
- Google AI Edge: [the audio classifier](https://developers.google.com/edge/mediapipe/solutions/audio/audio_classifier), [its Android guide](https://developers.google.com/edge/mediapipe/solutions/audio/audio_classifier/android) and [LiteRT-LM](https://ai.google.dev/edge/litert-lm/overview).
- llama.cpp: [the multimodal page](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md), and the GGUF repositories it lists, read through the Hugging Face API for file sizes.
- [whisper.cpp](https://github.com/ggml-org/whisper.cpp), [Tesseract](https://github.com/tesseract-ocr/tesseract), [Piper](https://github.com/OHF-Voice/piper1-gpl), [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), [SmolVLM-256M](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) and [Moondream](https://github.com/vikhyat/moondream).
- The Chrome DevTools protocol's [Accessibility domain](https://chromedevtools.github.io/devtools-protocol/tot/Accessibility/).
