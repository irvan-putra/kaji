# FreeLLMAPI: 87 free tiers behind one endpoint

Sources: the repository at commit c26072b (v0.16.78, 19 December 2026): `README.md`, `LICENSE`, `docs/en/architecture/00-high-level-index.md` (limitations and the Terms of Service review), `docs/en/architecture/02-quota-and-cooldown-engine.md`, `docs/en/providers/kado.md`, `server/src/services/catalog-sync.ts`, `server/src/lib/crypto.ts`, `server/src/lib/budget.ts`: plus the project's pricing page, its home page, and the GitHub API for stars, forks and the creation date. Denyut and Daya were read at their own repositories for the closing section. Irvan sent the link on 19 December 2026 with "Kaji this", then asked whether Denyut and Daya could use it.

Page: <https://vanipy.com/kaji/freellmapi/>

## Short version

A self-hosted router that turns 87 providers' free tiers into one OpenAI-compatible endpoint. MIT, 66,982 stars, 10,143 forks on 19 December 2026, created 21 April 2026. Nobody pays per token: the providers' free tiers do. The project earns from a catalog subscription, $19 a year or $49 once, which keeps the model list live; free installs get a monthly snapshot about 303 models behind.

## What it is

Monorepo: server (Node 20+, SQLite), dashboard, CLI (`npx freellmapi setup-claude`), Electron desktop app, Play and App Store apps. 76 provider adapter files under `server/src/providers`. Catalog: 87 providers, 736 model families, 1,313 endpoints (1,137 chat, 29 image, 41 audio, 68 embeddings, 19 transcription, 6 video, 13 decision). Keys stored with AES-256-GCM; Docker image multi-arch, so a Raspberry Pi runs it. `/v1` speaks the OpenAI chat shape with Anthropic and Gemini surfaces beside it, and every response carries `X-Routed-Via`.

## How it stays under the caps

Four sliding windows per provider, model and key: RPM, RPD, TPM, TPD, with Google's day window on midnight Pacific and provider-wide pools for OpenRouter (1,000/day free, 50/day under ten credits), Cloudflare (10,000 neurons/day, capped at 9,000), NVIDIA (40 RPM). In-flight leases close the check-then-act race. Cooldowns ladder 90s, 2m, 10m, 1h, 1 day; `Retry-After` and explicit daily-quota errors override; 402 and 403 bench a key for a day; a probe job clears guessed benches early. Limits are learned from error bodies as well as documentation. Routing is a score over reliability, speed and measured intelligence with a bandit layer per task.

## The money

| What                   | Who pays                               | How much                                                                        |
| ---------------------- | -------------------------------------- | ------------------------------------------------------------------------------- |
| The inference          | The providers, out of their free tiers | $0 to the user                                                                  |
| The router             | The user, on their own machine         | a 2 vCPU, 4 GB server is about Rp131,000/month at Hetzner's November 2026 price |
| The live catalog       | Premium subscribers                    | $19/year or $49 lifetime, Stripe with Link as merchant of record, tax included  |
| One provider's replies | Advertisers, through Kado              | sponsored offers in an opt-in chat model                                        |

The 10.1 billion tokens a month is a sum of catalog budgets, not a measurement: divided by 1,313 endpoints it is about 7.7M tokens per endpoint per month, or about 116M per provider. Where a row has no monthly label the code multiplies its daily cap by 30. Real caps from the code and docs: Groq `gpt-oss-120b` 1,000 requests/day but 8,000 tokens/minute; FreeAI 30,000 tokens/day and 1,000 requests/month (verified 2026-10-11); xKiro 5M tokens/day account-wide.

Premium gets the live signed catalog (Ed25519, pinned key, twice a day); free installs get the monthly snapshot. The only outbound request in the design is that catalog fetch with the licence key as a bearer token; the catalog server never sees prompts, completions or provider keys. The project publishes no usage, revenue or hosting numbers; the site's "1M+ users" and 112-provider, 1,820-model counts are not supported by the README, which says 87 providers and 1,313 endpoints.

## The terms question

