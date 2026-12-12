# Kenong: a posting queue with an approval gate

Page: <https://vanipy.com/kaji/kenong/>

Asked by Irvan in the app on 12 Dec 2026: "this social media management feel lonely, let's create a project to manage social media account together with approval gates and scheduling to auto post it / reminder to do it manually". Kenong is the name he settled on, after rejecting Susun, Titip and Bedug: the gamelan instrument that keeps time and marks where each section begins.

This is a design page, not a build. No repository was created, no application code was written, no platform app was registered and nothing was posted.

## What the page says

- The accounts are @buildclub.indo on Instagram (the one that carries the club, since Build Club's global Instagram and LinkedIn belong to headquarters), the Build Club Indonesia WhatsApp broadcast behind s.id/BCINDO, PythonID on Telegram (t.me/PythonID) with its Luma event page, his own X and LinkedIn member profile, and the Python Indonesia LinkedIn company page, which is left out because a company page needs organisation-level API access and an admin role.
- Instagram is the only platform where a personal project gets real auto-posting with no paid tier and no app review: a professional account, a Meta app in Standard Access, a long-lived token valid 60 days, two calls per post. 100 API-published posts per rolling 24 hours, JPEG on a public URL, no scheduling parameter anywhere in the API.
- Telegram is free and review-free through the Bot API. LinkedIn member posting is free through the Share on LinkedIn product and w_member_social; company pages need the Community Management API and an approved application. YouTube uploads are free with their own quota bucket of 100 uploads a day.
- TikTok publishes but keeps every post private until the app passes TikTok's audit. X has no free tier in the current changelog: pay-per-use since 6 Feb 2026, $0.015 per post and $0.20 for a post containing a URL, which is the per-call charge Irvan says he does not accept, so it stays a named limit rather than an option. WhatsApp has no official API for Channels or groups at all, only unofficial providers that drive WhatsApp Web.
- The approval gate is one message per post carrying the image at publish size, the caption, the account, the time in WIB and the platform's own constraint line, with approve, edit and skip as replies. An approval is per post and expires.
- An unapproved draft never posts. It becomes a reminder and is marked missed. The queue holds the exact bytes, so a scheduled post is Kenong calling the platform at the right minute, and a missed slot is a reminder rather than a silent hole.
- The manual path is the same object as an auto-post with one field different: instead of an API call at the due time, the due time sends the caption, the image file, a checklist and a done reply that marks it posted, plus a nudge after an hour.
- Cost: every API on the page is free at the point of use except X. Hosting is the Biznet NEO server he already runs, GitHub Actions (standard runners are free on public repositories, but cron can start late), or a free VM.
- The first version is Instagram plus reminders, with Telegram, LinkedIn, YouTube, TikTok, X and any analytics waiting.

## What was checked, and how

- Instagram: the Instagram Platform overview (Standard Access is enough for apps that serve only accounts you own; Advanced Access needs App Review and Business Verification; no login flow needed for own accounts; long-lived tokens last 60 days), the Content Publishing guide (create container, then publish; JPEG only; media must be on a public server; Reels and Stories through the same path; 100 API-published posts per rolling 24 hours; no scheduling), and the Instagram API with Instagram Login page (no Facebook Page needed).
- Threads: the API overview (250 API-published posts per rolling 24 hours) and the posts guide (without advanced access for threads_content_publish, an app can only post as a Threads tester on itself).
- Telegram: the Bot API reference for sending messages to a channel or group, and the requirement that a bot be in the chat.
- LinkedIn: Share on LinkedIn (add the product in the developer portal to get w_member_social, then post) and the Community Management overview (company pages, application for access).
- X: the API changelog for pay-per-use launched 6 Feb 2026, writes at $0.015 per post and $0.20 with a URL from 20 Apr 2026, and the credit incentives.
- TikTok: the Content Posting API get-started page, including the unaudited-client restriction to private viewing and the video.publish scope.
- YouTube: videos.insert and the quota page (uploads have their own bucket, 100 a day by default, 1 unit each, reset at midnight Pacific).
- WhatsApp: a Meta developer community answer stating the Cloud API does not support sending to channels, and that it cannot post to groups either.
- Buffer's pricing page for the free plan (three channels, ten scheduled posts per channel), and the Postiz repository (AGPL-3.0, self-hostable).
- GitHub Actions billing: standard GitHub-hosted runners in public repositories are free.

## Not checked

- No platform app was created, no token obtained, no publish call made. Every platform claim is documentation, not a test.
- Whether @buildclub.indo is a Business or Creator account, and whether it is linked to a Facebook Page or a business portfolio, decides which of Instagram's three setups applies. Not checked.
- Who else administers @buildclub.indo. If another organiser holds admin, the token and the gate need their agreement.
- Whether Irvan is an admin of the PythonID Telegram group, and whether announcements go to the group or a separate channel.
- His X handle and how often he posts there.
- Whether X still offers any free allowance. docs.x.com refused the fetch, so the per-post prices come from X's changelog and the "no free tier" reading from third-party write-ups, which the page labels as such.
- Whether Instagram's own-accounts rule covers an account owned by a community rather than by him. Read as covered, not confirmed by an explicit statement.
- Real posting latency, image processing and failure behaviour on any API.

## Sources

- Instagram Platform overview: developers.facebook.com/docs/instagram-platform/overview
- Instagram Content Publishing: developers.facebook.com/docs/instagram-platform/content-publishing
- Instagram API with Instagram Login: developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login
- Threads API overview and posts: developers.facebook.com/docs/threads/overview, /docs/threads/posts
- Telegram Bot API: core.telegram.org/bots/api
- LinkedIn Share on LinkedIn: learn.microsoft.com/en-us/linkedin/consumer/integrations/self-serve/share-on-linkedin
- LinkedIn Posts API and Community Management overview: learn.microsoft.com/en-us/linkedin/marketing/community-management/
- X API changelog: x-preview.mintlify.app/changelog (X's documentation preview host)
- TikTok Content Posting API, Direct Post: developers.tiktok.com/doc/content-posting-api-get-started
- YouTube Data API videos.insert and quota cost: developers.google.com/youtube/v3/docs/videos/insert, /youtube/v3/determine_quota_cost
- Meta developer community: "Sending message to WhatsApp channel using Cloud API", developers.facebook.com/community/threads/742260424389264/
- GitHub Actions billing: docs.github.com/en/billing/concepts/product-billing/github-actions
- Buffer pricing: buffer.com/pricing; Postiz: github.com/gitroomhq/postiz-app
- Bluesky posting: docs.bsky.app/docs/tutorials/creating-a-post

All vendor pages read on 12 Dec 2026.
