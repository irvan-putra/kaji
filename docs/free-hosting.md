<!-- Source note for https://vanipy.com/kaji/free-hosting/ . AI-written (Instinct); not everything reviewed by Irvan. -->

# Free hosting and storage: what the vendor pages say

[Kaji](../) / Research · 8 Dec 2026

Consolidated on 8 Dec 2026 from project research notes in [tindak](https://github.com/irvan-putra/tindak), [tampung](https://github.com/irvan-putra/tampung) and [denyut](https://github.com/irvan-putra/denyut), so the vendor facts live in one place. Vendor pages were read 16-18 Nov 2026 (each fact keeps its date below). Free tiers, limits and prices change without notice; the check date is part of the content. Nothing was signed up for, deployed or tested; no accounts were created. Project decisions stay in the project repos, which keep short notes linking here. Static personal-site hosting, rather than app backends, is in the [Neocities note](https://vanipy.com/kaji/neocities/).

## Always-on VMs and bot hosting

Read 16 Nov 2026. The assumed profile was a small long-running chat bot (IMAP out, SMTP 465/587, small persistent disk, no inbound traffic), about 22.5 MB idle memory in a one-off laptop test.

| Option                      | What the page said                                                                                                                                                                                                                                                                             | Not checked                                                                                                                |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Google Cloud free tier      | "1 non-preemptible e2-micro VM instance per month" in us-west1, us-central1 or us-east1; "30 GB-months standard persistent disk"; the Free Tier has no end date but can change with 30 days' notice. Outbound TCP 587 and 465 are not restricted; port 25 to external destinations is blocked. | Billing-account and card requirements for the free VM, current egress limits in practice, disk persistence across restarts |
| Oracle Cloud Always Free    | Arm A1 "equivalent to 2 OCPUs and 12 GB of memory" for Always Free tenancies. Idle Always Free compute may be reclaimed over a 7-day window. "Out of host capacity" means a temporary lack of Always Free shapes.                                                                              | Card requirement, outbound port rules, current utilization thresholds, whether a quiet bot counts as idle                  |
| Render free web service     | Spins down after 15 minutes without inbound traffic; ephemeral filesystem, no persistent disk; free Postgres databases expire 30 days after creation, with 14 days to upgrade before Render deletes them (rechecked 21 Dec 2026).                                                              | Other Render plan types                                                                                                    |
| PythonAnywhere free account | Internet access goes through a proxy allowlist over HTTP; paid accounts have no such limit.                                                                                                                                                                                                    | Whether any IMAP/SMTP host is on the allowlist                                                                             |
| Fly.io                      | "New organizations use Pay As You Go pricing." Fly stopped selling plans to new customers in October 2024.                                                                                                                                                                                     | Any specific price; free credit for new accounts                                                                           |
| Vercel                      | Outbound SMTP is allowed except port 25.                                                                                                                                                                                                                                                       | Always-on processes: not described on the page, none verified                                                              |

## Cloudflare free plan

Read 16 Nov 2026 from Cloudflare docs. Nothing deployed.

- Workers: 100,000 requests per day, 10 ms CPU per request or cron run, 128 MB memory, 5 Cron
  Triggers per account. CPU time excludes waiting on I/O, so a small CPU limit alone does not rule out services that mostly wait on the network.
- Outbound TCP from Workers through `connect()` with a STARTTLS option.
- Durable Objects have a Hibernation WebSocket API that lets an object sleep while clients stay
  connected; WebSocket message size limit 32 MiB.
- Containers list Free as N/A; they are included in the US$5/month Workers Paid plan.
- Whether a bot holding an outbound mail connection can be kept alive on a Durable Object under Free
  limits was not tested.

## Free databases

Free allowances read 16 Nov 2026 from each provider's official pricing pages. Free tiers change without notice.

|                | Turso                                                                                          | Neon                                                                                                                                | Cloudflare D1                                                                                                   | Firebase Firestore                                                       |
| -------------- | ---------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Free allowance | 5 GB storage, 500M rows read and 10M rows written per month, 3 GB monthly syncs, 100 databases | 1 GB storage per project (20 GB total), 100 CU-hours per project per month, 5 GB transfer per project per month, up to 100 projects | 5 GB storage total, 5M rows read and 100K rows written per day, 10 databases, plus 100K Worker requests per day | 1 GiB storage, 50K reads and 20K writes per day, 10 GiB egress per month |
| When idle      | Idle databases are just stored data                                                            | Sleeps after 5 minutes, wakes on demand; cannot be disabled                                                                         | Scales to zero; no pause                                                                                        | No pause                                                                 |
| Model          | SQLite (libSQL)                                                                                | Postgres                                                                                                                            | SQLite at the edge, behind Workers                                                                              | Document NoSQL                                                           |

Cards: Turso's pricing page says "no credit card required" for the free plan; Firebase's Spark plan says "no payment method needed". Card requirements for Neon and Cloudflare were not rechecked.

|                | Supabase                                                           | MongoDB Atlas M0                          | Upstash Redis                                                | Qdrant Cloud                                         |
| -------------- | ------------------------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------------ | ---------------------------------------------------- |
| Free allowance | 500 MB database, 5 GB egress, 1 GB file storage, 2 active projects | 512 MB, shared RAM and vCPU, free forever | 250 MB, 500K commands per month, 10 GB bandwidth, 1 database | 1 GB RAM, 4 GB disk                                  |
| When idle      | Paused after 1 week without activity                               | No pause                                  | No pause                                                     | Suspended after 1 week unused, deleted after 4 weeks |
| Model          | Postgres with auth and realtime                                    | Document NoSQL                            | Redis cache and queue                                        | Vector search                                        |

Qdrant explicitly states no credit card is needed for a free cluster.

### Which one fits an app like this

Judged 12 Nov 2026 for a local-first Android app whose mini-app cannot reach the network itself:

- **Turso** is the strongest fit. SQLite everywhere matches the local-first core, and embedded replicas sync devices against the same database.
- **Cloudflare D1** works as a small relay, paired with Workers for a sync API, but that API is vendor-specific.
- **Neon** wakes fast enough for occasional widget sync.
- **Firebase Firestore** is the Android-native pick: an offline cache and free FCM push, though server functions need the paid plan.
- **Supabase** is rich but pauses after a week without activity, so an always-on relay cannot sit on it.
- **MongoDB Atlas M0** is durable but tiny; 512 MB suits a small encrypted ops log.
- **Upstash Redis** is a sidecar for rate limiting or queues, never the primary store.
- **Qdrant Cloud** only if semantic search over items is wanted, not a general store.

None of these can be called from inside a mini-app. The [webxdc spec](https://webxdc.org/docs/spec/messenger.html) requires messengers to deny mini-apps all internet access, so every option here is for the native app or a separate relay process, never for code inside the `.xdc`.

## GitHub as storage

Read 16 Nov 2026 from GitHub's own pages.

- GitHub blocks ordinary Git files larger than 100 MiB. Repositories should stay small: ideally
  under 1 GB, under 5 GB strongly recommended. A repository that excessively impacts GitHub's infrastructure can be asked to take corrective action.
- The Acceptable Use Policies cover excessive bandwidth: usage far above similar users can lead to
  throttled file hosting or a limited account.
- API rate limits: 5,000 requests per hour authenticated, 60 unauthenticated, and a secondary limit
  of about 500 content-generating requests per hour.
- Everything in a public repo is world-readable. Ciphertext protects content, not metadata: file
  names, sizes, commit times and history stay visible. Git never forgets: old ciphertext survives in history and forks even after deletion, and rotating a key only protects future commits. Writes need credentials; a token embedded in a public-source app would leak.

Verdict from the research: workable as an encrypted backup and mirror for small files within policy; poor as a live database.

## Append-only backup routes

Read 18 Nov 2026. Append-only means the backup-writing credential cannot erase or replace previous recovery data. It says nothing about the storage administrator, provider, account closure, a failed disk or a physical attacker. A phone holding both upload and server-admin credentials has defeated the separation. A malicious writer can also fill the space, upload garbage snapshots or falsify timestamps, so quotas, retained-byte counts and restore checks are part of the design.

| Option                                | What is free                                                                | Enforced against a compromised writer?                                                                                                               | Admin/account limit                                                                                                                                    |
| ------------------------------------- | --------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| restic + rest-server `--append-only`  | Open-source software on storage you already own                             | Server rejects modification and deletion of existing backup content through that endpoint                                                            | Server admin can still erase it; cleanup credentials must stay separate. Hardware, power and network are not free hosted storage                       |
| Backblaze B2, narrow application key  | First 10 GB storage advertised always free; signup advertises no card       | Omit `deleteFiles`, restrict to one private bucket/prefix; old versions must remain discoverable. Add Object Lock for timed retention                | Master/account credentials are a separate threat                                                                                                       |
| B2 Object Lock, compliance mode       | Lock feature has no extra charge; storage still counts                      | Provider rejects changes/deletion of retained versions before expiry; compliance mode cannot ordinarily be removed or shortened                      | Backblaze's own FAQ says an excessively long mistaken lock may require closing the account; retention is per configured versions, not retroactive      |
| Borg 1.x `borg serve --append-only`   | Open-source software                                                        | Preserves low-level segment history against a restricted client                                                                                      | Delete/prune can still change the visible archive set; later compaction can make deletions permanent                                                   |
| Cloudflare R2 bucket locks            | 10 GB-month Standard storage, 1M Class A and 10M Class B operations monthly | Bucket policy blocks overwrite/delete while enabled, with writer-only credentials separated from bucket config                                       | An administrator with bucket-config access can remove the rules; R2 activation uses a subscription checkout with usage-based billing beyond allowances |
| Oracle Object Storage retention rules | Within the separate object-storage allowance                                | A locked rule is irreversible after a 14-day lock delay; Oracle says not even tenancy admin or support can delete it, and duration can only increase | Account suspension/closure remain separate threats; locked junk consumes the limited free quota                                                        |

B2 details verified 18 Nov 2026 on the current pricing pages: first 10 GB always free, then US$6.95/TB per 30 days billed on byte-hours; egress free up to 3x monthly average stored data, then US$0.01/GB; Class A/B/C API operations free, Class D US$0.004/10,000 after 2,500/day; caps/alerts documentation says unlimited charges can accrue if no caps are set, and an email alert is not an immediate hard stop. Older help pages and third-party tutorials show different historical prices; use the current main price page.

restic documents a subtle attack: a compromised client adds garbage snapshots and manipulates timestamps so a count-based retention policy later removes good snapshots. Its guidance prefers `--keep-within` for append-only cleanup, and even that only protects within the chosen window.

## Oracle Always Free, in detail

Read 18 Nov 2026 from Oracle's own pages.

| Resource                                            | Documented allowance                                                                                                                                                     |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| AMD micro compute                                   | Up to two VM.Standard.E2.1.Micro VMs, each 1 GB RAM and 1/8 OCPU baseline, burstable                                                                                     |
| Arm A1 compute                                      | First 1,500 OCPU-hours and 9,000 GB-hours per month, described as 2 OCPUs and 12 GB RAM total for Always Free. Do not repeat older 4-OCPU/24-GB claims as current fact   |
| Boot + block volumes                                | 200 GB combined in the home region, plus five combined boot/block volume backups. The page inconsistently mentions 47 GB and 50 GB boot-volume minima; plan around 50 GB |
| Outbound data                                       | 10 TB per month                                                                                                                                                          |
| Object storage, post-trial Always-Free-only account | 20 GB combined Standard/Infrequent/Archive and 50,000 API requests per month                                                                                             |
| Autonomous databases and NoSQL                      | Two Always Free Oracle Autonomous AI Databases, and a NoSQL Database with 3 tables of 25 GB each and 133 million reads and writes per month (rechecked 21 Dec 2026)      |

Why it should not be the only recovery copy:

- Idle compute can be reclaimed: an Always Free instance is deemed idle when, over seven days,
  95th-percentile CPU, network and (A1 only) memory utilization all stay below 20%. A quiet backup endpoint may meet the idle criteria precisely because it is efficient. Do not manufacture load to evade this.
- Account inactivity texts conflict: the Free Tier FAQ says accounts idle 30 days or more may be
  treated as abandoned; a promotion-expiry page says free accounts remain active when used within the past 60 days. Treat 30 days as a conservative risk boundary.
- Always Free compute must be in the home region, and out-of-host-capacity errors happen. One free
  account per person.
- The US$300/30-day trial is not the ongoing free allowance; trial-funded resources can be reclaimed
  after the promotion.
- Signup uses card/contact identity verification and can place temporary authorization holds;
  virtual, single-use, prepaid and PIN-only debit cards are excluded. Oracle says the account is not charged unless upgraded.

## Paid price examples

Checked 16 Nov 2026, originally for a limited single-user assistant server. Exchange rates dated 13 Nov 2026: 1 EUR = Rp 20,163.71; 1 USD = Rp 18,245. Hosting only: phone, power, data plan, foreign-exchange fees, domain and Indonesian taxes excluded; tax treatment unverified (Hetzner invoices non-EU countries without VAT; whether Indonesian VAT or self-assessment applies was not verified; Biznet PPN inclusion not verified).

| Option                                                        | Monthly estimate      | Notes                                                                                                           |
| ------------------------------------------------------------- | --------------------- | --------------------------------------------------------------------------------------------------------------- |
| Hetzner CX23 (2 vCPU, 4 GB, 40 GB NVMe, 20 TB traffic)        | about Rp 131,000      | EUR 5.99; worst case with IPv4 at EUR 0.50 is EUR 6.49. Optional backups 20% of server price                    |
| Biznet NEO Lite MS 4.2, Jakarta (2 vCPU, 4 GB, 60 GB)         | Rp 139,000 or more    | List price. Extra disk Rp 1,650/GB/month, snapshots Rp 1,500/GB/month. Shared bandwidth, 600 Mbps international |
| Hetzner CAX41 (16 Arm vCPU, 32 GB, 320 GB), for a small model | Rp 837,000-847,000    | EUR 41.49 plus possible EUR 0.50 IPv4. Model sizing was a guess; speed not measured                             |
| Hetzner GEX45 (24 GB GPU, 64 GB RAM, Helsinki)                | about Rp 4.32 million | EUR 214/month including IPv4, one-time setup EUR 209. First month EUR 423; first 12 months EUR 2,777            |

Hourly cloud GPUs are a surprise-bill risk: they charge by the hour including idle time. For scale, RunPod listed an RTX 4090 at US$0.34-0.89/hour, so a month left on is about Rp 4.5-11.9 million. RunPod describes a 24 GB card as suited to models up to roughly 13 billion parameters, but the real limit depends on quantization and context length.

![Denyut hosting-cost comparison chart in Rupiah millions, checked 16 November 2026.](assets/illustrations/hosting-costs-2026-11-16.png)

_Dated 16 Nov 2026 hosting-only estimate. Rp millions; Indonesian tax and card fees are excluded, as are existing phone, power and data costs. This was priced for a limited single-user assistant setup, not an equivalent general assistant. Prices need rechecking before any decision._

## Big-cloud introductory offers

Read 16 Nov 2026.

- Google Cloud: US$300 credit for new customers, then always-free monthly amounts.
- Microsoft Azure: US$200 credit for 30 days, free monthly amounts of 20+ services for 12 months,
  and 65+ always-free services.
- AWS: new accounts get US$100 in credits plus up to US$100 more earned by exploring services; the
  free plan closes on its own 6 months after opening or when credits run out. The old 12-month free tier no longer applies to new accounts.

## Unverified and not checked

- No candidate was tested end to end: ports, disk persistence, billing and signup requirements were
  not all checked for any one option.
- Card and identity requirements were read from pages, not tried, except where a page states "no
  credit card required".
- All prices and limits are dated snapshots; re-read the vendor page before relying on one.

## Sources

- Google Cloud: [free cloud features](https://docs.cloud.google.com/free/docs/free-cloud-features),
  [sending mail from Compute Engine](https://docs.cloud.google.com/compute/docs/tutorials/sending-mail), [google cloud free tier](https://cloud.google.com/free)
- Oracle:
  [Always Free resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm), [Free Tier FAQ](https://www.oracle.com/cloud/free/), [OCI Free Tier](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm), [promotion expiry](https://docs.oracle.com/en-us/iaas/Content/GSG/Tasks/signingup_topic-What_Happens_When_the_Promotion_Expires.htm), [instance termination](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/terminatinginstance.htm), [Object Storage retention rules](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingretentionrules.htm), [signup tutorial](https://docs.oracle.com/en/learn/cloud_free_tier/)
- Cloudflare: [Workers limits](https://developers.cloudflare.com/workers/platform/limits/),
  [TCP sockets](https://developers.cloudflare.com/workers/runtime-apis/tcp-sockets/), [Durable Objects WebSockets](https://developers.cloudflare.com/durable-objects/best-practices/websockets/) and [limits](https://developers.cloudflare.com/durable-objects/platform/limits/), [Containers pricing](https://developers.cloudflare.com/containers/platform/pricing/), [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/), [R2 bucket locks](https://developers.cloudflare.com/r2/buckets/bucket-locks/), [R2 pricing](https://developers.cloudflare.com/r2/pricing/), [R2 get started](https://developers.cloudflare.com/r2/get-started/)
- Databases: [Turso](https://turso.tech/pricing),
  [Neon](https://neon.com/faqs/free-plan-limits-and-quotas), [Firebase](https://firebase.google.com/pricing), [Supabase](https://supabase.com/pricing), [MongoDB Atlas](https://www.mongodb.com/pricing), [Upstash](https://upstash.com/pricing/redis), [Qdrant](https://qdrant.tech/documentation/cloud/create-cluster/)
- GitHub:
  [large files](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github), [acceptable use](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies), [API rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- Backblaze: [pricing](https://www.backblaze.com/cloud-storage/pricing),
  [service page](https://www.backblaze.com/cloud-storage), [caps and alerts](https://www.backblaze.com/docs/cloud-storage-data-caps-and-alerts), [manage caps](https://www.backblaze.com/docs/cloud-storage-create-and-manage-caps-and-alerts), [application keys](https://www.backblaze.com/docs/cloud-storage-application-keys), [Object Lock](https://www.backblaze.com/docs/en/cloud-storage-object-lock), [cancel B2](https://www.backblaze.com/docs/cloud-storage-delete-or-cancel-a-backblaze-b2-account), [upload API](https://www.backblaze.com/apidocs/b2-upload-file), [create-key](https://www.backblaze.com/apidocs/b2-create-key), [hide-file](https://www.backblaze.com/apidocs/b2-hide-file)
- restic: [rest-server](https://github.com/restic/rest-server),
  [removing snapshots, append-only security](https://restic.readthedocs.io/en/stable/060_forget.html), [rest-server releases](https://github.com/restic/rest-server/releases)
- Borg: [serve flags](https://borgbackup.readthedocs.io/en/stable/usage/serve.html),
  [append-only notes](https://borgbackup.readthedocs.io/en/stable/usage/notes.html)
- Others: [Render free](https://render.com/docs/free),
  [PythonAnywhere allowlist](https://help.pythonanywhere.com/pages/403ForbiddenError/), [Fly.io pricing](https://fly.io/docs/about/pricing/), [Fly.io discontinued plans](https://docs.fly.io/about/discontinued-plans), [Vercel SMTP](https://vercel.com/kb/guide/serverless-functions-and-smtp), [Azure free account](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account), [AWS Free Tier](https://aws.amazon.com/free/)
- Paid examples: [Hetzner cost-optimized](https://www.hetzner.com/cloud/cost-optimized/),
  [Hetzner billing FAQ](https://docs.hetzner.com/cloud/billing/faq/), [Hetzner GEX45](https://www.hetzner.com/dedicated-rootserver/matrix-gpu/), [Hetzner VAT](https://docs.hetzner.com/general/billing-and-account-management/billing-at-hetzner/value-added-tax/), [Biznet NEO Lite](https://kb.biznetgio.com/id_ID/getting-started/getting-started-neo-lite-dan-neo-lite-pro), [Biznet Gio pricelist](https://www.biznetgio.com/pricelist), [RunPod RTX 4090](https://www.runpod.io/gpu-models/rtx-4090), [Indonesian digital tax](https://pajak.go.id/en/digitaltax), [exchange rates 13 Nov 2026](https://api.frankfurter.dev/v1/latest?base=EUR&symbols=IDR)

## Project notes that fed this page

Each project keeps its own decision in its repo:

- [tindak: free hosting for an always-on chat bot](https://github.com/irvan-putra/tindak/blob/main/docs/research/free-hosting-for-an-always-on-chat-bot.md),
  [free storage options](https://github.com/irvan-putra/tindak/blob/main/docs/research/free-storage-options.md), [Cloudflare free plan](https://github.com/irvan-putra/tindak/blob/main/docs/research/cloudflare-free-plan-long-lived-bot.md), [GitHub storage limits](https://github.com/irvan-putra/tindak/blob/main/docs/research/github-storage-limits.md)
- [tampung: gratis append-only backup options](https://github.com/irvan-putra/tampung/blob/main/research/gratis-append-only-backups.md),
  [Oracle Always Free suitability](https://github.com/irvan-putra/tampung/blob/main/research/oracle-always-free-backup.md)
- [denyut: hosting cost estimate](https://github.com/irvan-putra/denyut/blob/main/docs/research/hosting-cost-estimate.md)

Desk notes, 8 Dec 2026, from research dated 16-18 Nov 2026. Not sponsored; no affiliate links.
