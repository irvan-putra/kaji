# Frozen trust: the eMudhra CA keys, and which devices escaped

Markdown copy of <https://vanipy.com/kaji/emudhra-trust-stores/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 18 Dec 2026

Eight intermediate certificate authorities from eMudhra had private keys small enough to guess, and anyone could recover them from the public certificates. Browsers blocked the certificates within hours. What was left was every client that trusts a bundle on disk and checks neither revocation nor Certificate Transparency, which includes most of the devices nobody can easily update. This note sets out what the keys were, which clients and device classes were exposed, why a microcontroller is usually not, the one SDK case where the careful choice made it worse, the pinning trade-off a device team can act on, and what a trust store that survives the next incident looks like. **Checked 18 Dec 2026.**

**Proven vs not.** Read for this note: Daniel Mangum's post of 21 October; Safeguard's device-class post of 22 October; Scott Helme's write-up of 20 October; FairSSL's article of 21 October; Mozilla's bug 2083449, including its timeline and the eight certificate hashes; Google's Chrome security post of 20 October; eMudhra's own incident page; Cloudflare's incident post; and Dennis Jackson's tracking site with the chain files it publishes. Also read directly today: ESP-IDF's certificate bundle at five 2026 revisions and on four release branches, its deprecated bundle and its common-authority list, and Zephyr's `http_get` sample. Every count below is from the file that was read. The expiry dates come from the certificates in the tracking site's chain files, opened with `openssl`, not from a summary. Not done: nothing was built, flashed or tested; no device was put on a network; no certificate was forged; the test hosts were not queried; no trust store on any machine here was changed.

## What happened, and why the keys were recoverable

Eight intermediate CA certificates from eMudhra, an Indian certificate authority, were created in April 2025 with private keys that were not random. Six are TLS issuing CAs, in DV, OV and EV flavours with two generations each, and two are code-signing CAs. All eight were also cross-signed by Sectigo's `AAA Certificate Services` root in May 2025, so the same weak key can be reached by two different paths to trust.

A P-384 private key is meant to be a random 384-bit number, which is about 10¹¹⁵ possibilities. eMudhra's keys were 47 bytes of zeroes followed by one byte. Helme recovered all eight from the public certificates on a laptop in under a second by trying 1, 2, 3 upwards, at most 255 steps, and printed the values.

| Intermediate       | Type         | d   |
| ------------------ | ------------ | --- |
| EM DV TLS CA - G3B | TLS          | 156 |
| EM DV TLS CA - G3C | TLS          | 230 |
| EM EV TLS CA - G3B | TLS          | 115 |
| EM EV TLS CA - G3C | TLS          | 56  |
| EM OV TLS CA - G3B | TLS          | 155 |
| EM OV TLS CA - G3C | TLS          | 4   |
| EM OV CS CA - G3B  | code signing | 66  |
| EM OV CS CA - G3C  | code signing | 237 |

The part worth stopping on is that nothing about these certificates looked wrong. A public key derived from d = 4 is a valid point on the curve, and the encoding, the curve and every structural check pass. There was no way to find out except to try.

eMudhra's own account, from its statement of 26 October: a script error during key generation left a second, weak key pair on the HSM, the names were similar, and the wrong keys went into the certificate request. The statement says it plainly: "A script error resulted in issuing CA's with weak keys." They revoked the eight certificates within 14 hours of confirming the issue, say no publicly trusted end-entity certificates were issued under them, and appointed KPMG as an independent reviewer. They have also stopped selling publicly trusted TLS certificates and are moving roughly 30,800 certificates, most of them in one US university federation, to other providers.

| Time, UTC      | Event                                                                                                       |
| -------------- | ----------------------------------------------------------------------------------------------------------- |
| 17 Oct, 18:05  | A researcher sends the report and per-key signed attestations to Apple, Chrome, Microsoft, Mozilla, eMudhra |
| 17 Oct, 19:45  | Chrome lands a CRLSet update blocking the SPKI hashes of the eight intermediates                            |
| 17 Oct, 20:08  | Mozilla acknowledges; 21:48 Mozilla recovers the keys independently, 22:59 OneCRL is complete               |
| 18 Oct, 09:38  | eMudhra marks the eight certificates revoked with reason `caCompromise`                                     |
| 19 Oct, ~17:00 | Cloudflare becomes aware and starts patching its own clients                                                |
| 20 Oct         | Microsoft platforms block them; Mozilla and Chrome publish the incident                                     |
| 21 Oct, 00:20  | FairSSL's test: Edge on Windows 11 still accepts a chain through the compromised intermediates              |
| 27 Oct         | The root, `emSign ECC Root CA - G3`, is removed from the Chrome Root Store                                  |
| 16 Nov, 30 Nov | The G1 hierarchy's own phase-out dates for Chrome and Mozilla, then Apple                                   |

