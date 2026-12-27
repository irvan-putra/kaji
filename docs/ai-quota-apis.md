# AI quota and limit APIs: what is documented, and what gets accounts suspended

Sources read on 27 December 2026: the Google Antigravity Additional Terms of Service (`antigravity.google/terms/`), the Antigravity FAQ (`antigravity.google/docs/faq/`), the Antigravity CLI usage docs (`antigravity.google/docs/cli/commands/usage/`), two Google AI developer forum threads (203171, 203779), the Gemini CLI announcement of 27 February 2026 (discussion 20632) and the service update of 18 March 2026 (discussion 22970), Google's account-suspension update of 29 November 2026 (`blog.google`), the AI Ultra third-party pilot pages (9 December 2026), the Cloud Quotas API overview and REST reference, the Google APIs Terms of Service, the Google Cloud Acceptable Use Policy, the AI Studio troubleshooting page, and the quota, usage and terms pages of OpenAI, Anthropic, xAI, Mistral, Cohere and Groq. Plus the tool changes that followed: T3 Code pull requests 43026 and 43087, issues 40713 and 41536, the 18-part audit of 25 November 2026, the 26 October and 2 December forum answers, Nowdex's notice of 27 November 2026, CodexBar issue 5420, OpenUsage issue 1739.

Page: <https://vanipy.com/kaji/ai-quota-apis/>

## Short version

The gossip is half right, and the half it gets wrong is the part that matters most.

- **True:** Google suspends access for third-party tools that use an Antigravity login's OAuth token to call Antigravity's own quota endpoints. The Antigravity terms name credentials used "directly within third-party software" as a violation, Google's February 2026 ban wave was announced as being about "3rd party tools or proxies to access Antigravity resources and quotas", and at least four tools removed exactly that code in November and December 2026.
- **False:** that this costs you your Google account. Google's own statement of 29 November 2026 says a policy violation disables that one service, after a warning, and "would not affect access to the rest of your Google account". The suspension that went viral was an anti-hijacking false positive, not an AI-usage ban.
- **False:** that dashboards and monitors are banned as a category. Google documents quota interfaces for the paid Gemini API (Cloud Quotas API, Cloud Monitoring, the AI Studio dashboards behind them) and a command for the CLI, `agy usage --json`, explicitly "for scripts". What is banned is reaching the same numbers by reusing the first-party client's credentials.

None of the other five providers I read restricts reading your own usage. OpenAI, Anthropic, xAI and Mistral publish organisation-level usage and rate-limit APIs; Cohere and Groq publish limits and console dashboards. Their terms ban circumventing limits, not measuring them.

## What he heard

On 27 December 2026 Irvan asked whether Google bans people who build harnesses, dashboards or monitoring that integrate "their internal API" to view Gemini quota and limits, and what the other providers' stance is. The claim as it circulates bundles three separate things: reading quota, how you read it, and what the punishment is. Separating them is the whole answer.

## What Google's Antigravity terms actually say

The Antigravity Additional Terms of Service, section 6, is the operative text. It forbids:

> (a) using entitlements or credentials (such as OAuth tokens) provided by the Antigravity service directly within third-party software, tools, or services outside the official Antigravity runtime; (b) modifying or bypassing the Antigravity runtime, or repurposing the Antigravity harness to act as a raw model proxy for an external agent loop or inference backend; or (c) sharing, pooling, or reselling individual entitlements across multiple users.

And it permits:

> running the unmodified Antigravity harness through its supported interfaces, such as wrapping it with a third-party user interface (e.g., via agent client protocol), calling it as a tool or subagent from another harness, using the Antigravity CLI in headless mode, or configuring it through supported customization and extension mechanisms.

The same section sets the penalty: "Violations may result in suspension of your Antigravity access with an appeal path for re-enablement. This will have no impact on your broader Google account."

The FAQ repeats both halves in plain words, and adds the quota case without naming it: "you may not use Antigravity entitlements or credentials (such as OAuth tokens) directly inside third-party software, tools, or services outside the official Antigravity runtime". So a harness that wraps the unmodified runtime over ACP is fine; a harness that takes the token and calls the backend itself is the violation, whatever it does with the answer.