The disclaimer: personal experimentation, not production; free tiers are not a stable substrate; swap to a paid API before shipping; the provider's terms still apply through the proxy and the user is responsible. Under it, a provider-by-provider review dated May 2026 covering 13 of the 87 providers: eight likely OK (Groq, Cerebras, Mistral, OpenRouter, Zhipu, Ollama Cloud, OVH, AI Horde), four caution or ambiguous (Google Gemini, NVIDIA NIM, Z.ai, Cloudflare), one avoid (Cohere, whose terms forbid "personal, family or household purposes"). Rules of thumb: one account per provider, no reselling, no sharing the endpoint, don't hammer a free tier as production.

Two of those are architectural: no multi-tenant auth and no billing. One is not: the router holds several keys per provider and picks the one with most headroom, which is the tooling to multiply a cap the review says is one account's. The other 74 providers are unassessed, and the review is a reading of terms, not legal advice.

## Compared with the alternatives

Eight others, each read from its own site or repository on 19 December 2026, not from freellmapi's comparison page.

- **OpenRouter**: account and card for credits; keys on their servers; hosted; free models 20 RPM and 50 requests a day, 1,000 a day once $10 of credits has been bought; credits at provider price with no markup plus a 5.5% fee on card purchases.
- **Requesty**: account, no card; hosted; 200 requests a day on free models; 600+ paid models at provider price plus 5%, same key; EU data residency.
- **LLM Gateway**: account, no card; hosted or self-hosted (AGPLv3 core); $0 plan with 300+ models across 40+ providers, BYOK included, metadata-only logs; credits with a 5% platform fee.
- **Bytez**: account, card only for credits; hosted; open models up to 7B with one concurrent request at $0; credits at provider price plus 2%, expiring four weeks after purchase.
- **freellmpool**: no account for the keyless routes; keys on your machine; local Python tool (CLI, proxy, MCP); 24 providers, 118 routes, with OVHcloud, Kilo Gateway and LLM7 needing no key; MIT.
- **FreeRouter**: account plus your own provider keys; hosted mediation layer over 30+ gateways; no allowance of its own; free during the preview, and the company's other arm is AdsRouter, which sells ads.
- **Ficelle**: no account, no card; keys on your machine; local; free core routes OpenRouter and Nous free models with paid fallback off in code; Pro maintains the wider 13-provider pool, price not published on the pages read; core is BSL 1.1.
- **FreeLLMs** (freellms.net): no account, no key on the community tier; hosted on donated GPU time; four listed open models, rate-limited, no number published; described as free forever. Not to be confused with FreeLLM (Devansh-365/freellm), a self-hosted MIT gateway over ten providers.

Two of the nine answer with nothing at all, freellmpool's keyless routes and FreeLLMs' community tier. Paying has three shapes: a markup on provider price (OpenRouter 5.5% on purchases, Requesty 5%, LLM Gateway 5%), a platform fee with expiring credits (Bytez 2%), or a subscription for the maintained list (freellmapi $19/$49, Ficelle Pro). Two are ad-funded: FreeRouter's AdsRouter and freellmapi's Kado.

## What it would mean for Denyut and Daya

Denyut decided on-device Gemma in November 2026, text-only, no cloud fallback, explicit model download; the hosted route was rejected then because Google's unpaid API terms forbid personal and confidential data. The seam exists (`OpenAICompatibleBackend(base_url, model, api_key_env)`, default `http://localhost:8080/v1`), so pointing it at a router is a config block. But the router is Node and SQLite and does not run on the phone, so every model reply would leave the device, and the free-tier terms would govern his notes and chats. Cost: a server at about Rp131,000/month or his existing credit, plus no SLA. Gain: a much better model than a 1B-3B on a Galaxy A24. Rules, notes and reminders are unaffected: they work offline with no model.

Daya has five routes (deterministic, browser model, in-page WASM SmolLM2-360M at 219 MB, a classifier in front, copy-paste prompt), and generated pages keep everything in the browser. A pooled endpoint would be a sixth route calling `localhost:3001/v1`, needing the same documented local-port exception Daya already wrote about in issue #6. It buys a bigger model and seconds instead of 68 with no download; it costs the offline compose page unless it is opt-in with fallback, plus a router on the machine. Daya is the better fit: the route is one of several, the fallback is the design, and nothing leaves the browser unless he opts in.

## What was not checked

Nothing was installed or run: no router, no provider key, no request. The 10.1 billion is the project's number. The terms table is the repository's reading; the providers' terms were not read for this page. Star and fork counts are the GitHub API at 18:36 WIB on 19 December 2026. Output quality is not judged here.