Two mechanisms limited the damage, and neither of them reaches every client. Revocation is a list the client has to fetch and act on. Certificate Transparency is a log the client has to enforce, and enforcement is the only thing that stopped the 17 months of exposure from being an unknown number of forgeries: no TLS certificate chaining to those six intermediates had been logged before Chrome's block, so CT-enforcing clients could not have been attacked. That is a statement about the past. CT detects mis-issuance afterwards, it does not prevent it, and it does not check who owns a domain, so a forged certificate can be logged now and accepted by a client that does not enforce the log.

## Who was exposed, by device class

The question is never "is this device vulnerable to eMudhra". It is "what is in this device's trust store, and who put it there, and can it change". Everything else follows from that.

| Client class                                   | What it trusts                                   | What the sources say happened                                                                              |
| ---------------------------------------------- | ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| Browsers, updated                              | Its own root store, plus CT and quick revocation | Blocked within hours; the six TLS intermediates were blocked before any forged certificate could be logged |
| Edge on Windows 11, before its update          | The same chain                                   | Accepted the test chain at 00:20 on 21 October, blocked by that evening                                    |
| Linux, Windows and macOS trust stores          | The distribution's `ca-certificates` package     | Exposed until the package updates                                                                          |
| Language runtimes, CLI tools, package managers | A bundle on disk, no revocation, no CT           | Helme's forged `api.stripe.com` certificate was accepted by curl, Python and Node                          |
| git over HTTPS                                 | A bundle on disk                                 | The tracking site's git test: if git lists a commit, your clones can be intercepted                        |
| Windows code signing                           | The eMudhra code-signing root directly           | Malware signed by the two CS intermediates looks signed to anything that skips revocation                  |
| Electron apps (Slack, Discord and the like)    | The Electron version they were built against     | Only fixed once the app is rebuilt on a patched Electron                                                   |
| macOS developer tools                          | A separate trust path                            | Fixed in macOS 27.2.1, 26.7.3 and 15.8.3                                                                   |
| Linux-class IoT: gateways, routers, Pi-class   | The distribution's `ca-certificates` package     | Likely exposed until the package is updated, and many never are                                            |
| MCU firmware pinned to one or two roots        | The roots the firmware was built with            | Not exposed unless one of those roots is `emSign ECC Root CA - G3` or the Sectigo AAA root                 |
| MCU firmware built with a full Mozilla bundle  | Mozilla's list as of the SDK's bundle date       | Exposed if the bundle carried `emSign ECC Root CA - G3`, which depends on the date                         |
| Devices that cannot or will not update         | Whatever shipped at manufacture                  | Exposed until the certificates expire                                                                      |

Helme's demonstration is the one to keep, because it is not a scan result: he made a certificate for `api.stripe.com` under one of the compromised intermediates and pointed it at a local server. With default settings, curl printed `SSL certificate verify ok`, Python completed the handshake and Node said `authorized: true`, on every Linux and macOS machine he tried. Windows' CryptoAPI accepted the chain unless revocation checking was switched on, and even then only one of the two cross-sign routes came back as revoked.

That leaves the question of how long a frozen device stays exposed, and the answer is in the chain the device would be asked to accept. Opening the tracking site's chain files gives three different dates, and they are three different chains rather than three opinions.

| Path the device accepts                                                                           | The certificate that expires first | Expires          |
| ------------------------------------------------------------------------------------------------- | ---------------------------------- | ---------------- |
| leaf → intermediate, cross-signed by Sectigo's AAA root                                           | `AAA Certificate Services`         | 31 December 2028 |
| leaf → intermediate → `emSign Root TLS CA - G3`, itself signed by `emSign ECC Root CA - G3`       | that cross-signed root certificate | 9 July 2039      |
| leaf → intermediate, for a client that trusts `emSign Root TLS CA - G3` directly, as Windows does | `emSign Root TLS CA - G3`          | 28 April 2040    |

The root itself, `emSign ECC Root CA - G3`, expires on 18 February 2043, read from the copy in ESP-IDF's August bundle, but it never appears in a served chain as an end entity, which is why the practical dates are the three above. This is the "frozen until 2039" that Helme and Russ Cox are talking about: not a policy failure but a certificate expiry, thirteen years out, on a device that has no way to change its list.

## The devices that did the careful thing are the exposed ones

