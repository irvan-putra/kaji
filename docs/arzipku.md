# Arzipku: family documents in your own Google Drive

Markdown copy of https://vanipy.com/kaji/arzipku/ . Built with AI assistance (Instinct and others).
Not everything has been reviewed by Irvan.

Kaji / Link note · 8 Dec 2026

Irvan shared a public Threads post by @malik_drajat (https://www.threads.com/share/BBNYWzD-tu ,
posted around 5 December 2026) with the note that it looks interesting for Saku and Tampung. This
note paraphrases the post and the app's privacy policy; everything about the app is the author's own
claim, not independently verified. Commenters are left unnamed; screenshots are not republished.

**Proven vs not.** Nothing here was installed, tested or audited. The app facts are the author's
say-so from the post, its comment thread and the privacy policy (effective 4 Dec 2026), all read 8
Dec 2026. The Saku and Tampung sections are our reading of what transfers.

## What the post says

- Arzipku is one place for family documents (KTP, KK, passport, driving licence, vehicle
  registration, others), built because documents still get hunted for when needed.
- Files stay in the user's own Google Drive, not on the app's server. The app is locked with a PIN.
  A photo becomes a PDF, details are filled with OCR help, expiry dates appear on the home screen,
  and search works by name, category or number.
- Not monetized: a personal project whose main cost is domain and hosting. On UU PDP the author
  describes a data-minimal design: no document server, no analytics, no ads, on-device OCR.

## Where the data lives, per the privacy policy

- Document files: an `Arzipku` folder in the user's Google Drive. Metadata: a Google Sheet
  `Arzipku - Data` in the same account. No document server of its own.
- Asks only for the `drive.file` scope (files it created or opened). Google token kept in memory
  only, gone when the page closes.
- Offline copy on the device encrypted with AES-GCM; PIN stored as a PBKDF2 hash.
- No analytics, ads, tracking or cloud OCR; no selling or sharing of document data; never asks for
  the Google password.
- Deletion: 30-day in-app trash; deleting the vault removes the folder and Sheet; signing out clears
  the PIN and local copies but leaves Drive files; user-made copies outside Arzipku are not cleaned
  up.
- Stated weak point: Sheet metadata is plaintext. The document number is optional and readable by
  anyone with access to the Sheet; the app only masks it on screen.

## On-device OCR

- Not an LLM: Tesseract.js 6 with Indonesian and English models, running in the browser via WASM on
  the device. No API call; document images are not sent to a server. Raw text is parsed into
  suggested names, numbers and dates. Classic OCR, so tilted or blurry photos can defeat it.

## The security question in the comments

- A commenter asked how an individual can promise safety when even the state leaks citizen data, and
  whether the author would accept liability. The author's answer is architectural: there is no
  document server of his to leak; the residual risk sits with the user's Google account and device,
  so 2FA and a screen lock still matter.

## What this suggests for Saku

- A working reference for the pieces a real Saku vault would need: PIN stored only as a PBKDF2 hash,
  AES-GCM offline cache, secrets held in memory, sensitive numbers masked in the UI even where the
  store is plaintext. The masking split (what the screen hides vs what storage protects) is worth
  copying deliberately.

## What this suggests for Tampung

- The user-owned-Drive pattern in production shape: one app folder, a user-owned Sheet for metadata,
  the narrow `drive.file` scope, in-memory token. Its deletion story (30-day trash, explicit vault
  deletion, sign-out leaves Drive data alone) contrasts with Tampung's append-only default; both
  worth keeping as named options. The plaintext-metadata caveat carries over to any Tampung metadata
  in user-visible files. The privacy policy is a compact template for explaining a no-server design.

## Sources

- Threads post by @malik_drajat: https://www.threads.com/share/BBNYWzD-tu (around 5 Dec 2026)
- App site: https://arzipku.my.id/ and privacy policy: https://arzipku.my.id/privasi (read 8
  Dec 2026)

Noted 8 Dec 2026.
