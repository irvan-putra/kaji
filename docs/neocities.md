<!-- Source note for https://vanipy.com/kaji/neocities/ . AI-written (Instinct); not everything reviewed by Irvan. -->

# Neocities: no ads, no AI training, and the score behind the browse page

[Kaji](../) / Research · 27 Dec 2026

Source note for the page. Everything here was read on 27 Dec 2026 unless a date says otherwise. Nothing was signed up for, uploaded or tested, and no account was created.

## What the service says about itself

- About page: "Since 2013, Neocities has been a place for people build personal, static HTML websites" (their grammar), and "You own your site, we just host it. Download your files whenever you want."
- Homepage headline: "Create your own free website. Unlimited creativity, zero ads." Counters printed that day: 1,910,300 web sites; 61,640,287,941 site hits; 17,762,001,933 site visitors; 370,178,060 site updates.
- Homepage infrastructure claim: own anycast CDN "in over a dozen datacenters", HTTP/2 and SSL on subdomains.
- What you get: subdomain, in-browser HTML editor, file upload, CLI tool, per-site RSS, API; static files only, no server-side scripting.
- Wikipedia: launched 28 June 2013 by Kyle Drake as a successor to GeoCities, 10 MB per user at the start; 1,763,200 sites as of May 2026; backend written in Ruby. The net-neutrality protest of May 2014 to Feb 2015 is on the same page and was not checked elsewhere.

## How it pays

| What                         | Free    | Supporter, US$5/month |
| ---------------------------- | ------- | --------------------- |
| Storage                      | 1 GB    | 50 GB                 |
| Bandwidth                    | 200 GB  | 3,000 GB              |
| Stats history                | 90 days | Forever               |
| No advertising, ever         | yes     | yes                   |
| Full AI blocking control     | yes     | yes                   |
| Custom domains, SFTP, WebDAV | no      | yes                   |
| One-click backups            | yes     | yes                   |

- Supporter page: "Neocities has no advertising, we're 100% powered by people like you!"
- About page: "We do not put ads or watermarks on your site, and we do not sell your data to marketers or AI companies"; "Supporters and donors help us grow sustainably without compromising the principles that brought us here".
- Not checked: whether subscriptions and donations cover the CDN. The site publishes no accounts. No advertising inventory was seen on any page read.

## The AI stance

- Homepage section heading: "Zero Advertising, Zero AI Data Selling".
- The supporter page's "Full AI blocking control" row is ticked on the free plan too. The text behind it: "We don't sell data to AI companies or force badly designed AI blockers on you that lock out millions of legitimate users. Instead we empower you with control through a customizable, pre-populated robots.txt file."
- The template in practice: `petrapixel.neocities.org/robots.txt` serves search engines allowed, then about forty AI crawlers (AI2Bot, Amazonbot, anthropic-ai, Applebot-Extended, Bytespider, CCBot, ChatGPT-User, Claude-Web, ClaudeBot, cohere-ai, Diffbot, DuckAssistBot, FacebookBot, FriendlyCrawler, Google-Extended, GoogleOther, ...) commented out under "# If you do not want AI bots to crawl your site, remove the # from the following lines". So the block is opt-in per site and the default is open.

### The cost of the stance

Commit `90478bc` in `neocities/neocities`, titled "Access note", 12 Nov 2026, rewrote the README: it removed "The web site for Neocities! It's open source. Want a feature on the site? Send a pull request!", the Vagrant setup instructions and the CI badges, and added:

> Due to recent high levels of AI abuse on the internet, there is currently a delay in publishing the source code for the backend and a verification process for viewing the latest version.
>
> We're not closing the source code, we're being safe. We still want (human) developers to be able to access, audit, and make changes.

Access is requested by email with a name, a personal site on Neocities, a GitHub username, and "Evidence of your flawed humanity (photos with bad lighting, bad posts on old social media accounts, stories about your cat that only you think are interesting, potato gun related arrest records, etc)".

Meanwhile the homepage still says: "We publish the code that powers the site for inspection. We want to win your trust - not lock you in." The repository is public and carries the code up to that commit; the current version is behind the request. Repo state on 27 Dec 2026: 1,944 stars, last commit 12 Nov 2026, licence listed as "Other".

## The browse page

Served HTML on 27 Dec 2026: 100 sites a page, pagination to page 66; each entry a screenshot, a name, its view count and tags. Sort dropdown: "Special Sauce" (default, selected), Random, Most Followed, Last Updated, Views, Tipping Enabled, Oldest; a `robots` option is commented out in the HTML. Tags are described on the homepage as "our version of Web Rings".

### The score, from `models/site.rb` (`compute_scores`)

| Part             | Points      | Cap                   |
| ---------------- | ----------- | --------------------- |
| Followers        | 0.1 each    | 30, at 300 followers  |
| Views            | 0.0001 each | 20, at 200,000 views  |
| Ever featured    | 20 once     | 20                    |
| Likes            | 0.01 each   | 20, at 2,000 likes    |
| Profile comments | 0.01 each   | 10, at 1,000 comments |

Then, in order: multiply by 0.1 if more than 500,000 API calls, or no followers with more than 5 blocks, or a block-to-follower ratio above 0.06; multiply by 0.5 if following fewer than 5 sites or holding fewer than 10 files; multiply by 0.5 if fewer than 20 comments; divide by (days since last update ^ 0.3); cap at 100 and floor at 0.

### The floors, from `app/browse.rb`

| Sort                      | Who appears                                          |
| ------------------------- | ---------------------------------------------------- |
| `special_sauce` (default) | score > 1, unless a tag is being browsed             |
| `random`                  | score > 3                                            |
| `last_updated`            | score > 3                                            |
| `oldest`                  | score > 0.4                                          |
| `views`, `hits`           | score > 5                                            |
| `most_followed`           | more than 10,000 views and an update within 9 months |
| `newest`                  | more than 100 views (signed-in UI only)              |

`BROWSE_PAGINATION_LENGTH = 100`. The `hits` sort exists in the code and is commented out of the browse form.

A new site with ten files, no followers, no likes and no comments scores 0 and is therefore absent from every sort a visitor can pick. Even "Random" is random among sites above 3.

### Prior readings of the same code

- 44nifty, "What Makes Neocities' 'Special Sauce' Sort So Special", 18 Sep 2024: reads `models/site.rb` and gives the same weights and penalties.
- Mew151, "Finding The Neocities Algorithm": same formula, with the recency division.
- Neither is about the floors; the floor values are read from `app/browse.rb` on 27 Dec 2026.

## Caveat on the code

The project says the published source now lags the running code, and the last published commit is 12 Nov 2026. The formula and floors below are what the published source says; the live site may have changed them. The two 2024 writeups agree with the published source, so the formula has been stable for at least two years, but that is inference, not a check of production.

## Sources

- <https://neocities.org/>
- <https://neocities.org/about>
- <https://neocities.org/supporter>
- <https://neocities.org/browse>
- <https://petrapixel.neocities.org/robots.txt>
- <https://github.com/neocities/neocities> and commit `90478bc`
- <https://github.com/neocities/neocities/blob/master/models/site.rb>
- <https://github.com/neocities/neocities/blob/master/app/browse.rb>
- <https://en.wikipedia.org/wiki/Neocities>
- <https://blog.44nifty.com/2024/09/what-makes-neocities-special-sauce-sort.html>
- <https://www.mew151.net/cyber/neocities.html>
