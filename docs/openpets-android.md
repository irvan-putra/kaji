# OpenPets on Android: what a pet over other apps takes

Source: <https://github.com/OpenPetsHQ/openpets>, read (cloned, code and docs) on 23 December 2026, default branch `main` at `9b23afa`. Android facts checked against the platform documentation on the same day; each one is linked under Sources.

Page: <https://vanipy.com/kaji/openpets-android/>

Asked by Irvan, 23 December 2026: "Kaji <https://github.com/OpenPetsHQ/openpets> and think how to have it in Android, i think i see chatbubble or something".

## Short version

OpenPets is an Electron desktop app: animated pets in a transparent window on macOS, Windows and Linux, a plugin SDK for their behaviour, and optional hooks that let coding agents move the pet. Nothing in the repository targets Android or iOS, and I found no issue or document asking for it.

What he saw is the pet's speech bubble, drawn by the host inside the pet's own window. Android's "chat bubble" is a different thing: a notification feature that floats an avatar over other apps.

That gives two honest routes. The notification bubble needs no special permission and can carry a pet avatar, but it stays a notification. A pet that walks over other apps needs an overlay window (`SYSTEM_ALERT_WINDOW`) plus a foreground service, and on Android 15 and later the overlay has to be visible before that service starts.

Pet artwork ports as it is: animated WebP clips plus JSON metadata, which Android decodes natively. The plugin runtime and the agent hooks do not port: they need a JavaScript host and, for the hooks, a desktop process to talk to.

## What OpenPets is

A desktop companion platform under the MIT licence, a pnpm and TypeScript monorepo with an Electron app in `apps/desktop`. It ships release builds for macOS arm64 and x64, Windows x64 and Linux x86_64 AppImage, plus a community AUR package. The site calls it free, and installed pets and plugins work without an account or the marketplace.

The pieces:

- **Pets.** Animated characters in a transparent, frameless, always-on-top window. Classic packages use a sprite atlas; Motion packages use named animated WebP clips with a versioned manifest and semantic bindings (idle, movement, states, actions).
- **Plugins.** A JavaScript runtime with a manifest that declares permissions, a host-rendered UI, quotas, storage, schedules, events, audio, notifications, voice, network with a host allowlist, files and an AI gateway. The README calls it SDK v3; the marketplace contract accepts "JavaScript SDK protocol 4" with manifest version 3.
- **Official plugins.** Focus timers, reminders, mood check-in, a Tamagotchi-style virtual pet, water reminder, magic 8 ball, launch shortcuts, day routine, an anxiety-aid exercise set.
- **Agent layer.** An MCP server (stdio, or one shared loopback HTTP server), Claude Code hooks, OpenCode, Cursor, Zed, Devin, Pi, OpenClaw. Agents trigger reactions and speech; prompts, code, paths and logs are deliberately kept out of the speech.
- **Hosted side.** `openpets.dev` serves catalogs and pet downloads. The Studio is a Python account and pet-generation service that also hosts the plugin marketplace, the feed and challenges.

## What it needs at runtime

| Layer          | Desktop today                                                                                                                                                      | What Android would need                                                                                                        |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| Shell          | Electron main process, tray, Control Center window                                                                                                                 | No Electron on Android. A new host in Kotlin or a WebView app.                                                                 |
| Pet window     | Transparent frameless window, always on top, per-pixel alpha hit test so only the pet's opaque pixels take a click                                                 | An overlay window: `SYSTEM_ALERT_WINDOW` plus `TYPE_APPLICATION_OVERLAY`. Rectangular touch, no per-pixel test.                |
| Pet artwork    | Sprite atlas, or Motion packages of animated WebP clips with a JSON manifest                                                                                       | `ImageDecoder` returns an `AnimatedImageDrawable` for animated WebP, so the artwork itself needs no conversion.                |
| Plugin runtime | JavaScript in a sandboxed BrowserWindow, host-rendered UI, manifest permissions, quotas                                                                            | A JavaScript host (WebView or an embedded engine) plus every host module re-implemented. The largest piece.                    |
| Local IPC      | Unix socket, Windows named pipe, or loopback TCP, with a discovery file                                                                                            | Local sockets exist on Android. The protocol could survive; the plumbing is new.                                               |
| Agent hooks    | MCP over stdio or loopback HTTP, editor config files written by a CLI                                                                                              | A phone has no stdio agents, and no Claude Code or OpenCode to hook. Loopback HTTP is possible, nothing is there to call it.   |
| AI             | Host-mediated provider gateway: Anthropic, OpenAI, OpenAI-compatible (Ollama, LM Studio, vLLM), system TTS, Whisper-compatible STT, keys in a plugin secrets store | Cloud providers work the same way and cost the same. Ollama needs a machine. A phone-local model needs a phone that ships one. |