Mangum's argument for why most microcontrollers escaped is about size, and it is worth restating precisely because the exception is the interesting part.

A microcontroller often has less than a megabyte of non-volatile storage, so its firmware carries only the certificates it needs for the service it talks to. Nobody maintains the list for the developer: on bare metal or an RTOS there is no OS vendor adding and removing roots. One root is the common case. And a bigger trust store costs more than storage: every extra algorithm, curve and hash adds code size, and longer chains need bigger buffers. The sample he uses is Zephyr's `http_get`, and it is in the tree exactly as described: `ca_certificate.h` carries one comment, "GlobalSign Root CA - R1 for `https://google.com`", and one DER file.

So a device that trusts only GlobalSign's R1 never accepts an eMudhra chain at all, and the incident passes it by. The same is true of a device that pins its own manufacturer's certificate or its own cloud's CA.

The exception is an SDK that ships a public root list for convenience, and ESP-IDF is the documented case. Its full bundle is generated from Mozilla's root store, and `CONFIG_MBEDTLS_DEFAULT_CERTIFICATE_BUNDLE` chooses between that full list and a shorter "common" list of about 35 authorities. Safeguard read the master bundle on 22 October and found `emSign ECC Root CA - G3` in it, with the file's header naming Mozilla's data of 13 August 2026. That reading is right about the bundle it describes, and the file has moved since, so the date in the header is the thing to look at rather than the branch name.

| ESP-IDF bundle, read 18 Dec 2026        | Mozilla data in the header  | Certificates | `emSign ECC Root CA - G3` |
| --------------------------------------- | --------------------------- | ------------ | ------------------------- |
| regeneration of 2 April 2026            | 11 February 2026            | 145          | present                   |
| regeneration of 15 May 2026             | 14 May 2026                 | 121          | present                   |
| regeneration of 17 July 2026            | 16 July 2026                | 119          | present                   |
| regeneration of 14 August 2026          | 13 August 2026              | 121          | present                   |
| regeneration of 21 October 2026         | 20 October 2026             | 118          | gone                      |
| master, regeneration of 4 December 2026 | 3 December 2026             | 113          | gone                      |
| release branches v5.3, v5.4, v5.5, v6.0 | March 2024 to December 2025 | 141 to 147   | never present             |

Three things follow. First, exposure is a property of the bundle date compiled into the image, not of the chip family: an ESP32 built from a bundle regenerated between roughly February and October 2026 carries the root, and one built from the December 2025 or earlier lists never had it. Second, the 21 October regeneration that dropped the root is one of a series of roughly monthly updates, so an SDK being current is not the same as a product being current. Third, the bundle is embedded in the application, so the newer list arrives only when the application is updated over the air.

The Sectigo cross-sign is the other half, and Safeguard could not settle it from the files it read. In the files read here it is not there: neither the full bundle at any of the five 2026 dates nor the common-authority CSV names `AAA Certificate Services` or `Comodo AAA Services root`. So an ESP-IDF build with the full bundle carried one path to the weak keys, through the G3 root, and not the other. That is a statement about these files on this date, and the common list is matched by name against the full bundle, so a custom or older bundle can differ.

## What each embedded stack does with roots

None of the general-purpose embedded TLS libraries ships a public root bundle. That is the structural reason Mangum is right about most MCUs, and it is visible in each stack's own documentation.

| Stack          | Where trusted roots come from                                                                                                        | Revocation, per the documentation read                    | Narrower option                                                                                     |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| Mbed TLS       | The application parses certificates and passes them to `mbedtls_ssl_conf_ca_chain()`; the tutorial tells you to supply your own list | An optional CRL list can be passed alongside the CA chain | Ship only the roots your endpoints use; `mbedtls_ssl_conf_ca_cb()` supplies them through a callback |
| ESP-IDF bundle | Generated from Mozilla's NSS root store; full list or common list                                                                    | Not described for the bundle                              | The common list, a custom bundle path, or no bundle and a single CA                                 |
| wolfSSL        | `wolfSSL_CTX_load_verify_locations()` from files, or `wolfSSL_CTX_load_verify_buffer()` without a filesystem                         | The manual chapter read does not cover CRL or OCSP        | `wolfSSL_CTX_trust_peer_cert()` and its buffer variant                                              |
| BearSSL        | A configurable set of trust anchors, each a name and a public key                                                                    | The minimal X.509 engine does not handle revocation       | Trust one key for one endpoint                                                                      |
| Zephyr         | `tls_credential_add()` registers a CA certificate under a security tag                                                               | Not covered on the credentials page                       | Register only the CA for your endpoint                                                              |