## The quota case specifically

Two forum threads put the question directly. On 20 November 2026 an iOS developer building a usage tracker asked whether a read-only quota call with the user's Google sign-in was allowed, and reported that the quota request returned `403 SERVICE_DISABLED`. On 22 November 2026 a developer building a terminal app asked whether running `agy -p /usage` or reusing the OAuth token to call `retrieveUserQuotaSummary` was acceptable. The replies, on 23 November, say there is "no public read-only quota API, OAuth scope, or developer access program", that reusing or reading a user's Antigravity OAuth token "is not permitted under our Terms of Service and FAQ and can result in account suspension", and that users should check quota in the official client or CLI.

One honest caveat about those replies: the account answering carries the forum's "Regular" badge, not a Google staff badge, so treat them as an experienced reading of the published terms rather than as a company statement. The terms and the FAQ are the company statement, and they say the same thing.

The enforcement record is real and Google announced it. On 27 February 2026 a Gemini CLI maintainer wrote that a wave of Antigravity bans had gone out "to address violations of the Antigravity Terms of Service (ToS), specifically the use of 3rd party tools or proxies to access Antigravity resources and quotas", that the bans also caught Gemini CLI users because of a shared backend layer, that the affected accounts were being unbanned system-wide, and that going forward a flagged account gets an email, a self-service form, and automatic reinstatement on recertifying that "bypassing system measures or circumventing usage limits is prohibited", with a second violation permanent. On 18 March 2026 the Gemini CLI team announced "more robust detection for policy-violating use cases (e.g. using Gemini CLI oAuth with third-party software)" and pointed users at their own API keys "to get direct control over your own quotas and billing".

The effect on tools is documented in their own repositories. T3 Code merged pull request 43026 on 25 November 2026, deleting 1,842 lines that read Antigravity quota from `cloudcode-pa.googleapis.com` (`retrieveUserQuotaSummary`, `fetchAvailableModels`); its description says "Antigravity supports only ACP for external clients. Google told us that calling its internal APIs can get an account flagged." Nowdex published a notice on 27 November 2026 warning users that its Antigravity quota reading is the risky path and offering a disconnect switch. CodexBar opened issue 5420 on 7 December 2026 proposing to drop the OAuth and local-server probes and keep `agy usage --json`, the status-line hook and an offline count. OpenUsage's issue 1739 records the same internal endpoint, called while identifying as `antigravity/hub/2.24.0`.

There is also a documented way to do it. The Antigravity CLI docs describe `agy usage` as checking quota without starting a session, and `agy usage --json` as the same output "for scripts", identical to `agy -p "/usage"`, unavailable when you sign in with a Gemini API key. So a single-account dashboard can be built on a supported command; a multi-account dashboard, which is what the suspended tools were doing, cannot, because the command reads whichever account the CLI is signed into.

## The case that made this concrete: T3 Code, November 2026

The clearest instance is documented in the tool's own repository rather than in a vendor statement. T3 Code's `antigravityUsageLimits.ts` read the Antigravity OAuth token out of local files and the OS keychain, called `cloudcode-pa.googleapis.com` (`retrieveUserQuotaSummary`, `fetchAvailableModels`), and presented itself as `antigravity/hub/2.24.0`. Separately, its ACP handshake sent `clientInfo: { name: "zed" }`, another editor's name, so that Google's backend would treat T3 as an allowlisted client. The first is the borrowed credential that section 6(a) forbids; the second is the rule the follow-up pull request names, that a client use ACP "as themselves": in its words, "Posing as another client breaks the same rule." Both were removed on 25 and 26 November 2026.

The reports that set it off do not say the same thing. In issue 40713 (22 November) the account was suspended during a delegated Antigravity task, and the reporter wrote that five to ten minutes earlier the same agent had sent 20 to 25 requests through a local CLIProxyAPI proxy: "the proxy holding my Antigravity login was most likely the trigger, not T3". A maintainer answered the same day that T3 does not call Antigravity's backend and does not reuse the login token, and the reporter accepted that. In issue 41536 (23 November) a freshly bought $20 plan, a T3-managed CLI and no proxy were suspended three minutes after the first prompt; it was closed as a duplicate five minutes after it was filed. On 24 November a third developer replied to 40713 with the code path above.