## The bubble you saw

Inside the app, a speech bubble is part of the pet's own window: the preload script installs click, hover and drop senses and the bubble's action, submit and dismiss handlers, and the host draws the bubble in HTML over the same transparent canvas the pet is drawn on. That is why the bubble follows the pet and sits wherever the pet is.

Android's bubble is a notification. You attach `BubbleMetadata` to a notification, reference a long-lived sharing shortcut, and the expanded view is an activity that must be resizable and embeddable. The user turns bubbles on; a bubble shows as an ordinary notification while the device is locked. Android 17 formalizes bubbles as a proper windowing mode, like split screen, so users can add any app to the bubble UI alongside notification bubbles.

So the thing he remembers seeing has a cousin on Android, and it is a notification, not a roaming pet.

## Route 1: the notification bubble

What it takes:

1. A notification channel and a notification, with `POST_NOTIFICATIONS` on Android 13 and later.
2. A long-lived sharing shortcut, pushed with `ShortcutManagerCompat`.
3. `BubbleMetadata` on the notification, pointing at an activity marked `android:resizeableActivity="true"` and `android:allowEmbedded="true"`.
4. The user tapping the bubble button, or an app-level setting, before any of it shows.

What you get: a round pet avatar floating over other apps, expandable into a panel that can hold the pet at a usable size, with the pet's line as the notification text. What you do not get: a pet that walks, drags anywhere, or survives the user dismissing the notification. It is the cheapest route and the one Play has no special reason to question.

## Route 2: overlay window plus foreground service

This is the desktop shape. The order matters:

1. Declare `SYSTEM_ALERT_WINDOW` and send the user to `Settings.ACTION_MANAGE_OVERLAY_PERMISSION`. There is no permission dialog: the user lands on a settings page, and the app checks `Settings.canDrawOverlays()` when it resumes.
2. Add the window with `WindowManager` and `TYPE_APPLICATION_OVERLAY` (API 26 and later).
3. Only then start the foreground service, if it is being started from the background. Since Android 15 the old `SYSTEM_ALERT_WINDOW` exemption for background starts is narrower: the app needs the permission **and** a visible overlay window first, otherwise the system throws `ForegroundServiceStartNotAllowedException`.
4. Declare `FOREGROUND_SERVICE` and a type. `specialUse` fits a pet that no other type describes; its subtype property is read by a reviewer when the app is submitted to Play. `dataSync` would be the wrong type: on Android 15 and later it is capped at six hours in any twenty-four.

The constraints that decide how good this can feel:

- **Touch is rectangular.** The desktop app hit-tests the sprite's alpha per pixel, so clicks land on the app behind the transparent parts of the window. An overlay window is either touchable, in which case its whole rectangle swallows taps meant for the app underneath, or not touchable (`FLAG_NOT_TOUCHABLE`), in which case the pet takes no taps at all.
- **Click-through has a limit.** Android 12 blocks touches that pass through an untrusted overlay unless the overlay is translucent enough: the combined opacity has to sit under the system's maximum obscuring opacity, 0.8 by default. A click-through pet therefore has to be faint, or the window has to shrink to the sprite.
- **The system can move it.** For `TYPE_APPLICATION_OVERLAY` the documentation says the system may change the position, size or visibility of these windows at any time to reduce visual clutter, and they sit below the status bar and the keyboard.
- **Typing is fiddly.** An overlay that wants text needs focus flags, and the keyboard is a separate window above it.
- **Review and battery.** A permanent overlay plus a permanent service is the combination Play looks at hardest, and it is the combination a phone's battery notices.

What you get: the desktop feel, a pet that walks, plugins driving its window, speech bubbles anchored to it.

## Route 3: the cheap ones

- **A home-screen widget.** No overlay permission, so it is the easy one to ship, but the pet only exists on the launcher, never over other apps. Widgets are `RemoteViews`, so animation is limited, and Android 17 adds a strict bitmap memory ceiling per widget update: oversized animated frames are rejected with an `IllegalArgumentException`.
- **The phone as a remote for the desktop pet.** The app already has an opt-in remote control line: line-delimited JSON over TCP, bound to a private or loopback IPv4 address, a paired token, and the default pet only. A small Android app could drive the pet on the PC over Wi-Fi. No pet on the phone, but it is a small app rather than a port.

## Where the pet's brain would run

The host owns AI today. Plugins call `ctx.ai` and the host resolves the provider and the key from its own secrets store, so a plugin never sees a key. Assistant conversation is host-private.

On Android that splits three ways:

- **Cloud provider.** Same code path, same keys, same bill. Anthropic and OpenAI are paid per use; an OpenAI-compatible gateway can point at something cheaper or local.
- **A phone-local model.** Only on devices that ship one, and the runtime differs per vendor. Whether a given phone supports it is a separate check.
- **No model.** Rules, timers, reminders, weather, and scripted reactions cover most of what the official plugins do. The virtual pet's hunger and affection need no model at all.

