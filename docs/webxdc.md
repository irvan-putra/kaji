<!-- Source note for https://vanipy.com/kaji/webxdc/ . AI-written (Instinct); not everything reviewed by Irvan. -->

[Kaji](../) / Research · 8 Dec 2026

# webxdc: upgrading an app and keeping its state, and Web Crypto availability

Moved to Kaji on 8 Dec 2026 from
[tindak's research folder](https://github.com/irvan-putra/tindak/tree/main/docs/research), because
these are webxdc platform facts, useful to any of the webxdc-related projects (tindak, cabang,
daya), not only tindak. Pages read 16 Nov 2026. Documentation, forum and source reading only; no
webxdc app was run, and a source read does not prove runtime behaviour.

## Upgrading an app and keeping its state

Source: a Delta Chat forum thread read 16 Nov 2026 (posts from May 2023 to March 2026, read as a
page of 15 posts). The forum is discussion, not a specification; this says what people there
reported and does not test any Delta Chat version.

- The question (May 2023): shared apps such as notes or a calendar are "sticky", so a new version of
  the app file would ideally replace the old one while keeping all state updates.
- A Delta Chat developer replied that it was considered and "postponed because there are so many
  open questions": apps cannot be expected to be perfectly backward compatible, so a backup or
  downgrade route would be needed; and in a peer-to-peer setting you cannot be sure everyone has
  received or installed the new version.
- Ideas listed there: send a new message or instance that replays the old updates with the new app
  version; or export and import state between instances. The same reply says apps are pinned to a
  single message.
- A later user-level workaround: export the state from the original app and import it into the new
  version, using the app's console (the thread says the console is disabled by default as a security
  measure and can be turned on in advanced settings). The poster notes it may not work for apps that
  call `webxdc.sendUpdate` immediately on first open.
- Later posts describe the cost of the manual route: everyone has to install the new app file again,
  and home-screen shortcuts for the old instance are lost.

The webxdc API page says `sendUpdate` sends an update to the chat's peers, and all receiving peers
(including the sender) get it through the callback given to `setUpdateListener()`; the page read
does not discuss app versions.

What this means for an app author:

- Sending a new version of the app file into the same chat should be treated as starting a new
  instance, unless you have confirmed otherwise on your target Delta Chat version. The thread
  supports that reading but is not an official statement for every version.
- If an app needs to survive upgrades, plan an export and import path in the app itself, and design
  update messages so newer versions can ignore fields they do not know.

## Can a webxdc app use the Web Crypto API (crypto.subtle)?

The answer differs by client. Pages read 16 Nov 2026.

- `crypto.subtle` is "available only in secure contexts (HTTPS), in some or all supporting browsers"
  (MDN).
- MDN lists what makes an origin potentially trustworthy, including a scheme of `https`, and a host
  of `localhost` or ending in `.localhost`.
- Desktop, historically: a webxdc docs issue lists "Things that require secure context don't work on
  Desktop (e.g. Geolocation, Device Orientation, Web Crypto API)". A participant there says
  "`crypto` works on iOS, so it is really implementation specific" (an attributed statement; iOS was
  not checked).
- Desktop, change: deltachat-desktop pull request #3413, "webxdc: make `isSecureContext === true`",
  merged 2023-09-27. Which releases contain it was not checked, so no version cutoff is claimed.
- Android: in deltachat-android's `WebxdcActivity.java` (main branch), the app's base URL is built
  as `"https://acc" + accountId + "-msg" + appMessageId + ".localhost"`. Combined with the MDN
  origin list this points to a secure context on Android, but the build in a user's hands was not
  tested.

For an app that depends on it: feature-detect the specific operation needed (for example
`globalThis.crypto?.subtle`) before relying on it. If security depends on that operation, fail
closed and mark the feature unsupported on that client rather than substituting something else. A
non-security checksum is a separate question, not addressed here.

## Sources

- [Delta Chat forum: upgrading a webxdc app, migrating state while keeping pinned apps unchanged](https://forum.delta.chat/t/upgrading-a-webxdc-app-migrating-state-while-keeping-pinned-apps-unchanged/2573),
  read 16 Nov 2026
- [webxdc sendUpdate spec](https://webxdc.org/docs/spec/sendUpdate.html)
- [MDN: Crypto.subtle](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/subtle),
  [MDN: Secure contexts](https://developer.mozilla.org/en-US/docs/Web/Security/Secure_Contexts)
- [webxdc docs issue 66](https://github.com/webxdc/webxdc_docs/issues/66),
  [deltachat-desktop PR 3413](https://github.com/deltachat/deltachat-desktop/pull/3413),
  [WebxdcActivity.java](https://raw.githubusercontent.com/deltachat/deltachat-android/main/src/main/java/org/thoughtcrime/securesms/WebxdcActivity.java)

## Project notes that fed this page

- [tindak: upgrading a webxdc app and its state](https://github.com/irvan-putra/tindak/blob/main/docs/research/upgrading-a-webxdc-app-and-its-state.md),
  [webxdc secure context and Web Crypto](https://github.com/irvan-putra/tindak/blob/main/docs/research/webxdc-secure-context-and-web-crypto.md)

Desk notes, 8 Dec 2026, from research dated 16 Nov 2026. Not sponsored; no affiliate links.
