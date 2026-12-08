# Neko: a browser or desktop on your server, watched from a phone

Markdown copy of https://vanipy.com/kaji/neko/ . Built with AI assistance (Instinct and others). Not
everything has been reviewed by Irvan.

Kaji / Research · 30 Nov 2026

Neko (m1k1o/neko, "n.eko") is a self-hosted virtual browser or desktop. It runs inside a Docker
container on your server and streams its screen, audio and mouse/keyboard control to any web browser
over WebRTC. The question behind this note: could it let you look inside a server, and check Bidik's
work there, from a phone browser when the laptop is not at hand?

**Proven vs not.** This is a desk review. Neko was not installed or run, and nothing was tested on a
phone. Everything about what Neko is and how to run it comes from its README, its docs site, its
docker-compose file and its GitHub issues, read on 30 Nov 2026 (sources at the bottom). The fit for
Bidik is our own reasoning from those pages, marked as such. Open items are collected under
"Unverified".

## What it is

- **A desktop in a container, streamed.** The container runs a Linux desktop (Xorg and PulseAudio)
  with one application, usually a browser. Neko captures the screen and audio and sends them to
  viewers as WebRTC video and audio. Viewers send mouse and keyboard back. The README's pitch is a
  virtual browser you reach from anywhere, shared by several people at once.