Plugins are JavaScript, so a WebView host keeps most plugin source alive if the `ctx` bridge is rebuilt on the Android side. An embedded engine is lighter, but then the host-rendered UI work moves to Kotlin.

The agent hooks are the part that does not travel. Claude Code, OpenCode, Cursor and the MCP server run on a computer. On a phone the pet could listen to the desktop over the LAN, or to the remote control line, but there is no local agent to hook.

## What I would build first

My judgement, not the project's:

1. **Pet package reader and renderer.** Read `pet.json`, decode the atlas or the WebP clips, play idle and movement. Small, and it is the part that proves the artwork is reusable.
2. **The bubble route end to end.** Notification, shortcut, activity with the pet in it, speech as notification text. Medium. This is the cheapest way to find out whether the shape is satisfying at all.
3. **The overlay route.** Permission flow, window, service, and a decision about touch: a small window that hugs the sprite is the honest default. Large.
4. **The plugin host bridge.** The largest piece, and the one that decides whether this is OpenPets or a pet viewer.
5. **The remote line.** If the desktop keeps the agent hooks, this is how the phone and the PC stay one thing. Medium.

If it ever becomes an app of ours it would be `com.vanipy.openpets`, per the namespace rule.

## Paid and hosted pieces

- The app is MIT and free, and installed pets and plugins work without an account, the marketplace, or a network.
- Hosted: `openpets.dev` for catalogs and pet downloads, and the Studio for pet generation, the feed, challenges and the plugin marketplace. Every marketplace release is administrator-reviewed.
- Studio credits appear in the repository's challenge documents. The repository does not say what a credit costs and I did not find a price on the site, so I am not calling them paid. Flagged because paid routes should be named.
- AI providers are the real recurring cost: Anthropic and OpenAI keys are paid, Ollama is local and free.
- The MIT licence covers the code. I did not check the terms of individual pet packages, so republishing someone's artwork needs its own look.

## What this note does not settle

- Nobody has built this. There is no Android code to read, and no issue or discussion in the repository about mobile.
- Whether Play would approve a `specialUse` service for a pet overlay is a reviewer's decision, not something the docs promise.
- Bubble behaviour on One UI and other OEM builds was not tested.
- Battery cost of a permanently animated overlay on a mid-range phone was not measured.
- Per-pet artwork licences were not checked.

## Sources

- OpenPets repository, read 23 December 2026, `main` at `9b23afa`: <https://github.com/OpenPetsHQ/openpets>. Files relied on: `README.md`, `codemap.md`, `DESIGN.md`, `LICENSE`, `docs/architecture.md`, `docs/pets.md`, `docs/motion-pets.md`, `docs/plugins.md`, `docs/sdk.md`, `docs/marketplace.md`, `docs/ipc.md`, `docs/lan-mode.md`, `docs/challenges.md`, `package.json`, `apps/desktop/src/preload/pet/pet-senses-and-bubbles.ts`, `apps/desktop/src/preload/pet/pet-hit-test-and-drag.ts`, `apps/desktop/src/pets/pet-alpha-hit-test.ts`.
- OpenPets site and Studio: <https://openpets.dev/>, <https://openpets.dev/studio/>.
- Android, notification bubbles: <https://developer.android.com/develop/ui/views/notifications/bubbles>.
- Android, `SYSTEM_ALERT_WINDOW`: <https://developer.android.com/reference/android/Manifest.permission#SYSTEM_ALERT_WINDOW>.
- Android, `Settings.canDrawOverlays` and `ACTION_MANAGE_OVERLAY_PERMISSION`: <https://developer.android.com/reference/android/provider/Settings#ACTION_MANAGE_OVERLAY_PERMISSION>.
- Android, `TYPE_APPLICATION_OVERLAY`: <https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY>.
- Android 12, untrusted touch events blocked: <https://developer.android.com/about/versions/12/behavior-changes-all>.
- Android, foreground service types including `specialUse`: <https://developer.android.com/develop/background-work/services/fgs/service-types>.
- Android, launching a foreground service: <https://developer.android.com/develop/background-work/services/fgs/launch>.
- Android 15, `dataSync` timeout and the narrower `SYSTEM_ALERT_WINDOW` start exemption: <https://developer.android.com/about/versions/15/behavior-changes-15>.
- Android 17, RemoteViews memory ceiling for widgets: <https://developer.android.com/about/versions/17/behavior-changes-17>.
- Android, `ImageDecoder` returning `AnimatedImageDrawable` for animated WebP: <https://developer.android.com/reference/android/graphics/ImageDecoder>.
