# cetakan: a deploy for things that are not static files

Page: <https://vanipy.com/kaji/cetakan-deploy/>

Asked by Irvan on WhatsApp, 9 Dec 2026, quoting the cetakan README line under "What it does not include": "A deploy for anything but static files." The question was "any suggestions on how to do that?".

This note records what was checked and what the page recommends. The page itself is the review he picks from.

## The four paths

- A container image run on a host the template user brings: Dockerfile, compose file, a tiny Node server, a CI job that builds it and curls `/health`, push to GHCR.
- A PaaS blueprint: one vendor config file (`fly.toml`, `render.yaml`, `railway.json`) pointing at the same image.
- Serverless or edge: a Cloudflare Worker or Pages Function, Deno Deploy, or the same container on Cloud Run.
- GitHub Actions as a job runner: a scheduled workflow and a Node script, for work that is a clock rather than a server.

## What the vendor pages said, read 9 Dec 2026

- Cloudflare Workers, <https://developers.cloudflare.com/workers/platform/pricing/>: Free plan 100,000 requests a day, 10 ms CPU per invocation. Paid plan is a $5/month minimum per account with 10 million requests and 30 million CPU-ms included, then $0.30 per million requests and $0.02 per million CPU-ms. A spending limit is documented and can stop new invocations. Requests for static assets are free and unlimited. Pages Functions run on the same plans.
- Cloudflare Containers, <https://developers.cloudflare.com/containers/pricing/>: no free tier. Included in the Workers Paid $5/month: 25 GiB-hours, 375 vCPU-minutes, 200 GB-hours a month; billed for every 10 ms a container is running.
- Fly.io, <https://fly.io/docs/about/pricing/>: Free plan gives $1 of credit without a card and $5 of usage a month once a card is added, up to 3 Machines; every organization needs a card on file. Smallest always-on Machine $2.19/month (shared-cpu-1x, 256 MB), 512 MB $3.69/month. Outbound data $0.02/GB in North America and Europe, $0.04/GB in Asia Pacific.
- Render, <https://render.com/docs/free> and <https://render.com/pricing>: free web service is 512 MB, spins down after 15 minutes without inbound traffic, takes about a minute to wake, and the docs say not to use it for production. Paid compute plans bill per second.
- Railway, <https://railway.com/pricing/>: Free plan is $0 with $5 of usage credits every month, no card, 1 project with up to 3 services, up to 1 vCPU and 0.5 GB RAM per service, services sleep after 5 to 10 minutes without outbound traffic. Hobby is $5 minimum with a card, usage past the credits billed.
- Deno Deploy, <https://deno.com/deploy/pricing>: Free 1 million requests a month, 20 GiB egress, 10 CPU-hours; Pro $20/month.
- Google Cloud Run, <https://cloud.google.com/run/pricing>: free tier 2 million requests and 180,000 vCPU-seconds a month (us-central1, aggregated per billing account), then billed; a Google Cloud billing account is required.
- GitHub Actions limits, <https://docs.github.com/en/actions/reference/limits>: 6 hours of execution per job on GitHub-hosted runners. Billing, <https://docs.github.com/en/billing/concepts/product-billing/github-actions>: standard runners in public repositories are free.
- Scheduled workflows, <https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows>: in a public repository they are disabled automatically after 60 days without repository activity.
- GitHub Pages limits, <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits>: 1 GB site, 100 GB a month of soft bandwidth, 10 builds an hour unless the site is built by a custom Actions workflow.
- DigitalOcean Droplets, <https://www.digitalocean.com/pricing/droplets>: Basic 512 MiB $4/month, 1 GiB $6/month.
- Oracle Always Free, <https://www.oracle.com/cloud/free/>: Arm Ampere A1 compute is always free; accounts left idle for 30 days or more may be suspended or terminated.
- NEO App, <https://neoapp.id/>: from Rp50/hour, top-up from Rp100,000, no monthly contract, free subdomain and SSL.

## What the page recommends

A container as the default, a scheduled Actions job as the second example, Workers documented but not shipped, no PaaS config files, and GitHub Pages left alone for the site. Both shipped paths cost nothing, need no account and no card, and name no vendor. The reasoning and the cost to the template are on the page.

## Unverified

- Nothing was signed up for, deployed or run. No card was added anywhere.
- Whether Cloudflare asks for a card during free-plan signup was not tested.
- Rupiah figures come from the exchange rates recorded on the free-hosting page (13 Nov 2026) and were not refreshed.
- Render's paid prices were not extracted; only its free-instance facts were read.
- Koyeb, Vercel, Netlify and Supabase were not checked.
- Whether Fly, Railway, Render and Cloud Run offer a hard spending stop equivalent to Cloudflare's was not checked. Their pricing pages document included amounts, not a stop.
