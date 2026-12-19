# LowEndTalk and LowEndBox: how the cheap VPS market works

Markdown copy of <https://vanipy.com/kaji/lowendtalk-lowendbox/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Low-end hosting · 19 Dec 2026. Irvan asked for a page on lowendtalk.com and lowendbox.com. What the two sites are, how their offers are built and priced, what to check before paying, how the cheap end fails, and what it means for the small always-on box he keeps deferring. Public pages only; no provider was contacted, nothing was bought or benchmarked.

## What the two sites are

- LowEndBox: a deals blog, publishing cheap hosting offers since 2008. Providers submit offers free; editors choose what to publish; one published offer per provider every 30 days. Posts carry a provider blurb, specs, price, coupon, location, test IP, looking glass and order link, plus reader comments.
- LowEndTalk: the companion forum, started around 2010 by its own glossary's count. Reviews, troubleshooting, offers, requests and industry talk. Offer threads require a $100 per 6 months Patron Provider tag, one per brand every 14 days.
- ServerVerify: a public benchmark database from the same owner.
- Owner of all three: Jon Biloh through WNY IT Services, Inc. The About page claims 6 million monthly pageviews, 2 million forum posts, 8,000 offers and 1,200 providers, which are the site's own figures.

## How offers are built

- Required: CPU, memory, storage, bandwidth, port, virtualization, datacenter, test IP or looking glass; currency; price per plan; total per billing period; recurring price after discounts; the real price in the thread title.
- Ceilings: LowEndTalk VPS/VDS offers at $10/month recurring or less; LowEndBox unmanaged VPS at $10, shared at $7, reseller at $12, dedicated at $200, GPU at $300 per month.
- Term limits: providers under a year old may sell at most quarterly; older providers at most three years.
- Frequency: one offer per brand every 14 days on LowEndTalk, every 30 days on LowEndBox.
- LowEndBox refuses lifetime offers in general, "limited stock" except unusual cases, IPv6 smaller than /64, and non-disparagement clauses in terms of service.
- Giveaways and "double your bandwidth for a review" are thread-bumping mechanics by the community's own glossary.

## Prices, November 2026 lists, rupiah at Rp18,404.5/USD (18 Dec 2026 reference rate)

- CloudServer 1 vCPU/1GB/20GB/1TB: $10.00/year, about Rp 184,000.
- DediRock 1 vCPU/768MB/10GB/1TB: $10.18/year.
- RackNerd 1 vCPU/768MB/10GB/1TB: $10.28/year, listed out of stock.
- Server Host 1 vCPU/1GB/15GB/unmetered: $11.00/year.
- RackNerd 1 vCPU/1.5GB/30GB/3TB: $16.88/year.
- RackNerd 2 vCPU/2GB/25GB/4TB: $20.98/year.
- Server Host 1 vCPU/2GB/30GB: $21.88/year.
- CloudServer 1 vCPU/2GB/50GB/5TB: $23.88/year.
- Skrime 1GB in the Netherlands: €0.99/month IPv6-only, €1.49 with IPv4 (March 2026 post).
- NAT VPS at $5.50/year: shared IPv4 through port mapping (LowEndTalk offer thread, December 2026).
- Context: the community calls anything up to $7/month a low end box. Hetzner's cost-optimized cloud starts at €5.99/month excluding VAT, roughly a year of a $12 box per month.

## Before paying

Terms and acceptable use, recurring versus first-term price, who runs the provider and for how long (company registration plus WHOIS), a forum search for the name read from the last pages, the test IP pinged from Jakarta, what is included (dedicated or NAT IPv4, /64 IPv6, port 25, snapshots, rDNS, custom ISO, console), a ServerVerify or YABS benchmark, a payment method with a dispute window (PayPal 180 days, card chargeback, crypto neither), and a prepay small enough to lose.

## Failure modes

- "Deadpool" is the community's word for a provider that dies. LowEndBox's March 2026 retrospective reads DediPath (2023, under 24 hours' notice, a large provider), NexusBytes (a one-man band, illness, servers offline), MyW (lifetime deals on thin margins, one member down $4,100 across two providers) and DataIdeas (2025, notice given, prepaid customers refunded) as the counter-example.
- Its own count: 25 of 569 offers over two years came from providers that later deadpooled, 4.4%, or 2.8% without DediPath. LowEndBox's study of its own archive, not an independent audit.
- The pattern: aggressive launch, slipping support, silence on the forum, then a short-notice email or servers off. The warning is usually a LowEndTalk thread weeks before.
- Losses: data if the backup sits on the same provider, the prepaid term, and card details left behind. The retrospective repeats a rumour that DediPath's customer database was for sale, labelled a rumour.
- Support is what the price removes: a $12 year cannot fund an hour of ticket time.

## The box this was written for

- Two jobs: Monika (uptime monitor, outbound only, 512MB is enough) and the demo backend (Node plus a DeltaChat core, payment callbacks, 1 to 2GB with a volume and an offsite dump).
- Options: Oracle Always Free (up to 4 Arm cores and 24GB RAM, 200GB block storage, two AMD micro VMs, no SLA, one account per person), a $12 to $20 a year 1GB box (Rp 220,000 to Rp 370,000), or the prepaid platform already in use until its credit ends.
- Reading: monitor first on a cheap box, because a dead monitor costs a checker and no data, and it tests the provider before anything important lives there. Move the backend only with an offsite dump and the existing rebuild runbook, a year at a time. Oracle remains the right answer for the backend if the signup is acceptable.
- Test either way: rebuildable from the repo in an hour, data restorable from somewhere the provider cannot reach.

## What could not be checked

No server bought, no provider contacted, no test run. LowEnd Score stars have no published method. The 4.4% figure is LowEndBox's own. Prices and stock are from November 2026 lists and one March 2026 post. Indonesian card and PayPal acceptance per provider was not tested. Latency figures are estimates. Oracle region capacity and signup requirements from Indonesia were not checked.

## Source URLs

- <https://lowendbox.com/about/>
- <https://lowendbox.com/submit-an-offer/>
- <https://lowendtalk.com/discussion/153228/lowendtalk-selling-rules-updated-august-2026>
- <https://lowendbox.com/blog/1-vps-1-usd-vps-per-month/>
- <https://lowendbox.com/blog/2-usd-vps-cheap-vps-under-2-month/>
- <https://lowendbox.com/blog/awesome-deals-in-the-netherlands-from-skrime-e0-99-month-gets-you-a-1gb-vps/>
- <https://lowendtalk.com/categories/offers>
- <https://lowendtalk.com/categories/requests>
- <https://lowendbox.com/blog/deep-lore-on-the-leb-provider-graveyard-lessons-from-every-major-deadpool-of-the-last-few-years/>
- <https://www.datacenterdynamics.com/en/news/us-hosting-firm-dedipath-abruptly-ceases-operations-with-less-than-24-hours-notice-to-customers/>
- <https://lowendbox.com/blog/before-you-click-buy-on-that-hosting-deal-read-this-checklist-and-avoid-the-1-mistake-people-make/>
- <https://lowendbox.com/blog/when-consider-a-provider-be-alert-to-these-six-red-flags-on-their-web-site/>
- <https://lowendbox.com/blog/lowendlore-a-community-glossary-for-the-confused/>
- <https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm>
- <https://www.oracle.com/cloud/free/faq/>
- <https://www.hetzner.com/cloud/>
- <https://databoks.katadata.co.id/en/market/statistics/32ec67c22c32882/rupiah-exchange-rate-strengthens-to-idr-184045-per-us-dollar-friday-18-december-2026>