- **Not only a browser.** Images exist for Firefox, Chromium, Google Chrome, Brave, Edge, Vivaldi,
  Opera, Tor Browser and Waterfox, for the Xfce and KDE desktops, and for Remmina (a remote-desktop
  client) and VLC. A separate repo, m1k1o/neko-apps, has more (for example VS Code, OBS, Kodi, Zoom,
  Ghostty, a VNC viewer and one called chrome-remote-debug). Safari is not offered, by design
  (Apple's licence).
- **Project facts (GitHub API, 30 Nov 2026).** Apache-2.0 licence, written in Go, created March
  2020, about 22.7k stars, latest release v3.2.0 (15 Oct 2026), last push 26 Nov 2026.
- **Compared with VNC or noVNC** (the README's own comparison): smoother video because it is WebRTC
  rather than images over WebSockets, built-in audio, and several people able to take turns
  controlling.

## How it works

1. You start the container. It exposes a web UI and signalling on TCP 8080 and a range of UDP ports
   for the media stream.
2. You open `http://server:8080` in a browser and log in. The default setup has two passwords: a
   regular user (`neko`) and an admin (`admin`). Which one you typed decides your role.
3. Your browser and the server set up a WebRTC connection (Neko uses the Pion library). Screen and
   audio flow down. Only the "host" can control the mouse and keyboard, and a user can be given
   watch-only rights.
4. Settings are environment variables, for example `NEKO_DESKTOP_SCREEN=1920x1080@30` for resolution
   and `NEKO_WEBRTC_EPR=52000-52100` for the UDP port range.

## What it takes to run

- **A server with a public IP.** The quick start says to deploy a VPS and lists Hetzner,
  DigitalOcean, Contabo, Linode and Vultr as examples. Sumopod is not mentioned there; whether it
  works is a question for the firewall and IP settings below.
- **Resources.** The docs' recommendation table: 1280x720 at 30 fps with 2 cores and 2 GB RAM is
  "not recommended"; 4 cores and 3 GB is "good"; 6 cores and 4 GB is "recommended". Their reason: it
  runs a full desktop, a browser and a video encoder at once. Chromium-based images need
  `shm_size: 2gb` or they crash (black screen). A CPU image is the focus; the GPU flavours (Intel,
  Nvidia) are marked as less tested.
- **Ports.** TCP 8080 for the UI, plus the UDP range for media (the compose file uses 52000-52100).
  The UDP range must be published without remapping, and `NEKO_WEBRTC_EPR` must match it.
  `NEKO_WEBRTC_NAT1TO1` must be the public IP clients can reach (never 127.0.0.1, except for the
  tunnel case below).
- **Minimal compose, copied in shape from the repo's docker-compose.yaml:**

```yaml
services:
  neko:
    image: "ghcr.io/m1k1o/neko/firefox:latest"
    restart: "unless-stopped"
    shm_size: "2gb"
    ports:
      - "8080:8080"
      - "52000-52100:52000-52100/udp"
    environment:
      NEKO_WEBRTC_EPR: 52000-52100
      NEKO_WEBRTC_NAT1TO1: <your-public-IP>
      NEKO_DESKTOP_SCREEN: 1280x720@30
      NEKO_MEMBER_MULTIUSER_USER_PASSWORD: <not "neko">
      NEKO_MEMBER_MULTIUSER_ADMIN_PASSWORD: <not "admin">
```

- **If UDP is blocked.** The docs describe a TCP fallback (`NEKO_WEBRTC_TCPMUX`, multiplexing media
  over one TCP port) and TURN servers (including a Cloudflare TURN option). Their troubleshooting
  page also shows an SSH-tunnel setup, which needs two forwarded ports.
- **Install path from the docs:** Docker via get.docker.com, the compose plugin,
  `docker compose up -d`.
- **Hardening (our reading).** Anyone who reaches the page and knows a password gets a desktop on
  your server. The defaults are public in the docs, so change both passwords before opening any
  port. The docs say the clipboard button needs HTTPS on a Chromium-based host browser; the
  reverse-proxy and HTTPS page was not read here.

## The phone question

This is the weak spot, so it comes first.

- **Mobile support is a known gap, not a feature.** The tracker has open issues titled "Feature:
  Mobile support" (#251), "Mobile track pad support" (#640) and a report that the on-screen keyboard
  opens and closes unpredictably on mobile (#566). Closed ones show work on the keyboard icon,
  keyboard behaviour and iOS clipboard (#497, #522, #473), so a phone can load and use it, but it is
  not the polished path.
- **A live bug in the latest release.** Issue #719 (open, last updated 27 Oct 2026): on 3.2.0 over
  iOS Safari and on an Android tablet, taps stopped clicking after the first one. A maintainer-side
  commenter could not reproduce it with the stock Vivaldi image, including from a real Android
  phone, and traced the reporter's case to settings (implicit hosting turned on, so later taps were
  sent as touch events). So it may not hit a clean setup, but nobody has tested it for us.
- **What a phone would do well (expectation, untested):** watching. Video and audio are the core of
  the product. Typing commands and precise tapping on a phone screen are the hard part, which fits a
  "look, don't operate" use.
- **For logs and terminal work, Neko is probably heavy.** A phone SSH app or a web terminal would
  likely be lighter than streaming a whole desktop. Not researched here.

## How it could fit Bidik and server work (our reasoning)

Bidik is an Android app that captures pages and screens. Neko streams a Linux desktop. They meet in
three places, with different odds:

1. **See what a server browser sees, from the phone.** Run a Chromium or Firefox Neko container next
   to the things Bidik captures (for example the vanipy.com pages) and watch it from a phone. This
   works with the stock images. It shows how a page renders in that server browser, which is not the
   same as Bidik's in-app WebView on the Samsung A24, so it can't replace Bidik's real captures.
   Whether a screen size close to a phone's (`NEKO_DESKTOP_SCREEN`) gives a useful stand-in is
   untested.
2. **Watch an Android emulator running on the server.** This is the closest match to "check Bidik's
   work". Neko would need an Android emulator (or Waydroid) inside a desktop image, which needs
   hardware virtualisation (KVM) on the VPS. Neko ships no Android image. Two feature requests for
   exactly this, a libvirt/qemu image (#590) and Waydroid support (#631), were closed; the reply on
   #590 reads as not planned. Whether a Sumopod VPS allows KVM, and how an emulator would perform on
   4 cores, is unknown. Bidik already has emulator capture tests, so the emulator side exists; the
   Neko wrapper does not.
3. **Watch server-side tooling.** An Xfce or KDE image gives a terminal, editor or log viewer in the
   browser. Works in principle; poor on a phone screen.

**A cheaper first test (suggestion):** one small VPS, the Firefox or Chromium image, 1280x720,
changed passwords, a UDP range open, opened once from the phone's mobile data and once from Wi-Fi.
That answers the phone questions in under an hour and is the only way to settle #719 for this phone.

## Unverified

- Nothing here was run. No container was started and no phone connected.
- Whether the tap bug (#719) affects a clean 3.2.0 setup on his Samsung phone.
- Whether mobile carriers in Indonesia pass the UDP media range; if not, whether TCPMUX or TURN is
  enough. (Carrier blocking is our guess; the docs only say that blocked UDP is a common cause of a
  black screen.)
- Whether Sumopod's default firewall opens TCP 8080 and the UDP range, and whether its VPS allows
  KVM.
- Resource needs for a desktop plus an emulator (the docs table covers only a browser).
- The reverse-proxy and HTTPS setup (docs page not read), and how the default two-password login
  holds up if the port is exposed.
- Why #631 (Waydroid) was closed; only its title and state were read.

## Sources

- github.com/m1k1o/neko - README (what it is, use cases, comparison with VNC, image list), licence,
  release and activity figures from the GitHub API.
- neko.m1k1o.net/docs/v3/quick-start - resource table, install steps, cloud providers.
- neko.m1k1o.net/docs/v3/installation/docker-images - images, `shm_size` for Chromium, GPU flavours,
  Safari note.
- neko.m1k1o.net/docs/v3/troubleshooting and /configuration/webrtc - UDP port range, NAT1TO1, TCP
  mux, TURN, SSH tunnel.
- neko.m1k1o.net/docs/v3/configuration/authentication and /faq - default two-password login,
  clipboard and HTTPS note.
- github.com/m1k1o/neko-apps - extra application images.
- github.com/m1k1o/neko/issues/719, /251, /640, /566, /590, /631 - mobile problems and Android
  requests, state as of 30 Nov 2026.

Related Kaji notes: [Remote Browser](https://vanipy.com/kaji/remotebrowser/),
[Long-running work on a phone](https://vanipy.com/kaji/long-running-work/).

Desk review, 30 Nov 2026. Not sponsored; no affiliate links.