The correction came on 25 November in that same thread: "the one sketchy thing we did was reading usage limits directly through their API, not ACP. That has now been removed in pull request 43026." That pull request deleted 1,842 lines, including the OAuth refresh, the keyring and Windows Credential Manager reads and the fake user agent. Pull request 43087 followed the next day: the handshake now sends its own name, and `agy` 1.5.0, the version that only served allowlisted editors, is refused. The vendor's terms had said one thing for months, the tool's code had done another, and the tool's own commits are what settled which was true.

Google's answer moved too. A 26 October forum reply had already permitted T3 Code over the official ACP binary for a single user; the 1 December revision turned that into the rule for any ACP client and confined a violation to Antigravity access with an appeal. Google's AI Ultra pilot page then named T3 Code and said it does not need the pilot, because it runs the official runtime over ACP. A suspension reported on 3 December, two days after the revision, was lifted the next day; its owner later said an OpenCode plugin he had installed months earlier, polling in the background, was the likely trigger, not T3 Code.

What the case shows for the rule: the tool's code is the evidence, not the tool's statement and not the vendor's blessing. A dashboard or harness that only speaks ACP to the unmodified binary is on the permitted side of the line even when the same tool spent the previous week on the other side of it. And the suspension reports are not interchangeable: one had a proxy running minutes earlier, one had nothing, and Google has published a cause for neither.

## What Google does provide for quota, on the paid API

The Gemini API's quota story on Google Cloud is documented and meant to be automated. The Cloud Quotas API "provides Google Cloud service consumers with management and observability for resource usage, quotas, and restrictions of the services they consume", and the overview describes automating adjustments when a resource reaches 80% of quota, cloning quota configurations across projects, and serving customer quota requests. The AI Studio troubleshooting page lists the permissions behind its own dashboards: the usage dashboard needs `monitoring.timeSeries.list`, the rate limit dashboard needs `cloudquotas.quotas.get`, and the Viewer role can see dashboards without changing keys. So Google's own quota UI is built on the same documented interfaces a third party would call.

Two clauses bound how you may use them. The Google APIs Terms of Service, section 4d: "Google sets and enforces limits on your use of the APIs ... You agree to, and will not attempt to circumvent, such limitations documented with each API." The Cloud Acceptable Use Policy forbids using the services "to alter, disable, interfere with or circumvent any aspect of the Services" or to "test or reverse-engineer the Services in order to find limitations or vulnerabilities". Reading a documented quota is not circumvention. Reading an undocumented endpoint to get around what the documented one does not expose is much harder to defend.

## The account ban that was not

The story that made this gossip travel is the one Google answered directly. On 29 November 2026 Google published an update saying a widely shared account suspension was "a mistake on our part", that its automated systems look for signs of account hijacking, that "this temporary account suspension was not the result of Antigravity or Gemini usage", and that for actual policy violations "our standard approach is to disable access to that particular service (and we would warn the user first). If that service is disabled, it would not affect access to the rest of your Google account."

The same month Google opened an officially supported route for third-party agents: a pilot, through 9 January 2027, letting Google AI Ultra subscribers use Gemini 4 in seven named coding agents, with a separate allowance. The conditions are explicit: "Only connect your Google AI Ultra plan to officially listed eligible apps ... Using your subscription in unlisted apps, unofficial plugins, or proxies may result in permanent loss of access to this feature", and "Reusing an Antigravity login or unofficial plugin in a third-party app remains against Antigravity's Terms of Service." That is the clearest statement of the line: the account type and the app can be supported, the borrowed Antigravity credential cannot.

## The other providers

All six document how to read usage, and none of the terms I read restricts building a dashboard on it.

