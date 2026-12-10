# usaciv: Karpathy's 7-hour Claude Code map of the US — source note

Read 29 Nov 2026. Published page: <https://vanipy.com/bendang/notes/usaciv/>

## What was read

- The New Stack, "Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and
  skipped a few states.", Amanda Caswell, 28 Nov 2026: <https://thenewstack.io/karpathy-claude-code-map/>
- App page (confirmed live, not exercised): <https://karpathy.ai/usaciv/>
- Karpathy's X post, as cited by the article and HN:
  <https://x.com/karpathy/status/2125779541952246039>
- HN discussion: <https://news.ycombinator.com/item?id=50659042>

## Claims (from the article, itself reporting Karpathy's post)

- Civilization-style interactive map of the US populated with real data; built by Claude Code
  desktop with Opus 5.5, medium reasoning effort, ultracode enabled.
- Seven hours, about 45,000 lines of code. Claude handled data acquisition and reconciliation, the
  domain model and the application.
- 31 public data sources: Census Bureau, BEA, BLS, EIA, USGS, FEMA, among others. Reconciled onto a
  25 km hexagonal grid.
- 19 visualization lenses; 524 metropolitan areas in detail; tables and scatter plots over 3,100+
  counties, in-app.
- Civ translation: gold yield is GDP. San Jose gets a Campus district (1 in 4 workers are
  engineers/programmers/scientists vs 1 in 14 nationally); Detroit is "Motor City"; wonders from national park attendance and university research spending.
- "Claude decided to skip a few states and territories sry" — cause not explained in the post.
- Source code available through the app's help menu. Session ended with about half the weekly Claude
  usage allowance left; further development suggested for someone else.

## Verification framing (the article's)

- Validation of a build like this can cost more engineer time than the agent spent producing it.
- Tests written against a flawed transformation reinforce the error; coverage requirements must be
  set independently of the implementation.
- The post does not state session cost or how much human work was involved.

## Not done

- The app was not exercised; the quoted figures are the author's/article's claims, unverified by us.
- The X post was not read directly (paywalled/JS); its URL is as cited by the article and HN.

## Spawned work

- irvan-putra/bendang — the same idea for Indonesia: <https://github.com/irvan-putra/bendang> ·
  <https://vanipy.com/bendang/> (v0: 38 provinces, population/area/density lenses, dated sources).
