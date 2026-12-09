# 16 Million Web Servers on One CPU Core: a Better Stack video, summarized

Source: Better Stack video "16 Million Web Servers on Just ONE CPU Core" (3 Dec 2026), <https://www.youtube.com/watch?v=ay189tfIR5c>. Read as its transcript on 6 Dec 2026. Shared by Irvan as a Gemini summary with six diagrams.

Page: <https://vanipy.com/kaji/16m-servers/>

## Short version

The developer fixed three limits in turn: ports (IPv6 AnyIP), process memory (one process, 16-byte guests), and the Linux kernel (user-space TCP/IP with smoltcp, DPDK or AF_XDP).

## What the video says

- Goal: 15 million web servers on one CPU core and 10 GB RAM; it reached 16 million.
- Baseline: a minimal C server (listen, accept, read, reply), about 65,000 requests per second.
- Wall 1, ports: a port is 16 bits. AnyIP routes a whole IPv6 /64 (about 18 quintillion addresses)
  so each server has its own IP. IPv4 would cost about $250 million.
- Wall 2, memory: about 1.5 MB per process, about 20 TB for 15 million. Instead, guests in one
  process with a tiny scheduler, 16 bytes of state each, about 220 MB total.
- Wall 3, kernel: about 3,300 bytes per socket; the kernel stack ran out of RAM at about 2.5 million
  servers. Skipped it with smoltcp plus DPDK and AF_XDP: 620 bytes per idle server, 16 million servers, DPDK fastest, AF_XDP close behind.
- Takeaway: when you hit a wall, you are usually working at the wrong layer.

## Unverified

- Nothing was run. All numbers are the video's claims.
- The six diagrams are Gemini-generated, not video frames, and add details the narration does not
  state (28,232 port figure, struct fields, a "kapteko.com" source label).
- The original blog post and code were not opened.