The last column of that table is the whole argument. On a device there is rarely a CRL fetcher, so eMudhra revoking eight certificates changes nothing on it. The only thing that changes a device's trust store is a new firmware image, which makes the update path part of the security boundary rather than an operational detail.

## The pinning trade-off, which is the part you can act on

"Pinning" covers five different decisions, and they behave differently in an incident like this one.

| What you pin                              | Exposure to this incident                                         | Main risk                                                     |
| ----------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------- |
| A full public root bundle, no pinning     | Exposed if the bundle carries the G3 root or the Sectigo AAA root | Inherits every CA failure in the bundle                       |
| One or two specific roots                 | Exposed only if you chose one of those two                        | Breaks when your service moves to another CA                  |
| An intermediate                           | Not exposed unless you pinned an eMudhra intermediate             | Intermediates rotate more often than roots                    |
| A leaf certificate or its public key      | Not exposed                                                       | Breaks on every renewal unless the key is reused              |
| A whole-certificate hash, issuer included | Not exposed                                                       | Breaks when the same key is cross-signed under another issuer |

AWS's IoT Core documentation is the useful real-world reference here, because it is a vendor telling device teams to do the thing that is inconvenient. It recommends installing all of the supported Amazon root certificates on a device, warns against pinning by hashing the whole certificate because its endpoints' certificates are cross-signed by Starfield and carry a different issuer name, and tells developers to make sure they can update root certificates on every device. That is a full bundle plus an update path, which is the opposite of the narrow pin, and both of them are defensible as long as the update path exists.

## Verification sits lower than the SDK

Cloudflare's incident post has the sentence that generalises this beyond certificates: "For developers, look beneath the SDK. An API client may delegate certificate verification to an HTTP library, a language runtime, the operating system, or a custom trust configuration. Updating the SDK alone may not change the underlying policy."

On a server that means the language runtime, the base image and the application's own bundle are three separate places to fix, which is why Cloudflare's remediation ran through shared trust stores and base images as well as its own products. On a device the same sentence points at a harder layer: the TLS library the product chose, a modem module's own firmware, or a root file in a read-only partition that no OTA update can write.

Cloudflare adds a second warning that applies to any check anyone runs: a test result applies to the verification path that was tested, not to every application on the machine, and a browser test that passes proves nothing about a background service with a different verifier. The same is true of a device fleet. Testing one product from a family tells you about that product's trust store.

## What holds, and the failure mode that does not

The pattern that survives is small and boring: a small set of roots for the endpoints you actually talk to, a second root from a different CA so that one CA's failure is not fatal, and a tested way to change both. That is what the narrow-trust MCU already has, minus the update path, and it is what a full bundle lacks, which is the change discipline.

Three things decide whether a device class turns this into a field problem.

Firmware signing is the first. If images are signed with your own key and verified on the device before install, a forged TLS certificate for the update server is not enough to install code: the attacker can block or replay an update, but not substitute an image. If the device trusts whatever the update server sends over TLS, the trust store is the only defence left, and that device class belongs at the top of the list.

The order of the fix is the second. Confirm that your own update and cloud endpoints do not chain to the roots you are about to remove, because a firmware update that drops a root its own provisioning server uses strands the fleet on the old image. Then rebuild with a refreshed or reduced bundle, roll out in stages, and watch connection error rates: a spike usually means some endpoint still needs a root you took away.

Network controls are the third, and they are what remains when there is no update path at all: restrict outbound traffic to the endpoints the device needs, control fleet DNS where you can, and set a replacement date. That narrows who can get in the middle without fixing the trust store, which is an admission rather than a fix.

The failure mode is the one Russ Cox named and Helme repeated: a box that cannot or does not update stays trivially interceptable until the certificate expires. For this incident that is 2039 on the G3 path. For the next CA migration it is whatever the next expiry date happens to be, which is why "narrow trust" on its own is half a design.

## How to check a fleet you cannot apt upgrade

Do it per device class, not per device, and record one decision for each: not affected, next release, urgent, or cannot update.

