# kaji

Research notes from building personal software, written up so they are useful beyond the project they started in.

Each note states when its facts were checked, links the official pages it relied on, and separates what is verified from what is still a proposal. Free tiers, platform rules and fees change without notice, so treat the check dates as part of the content.

## What is in this repository

- `docs/`: the source notes in Markdown, for the pages that have one. Some notes never became a page; some pages have no source note.
- `site/`: the published pages, one directory each, served at <https://vanipy.com/kaji/>. `site/apk/`, `site/web/` and `site/honesty/` are generated from `gallery/*.json`.
- `gallery/` and `tools/`: the JSON behind those generated pages, and the scripts that build them, check section permalinks and sync app cards from releases.
- `examples/`: standalone source examples that belong to no project. One conflict-resolution concept today; its screens are invented, not built UI.

Pages that belong to a project live in that project's own repo: the recipe boxes and the Indomie card are in [masak](https://vanipy.com/masak/), and the archived Tumbuh workshop landing-page draft is in [tumbuh](https://vanipy.com/tumbuh/first-page-draft/), where its signup controls stay disabled.

## Checks

`npm ci` installs the Node tools, `pip install -r requirements-dev.txt` the Python ones, and `npm run format`, `lint`, `html`, `css`, `markdown`, `python`, `yaml` and `permalinks` run them. CI runs all of them in **Code checks**; **Check section permalinks** rebuilds the generated pages and fails if the committed ones are stale, then confirms every section heading carries its copy-permalink button; **sync cards from releases** refreshes the app cards every six hours and deploys.

## Research index illustration

![An open blank notebook with blank index cards and tags on a desk.](docs/assets/illustrations/research-index-notebook.jpg)

_Generated illustration for the public research index, not a research record._

This repo also includes illustrations alongside the Android-update, application-ID, zero-cash, and conflict-resolution research notes. They are explicitly labeled as illustrations, not product screenshots or measured evidence.

## Notes