| Provider  | Documented way to read usage and limits                                                                                     | Who can call it                                                                           | Terms on building on it                                                                               |
| --------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| OpenAI    | Admin API `GET /organization/usage/*` and `GET /organization/costs`; Analytics usage dashboard; rate-limit headers          | Organisation owners and admins with an admin key                                          | Services Agreement 3.3(i) forbids violating or circumventing usage limits; reading them is documented |
| Anthropic | Admin API Rate Limits API (`/v1/organizations/rate_limits`); Usage and Cost Analytics API (beta); legacy usage and cost API | Claude Console organisations only, not the claude.ai Team plan, not an individual account | Commercial Terms D.4 forbids building a competing product or reselling the service                    |
| xAI       | Management API at `management-api.x.ai` with a separate management key; Usage Explorer in the console; rate-limit docs      | Enterprise and team admins                                                                | Management API exists to be automated; no monitoring restriction found                                |
| Mistral   | Admin API usage metrics (`POST /v1/admin/usage/query`, `GET /v1/admin/rate-limit`); billing usage and product analytics     | Organisation admins with an admin key                                                     | No monitoring restriction found                                                                       |
| Cohere    | Rate limits by key type and model; console keys page                                                                        | Any account holder                                                                        | No usage API found in the docs read; nothing forbids a dashboard over the documented limits           |
| Groq      | Rate limits at organisation level, returned in response headers; console Usage, Metrics and Limits pages; Projects          | Organisation members                                                                      | No monitoring restriction found                                                                       |

The gap that matters for this gossip is subscriptions rather than APIs. None of the six documents a quota API for a consumer chat subscription: the documented interfaces are organisation-level, keyed to admin credentials, and priced for API customers. A dashboard for a personal Gemini, ChatGPT or Claude subscription therefore has no supported interface to call, which is exactly why the tools that wanted one ended up on internal endpoints.

## Documented and rumour, side by side

| Claim                                                                    | Status                                                                                                                                           |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Google bans tools that read Gemini quota through internal APIs           | True for Antigravity consumer plans: terms section 6(a), the FAQ, and the February 2026 announcement that names "resources and quotas"           |
| Google bans the whole Google account for it                              | False as policy: Google's 29 November 2026 statement says the service is disabled, the account is not                                            |
| Google bans quota dashboards as a category                               | False: Cloud Quotas API, Cloud Monitoring and `agy usage --json` are documented and meant to be used                                             |
| Google bans harnesses                                                    | Partly: wrapping the unmodified Antigravity runtime over ACP or headless is permitted; reusing credentials or acting as a raw model proxy is not |
| Other providers ban quota dashboards                                     | Not found: all six publish usage or limit interfaces, and none of the terms read restricts reading your own usage                                |
| The viral account ban was caused by using Gemini with a third-party tool | False per Google: an anti-hijacking false positive, and the account was restored                                                                 |

## If you build one

- Read quota through the documented interface for the account type you have: Cloud Quotas API and Cloud Monitoring for a paid Gemini project, `agy usage --json` for one Antigravity login, an admin usage API for an organisation.
- Never reuse a first-party client's OAuth token, keyring entry or user agent to call a backend the vendor has not published. That is the specific act the Antigravity terms and every enforcement report describe.
- Do not build a multi-account view on a single-account command. The supported command reads the signed-in account; looping it over saved accounts is the pattern the suspended tools used.
- Keep the appeal path visible. Antigravity suspensions carry one, and Google says the rest of the account is untouched, so a user who hits it needs to know where to go.

## What was not checked

No account was created, no API called, no quota read. No enforcement action is documented publicly by name: the February 2026 announcement and the November 2026 statement are the company's own words, and the tool changes are the tools' own commits, but no list of suspended accounts exists to inspect. The forum answers quoted carry a "Regular" badge rather than a Google staff badge. One contradiction is left standing: the FAQ permits wrapping the unmodified harness, including headless CLI use, while a forum reply says running `agy -p /usage` from a third-party app "is not supported under consumer plans"; the newer documented `agy usage --json` is the safer reading, and Google has not reconciled the two in anything I read. xAI's per-response `cost_in_usd_ticks` field and its billing semantics were seen only in secondary write-ups and are not relied on here.