1. List the classes by TLS stack and trust source: the TLS library, the SDK version, and where the roots come from. An embedded byte array, an SDK bundle, a file on a Linux filesystem and a modem module are four different answers.
2. Search the source for the two names, because searching for "eMudhra" finds nothing: certificates use the emSign brand. The names to search for are `emSign ECC Root CA - G3` and, for the cross-sign path, `AAA Certificate Services` or `Comodo AAA Services root`.
3. For an ESP-IDF product, check which bundle was selected and when it was generated: `grep -E "CONFIG_MBEDTLS_(CERTIFICATE_BUNDLE|DEFAULT_CERTIFICATE_BUNDLE|CUSTOM_CERTIFICATE_BUNDLE)" sdkconfig`, then read the date in the header of the bundle the image actually embedded.
4. With no source, search the shipped image. Subject names sit in readable text inside DER, so `strings -n 8 firmware.bin | grep -i -e emsign -e "AAA Certificate Services"` usually finds them. A miss is not proof, because a compressed or encrypted image hides them.
5. Test a lab unit against the tracking site's hosts, including one chain through the Sectigo cross-sign and one whose leaf was never logged to CT. A certificate error is the result you want. Never ship a build with a test hostname in it.
6. Check what your own endpoints present before you remove anything: `openssl s_client -showcerts -verify 5 -connect ota.example.com:443 -servername ota.example.com </dev/null`.

The tracking site also publishes an offline route that is better than a live request when you have a bundle in hand: `openssl verify -show_chain -CAfile bundle.pem -untrusted chain.pem chain.pem`, where "OK" means the store still trusts the compromised intermediate and an error naming the issuer means trust is gone. It notes, correctly, that `openssl verify` does not check revocation unless asked.

## Unverified, and what would settle it

- Whether anyone used the keys against clients that check neither revocation nor CT. Mozilla's position is that it does not know, and nothing in these sources establishes either answer.
- Whether Espressif published an advisory. The bundle regeneration of 21 October is a routine-looking commit, not an advisory, and no Espressif statement was found.
- Whether the common-authority list's absence of the AAA root holds for every SDK version. Only the current CSV and the bundles listed above were read.
- Whether any particular product selected the full bundle, the common list or a single CA. That is per product, and it decides the exposure entirely.
- What a given fleet's error rates look like when a root is removed. Nothing here was deployed.
- The expiry dates are read from the certificates in the tracking site's chain files, captured on 20 and 22 October 2026. They are properties of those certificates, and a re-issued chain would carry different ones.

## Sources

- Daniel Mangum, [Your MCU Likely Escaped the eMudhra Intermediate CA Compromise](https://danielmangum.com/posts/mcu-emudhra-intermediate-ca-compromise/), 21 October 2026.
- Safeguard, [eMudhra and Embedded Devices: MCU Trust Stores, Pinning and Firmware](https://safeguard.sh/resources/blog/emudhra-embedded-devices-mcu-trust-stores), 22 October 2026.
- Scott Helme, [Eight Bits of Trust; eMudhra's CA keys cracked in milliseconds](https://scotthelme.co.uk/eight-bits-of-trust-emudhras-ca-keys-cracked-in-milliseconds/), 20 October 2026.
- FairSSL, [eMudhra's CA key was the number 4](https://www.fairssl.dk/en/articles/emudhra-ca-noegler-knaekket/), 21 October 2026.
- Mozilla, [bug 2083449, eMudhra: Private key compromise of Intermediate Certificates](https://bugzilla.mozilla.org/show_bug.cgi?id=2083449).
- Google, [Protecting Chrome and Android Users from Compromised eMudhra Intermediate CA Certificates](https://blog.google/security/protecting-chrome-and-android-users-from-compromised-emudhra-intermediate-ca-certificates/), 20 October 2026.
- eMudhra, [Statement on Recent Certificate Security Incident](https://emudhra.com/en/post/certificate-security-incident), updated 5 November 2026.
- Cloudflare, [8 eMudhra certificates are compromised. Here's what you need to know](https://blog.cloudflare.com/emudhra-certificate-compromise/), 20 October 2026.
- Dennis Jackson, [eMudhra Intermediate CA Compromise](https://emudhra.we-have-a-problem.com/) tracking site, including its [chain files](https://emudhra.we-have-a-problem.com/chains.zip).
- ESP-IDF, [`cacrt_all.pem`](https://github.com/espressif/esp-idf/blob/master/components/mbedtls/esp_crt_bundle/cacrt_all.pem), [`cacrt_deprecated.pem`](https://github.com/espressif/esp-idf/blob/master/components/mbedtls/esp_crt_bundle/cacrt_deprecated.pem) and [`cmn_crt_authorities.csv`](https://github.com/espressif/esp-idf/blob/master/components/mbedtls/esp_crt_bundle/cmn_crt_authorities.csv), read at the revisions listed above.
- Zephyr, [`samples/net/sockets/http_get`](https://github.com/zephyrproject-rtos/zephyr/tree/main/samples/net/sockets/http_get).
- AWS, [IoT Core server authentication certificates](https://docs.aws.amazon.com/iot/latest/developerguide/server-authentication.html).