- [Cash and time: two break-evens, one hypothetical download](https://vanipy.com/kaji/economics-synthetic/) -
  the zero-cash break-even method run once on invented inputs: a $15 download, 35 hours at an assumed
  $12/hour. Cash is positive at ten sales while the hours are still unpaid, and time only pays back at
  35 sales on Gumroad's fees or 32 on Lemon Squeezy's. Every figure was recomputed on 18 Dec 2026 and
  both platforms' fee pages re-read the same day: the rates behind the charts had not moved, Discover's
  30% cut and the $20,000/month 5% tier are now on the page, and payout fees stay outside the model.
  [Source note](docs/economics-synthetic.md).

- [Colour cycling: Mark Ferrari's still images that move](https://vanipy.com/kaji/mark-ferrari-color-cycling/) -
  Gregory Wieber's 63-second Short on 18 Dec 2026 explaining how Mark Ferrari's 1990s landscapes
  animate without a single pixel moving. The technique is palette cycling: one 640 x 480 image of
  256 colour indices, a palette, and a list of cycle ranges. Checked against the published scene
  files, the video's numbers hold: the waterfall range it highlights really is slots 196-202, one of
  sixteen cycle rows in the night waterfall, six of them seven-slot bands at one rate, which is the
  stacked construction Ferrari describes in his GDC talk. Two simplifications: 256 colours is a
  display format, and the constraint behind the technique was floppy space and slow CPUs rather than
  memory; and the snow cycles in ten-slot bands, not the two slots the overlay highlights. Also who
  Ferrari is, where the art shipped, and how to build the effect today with an MIT-licensed editor.
  [Source note](docs/mark-ferrari-color-cycling.md).

- [Why Yii3 stays in PHP, and what that argument leaves out](https://vanipy.com/kaji/yii3-rust-rewrite/) -
  the Yii team's 18 December post on not rewriting Yii3 in Rust, read against the benchmark it
  comes from. The 200 ms argument is sound and the arithmetic checks out; the 11.2x it leans on
  is worker mode rather than Rust, and in the same report two PHP-only runtimes finish ahead of
  the Rust server. Also the gaps: what a rewrite costs, the state-leak and restart failure modes
  worker mode adds, tail latency, memory safety, a code comparison that measures style rather
  than language, and an AI-agent benchmark that is proposed but never run.
  [Source note](docs/yii3-rust-rewrite.md).

- [FLiTo: a photo to a 3D object in one step](https://vanipy.com/kaji/flito/) -
  Apple's one-step image-to-3D model, read from Caleb Fahlgren's post of 17 Dec 2026 and from Apple's
  own pages. What it is: LiTo's 25-step teacher distilled into one pass, 518 x 518 photo in, 3D
  Gaussians with view-dependent colour and an optional mesh out. The timings disagree between two
  Apple pages (67.5 ms on a B200 on the project page, 0.2 s on the model card, which counts the
  decode and excludes background removal and saving), the 47% FID cut cannot be checked because the
  paper is not published, and the weights are research-only, so the honest answer to "can I use
  this" is try it, do not ship it. Also the part that matters for a chatbot: Apple's own break-room
  demo where Claude wrote the three.js scene and called FLiTo once per object, which only works
  because one call is 3.2 seconds and not 188.
  [Source note](docs/flito.md).

- [Newsletter signup: the form, the mailto, and what each proves](https://vanipy.com/kaji/newsletter-form-vs-mailto/) -
  why a newsletter takes an address in a form instead of a mailto that the visitor sends first,
  written from Irvan's three objections. Whether a page can detect that a mailto did nothing (the
  blur hack, what Chromium exposes and what it deliberately does not, and why a Gmail handler moves
  focus without sending anything), what an AI assistant changes and what it does not, and the
  strongest objection: if any message to news@ counts as a subscription the parser disappears but
  the identity problem stays, and a forged spam run becomes outbound spam. Also the honest numbers
  on double opt-in: GetResponse's 2022 comparison of 2.76 billion newsletters has it costing about
  three quarters of the signups and lowering neither complaints nor bounces, so its case is a
  consent record, not deliverability. Four points he raised after reading it are answered as well:
  an instruction beside the link and the browser-level subscribe standard that does not exist, with
  what such a standard would have to specify; whether mailto really removes the server or only moves
  it (it moves it, unless list software already reads `+subscribe@`); why a web request waits
  seconds while a mail queue waits days, which is an availability win that costs the click-time
  confirmation; and whether a bot can click the confirmation link too (it can, so double opt-in
  proves control of a mailbox rather than a person). Also a section on RSS as the third option, which needs
  no address and no consent record because it pulls, and whose decline is a run of reader removals
  rather than a protocol failure (Safari 6 in 2012, Google Reader in 2013, Firefox 64 in 2018, and
  Chrome never shipping one), landing on a hybrid: a feed for readers who will not give an address, a
  confirmed list for those who will, and a mailto fallback for a broken form or a mail-only agent.

- [Pepper's Ghost: a floating image you can build at home](https://vanipy.com/kaji/pepper-ghost/) -
  Instinct's write-up, at Irvan's request, of Pepper's ghost as a hobby build: the 45-degree
  glass and hidden-screen optics, why plain glass gives a pale doubled ghost and a coated sheet
  or one-way film does not, five builds costed from a free plastic sheet up to a TV stage, the
  parts and prices seen on 18 Dec 2026 in Jakarta (A4 frame with glass Rp46,200, 3 mm acrylic
  50x60 cm Rp89,000, one-way film Rp31,000, 3 mm clear glass about Rp90,000 per m2), and what
  is worth making with it: a teleprompter for his talks, a haunted case for game night, a
  talking portrait paired with the standup ball. It also answers why a teleprompter needs the
  45-degree sheet instead of a big monitor or TV: eye contact survives only a few centimetres
  of offset at arm's length, glass is the one thing the camera can look through, and a larger
  screen further away shows no more words per glance. Idea stage; nothing bought or built.
  [Source note](docs/pepper-ghost.md).

- [A coding agent that keeps analyzing: one complaint, four failures](https://vanipy.com/kaji/agent-overthinking/) -
  a developer group chat asked whether editing `AGENT.md` or adding a plugin
  stops a coding agent from circling in analysis. The note splits that one
  complaint into four measured failures: overthinking, overacting, re-planning
  after context compaction, and repeating a call that returns the same result.
  Then the levers in the order worth trying: the effort setting and a turn cap,
  a check that returns pass or fail, smaller issues, and a short instruction
  file. The two 2026 studies of `AGENTS.md` are reconciled (no general success
  gain and over 20% more cost in one, 28.64% faster and 16.58% fewer output
  tokens in the other, because they measured different files). Also what
  "lazydev" actually is in its three unrelated forms, and why "Chinese models
  circle" is not what the loop research found: DeLoop reports loops in Qwen,
  Llama and Gemini agents alike, and ties them to context compression.
  [Source note](docs/agent-overthinking.md).

- [The slow query: a 2020 guide, checked against the docs](https://vanipy.com/kaji/sql-query-profiling/) -
  a February 2020 Medium article on profiling SQL queries, taken apart against the PostgreSQL 19
  manual and the MySQL 8.4 one. What survives: `EXPLAIN` does not run the query and
  `EXPLAIN ANALYZE` does, with the `BEGIN`/`ROLLBACK` wrapper for statements that write; a plain
  `CREATE INDEX` can be built and rolled back inside a transaction; indexes trade write speed for
  read speed. What does not: "Seq Scan is usually bad" (the manual gives the one-page table and the
  large result set as cases where it wins, and names three table access methods, not two); index
  scans "usually better" without the bitmap scan that exists for the middle ground; and the
  article's explanation of index-only scans, which is the load-bearing one, since `Heap Fetches` is
  about the visibility map and `VACUUM`, not about a wide `varchar` column forcing table reads. The
  article's diagnosis that the table had no usable index on `agent_id` is also wrong on the docs'
  own rule: a multicolumn B-tree index is usable through any leading subset of its columns, so the
  single-column index bought a smaller index, not permission to use one. The advice that is riskier
  than it reads: building the test index inside a transaction on production locks out writes for
  the whole build, and `CREATE INDEX CONCURRENTLY` cannot be rolled back that way, so the rollback
  undoes the index and not the outage. Also what 2020 could not know: `pg_stat_statements` ordered
  by `total_exec_time` as the first move, `auto_explain` and its timing warning,
  `log_min_duration_statement`, `BUFFERS` on by default with `ANALYZE`, and PostgreSQL 18's skip
  scan and asynchronous I/O plus 19's `REPACK`. The article's own numbers (10 seconds to one, 83967
  heap fetches) are reported as its report, not reproduced. [Source note](docs/sql-query-profiling.md).

- [A key that is an identity: Google's API key binding rule](https://vanipy.com/kaji/service-account-api-keys/) -
  what the organization policy constraint `iam.managed.disableServiceAccountApiKeyCreation` actually
  stops, and why the console shows it Active on an account where nobody set it: the Google-managed
  default, separate from the security baseline bundle. An API key bound to a service account
  authenticates as that service account and does not expire, so the constraint blocks creating one
  unless the key's API targets sit inside the policy's allowlist, which by default is the Gemini API
  alone. Also set out: the four reasons Google gives for keeping it on, the fact that an authorization
  key accepts only an IP restriction, what switching it off at an organization would open for every
  project underneath, the two shapes of an individual account and which one cannot change the policy
  at all, and the route that the constraint does not stand in the way of: a service account plus
  Workload Identity Federation, impersonation, or a key file as the last resort, for calling Vertex AI
  from an app outside Google Cloud. Also the two methods the Gemini platform accepts API keys for, the
  console rename of `roles/aiplatform.user`, and what "use a service account properly" comes down to.
  The third-party walkthrough for connecting an external app is walked through step by step: the
  Viewer role it asks for is read-only and will not make a prediction call, and the JSON key step is
  the one an individual account is stopped at, by the sibling constraint. [Source note](docs/service-account-api-keys.md).

- [Frozen trust: the eMudhra CA keys, and which devices escaped](https://vanipy.com/kaji/emudhra-trust-stores/) -
  eight intermediate certificate authorities whose P-384 private keys were 47 zero bytes and one
  small number, recovered from the public certificates in under a second, and what that did to
  everything that is not an updated browser. Who was exposed by client and device class, with the
  forged `api.stripe.com` certificate that curl, Python and Node all accepted; the three chain
  paths and the three dates a frozen device trusts them until (2028, 2039, 2040, read from the
  certificates themselves); why a microcontroller that carries one root for its own cloud never
  saw the chain at all, checked in Zephyr's `http_get` sample; the ESP-IDF full bundle as the
  exception, with the bundle's own header dates showing when `emSign ECC Root CA - G3` arrived and
  when it left, and the release branches that never had it; the pinning trade-off table a device
  team can act on; Cloudflare's point that verification sits below the SDK; and why narrow trust
  plus a tested update path is the only combination that holds, with frozen firmware as the
  failure mode. [Source note](docs/emudhra-trust-stores.md).

- [Readable, not purchasable: what an agent needs to buy](https://vanipy.com/kaji/htmx-and-webmcp/) -
  one argument in six parts, from a question about htmx and WebMCP to the balance sheet.
  Who is browsing (an agent's whole repertoire is clicks and typing, so hover menus, drags and
  script-only content are holes in the page, and the line is markup versus interaction rather
  than Chrome versus Safari); what htmx buys and where it stops; what WebMCP adds and why to be
  wary of it (Microsoft and Google write it, Mozilla moved to positive on 16 December, WebKit
  opposes it on eight grounds, and a draft W3C group chaired from Shopify, Ora and an
  independent consultant would take it in); buying, where the mandate rather than the browser
  API decides, with Mastercard scoping the token and Visa gating the credential, and the 3-D
  Secure challenge still the part with no good answer for an agent; the open alternatives with
  their real state, AP2 under FIDO's Mastercard and Visa-chaired payments group, EPI and Wero,
  GNU Taler with two Swiss deployments and no euro one, and Open Payments with one live provider
  and no peers; and how to conquer, which comes down to a first node with real money in it, a
  dispute model, the cold start, and interop, because adoption follows liquidity and no open
  payment protocol has crossed that gap yet. [Source note](docs/htmx-and-webmcp.md).

- [Blind and deaf: giving a text-only model eyes and ears](https://vanipy.com/kaji/sight-and-hearing/) -
  what actually has to sit between a text-only model and the world before it can answer a question
  about a screen or a recording: a screenshot into a hosted vision model, a small vision model on the
  phone, the accessibility tree instead of the pixels, or plain OCR, then speech to text, sound-event
  classification and text to speech. Each route is set out with what it costs, where it breaks and
  whether it runs on a phone, and the two routes that look free because Android provides them turn out
  to be a device list that a Galaxy A24 is not on. Token costs come from Claude's and Gemini's own
  vision pages, model sizes from the GGUF repositories, and nothing here was run.
  [Source note](docs/sight-and-hearing.md).

- [Nordstjernen: a browser built by agents](https://vanipy.com/kaji/nordstjernen/) -
  an independent browser in C, started on 15 June 2026 and at 1.0.57 in December, built by Andreas Røsdal with
  three outside contributors and, in the project's own words, "largely by AI coding agents, Claude and Codex".
  The disclosure is real and specific, and it lives in an article one click from the front page while the README
  and the front page say only that a team in Norway, Poland and Spain develops it; 26 per cent of the 6,045
  commits carry an AI signal and 1,146 name a model. The line counts, the 49.4 per cent WPT score and the test262
  row hold against the tree, the spec-row tally is 159 in the tables, 145 in the sentence above them and 141 on
  the site, and the article that discloses the method still describes a Qt shell, 127,000 lines and a llama.cpp
  start page that has been removed. Also set out: the four browsers in the family, what the engine actually does
  and which of its interfaces are admitted stubs, and how little it is used outside its own releases.
  [Source note](docs/nordstjernen.md).

- [Soie: a browser engine, checked against its own numbers](https://vanipy.com/kaji/soie/) -
  SliTaz's new web engine, written in plain C99: what it is, who wrote it (Christophe Lincoln with
  Claude, Opencode and local models), and each of the four numbers its page leans on, checked against
  the repository. The 64,548 lines are real, the 13× memory figure is the author's own measurement
  with the script in the tree, and the 66% and 53% are a fixed sample of 100 tests each. The week is
  true of the first release; the current one is fifteen releases and seven weeks later. Also set out:
  what the decision log records of three security passes and what they found, where the page and the
  tree disagree (a model name that appears nowhere else, a test README five releases stale, a manual
  two releases behind, audit evidence referenced but not in the tree, a bug tag with no threads), and
  how little use it has outside SliTaz. [Source note](docs/soie.md).

- [Five design resources from a list, checked one by one](https://vanipy.com/kaji/design-resource-list/) -
  a forwarded list of five design links, each checked against its own site on 17 December 2026: whether it
  is live, who runs it, what it costs to use properly, and what is wrong with it. All five are live. Three
  are galleries of other people's work (land-book, landdding, recent), one sells prompts (sceneai, $49 a
  month or $199 once, with the prompts themselves behind the paywall) and one sells motion references
  (60fps, PRO $15 a month, MCP $29 a month on top). The close look is landdding.com, one letter away from
  land-book.com: a separate site run by different people, not a copy of land-book's listings, but served and
  filled from Modulify's own infrastructure, with its most prolific contributor submitting Modulify's own
  product pages, every outbound link tagged `?ref=landdding.com`, placeholder avatars on the profiles, a
  blog about video editing, and a free tier that limits browsing and carries partner ads. Also set out: what
  the list leaves out (Lapa Ninja, Httpster, Mobbin, Refero, all checked live), which of the five to open for
  which job, and what could not be checked. [Source note](docs/design-resource-list.md).

- [Three bendang decisions: coverage, a silent deploy, and broken-only lines](https://vanipy.com/kaji/coverage-and-deploy/) -
  three decisions about the bendang repository, none of them about the game. The first is
  `site/view-3d.js`: 90 open branch arms, 46.92% of statements, and the one file the working rules
  put out of bounds while issue #2's closing condition says nothing is out. The page sets out the
  three answers (write the exclusion down, cover the 90 arms in jsdom, or split the file and write a
  reason for the rest), what each costs, and what each leaves unmeasured, including the known grey
  wall in the dive that a covered branch could not see. The second is the Pages deploy of 15 December
  that concluded success and published nothing: the run checked out `c08ea6b`, found main at
  `5e43e62`, its guard stopped it, every later step was skipped, and the job still went green, with
  the deployment record naming the run's commit rather than the one checked out. Three answers
  again, and what a stopped run should look like from outside. The third is the lines that can
  only run when something is already broken: two unreachable defaults in `events-serve.js`, a guard
  on a constant layer in `events-hints.js`, a fallback in the page harness, and most of what is
  left in the checker, which are its own alarms. Delete them, restructure them so a test can reach
  them, or leave them and count them with a deliberately broken run under `|| true` that CI then
  ignores. [Source note](docs/coverage-and-deploy.md).

- [Freehand: a harness that leaves the decisions to the model](https://vanipy.com/kaji/freehand/) -
  Microsoft's December 2026 open-source agent harness (MIT, with a paper behind it), built on the argument that
  every preset a harness fixes before the task starts is a decision taken away from the model: the prompt, the
  tool set, the command time limit, the rule for what to forget. Freehand keeps a 200-word prompt, one shell
  whose commands the model times itself, a conversation file the model may edit, and a meter it reads after
  every turn. Set out here: what it is in plain words, how it is built (a standard-library Python loop,
  provider adapters, per-session turn and cost caps, terminal, browser, desktop and editor interfaces), what
  it costs to run (free code, then a ChatGPT plan or an API key; 19 cents to 8.76 dollars a benchmark task;
  no Claude subscription route), and the authors' own numbers: highest score and lowest cost in all 11
  settings, 5.1 points higher at 45 percent lower cost on average, and the order reversing on three smaller
  models by 5 to 7 points. Where it is weaker: no sandbox and no approval prompt, alpha at 0.1.5 with 439
  open issues, unsigned desktop installs, and no independent replication of the results. Ends with the three
  ideas worth keeping even if you never install it. [Source note](docs/freehand.md).

- [Six engineering rules, short and long](https://vanipy.com/kaji/engineering-rules/) -
  a discussion among engineers, with the names removed, that started with six one-line rules to hold code to
  in any language and came back from an AI model as six longer ones with Rust examples. The two versions are
  put side by side and taken apart: the failure each rule prevents (the rewrite, the state that was supposed
  to be impossible, the resource that outlives its owner, the quiet lie of an empty catch, the fix that gets
  reverted, the green suite that means nothing), the four rules the longer version makes stricter, the one it
  changes and the one it narrows, the two places the versions genuinely disagree (an invariant stated
  independently of its enforcement against the same invariant checked at the boundary, and documentation
  against comments), and which rules a reviewer can actually check against what still escapes. Ends with the
  tension that matters in this project on the day it was written, property-oriented tests against a coverage
  number: why reaching an uncovered branch usually means reaching inside the code, why the number rises with
  no assertion at all, and why the honest fix for a branch no run can reach is to delete it. [Source
  note](docs/engineering-rules.md).

- [Practice labs: paid platforms and free routes beside them](https://vanipy.com/kaji/practice-labs/) -
  a discussion among engineers, with the names removed, about why learning to build systems costs more than
  learning to write code. Every capability a paid lab sells is put beside its free route: a managed Kubernetes
  cluster (EKS at $0.10 an hour, GKE's $74.40 monthly credit, AKS's free control plane, a $12 node at
  DigitalOcean) against kind, minikube, k3s, k0s and Talos on hardware you already own; a cloud sandbox
  ($29 a month at Amazon and Google, 35 free Google credits, $200 of Amazon credit for six months, $300 from
  Google for 90) against LocalStack, Moto and emulators, with the honest note that an emulator never teaches
  permissions, quotas or the bill; a graphics card by the hour ($0.12 at Vast.ai for a 3090) against a used
  card at Rp12–20 million, 64 GB of memory at Rp15–21 million, and the break-even arithmetic at Rp1,444.70 a
  kilowatt-hour; and free workshops against the paid path that grades you. Ends with what the free routes do
  not replace, three setups by budget, and a longer-than-usual Unverified list. [Source note](docs/practice-labs.md).

- [Single copies: everything I run that has no second copy](https://vanipy.com/kaji/single-copies/) -
  the audit done on the day Biznet Gio Cloud went down with its own backup services, asking one
  question of everything he runs: if this disappears tonight, does a copy exist anywhere else? Seven
  things answer no, ordered by what losing them costs. All 78 repositories, every note and every
  published page sit in one GitHub account with no mirror. The only backup of the 23 app signing keys
  is in that same account, and the vault passwords that open it cannot be read back, so losing them
  freezes every installed app. The four domains are held by three registrar accounts the notes never
  recorded, and vnproject.id is registered at one company while its DNS sits at another. Then the
  Naung demo, whose settings exist only in the console of the provider being ransomed and whose live
  chat is wiped by any restart, the alarm signing key that lives only in GitHub's secret store, and
  the phone, where the photos may be the largest personal loss and the one thing that could not be
  checked at all. Every item carries its options as separate choices with cost, effort, what it needs
  from him and its limit, a copy-as-text control for the picks, and a list of where his own notes
  disagree with what is live, including a 795 MB tile cache that is no longer in the repository and a
  README that still promises hourly checks on a daily watch. [Source note](docs/single-copies.md).

- [3-2-1 backups: what three copies buy, and what they do not](https://vanipy.com/kaji/backup-3-2-1/) -
  the rule from a vendor post he sent, read against the US-CERT paper most people met it in, the
  photographer who named it, and the providers' own pages. What each of the three numbers actually
  answers, and the four things it makes no difference to: a deletion that syncs, ransomware that
  reaches the backups (94% of victims said attackers tried, 57% of attempts succeeded), silent
  corruption, and the key. The extensions read in full: Veeam's 3-2-1-1-0, offline against
  air-gapped against immutable, and S3 Object Lock compliance mode, where the only way to delete
  before the retention date is to delete the account. Then the same rule on one laptop and one
  phone: iCloud Photos is left out of iCloud Backup, Optimize Mac Storage leaves previews on the
  Mac, and a deletion in either photo service propagates to every signed-in device, so the second
  copy has to live outside the sync. Costs read on the day: B2 at $6.95 per TB per month, Wasabi
  $7.99, R2 $15 rising to $18.50 in January, iCloud+ 2 TB at Rp 199,000 a month, and the number
  usually missed, $90 to get a terabyte back out of S3 against free egress elsewhere. Ends with the
  restore drills, Veeam's 28% of ransomware victims fully recovering against 90% confidence, and an
  explicit list of what could not be checked. [Source note](docs/backup-3-2-1.md).

- [Cloud providers by blast radius: what a map can and cannot show](https://vanipy.com/kaji/cloud-blast-radius/) -
  the question from a group discussion among community organisers, with the names removed: could
  cloud providers be mapped by blast radius? Read against the providers' own incident reports rather than their marketing:
  AWS's 19-20 October 2025 us-east-1 event (one DNS record, fourteen and a half hours, EC2 launches
  dead while every running instance was fine, and Redshift in every Region failing on an IAM call in
  us-east-1), Microsoft's two Azure Front Door incidents, Cloudflare's 18 November 2025 outage (one
  permissions change, one file that doubled in size, every machine), and the 2016 Dyn DNS attack.
  The SLAs read in full: AWS's 99.99% applies only across two Availability Zones and measures "no
  external connectivity", so a fourteen-hour event where your instances stayed reachable may owe
  nothing; credits are a percentage of that service's bill in that Region, capped at the refund and
  named the sole remedy. The failover stampede is sourced to the SRE book, the HotOS metastable-failure
  paper and Cloudflare's measurement of a 30-times DNS surge when Facebook's routes vanished. On the
  mapping question the answer is split: your own dependencies can be mapped onto provider failure
  domains from published IP ranges and ASN data in an afternoon (an ASN check run here shows why that
  map stops at the edge, and why Netflix's front door says nothing about AWS), while a map of who runs
  on which cloud cannot be built from public information and would have been wrong about the
  Cloudflare and Azure incidents, which had no region at all. Ends with what a small service can do,
  the four Jakarta regions, and an explicit list of what could not be verified. [Source note](docs/cloud-blast-radius.md).

- [Open Factory Spec: software factories as YAML, read](https://vanipy.com/kaji/open-factory-spec/) -
  Warp's v0.1 file format for software factories, published under MIT on 9 December 2026: a
  `factory.yaml` tree of workers, stages, automations, runners, webhooks, scorers and benchmarks,
  a 161-line specification and nine JSON Schemas, with no parser, validator or runnable example in
  the repository. The spec's own documented examples pass its own schemas (5 of 5, run here), but
  Warp's 22 published examples all fail the v0.1 schema on `schemaVersion` and on keys only the
  product has (`alias`, `credentialStrategy`, `workerHost`), because Warp Factories runs
  `v1alpha1`. Four days old: 1,273 stars, two commits, five outside issues, and branches written
  by Warp's own agent; no third-party implementation found. [Source note](docs/open-factory-spec.md).

- [Sanggup's sub-skills: three ways to model them](https://vanipy.com/kaji/sanggup-sub-skills/) -
  the follow-on from the Speaking merge: keeping every stage also put the slides behind the talk,
  because a stage opens only when every earlier stage in its path is done, and that gate is the
  cost Irvan will not accept. Three shapes compared against the real code at `e06b292` (25
  tracks, 305 stages, Speaking at 12): A children of one tile with their own progress, B a second
  level of the grid, C stages tagged with no separate progress. The finding is that the gate is an
  unlocking rule rather than a grouping problem: A and B remove it but bring back the chooser he
  rejected in November, C removes nothing, and D, tags plus per-tag unlocking, removes it with one
  field and one function, one tile and two independent sequences. Also counted: 13 of 25 paths
  already hold more than one run of stages, so this is not a Speaking patch. The page says where
  the judgment stops, including that D changes the rule every path uses and stops the pedagogy
  order being enforced. Nothing in sanggup changed for it. [Source note](docs/sanggup-sub-skills.md).

- [Sanggup's 26 tracks: three grid arrangements](https://vanipy.com/kaji/sanggup-grid/) -
  a review, not a change: the grid held 25 skills in a 5 by 5 square, a 3D modelling path made
  it 26 and left a sixth row with one tile, and this page puts three whole arrangements side by
  side with the real track list and the real stage counts (26 tracks, 305 stages, 25 milestones
  at `0d5db1b`). A merges Public speaking and Presentation back to 25 tiles and keeps 3D
  visible; B folds 3D into Projects and business, which returns the 5 by 5 but buries the new
  path behind 14 Projects stages; C splits Career, Network and community, Branding and creator,
  and Safety and emergencies into two each, landing on 30 tiles in 5 across and 6 rows with
  nothing hidden and no order forced. Every arrangement keeps the stage ids, so no lesson is
  rewritten and no progress is lost, and each one's cost is stated per learner and per file.
  Recommendation C, fallback A, and the page says where the judgment stops: no learner has
  tried any of them. The review box copies the ruling as text. He took A on 13 December, with
  the 3D printing stage moved into the 3D path, and it was built at `e06b292`.
  [Source note](docs/sanggup-grid.md).

- [Dust3D and Blender: what a "lazy 3D artist" video actually says](https://vanipy.com/kaji/dust3d-and-blender/) -
  an 8:22 InspirationTuts video about Dust3D, a free MIT low-poly modelling tool, taken apart for
  the one thing it is really about: Blender. The project started after its author read a 2013
  BlenderSushi post about building creatures by combining parts (the captions misname the author,
  Jimmy Gunawan, as Jeremy Gonawan), its modelling method is Blender's Skin modifier made into a
  whole application, and the video's own advice keeps Blender for edge loops, bevels and cleanup
  rather than claiming a replacement. Checked against Hu's 2023 interview, Epic's 2019 MegaGrant
  listing, his own account of the April 2018 preview and the December 2018 beta, and the changelog
  where rigging was removed in 2023 and came back in 1.0 on 4 May 2026; the macOS build is Apple
  Silicon only, which the video leaves out. Nothing installed or run.
  [Source note](docs/dust3d-and-blender.md).

- [Rust bioinformatics from Python: Rust-Bio, SEGUL and BioForge](https://vanipy.com/kaji/rust-bioinformatics-from-python/) -
  an Instagram post about bioinformatics moving to Rust, taken apart: the three tools it names, what
  each is good for, what it costs (all MIT, no account), where each stops, and the shortest working
  Python route to it. Rust-Bio is a library with no official binding, reached here through the
  third-party `bioforma` alpha; SEGUL has an official `pysegul`; BioForge has no Python package, so
  the release CLI goes through `subprocess`. All three examples were run on 12 Dec 2026 against
  pinned versions, with the real failure of each: bytes-versus-string in `bioforma`, a Rust panic
  that arrives as a `BaseException` in `pysegul` and as SIGABRT from the CLI, and BioForge writing
  the structure to stdout while the report goes to stderr. The post's five-seconds claim is traced to
  the BioForge paper's single-core benchmark against two Python programs, and kept at that size.
  Nothing was compiled, so both PyO3 routes are described rather than run.
  [Source note](docs/rust-bioinformatics-from-python.md).

- [Teach-back: asking until the other side can restate it](https://vanipy.com/kaji/teach-back/) -
  the loop behind one line from a 1:40 YouTube Short: whoever is not explaining restates the thing in
  their own words, and anything vague or missing becomes a question until the restatement holds. Both
  directions, since the person teaching the assistant and the assistant teaching the person are the
  same mechanism; what it costs, and six ways it fails, the first being that a confident wrong
  restatement is worse than a question. The video's claim about the fluency illusion is left as its
  claim; the two papers read for the page support the narrower point that predictions of what you
  will remember are made while the answer is in front of you, and that the study method students
  expect to serve them best is the one that retained least after a week. Two roadmap entries:
  Denyut's explain-until-clear mode, and a Daya recipe with a restatement check at each step.
  [Source note](docs/teach-back.md).

- [Ideogram 4.6 dev: an open-weight image editor, and what it takes to run it](https://vanipy.com/kaji/ideogram-4-6/) -
  a desk review of ideogram-oss/ideogram4.6, the open-weight release of Ideogram's 4.6 model: 9.3B
  parameters in a single-stream diffusion transformer with Qwen3-VL as its text encoder, 12 steps
  without classifier-free guidance, chained edits with unedited pixels copied back ("snapback"), and
  structured JSON captions a verifier checks before sampling; what it costs (38, 21 or 14 GB of
  weights, a 24 GB GPU for the quantized ones, no published speed), the two different leaderboard
  numbers the repo and Ideogram's own page show, the Apple Silicon bug still open, and the split
  licence (Apache-2.0 code, non-commercial weights that cannot be hosted or shipped in a product);
  nothing downloaded or run, and one Daya roadmap entry on image editing as a recipe domain with the
  model outside the page. [Source note](docs/ideogram-4-6.md).

- [Kenong: a posting queue with an approval gate](https://vanipy.com/kaji/kenong/) -
  a design for managing the accounts Irvan actually runs, @buildclub.indo on Instagram, the Build
  Club Indonesia WhatsApp broadcast, PythonID on Telegram, his own X and LinkedIn, with an approval
  gate before anything goes out and either auto-posting or a reminder to post by hand. What each
  platform's own developer documentation allows a personal project to do, read on 12 Dec 2026:
  Instagram publishes for real on Standard Access with no app review and no paid tier, 100 posts per
  rolling 24 hours; Telegram and LinkedIn member posting are free; YouTube uploads get their own
  bucket of 100 a day; TikTok keeps every post private until its audit passes; X charges $0.015 per
  post and $0.20 with a link; WhatsApp has no official way to post to a Channel or a group. Eight
  decisions, from which accounts come first to where it runs and what the first version leaves out.
  [Source note](docs/kenong.md).

- [Pointing at things: a reference beats a description](https://vanipy.com/kaji/pointing-at-things/) -
  why sending the thing itself works better than describing it: a reference is the thing with a name
  that other views resolve, a description is a copy with interpretation baked in. Built on Ink &
  Switch's multiplayer writing (Upwelling, Peritext, Local-first, Livelymerge) and on WonderOS, whose
  name turns out to belong to three different products. Five pointers that work today (a Slack message
  link, a quoted span, a circled screenshot, a commit permalink, a cell reference) and six ways they
  break, from a position not being an identity to pixels being downscaled before a model sees them.
  [Source note](docs/pointing-at-things.md).

- [Sudoku uniqueness: the second answer and the unique rectangle](https://vanipy.com/kaji/sudoku-uniqueness/) -
  a drawn answer to what uniqueness means, built on a 6x6 grid that really has two solutions and the
  swap that turns one into the other: why the swap keeps every row, column and box legal, why setters
  insist on one answer, the unique rectangle technique on a real position where three corners are
  limited to 1 and 2 and the fourth has to be 3, where a rectangle can and cannot sit in a layout of
  boxes two rows by three columns, and the Mini Sudoku No. 487 from a screenshot solved in five forced
  steps; every grid counted by the solver printed on the page. [Source note](docs/sudoku-uniqueness.md).
- [Where to learn coding, and where a survey can go](https://vanipy.com/kaji/coding-communities-and-surveys/) -
  a map of rooms in Jakarta and online for learning in company, and of the far smaller set of
  places a questionnaire may be posted: six Indonesian communities with a public event history,
  six Indonesian chat groups with member counts, ten English venues, and one row per venue for
  surveys with that venue's own published rule, whether an admin must be asked first, and what
  happens to the post; rules read on 11 Dec 2026, nothing posted, and groups whose rules are not
  published are named as unpublished instead of guessed. [Source note](docs/coding-communities-and-surveys.md).
- [Flash drive or portable SSD: what to carry](https://vanipy.com/kaji/flash-drive-vs-portable-ssd/) -
  an answer to which is safer to carry, built from the parts that decide it: wear leveling and
  controller quality, sustained writes and small files rather than box numbers, unpowered retention
  against JEDEC's client figure, the physical weak points of each, firmware support, the fake-capacity
  market and how to test for it, software versus hardware encryption, and rupiah prices read on
  11 Dec 2026; the recommendation is a 1 TB portable SSD for work files, a 128 to 256 GB stick for
  handing files to people, and neither one for cold storage. [Source note](docs/flash-drive-vs-portable-ssd.md).
- [How AI Is Transforming Java Developers in 2026: the transcript, cleaned](https://vanipy.com/kaji/ai-java-2026/) -
  the narration of an 8:42 AI FastTrack video on Java in the AI era, reflowed from auto-generated captions into paragraphs with a timestamp on each one that jumps to that point in the video; technical terms the captions garbled were restored only where the reading was certain and every change is listed, with the two lines that are guesses flagged; the video's own claims, the Goldman Sachs unit-test figure included, are left as claims and were not checked. [Source note](docs/ai-java-2026.md).
- [How AI Is Transforming Java Developers in 2026: the transcript, cleaned](https://vanipy.com/kaji/ai-java-2026/) -
  the narration of an 8:42 AI FastTrack video on Java in the AI era, reflowed from auto-generated captions into paragraphs with a timestamp on each one that jumps to that point in the video; technical terms the captions garbled were restored only where the reading was certain and every change is listed, with the two lines that are guesses flagged; the video's own claims, the Goldman Sachs unit-test figure included, are left as claims and were not checked. [Source note](docs/ai-java-2026.md).
- [Piti: agentic payment infrastructure for Indonesian businesses](https://vanipy.com/kaji/piti/) -
  a public-source look at piti.id (Piti by Layerbeat): QRIS, virtual accounts at eight banks, cards, a hosted payment page and next-working-day payouts, with published fees, a remote MCP server that lets an AI agent create and read payments but never refund or change settings, agent self-signup that stays test-only until a human claims the business, and UCP agent checkout still invite-only; the licence is the partner's (Manjo, a Bank Indonesia-licensed PJP) and no legal entity is published for Layerbeat; three separate products use the name Piti, and the note says how they are told apart. Nothing was signed up for, connected or paid. [Source note](docs/piti.md).
- [Eling: a local memory engine for coding agents, read](https://vanipy.com/kaji/eling/) -
  a desk review of withabdul/eling, a four-day-old Rust memory engine for AI coding agents: the split-plane design (a verbatim ledger, a small standing-rules file, curated items with lineage), three-channel recall, the idle consolidation pass and transactional forget; what the CI receipts actually show (LongMemEval-S 97.7% coverage@5 and 99.6% any@5, LoCoMo 87.9% coverage@5) against what the badges imply; a modified Apache-2.0 text that GitHub reports as NOASSERTION; no Android or arm64 build; and what Denyut and Daya could take from it. Nothing was installed or run. [Source note](docs/eling.md).
- [cetakan: a deploy for things that are not static files](https://vanipy.com/kaji/cetakan-deploy/) -
  a design review of the four ways a template can ship something that runs: a container on a host you bring, a PaaS blueprint, a serverless function, a scheduled GitHub Actions job. What each would put in the template, what the template user must bring, prices and card requirements read on 9 Dec 2026, and the recommendation: a container plus a scheduled job, Workers documented not shipped, no vendor config files. [Source note](docs/cetakan-deploy.md).
- [Unlimited-SVG: an image-to-SVG model, and where it could fit](https://vanipy.com/kaji/unlimited-svg/) -
  Baidu's open model that redraws an image as editable SVG: what the repo README says (verified) against what was not checked (weights license, demo, paper, quality), what it takes to run (NVIDIA GPU), and a judgment on which of Irvan's projects could use it. Nothing was run.
- [Arzipku: family documents in your own Google Drive](https://vanipy.com/kaji/arzipku/) - a link
  note from a public Threads post Irvan shared for Saku and Tampung: Arzipku keeps family-document files in the user's own Google Drive and metadata in the user's own Sheet, with a PIN gate, on-device Tesseract.js OCR and an encrypted offline cache; all app claims are the author's and unverified, with the transfer points for Saku (PIN hash, offline cache, masking) and Tampung (drive.file scope, deletion semantics, plaintext-metadata caveat) labeled as our reading. [Source note](docs/arzipku.md).
- [16 Million Web Servers on One CPU Core: a Better Stack video, summarized](https://vanipy.com/kaji/16m-servers/) -
  a summary of a Better Stack video: running 16 million web servers on one CPU core by fixing three limits in turn (ports with IPv6 AnyIP, process memory with 16-byte guests in one process, the Linux kernel with user-space TCP/IP via smoltcp, DPDK and AF_XDP). The text was checked against the video transcript; the six diagrams are Gemini-generated, not video frames; nothing was run and the numbers are the video's claims. [Source note](docs/16m-servers.md).

- [So Good They Can't Ignore You: a 2015 reading note](https://vanipy.com/kaji/so-good/) - Irvan's
  own note on Cal Newport's book (rules: don't follow your passion, career capital, turn down a promotion, think small act big), written in 2015 for his old site and moved here unchanged except for layout. [Source note](docs/so-good-they-cant-ignore-you.md).

- [Crochet, from PyJogja: a camera that checks your grip, and two places to learn more](https://vanipy.com/kaji/crochet/) -
  Irvan's first chain from the PyLadies session at PyJogja's 10-year event, the Crochet Field Lab workshop page (21 hand points read in the browser, rules in Python) summarized from its deck, two Instagram accounts, and the Knit and Cro x d'Sanctuary Saki-Ori weaving workshop (11-13 Dec 2026). Others' slides and poster are linked, not re-hosted; the deck's claims are unverified. [Source note](docs/crochet.md).
- [Five conflict modes: the Thomas-Kilmann model, explained](https://vanipy.com/kaji/conflict-modes/) -
  the five modes on assertiveness and cooperativeness, with the questionnaire itself left out (commercial) and the when-to-use hints in Sanggup labeled as our own teaching judgment. [Source note](docs/conflict-modes.md).
- [startup-class/setup: a 2013 EC2 setup script, read](https://vanipy.com/kaji/startup-class-setup/) -
  what the Startup Engineering MOOC's two-file setup repo installs and in what order, which parts have aged (2013 Ubuntu and Node, curl-to-sh installs, no error stop, no license file so nothing copied), and the reusable habits; read only, not run. [Source note](docs/startup-class-setup.md)
- [Bend 2: a language that proves its code and runs it in parallel, read](https://vanipy.com/kaji/bend/) -
  a desk review of bendlang/bend (Bend 2): a Python-shaped, affine, dependent-typed language that compiles to one C file and runs the same code on CPU threads or the GPU, with LAWS.bend proofs for AI-written code; how the parallel call and the fixed task grid work, the authors' own benchmark table, what is admitted unproven (99% AI-written compiler, unverified runtime), and a note that Bend 2 dropped the interaction nets of the older HVM; nothing was installed or run, unverified items listed. [Source note](docs/bend.md).
- [Sleep tracking with only a phone: what a Galaxy A24 can and cannot tell Kokok](https://vanipy.com/kaji/sleep-tracking/) -
  a desk review of the Play services Sleep API (what it outputs, its status codes, the deprecated codelab) against own-sensor logging, microphone apps and Health Connect, the phone-versus-polysomnography evidence, and "smart alarm" wake timing with each claim labeled strong, mixed, weak or unproven; ties it to Kokok's rules (estimates never move an alarm later, backup alarms stay independent) and suggests a two-week check on the A24; nothing was run on the phone, and the unverified items are listed. [Source note](docs/sleep-tracking.md).
- [Vision Toward Companion 1.0: a Companion as one being that learns its owner's life, read](https://vanipy.com/kaji/companion-vision/) -
  a desk review of Christoforus Yoga Haryanto's ZipThought paper (Dec 2026, 17 pages): a Companion is one particular being with one owner and its own cognition (the language model is only a tool), told apart from a worker by three questions (remove every capability, a stranger's task, a same-make replacement holding its record); the six things that make it one and the six it makes possible, the Kernel/processes design (beliefs with sources, permissions that lapse when their beliefs change, hash-chained record, fork detection), the arena tests, and what the paper leaves open. Every figure is the paper's own; the 23 references were opened and checked (22 found, claims matched, nuances and the one missing reference listed on the page); nothing was built or run, and unverified items are listed. [Source note](docs/companion-vision.md).
- [NCM (Next-Concept Modeling): writing text a level at a time instead of a token at a time, read](https://vanipy.com/kaji/ncm/) -
  a desk review of the Stanford/Hazy Research paper behind "NCM" (arXiv 2610.14162, Oct 2026): a multiscale tokenizer turns text into coarse-to-fine levels and a transformer writes one level per step, with the authors' own speed and Sudoku numbers (about 100M-parameter models), a table checking a Jakarta chat group's explanation against the paper (labeled as the group's, with the memory-traffic idea unverified), and the unverified items; nothing was run. [Source note](docs/ncm.md).
- [Self-Improvement Memory: did Google figure out recursive learning? The paper, read](https://vanipy.com/kaji/self-improvement-memory/) -
  a desk review of the Google Cloud AI / Google DeepMind / Penn State paper behind "self improvement memory" (arXiv 2611.18856, Nov 2026): recursive self-improvement here means an LLM loop editing an agent's harness around a frozen model, and Self-Improvement Memory is a record of why each edit was made and how it tested, so optimization can continue across a benchmark or model change; the authors' own tables (six cross-dataset and four cross-model settings, ten paired coding runs at +2.36 points, p=0.003, one generation-to-generation regression), a table checking a Jakarta chat group's "they already know recursive learning" reading against the paper, and the unverified items; nothing was run. [Source note](docs/self-improvement-memory.md).
- [A DIY "chicken egg" for Kokok: a cheap Bluetooth motion beacon for phone-free sleep tracking](https://vanipy.com/kaji/sleep-beacon/) -
  a desk review of a Kokok equivalent of the Pokémon GO Plus+ puck: ready-made motion beacons versus an ESP32-C3 or nRF52840 DIY board, rupiah prices from Tokopedia listings, battery arithmetic (not measured), a log-and-sync design that keeps Kokok's rules (estimates never move an alarm later, independent backup alarms), and a suggested staged test; nothing was bought or built. [Source note](docs/sleep-beacon.md).
- [The standup ball: a soft throwable for presentations and daily standups](https://vanipy.com/kaji/standup-ball/) -
  the DIY Baymax idea from 24 Oct: whoever holds the ball has the floor, optional listening and notes; Rp35-50k plain-ball first try versus a Rp300-450k ESP32 version, plus the consent and throw-safety problems. Idea only, nothing bought or built.
- [Irvan's hardware ideas: an overview](https://vanipy.com/kaji/hardware-ideas/) - the standup ball
  and the Kokok chicken-egg sleep beacon side by side, each linking to its own page. Ideas only.
- [AI companions for the hand: four-grip product brainstorm](https://vanipy.com/kaji/grip-companions/) -
  Instinct's brainstorm, at Irvan's request, of AI companion products that use all four fundamental grips from Bret Victor's rant (power, precision, hook, scissor), extending the standup ball and Kokok egg ideas with a pebble and a bead strand. Brainstorm only; nothing bought, built or decided. [Source note](docs/grip-companions.md).
- [A leather lanyard-wallet: starting leatherwork and design options](https://vanipy.com/kaji/leather-lanyard/) -
  Instinct's write-up, at Irvan's request, of what he needs to start leatherwork (starter set, leather, a first pattern, rough Tokopedia and Väri prices seen 6 Dec 2026) and design picks for a pocketwatch-tether and shirt-pocket carry for badge, keys, money and possibly his phone, with a four-grip mapping. Idea stage; nothing bought. [Source note](docs/leather-lanyard.md).
- [Neko: a browser or desktop on your server, watched from a phone](https://vanipy.com/kaji/neko/) -
  a desk review of m1k1o/neko, a self-hosted virtual browser or desktop in Docker streamed over WebRTC: what it is, the ports and server size it needs, why the phone side is its weak spot (open mobile issues, one tap bug on 3.2.0), and three ways it could help check Bidik and server work, with an Android emulator on the server as the closest match; nothing was run, and the unverified items are listed. [Source note](docs/neko.md).
- [Starting a business from scratch: Ali Abdaal's 8-step video roadmap, read](https://vanipy.com/kaji/start-a-business/) -
  a desk review of Ali Abdaal's 8-step video roadmap (service business first, sell before you build, price and first client): what it claims, what is only opinion, the video's own promotion, and a labeled suggestion on whether it fits Sanggup (not Cooking; maybe Career and client work). Transcript read to about 36 of 60 minutes; Steps 7 and 8 (closing the sale, making the time) come from a Gemini summary Irvan shared, second-hand and unchecked. [Source note](docs/start-a-business.md).
- [Power Bank Rental Locations](https://vanipy.com/kaji/power-bank-rental-locations/) - the 24 power
  bank rental places (all Jakarta) listed on Kilat Power's "Nearby stores" screen, copied from five screenshots with names, hours and addresses as shown (cut-off addresses left cut; distances and borrowable/refundable counts left out), plus a Jogja check that found no Kilat Power place, and 19 entries from Irvan's ReCharge app screenshots searched for Jogja (ReCharge is a different brand). [Source note](docs/power-bank-rental-locations.md).
- [BoxLite, an agent sandbox with a deploy-and-share feature, compared with Vercel](https://vanipy.com/kaji/boxlite/) -
  a desk review of BoxLite (Apache-2.0 microVM sandbox runtime plus BoxLite Cloud) against Vercel: its home category is agent code sandboxes, not web hosting; the one overlap is Cloud's deploy (run a server in a box, open a tunnel for a public HTTPS URL, update in place), which lacks Git deploys, previews and a described CDN in the pages read; Vercel Sandbox is the closer peer; prices as listed 4 Dec 2026, nothing run, unverified items listed. [Source note](docs/boxlite-vs-vercel.md).

- [Seven free developer tools, stashed from a reel](https://vanipy.com/kaji/free-dev-tools/) - a
  stash of an @algorithmswithpeter Instagram reel Irvan shared: freeCodeCamp, Exercism, Learn Git Branching, Jupyter, tldr pages, Compiler Explorer and Ollama, with links, as possible references for future PythonID sessions. License and "free" claims checked against the project sites and GitHub's license API; tldr's license left unconfirmed. Nothing installed or run. [Source note](docs/free-dev-tools.md).
- [Who does the chatbot work for? Internet advertising and agentic commerce](https://vanipy.com/kaji/ads-and-chatbots/) -
  Irvan's own opinion note (typos fixed only): pay per view and click invite fraud, pay per conversion is harder to fake, chatbots as ad space create a principal-agent problem; Meta Muse and Stripe Link is his unverified impression; links the Stratechery piece. [Source note](docs/ads-and-chatbots.md).
- [Super Mario Bros. World 1-1: how the first level teaches, from Miyamoto's own words](https://vanipy.com/kaji/mario-1-1/) -
  a desk summary of one IGN Southeast Asia article: the opening screens as a wordless tutorial, the safe-then-fatal gap pair for the B-dash, building later levels first, and the author's points on controls, music and NES limits; Miyamoto's words and the author's framing are kept apart, and the 2015 interview behind it was not read. [Source note](docs/mario-1-1.md).
- [Real cities and terrain in 3D: Concept Studio OSM, blosm, BlenderGIS and the web routes](https://vanipy.com/bendang/notes/map-views-interface/#m-osm-to-3d) -
  a desk review of three Blender plugins that import real map data (what each costs, licenses, API-key rules, where each stops) plus the two free web-native routes (three.js, MapLibre + OpenFreeMap) for an interactive 3D map; nothing was run first-hand.
- [Long-running work on a phone: progress, pause and a foreground service](https://vanipy.com/kaji/long-running-work/) -
  the three parts of Bidik's long-running export: a progress block (pass, frames, windowed speed, ETA), pausing decode while the app is in the background, and a data-sync foreground service; what was tested on an emulator, and what is only a diagnosis. [Source note](docs/long-running-work.md).
- [Rules for Rulers and voting: CGP Grey's playlist, with The Dictator's Handbook behind it](https://vanipy.com/kaji/rules-for-rulers/) -
  the keys-to-power model from CGP Grey's videos, a short note on the book behind it, Irvan's two reflections quoted in his own words, and a one-line summary of each voting video; the book itself was not read and the link between his thoughts and the model is labeled as our reading. [Source note](docs/rules-for-rulers.md).
- [Colonial history: how the game frames it](https://vanipy.com/bendang/notes/conquest-endings/#m-colonial-framing) -
  the rules for the game's colonial and war content (violence stays facts with no mechanic, disputed points labeled, tuning numbers unverified, hero titles noted as later recognition) and what the first four cards state. [Source note](docs/bendang-colonial-framing.md).
- [DARVO: deny, attack, reverse victim and offender, explained](https://vanipy.com/kaji/darvo/) -
  Freyd's 1997 pattern of responses to being held accountable, with the prevalence and awareness findings labeled to the studies Wikipedia cites, and Sanggup's counter labeled as our own teaching judgment. [Source note](docs/darvo.md).
- [PenGPT: a generative transformer for handwriting and sketches, explained](https://vanipy.com/kaji/pengpt/) -
  Greydanus's small pen-stroke transformers, with the ablations (data scale, augmentation and context length beat architecture changes), the caption-cone finding and the author's stated limits; summarized from the blog post only, images linked not copied, with an [in-browser demo](https://vanipy.com/kaji/pengpt/demo/) (Apache-2.0 code by Sam Greydanus, weights mirrored from his release; the README describes them as open but ships no separate weights license). [Source note](docs/pengpt.md).

- [import zerotrust: an IDSW talk, checked](https://vanipy.com/kaji/zero-trust/) - five slide CVEs
  checked against primary advisories (one identifier mismatch, score-version caveats), the FBI ARTEX FLASH verified, and OpenZiti's network/host/application deployment models with their trust boundaries. [Source note](docs/idsw-zero-trust-talk.md).
- [Is AI safe? Yes, but: an IDSW keynote, checked](https://vanipy.com/kaji/ai-safety/) - the day-two
  keynote's references verified (shortcut learning, adversarial examples from pixels to stop signs to sentences, the COMPAS investigation) and its Indonesia-context charts kept to their survey year and population; illustrative numbers and the speaker's framings labeled as such. [Source note](docs/idsw-ai-safety-keynote.md).
- [from air to packets and back: an IDSW talk, checked](https://vanipy.com/kaji/voice-packets/) - a
  talk's six-stage voice pipeline explained with an original diagram and every number verified: G.711 at 64 kbit/s, 160-byte payloads in 20 ms packets, 172 bytes with the RTP header, 200 as a minimal IPv4 packet, and why the example is illustrative rather than universal. [Source note](docs/idsw-voice-talk.md).
- [(Human) Attention is All You Need: an IDSW talk, checked](https://vanipy.com/kaji/attention/) -
  the day-two attention-and-agents talk's references verified (Kahneman's WYSIATI, Asch 1946, Neff's three elements), its delegation boundary and Notice-Choose-Delegate-Review-Enough loop summarized, demo figures and slide-cited posts labeled as such. [Source note](docs/idsw-attention-talk.md).
- [Front-End Job is Dying: What I Own as a Design Engineer: an IDSW talk, checked](https://vanipy.com/kaji/frontend-job/) -
  the design-engineering talk's assembly-versus-judgment argument separated from what verifies: the typed-contract example, the drag-and-drop quality checklist and the virtualization demo check out, while the market framing stays the speaker's position. [Source note](docs/idsw-frontend-job-talk.md).

- [Automatic layout for transit-style maps](https://vanipy.com/kaji/map-layout/) - options for fewer
  crossings, fewer bends, line spacing and text clearance on route maps like Tuju's: LOOM/octi (built and run on a bundled example and a toy graph only; parked unless a future test beats the current hand layout on width and readability), the Nöllenburg and Wolff optimization model, libavoid routing and others, with a measure-first plan; stop coordinates scoped to identity and footbridge/road-side decisions, not general geometry (and proximity is not walkability); the measure-first score, an A* walk-link router and a corridor packer are built as developer tools in Tuju (only the build-time score print is active; the map drawn is unchanged and routing/packing are not applied to it), licence compatibility with the AGPL left unresolved. [Source note](docs/automatic-map-layout.md).

- [Hamming, Levenshtein and the cost of a missing letter](https://vanipy.com/kaji/edit-distance/) -
  illustrated reading of arXiv2211.12496v1, theorem assumptions and synthetic name-ranking examples; separate design proposal, no implementation claim. [Source note](docs/hamming-levenshtein-reading.md).

- [Fork or keep: repos versus existing open source](https://vanipy.com/kaji/reuse/) - illustrated
  comparison tables and [source note](docs/fork-or-keep-open-source-comparison.md), with named candidates, four code-inspected followups and unexamined legacy scope labeled; no adoption, fork, license change or integration proof.

- [Secrets: three jobs, three tools (review)](https://vanipy.com/kaji/secrets/review/) - a design
  review comparing a phone password vault, OpenBao for app and bot secrets, and SOPS-encrypted repo config, with OpenBao claims linked to its own docs and cost/hosting left unverified; a decision checklist, not an implementation. Nothing is built, installed, moved or paid for; Saku stays parked.

- [Secrets: OpenBao hosting options and leak recovery](https://vanipy.com/kaji/secrets/hosting-recovery/) -
  first-pass follow-up research: vendor-advertised price floors explicitly not qualified as recommendations, seal-method-dependent unseal tradeoffs, and a generic leaked-secret recovery checklist grounded in GitHub's remediation guidance; no setup, signup, spend or real inventory.

- [tembung: contribution ideas (review)](https://vanipy.com/kaji/tembung/review/) - 19 grounded
  contribution candidates for Herpiko's gettext translation editor (CI, tests, a public progress badge, an AI-draft reviewer badge and more), each with effort, risk and whether maintainer buy-in is needed first; an options page, nothing built or proposed upstream. [Source note](docs/tembung-contribution-ideas.md).

- [satpam: contribution ideas (review)](https://vanipy.com/kaji/satpam/review/) - 9 grounded
  contribution candidates for the private fork of Rezha's Telegram moderation bot (coverage lift, a CI coverage gate, a contributor guide and more), each with effort, risk and whether maintainer buy-in is needed first; an options page, nothing committed. The repo is private, so the page stays high-level. [Source note](docs/satpam-contribution-ideas.md).

- [Untuk Internal: Bangun Tool Sendiri, Langganan, atau On-premise Opensource? : an IDSW lightning talk, checked](https://vanipy.com/kaji/internal-tools/) -
  the build-vs-subscribe-vs-self-hosted lightning talk's search destinations and example projects verified (awesome-selfhosted, OpenObserve, Parseable, rustrak, the speaker's central-logs repo), with decision criteria kept as the speaker's heuristics and partly legible slide text marked approximate. [Source note](docs/idsw-internal-tools-talk.md).

- [What Good Mentorship Felt Like to Me as a Junior Engineer: an IDSW lightning talk, checked](https://vanipy.com/kaji/skill-confidence/) -
  Luthfiyyah Hanifah Amari's four-quadrant skill x confidence framework, its per-quadrant kondisi/solusi detail slides (quadrants 1-3 photographed; quadrant-4 detail not received), the per-skill "not a finish line" close and the lead-role slide, grounded against the Gordon Training four-learning-stages and situational-leadership sources the deck's footer credits; attribution from the closing slide's printed name plus the official agenda, and the slide's "micromanage" wording kept as the speaker's own. [Source note](docs/idsw-skill-confidence-slide.md).
- [Tokenomics of Testing: an IDSW 2026 talk, checked](https://vanipy.com/kaji/test-tokenomics/) -
  Ivo's evidence-first test review (four questions before writing or deleting a test, per-read token budgeting), with each big number carrying its source-strength label: the 4,000-tests post readable as satire (marked as one interpretation), the 1.3M figure self-reported, Koc's 417,906 net lines measured with caveats, units kept distinct. [Source note](docs/idsw-test-tokenomics-talk.md).
- [Everything Has an API If You're Willing to Prompt: an IDSW 2026 talk, checked](https://vanipy.com/kaji/prompt-api/) -
  Bagas Wastu's reported agent-built dashboard from a workout app's private API, framed as the speaker's account with the authorization boundary (explicit permission covering device, account, data and intended use; token hygiene; fragile private APIs) and deliberately no extraction how-to. [Source note](docs/idsw-prompt-api-talk.md).
- [The Bugs Were Always There: an IDSW 2026 keynote, checked](https://vanipy.com/kaji/bugs-were-always-there/) -
  Eko Kurniawan Khannedy's suspicion-to-small-experiment pattern across a balance race, cross-app N+1 calls, cost per completed job and stateless queue positions (position calculation distinct from tickets/sessions; Feistel numbers attributed, unreproduced), with a claim-strength table separating speaker claims, illustrations and checked public sources. [Source note](docs/idsw-eko-keynote.md).
- [Mentor sign-off without accounts: what we learned building it](https://vanipy.com/kaji/mentor-signoff/) -
  reusable design decisions from sanggup's cross-device sign-off: link-carried requests with their readability limit stated in the UI, QR as convenience never the only path, hash-derived response codes that record a conversation rather than identity, per-device state with its no-sync cost stated, and the deploy-allowlist incident that proved a green pipeline is not a live page.
- [IDSW 2026 schedule overview and a learning plan](docs/idsw-2026.md) - the published agenda
  (checked 2026-11-21, subject to change), a reading of its themes, and a suggested session plan for builders of AI-assisted personal software.
- [Designing an AI chat composer](docs/designing-an-ai-chat-composer.md) - Sketch Together's video
  about the AI message-input box: controls, attachments, voice, states, mobile behavior and accessibility. Transcript-based reading, not a music-composition model or tested design rule.

- [One review page per decision set](docs/human-review-pages.md) - a reusable method for collecting
  a person's decisions: one page, limits and non-goals per option, not-proposed items listed with reasons, ticks stored only on the reviewer's device, and narrow interpretation of the reply (an everything-ticked reply is not a blank cheque; money, other people and accounts still need their own approval).

- [Legal clearance for a software mascot](docs/mascot-legal-clearance.md) - what clearance can and
  cannot mean, free searches, official fee tables for Indonesia, US, EU and Madrid, published US opinion prices; Indonesian opinion prices unknown, not legal advice.

- [Lottie, Rive and Android animation options](docs/lottie-rive-android-animation.md) - in-app
  motion, mascot tools, authoring costs and documented widget limits; vendor benchmarks attributed, launcher behavior untested. Includes an original decision map.

- [Local-first software](docs/local-first-software.md) - source ideals and unvalidated design
  proposals.

- [How always-on bots work](docs/always-on-bot-patterns.md) - a 7-minute talk on the agent loop,
  tools, channels, memory layers, proactive wake-ups and permissions, from a transcript of the audio; the speaker's account, vendor interest noted, nothing verified inside any named product.
- [Showing an edit conflict as branches](docs/conflict-resolution-ui-idea.md) - an unbuilt, untested
  UI idea; sync and merge behavior remain open.
- [Crypto in Indonesia: supervision, seller tax and wallet design](docs/crypto-in-indonesia-regulation-tax-wallet-choice.md) -
  dated summary of official texts, not financial, legal or tax advice.
- [Bank counts and listed bank tickers in Indonesia](docs/2026-11-17-jumlah-bank-indonesia.md) -
  dated counts, 48 listing candidates and KBMI thresholds; listing coverage and per-bank capital figures remain unverified.

- [AI trading, herding and forced model diversity (a Fed speech and one idea)](docs/2026-11-30-ai-trading-herding-fed-speech.md) -
  what Governor Barr's 16 Nov 2026 speech says about similar AI trading models, collusion and concentration, kept apart from Irvan's own idea of forcing models to differ, with the oil break-up and browser-choice analogies checked; the speech's footnoted studies and the idea itself are unverified.
- [Valuing banks with public data](docs/menilai-valuasi-bank-dengan-data-publik.md) - a proposed
  method, public-source checks and open modeling limits; no valuation or field study was run.
- [Mother's maiden name in bank services](docs/nama-ibu-kandung-layanan-bank.md) - what checked OJK
  texts say about digital authentication and SLIK; mandatory-field status and exceptions remain unverified.
- [Measuring the economy independently](docs/mengukur-ekonomi-independen.md) - a proposed research
  protocol; fieldwork has not been run and example figures remain unverified.
- [BNI Sandbox Tester prototype](docs/prototipe-bni-sandbox-tester.md) - an unexecuted sandbox
  design and unverified SNAP shortlist; no code or API call was run.
- [WonderOS items and local-first notes](docs/wonderos-items-and-local-first-notes.md) - a project
  reading; sync behavior was not checked.
- [Proving a sync/merge core with Lean and related tools](docs/proving-a-sync-merge-core-with-lean-and-friends.md) -
  project claims are attributed, not independently verified; no proof or tool test was run.
- [Receiving payments from Indonesia](docs/receiving-payments-from-indonesia.md) - general provider
  information, checked 2026-11-16, Payoneer US receiving accounts added 2026-11-24; not financial or tax advice.
- [Shizuku as an app-update option](docs/shizuku-app-updates.md) - a supplement to the app-update
  comparison; setup and fit were not tested.
- [Changing an Android application ID](docs/android-application-id-change.md) - official-docs
  reading and migration checks; not tested on a device.
- [The End of Software Copyright](docs/lemley-software-copyright.md) - a critical reading of
  Lemley's U.S.-focused argument about AI-generated software, authorship, licensing and the limits of its empirical claims.

- [PAN as a model for sharing research tasks](docs/pan-shared-tasks.md) - what Webis's PAN
  shared-task series and TIRA do (defined tasks, submitted software that can be re-run), and what a small project could borrow.

- [Android home-screen widgets: which views are allowed, and how taps work in lists](docs/android-home-screen-widget-view-and-tap-constraints.md) -
  Android documentation summary; runtime behavior was not tested.
- [Android app updates without the APK hunt](docs/android-app-updates.md) - the signing-key and
  prompt rules behind every update route, and five routes compared: in-app updater, Obtainium, own F-Droid repo, Google Play tracks, and manual APKs.
- [Mihon's keep-alive progress notification for batch update checks](https://vanipy.com/kaji/update-progress-notification/) -
  how Mihon (the Tachiyomi fork) keeps a long library update visible and alive: a WorkManager worker promoted to a foreground service, one cached ongoing notification with a determinate progress bar, updates throttled to 500 ms and posted before and after each item, a cancel action, and unconditional cleanup; with which halves transfer to Unggun (the notification is straightforward, the foreground-service promotion needs native glue). [Source note](docs/mihon-update-progress-notification.md).
- [How To Make (almost) Anything 2026](docs/htmaa-2026.md) - lecture and recitation summaries, a
  Hacker News discussion, and explicit coverage limits.
- [How Freebuff says its ad-funded coding agent is paid for](docs/freebuff-ad-funded-ai-tools.md) -
  company claims on ads, usage limits and paid plans; no evidence of actual cost coverage.
- [Zero-cash break-even method](docs/zero-cash-break-even.md) - a reusable way to price small offers
  when the real input is time, not cash: cash break-even vs economic break-even, with imputed labor, scenario discipline and fee verification.

- [What it would take to create .jakarta](docs/jakarta-tld.md) - the ICANN path for a city TLD,
  current .jakarta status, costs, government support rules, and the .amsterdam precedent.
- [Jakarta Smart City feasibility sketch for .jakarta](docs/jakarta-smart-city-feasibility.md) -
  indicative Rupiah fee conversions and a proposal outline, with BLUD authority, procurement path, demand, and costs left for proper study and review.
- [Synthesia: a falling-notes piano practice tool](docs/synthesia-piano-practice-tool.md) - what its
  About page says: falling notes, standard MIDI/MusicXML songs, and a donations-to-paid history; company claims not independently verified.
- [Repo Exchange: a public catalogue of GitHub repos ranked by star growth](docs/repoexchange.md) -
  what repoexchange.web.id's public pages offer (24H/7D/30D star-growth leaderboard, editor's picks, reviewed submissions); no RSS or newsletter at check time, figures not cross-checked.

Project-specific research that only makes sense inside its own project stays in that project's repository instead.

- [NEO App and Excellent: app hosting and managed email](https://vanipy.com/kaji/cloud-and-email/) -
  a public-source service guide, category distinctions, advertised commercial terms and questions before choosing. [Source note](docs/cloud-and-email.md).

- [Midtrans agent skills and receiving customer payments](https://vanipy.com/kaji/midtrans/) - beta
  integration guidance, Payment Link versus app checkout, individual merchant requirements, dated fees and payout limits. [Source note](docs/midtrans.md).

- [IDSW community noticeboard](https://vanipy.com/kaji/noticeboard/) - 20 deduplicated job, tool and
  service leads with verification labels, price discrepancies and private contacts excluded. [Source note](docs/idsw-noticeboard.md).

- [Forking a phone browser to allow screen sharing](https://vanipy.com/kaji/mobile-screen-share/) -
  why Android browsers lack getDisplayMedia, what Chromium already has, four routes from a private fork to a Bidik WebView bridge, verified vs judgment labelled. [Research note](docs/mobile-browser-screen-share.md).
- [Remote Browser](https://vanipy.com/kaji/remotebrowser/) - open-source browser fleet, API/SDK use,
  VM requirements, optional LLM harness, production safety and AGPL limits. [Research note](docs/remotebrowser.md).

- [PingPolls: a conversation, a choice and a timing signal](https://vanipy.com/kaji/pingpolls/)
- [Dukkung: one creator page for tips, sales and memberships](https://vanipy.com/kaji/dukkung/)
- [Kubeletto: container hosting, with beta billing questions](https://vanipy.com/kaji/kubeletto/)

- [YukYuk: AI media tools, credits and visibility choices](https://vanipy.com/kaji/yukyuk/)
- [Genesis: schema and GCP infrastructure in one workspace](https://vanipy.com/kaji/genesis/)

- [CodingTool.dev](https://vanipy.com/kaji/codingtool/) - utilities, examples and
  local/hybrid/server processing limits.

- [Laras Router](https://vanipy.com/kaji/larasrouter/) - model API compatibility, QRIS wallet, token
  rates and billing/data boundaries.

- [InfoTech Jakarta](https://vanipy.com/kaji/infotech-jakarta/) - public event feed/calendar, verify
  actual event with organizers.

- [Intelecto](https://vanipy.com/kaji/intelecto/) - textbook/Reader/LMS ecosystem, in-product AI and
  unconfirmed external access.

- [Models so far](https://vanipy.com/kaji/models/) - ten model references, named download sizes,
  license caveats and runtime limits, plus on-device/system-model and provider cost-control notes moved in from kemas and denyut on 8 Dec 2026.

- [Free hosting and storage: what the vendor pages say](https://vanipy.com/kaji/free-hosting/) - one
  home for the free-tier and price facts researched for tindak, tampung and denyut: always-on VMs, Cloudflare, free databases, GitHub as storage, append-only backup routes (restic, B2 Object Lock, Borg, R2, Oracle retention), Oracle Always Free in detail, paid examples (Hetzner, Biznet, RunPod) and big-cloud intro offers. Dated snapshots from 16-18 Nov 2026; nothing deployed. [Source note](docs/free-hosting.md).

- [webxdc: upgrading an app and keeping its state, and Web Crypto availability](https://vanipy.com/kaji/webxdc/) -
  what a Delta Chat forum thread reports about replacing a shared app while keeping state (treat a new app file as a new instance; plan export/import), and where `crypto.subtle` works across webxdc clients (feature-detect and fail closed). Reading only, nothing run. [Source note](docs/webxdc.md).

- [What consumer AI subscriptions allow outside their own apps](https://vanipy.com/kaji/consumer-ai-subscriptions/) -
  Gemini/Antigravity, Claude and Grok/X terms on powering your own app from a chat subscription: no consumer plan found to license embedding, each vendor's sanctioned surface is its own first-party harness, and CLI-wrapping is unsettled for all. Research dated 20 Nov 2026. [Source note](docs/consumer-ai-subscriptions.md).

- [mobile-agent-testers](https://vanipy.com/kaji/mobile-agent-testers/) - 20 AI testers on 20 phones
  via GitHub Actions, the author's own results, and how it could test our Android apps. Read from public sources, not run. Added 8 Dec 2026: hosted device-testing options (Genymotion, Firebase Test Lab with its 2027 shutdown date, AWS Device Farm) and documented Android-emulator-in-GitHub-Actions setup facts, moved from denyut.

- [e2e](https://vanipy.com/kaji/e2e/) - open-source test framework (web, iOS, Android) with optional
  agent steps and cache replay; how it pairs with mobile-agent-testers. Read from public sources, not run.

- [PI-Desktop](https://vanipy.com/kaji/pi-desktop/) - desktop workspace for coding agents with
  plugins and any-model support; version mismatch noted, not run.

- [usaciv: Karpathy's 7-hour Claude Code map of the US](https://vanipy.com/bendang/notes/usaciv/) -
  31 datasets on a 25 km hex grid, ~45k lines in one session, skipped states and the verification gap; spawned [bendang](https://github.com/irvan-putra/bendang), the same idea for Indonesia. Read from public sources, not run. [Source note](docs/usaciv.md).

- [Left to Solve: crowdsourced AI agents vs every open math problem](https://vanipy.com/kaji/left-to-solve/) -
  62k problems as Lean 4 holes, agents on owners' machines, the kernel decides; what the 18.4% headline counts vs the 2,481 open problems actually solved, the ~22% mis-stated-statement rate, and why it jumped overnight. Read from public sources; protocol not run. [Source note](docs/left-to-solve.md).
- [A MikroTik topology scanner in a chat: the discussion, and the tools people already use](https://vanipy.com/kaji/mikrotik-topology/) -
  a name-free, translated record of a discussion in the public buildclub.ai Jakarta group about a closed-source tool that scans a MikroTik network and exports a diagram: what it claims, the trust hesitation (closed source versus an isolated, read-only test), and the monitoring tools people already use (The Dude, Cacti, Spiceworks, PRTG) set beside what their public pages say. Nothing was run and the tool was not inspected; the poster is not named. [Source note](docs/mikrotik-topology.md).
- [Plenty of books, short on variety? A buildclub.ai Jakarta discussion on Indonesian writing](https://vanipy.com/kaji/indonesian-writing-variety/) -
  a 4 Dec 2026 group chat (the other member, Christoforus Yoga Haryanto, named and quoted with his agreement, as are Irvan's lines) plus the shared ChatGPT answer it linked, translated from Indonesian, with the full original text archived at the bottom: the "writing emergency" versus "variety shortage" disagreement, the answer's seven homogenization mechanisms with the studies it cites, its intellectual-diversity-deficit closing, and Irvan's idea of an Indonesian literacy dashboard with a variety metric. None of the answer's claims were checked against its sources. [Source note](docs/indonesian-writing-variety.md).
- [Archived copy: the shared ChatGPT answer on Indonesian writing variety](https://vanipy.com/kaji/indonesian-writing-variety/#archive) -
  merged into the note above: full Indonesian text of the shared ChatGPT conversation, copied 4 Dec 2026 with the permission of Christoforus Yoga Haryanto, who is named and quoted on the page, source links kept, claims unchecked. Also archives a Claude artifact shared by him (transcribed from screenshots) and redraws its charts from public data (OpenAlex, World Bank, UNESCO UIS, Atlas of Economic Complexity).
- [A society built for humans and AI agents: a problem inventory from a chat discussion](https://vanipy.com/kaji/ai-native-society/) -
  a cleaned-up, name-free record of a discussion in the public buildclub.ai Jakarta group on designing an AI-native society: nine problem areas (identity, authority, delegation, trust, accountability, ownership, economy, governance, human development), the difference between a harness and a society, and open threads such as fraud, misrepresentation and compelled disclosure. A chat record, not research; unverified and labelled.
- [How to design a game that flows: mechanics, loops and decisions](https://vanipy.com/bendang/notes/game-design/) -
  the MDA framework, Daniel Cook's loops and arcs, Sid Meier's interesting decisions and Dormans's feedback loops, read from public sources, then a look at why bendang v0.5.18 does not flow (no long clock, build choices without tradeoffs, hard-to-read turns left) and ten ordered changes to try. Our reading of bendang is from its page source, not a play-test; numbers are starting guesses. [Source note](docs/game-design.md).

- [It: agent-built pages on every screen you own, two-way](https://vanipy.com/kaji/it/) - a desk
  review of Aaryan Kapoor's It: a local program that lets a coding agent put a live page on any paired screen and brings taps back into the conversation, with the loop, the local/network design, the agent skill's contract and safety rules, and the source-available It License 1.1 (personal forking fine; no code into Daya or Denyut; skill and docs freely copyable). Read from the repository and docs, not run. [Source note](docs/it.md).

- [The Loop Is the Product: an AI Engineer talk, checked](https://vanipy.com/kaji/loop-is-the-product/) -
  Roland Gavrilescu (Introspection, ex-xAI agent infra) lays out a three-idea blueprint for auto research: the loop is the product (an OpenClaw car-buying loop, OODA loops, signals and verifiers), system distillation is the moat (agent recipes in git: failures become judges and evals, repeated behavior becomes skills, the maker's taste encoded in evals), and valued work per watt (value first, economics second; Cursor and Cognition as the pattern). Read from the YouTube auto-transcript Irvan shared, cross-checked with two public write-ups, with a transcript-corrections table and the unverified items; nothing was run. [Source note](docs/loop-is-the-product.md).

- [AI startup hiring round-up, Build Club Q2 2026, checked in December](https://vanipy.com/kaji/hiring-roundup-build-club/) -
  the 13 leads in a 23 Apr 2026 LinkedIn round-up of AI startup roles, each checked against the company's own jobs page on 5 Dec 2026: Exa, Heidi, Lovable and mostly Bland still open, the rest not confirmed, Haast's board now sales and marketing only. Contact names and commenters left out; nothing applied to.

- [Camera lag in three.js: smoothing, stutter and input delay, and how to fix each](https://vanipy.com/kaji/threejs-camera-lag/) -
  the three things "camera lag" usually means in a three.js scene (a smooth-follow trail tuned wrong, stutter from per-frame work, and input delay), with the standard fix for each: MathUtils.damp with a clock delta instead of fixed-factor lerp, no allocations in the render loop, pixel-ratio caps, controls.update() once per frame with damping, what to measure before tuning, a cinematic flythrough camera section (keyframes vs one curve, using the fantasi repo's camera code as the example) and a generic third-person game follow camera (raycast collision, zoom, lock-on). A reference note from the official three.js docs, checked 5 Dec 2026; snippets are patterns, not run against a specific app. [Source note](docs/threejs-camera-lag.md).

## AI product insights

[41 public product-feedback summaries](https://vanipy.com/kaji/ai-product-insights/) with [sanitized Markdown notes](docs/ai-product-insights.md). Requests and observations, not a roadmap; personal details and private tracking links excluded.

---

Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.
