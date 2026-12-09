# Forking a phone browser to allow screen sharing

Checked 29 November 2026. Research only, nothing built or compiled. Page: <https://vanipy.com/kaji/mobile-screen-share/>

Short answer: possible, but a long-term maintenance job. Cheaper routes exist: (D) keep the web button and wait for upstream, (C) have Bidik's own WebView bridge to its existing recorder.

## Verified

- Chrome, Firefox and Samsung Internet on Android do not offer getDisplayMedia to web pages.
- Chromium issue 40418135 (2015) is still open; a 2015 patch was never merged.
- Chromium has Android MediaProjection capture code (ScreenCapture.java) and a 9 Jun 2025 commit
  (ecfee30, bug 352187279) initialising it in desktop_capturer_android. Whether it is wired to getDisplayMedia is unverified.
- Firefox's getDisplayMedia web-platform tests are disabled on Android (bug 1550895); a Mozilla
  Connect idea (6 Aug 2026) requests it.
- Chromium Android builds need 64-bit Linux, 8 GB RAM minimum (16 GB+ recommended), 100 GB disk.
- Android 14+ requires a mediaProjection foreground service and a user consent prompt.

## iOS and WebKit (added 29 Nov 2026)

- Verified: Safari on iOS supports getDisplayMedia from 27.0 (14 Sep 2026) per Can I use and
  web-features-explorer. Some older-looking articles still say no.
- Verified: Apple's implementation is a ReplayKit capture source (WebKit bug 231455), i.e. the
  engine plugs into the OS capture API; so this is not a web-security barrier.
- Unverified: whether WKWebView in third-party apps gets it (sources list Safari only; WebKit bug
  274896 shows embedders need a media-capture permission handler).
- iOS WebKit cannot run on Android. WPE WebKit on Android (Igalia, LGPL-2.1) exists as an
  experiment; no sign it supports getDisplayMedia (unverified). It would need a MediaProjection capture source: route E.
- Sources: <https://caniuse.com/mdn-api_mediadevices_getdisplaymedia> ,
  <https://web-platform-dx.github.io/web-features-explorer/features/screen-capture/> , <https://bugs.webkit.org/show_bug.cgi?id=231455> , <https://bugs.webkit.org/show_bug.cgi?id=274896> , <https://blogs.igalia.com/alex/2026/09/11/wpe-webkit-on-android-now-with-wpeplatform/> , <https://github.com/Igalia/wpe-android>

## Our judgment / unverified

- Effort: Chromium high, Firefox high (less to start from), WebView bridge low to medium.
- Upkeep (security releases, rebasing, A24 testing) is the real cost.
- Unverified: Samsung Internet source, licence and trademark terms, Gecko build setup, Galaxy A24
  Android version.

## Sources

- <https://issuetracker.google.com/issues/40418135>
- <https://codereview.chromium.org/1140113002/>
- <https://github.com/chromium/chromium/commit/ecfee30b6e135e3cf275eef8a25ab5bd4b9dd9b3>
- <https://chromium.googlesource.com/chromium/src/+/8c6cff65cbe641a213c46a086fd7efb939b0e355/media/capture/content/android/java/src/org/chromium/media/ScreenCapture.java>
- <https://groups.google.com/a/chromium.org/g/blink-dev/c/jdCVfxAUFLc/m/lXSB41fJBgAJ>
- <https://github.com/chromium/chromium/blob/main/docs/android_build_instructions.md>
- <https://raw.githubusercontent.com/mozilla-firefox/firefox/main/testing/web-platform/meta/screen-capture/getdisplaymedia.https.html.ini>
- <https://connect.mozilla.org/t5/ideas/implement-webrtc-screen-sharing-getdisplaymedia-on-firefox-for/idi-p/134080>
- <https://developer.android.com/media/grow/media-projection>
- <https://developer.android.com/develop/background-work/services/fgs/service-types>
- <https://www.anslation.com/remote/guides/share-screen-on-phone>

## Gemini's answer compared (29 Nov 2026)

Irvan pasted a Gemini answer with three options. Checked against the sources in the page:

- WebView + native WebRTC bridge: matches route C. WebView has no getDisplayMedia (MDN compat data,
  verified). Effort estimate is our judgment only.
- Fork GeckoView with a "display-capture delegate": unverified. Firefox for Android does not support
  getDisplayMedia (verified, MDN compat data); we found only a user idea (Mozilla Connect), no existing capture code or delegate. Bug 1550895 is a disabled flaky test ("frequently fails on geckoview"), not proof either way.
- Custom Chromium build: matches route A.
