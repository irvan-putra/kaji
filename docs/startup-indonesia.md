# Startup Indonesia: the Komdigi startup directory, read

Markdown copy of <https://vanipy.com/kaji/startup-indonesia/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 11 Dec 2026

Irvan sent <https://startupindonesia.id/about> on 11 Dec 2026 and asked for a note that is plain and dense where their site is branded. Everything below was read from the site itself on that date: the About page, the four directories, one profile of each kind, the nine insight articles, the page source, and the search index the directory queries. Counts were recomputed from that index rather than copied from their headline cards, and each number below says where it came from. Nothing was signed up for or submitted.

## What it is

**Verified (About page):** Startup Indonesia is "an initiative of the Ministry of Communication and Digital Affairs (Komdigi) together with Tech in Asia to map the startup and technology innovation ecosystem in Indonesia". The collaboration block lists Komdigi as _Initiator_, and Tech in Asia and iDNA as _Collaborators_. That is the whole of the About page's organisational detail: no launch date, no legal entity, no team, no funding source, no editorial policy, no privacy or terms page (both return 404), and no statement of who owns the data.

**Verified (page source):** the site is a Next.js front end over a Payload CMS, bilingual (EN/ID), with a free newsletter and a "Register your company" button. Registration is not a form on their site: it opens a JotForm (<https://form.jotform.com/261401109064041>). Corrections to an existing profile go through a second JotForm, via the "Verify here" link on every profile (<https://www.jotform.com/form/261440337147049>). The FAQ says the team reviews each submission before it appears, and that a startup can be listed without ever having raised money.

**Unverified:** whether Komdigi or Tech in Asia does the curation. The About page says the "Startup Indonesia team" reviews submissions without saying whose team that is, and the insight articles credit "Source: Tech in Asia" for their data.

## What it holds

**Verified (search index, counted 11 Dec 2026):** the directory queries its own Meilisearch index, and that index holds the records behind the public pages. Counted there, not taken from the homepage:

| Records           | Count | Detail                                                                                   |
| ----------------- | ----- | ---------------------------------------------------------------------------------------- |
| Startup profiles  | 1,079 | 714 marked active, 365 marked inactive                                                   |
| Investor profiles | 102   | 86 active, 16 inactive                                                                   |
| Program profiles  | 30    | 28 incubator/accelerator, 2 community; 19 private, 11 ministry; 10 open for registration |
| Insight articles  | 9     | all dated 13 Mar to 29 May 2026                                                          |

Every startup profile also has a public page: the startups sitemap carries exactly 1,079 URLs, and the investors sitemap 102. Founding years run from 1993 to 2026, with the peak at 2015 (110 startups), then 2018 (104), 2020 (98) and 2021 (94). The four years since are thinner: 2023 has 31, 2024 has 19, 2025 has 15 and 2026 has 17, which is what a directory that fills in founding year on submission would look like while recent companies are still arriving.

**Verified (profiles):** a startup page carries industry and business type (both multi-value), operational status, founding year, headquarters province and country, countries of operation, founders and C-level with role and active status, the governance and fundraising labels, a funding history with round, month, investor, amount and a source link, related press articles, and website and social links. An investor page carries investor type, sector and stage focus, leaders, total funding involved, portfolio size, and, where they exist, founder reviews of the fundraising process from Glasswall Tech in Asia with a score and a response count (East Ventures: 4.2 from 68 responses). A program page carries organiser, program type, startup stage, whether registration is open, and a description.

**Verified (empty fields):** two fields the site's own code carries have no data at all. No startup has a business stage set (a filter on "business stage is not null" returns nothing), and the "Startup Business Maturity Index" field is null on every profile. The i18n strings for a "Business Stage Calculator" tool are in the bundle, but /tools and /business-stage both return 404: it is not published.

## The numbers on the site

**Verified (homepage, 11 Dec 2026):** the homepage shows eight cards and dates them "Last updated on 2 November 2026": 1,079 registered startups, 102 registered investors, 5 programs/communities/incubators, 50 ecosystem enablers, 51 green technology startups, 103 AI-based startups, 233 women-founded startups, 32 startups outside Java.

**Where they disagree with the directory:** the homepage says 5 programs; the program directory has 30 profiles. Its own stored record for that card carries 30 against a previous value of 5, and for ecosystem enablers 1,096 against 50, while the page renders 5 and 50. Two cards are live counts and two are not, and the page does not say which. The label counts do move: the homepage's 233 women-founded startups reads 234 in the index today, so the index is ahead of the card that quotes it.

**Verified (labels, index, 11 Dec 2026):** 103 AI-based, 51 green technology, 19 sharia-based, 234 women-founded (the label says at least one founder is a woman), 16 public companies, 384 registered in the Komdigi PSE registry, and 38 startups with the separate "Fundraising" activity mark. AI-based and green technology match the homepage exactly; women-founded does not.

**Verified (index):** the 1,079 split 714 active and 365 inactive, so a third of the directory is companies the site itself marks as no longer operating. That is the most useful thing in the data and it appears nowhere on the homepage.

## How the coverage is shaped

**Verified (index facets, 11 Dec 2026).** Industry and business type are multi-value, so these columns sum past 1,079.

| Industry                              | Startups | Industry          | Startups |
| ------------------------------------- | -------- | ----------------- | -------- |
| Digital technology and infrastructure | 965      | Agriculture       | 63       |
| Services                              | 286      | Property          | 58       |
| Trade                                 | 227      | Green technology  | 48       |
| Finance                               | 195      | Game              | 29       |
| Consumer                              | 135      | Tourism           | 29       |
| Media                                 | 128      | Transport         | 25       |
| Logistics                             | 94       | Automotive        | 20       |
| Manufacturing                         | 79       | Telecom           | 5        |
| Health                                | 70       | Energy            | 1        |
| Education                             | 67       | Food and beverage | 1        |

**Verified:** the country is one market in practice. Headquarters provinces: DKI Jakarta 878, West Java 65, Banten 47, East Java 26, Yogyakarta 19, Bali 12, Central Java 12, then 15 more provinces with between one and four each, and one record with no province at all. That is 81% Jakarta and 32 startups outside Java, which matches the homepage's 32. Business models: B2B 792, B2C 673, B2B2C 152, C2C 32, B2G 30, C2B 7, B2B2G 3.

**Verified:** 833 of the 1,079 have a latest funding round recorded and 246 have none, which is not the same as "unfunded" (a round can be undisclosed). By round: Seed 430, Bridge 129, M&A 65, Series A 60, Early stage 40, Pre-series A 35, Strategic investment 27, Grant 25, Series B 10, Late stage 5, Debt 3, product crowdfunding 2, unspecified 2. Investor side: 50 venture capital firms, 29 corporate venture arms, 12 private equity, 7 other institutions, 4 angel or family office; stage focus is mostly Seed (41) and Series A (26).

## How the filtering works

**Verified (directory pages):** both directories are client-side search over that index, with the filters and the result page in the URL, so a filtered view can be linked and shared. Startups: seven quick buttons (six labels plus Fundraising), then operational status, province, industry, business type, market segment, latest funding round, keyword search, and a sort of Name A-Z or Z-A. Investors: operational status, location, investor type, sector focus, round focus, portfolio size, keyword search, sort. Above the filters sits a province map; the page says picking a region shows its data in detail.

**Verified (browser):** results come 20 at a time and load as you scroll. There is no total count anywhere on the page, no page numbers and no way to jump to the end, so "how many match" is only knowable from the index. Two of the filters the FAQ describes are not in the UI: the FAQ lists "Open to academic collaboration" among the eight most-searched filters, and no such button exists.

**Verified (broken links):** the industry and business-type chips on a profile link back into the directory with the English label (`/startups?industries=Finance`, `/startups?businessTypes=Investment technology`), and both return "No companies found". The index stores the Indonesian value: `?industries=Finansial` and `?businessTypes=Teknologi%20investasi` return 20 results. The same applies to any query parameter the page does not know: an unknown parameter such as `page=2` also returns nothing rather than being ignored.

## Links that are worth having

**Verified (opened 11 Dec 2026):** the filters travel in the URL, so these go straight to a view. Each count is from the index; the two label links and the status, province, fundraising and industry links were also opened in a browser and returned results. The values are the index's own facet values, in Indonesian, which is why the English label from a profile page does not work.

| View                           | Link                                                                       | Count |
| ------------------------------ | -------------------------------------------------------------------------- | ----- |
| AI-based startups              | <https://startupindonesia.id/startups?labels=Berbasis%20AI>                | 103   |
| Green technology               | <https://startupindonesia.id/startups?labels=Berbasis%20teknologi%20hijau> | 51    |
| Women-founded                  | <https://startupindonesia.id/startups?labels=Dirintis%20perempuan>         | 234   |
| Registered in the PSE registry | <https://startupindonesia.id/startups?labels=Terdaftar%20PSE%20Komdigi>    | 384   |
| Public companies               | <https://startupindonesia.id/startups?labels=Perusahaan%20terbuka>         | 16    |
| Sharia-based                   | <https://startupindonesia.id/startups?labels=Berbasis%20syariah>           | 19    |
| Actively raising               | <https://startupindonesia.id/startups?fundraisingActivity=Fundraising>     | 38    |
| Marked inactive                | <https://startupindonesia.id/startups?operationalStatus=inactive>          | 365   |
| Jakarta                        | <https://startupindonesia.id/startups?province=DKI%20Jakarta>              | 878   |
| Finance                        | <https://startupindonesia.id/startups?industries=Finansial>                | 195   |
| Investor directory             | <https://startupindonesia.id/investors>                                    | 102   |
| Program directory              | <https://startupindonesia.id/program>                                      | 30    |

The other filterable fields, if you want to build a view yourself: `industries`, `businessTypes`, `businessModels`, `latestFundingRound`, `foundedAtYear`, `operationalCountries`, `headquarters.country`, `investors`, `sortBy`. Filters combine, and the page shows how many are active.

## The insight centre

**Verified:** nine articles, all from 13 March to 29 May 2026, all credited "Source: Tech in Asia", each a short written piece with charts embedded from Flourish rather than an interactive tool of their own. The centre describes itself as interactive visualisations; what is actually there is text plus embeds. They are the only analysis on the site, and they are nine articles old by a season.

- [Indonesia's AI startup ecosystem dominated by enterprise solutions](https://startupindonesia.id/insight-center/ekosistem-startup-ai-indonesia-didominasi-solusi-enterprise), 29 May 2026
- [List of startup incubator and accelerator programs](https://startupindonesia.id/insight-center/daftar-program-inkubator--akselerator-startup-di-indonesia), 17 Mar 2026
- [Exit routes: IPOs and M&A over the past decade](https://startupindonesia.id/insight-center/jalur-keluar-startup-indonesia-peta-ipo-dan-ma-dalam-satu-dekade-terakhir), 17 Mar 2026
- [The pentahelix support landscape](https://startupindonesia.id/insight-center/lanskap-pendukung-pentahelix-untuk-transformasi-digital-indonesia), 17 Mar 2026
- [Funding distribution and the challenges facing women founders](https://startupindonesia.id/insight-center/distribusi-pendanaan-startup-dan-tantangan-pendiri-perempuan), 17 Mar 2026
- [Sector distribution and business activity types](https://startupindonesia.id/insight-center/peta-startup-indonesia-sebaran-sektor-dan-jenis-kegiatan-usaha), 17 Mar 2026
- [Investor dry powder behind the investment slowdown](https://startupindonesia.id/insight-center/tumpukan-dry-powder-investor-di-balik-perlambatan-investasi-startup-indonesia), 17 Mar 2026
- [Funding trends over the past decade](https://startupindonesia.id/insight-center/tren-pendanaan-startup-indonesia-dalam-satu-dekade), 13 Mar 2026
- [Startup distribution across Indonesia by province](https://startupindonesia.id/insight-center/peta-sebaran-startup-di-indonesia-per-provinsi), 13 Mar 2026

**Read against the directory:** the AI article counts "at least 86 Indonesian AI startups" while the AI-based label now covers 103, and puts 87% of them in Jakarta against 81% of all startups. The province article's concentration finding holds in today's data either way.

## How fresh it really is

**Verified:** the homepage says "data updated every day". The dates on the site say otherwise. The homepage stat block is stamped 2 November 2026; the startups directory carries a last-updated stamp of 24 November 2026 in the payload it serves; every sitemap entry was last modified on 24 November 2026. On 11 December 2026 the newest of those stamps is 17 days old, and the headline numbers are 39 days old.

**Verified:** the data does change without the page changing. The women-founded count moved from 233 to 234 while the card that quotes it still says 233, and the program card renders 5 where the stored record says 30. Treat any single number on this page as a reading with a date, not as a live figure.

## Getting at the data

**Verified (probed 11 Dec 2026):** there is no export, no download link, no CSV and no documented API anywhere on the site. There are two ways in anyway, and only one of them works.

**The CMS API is closed.** The Payload REST API answers, but the collections that matter are refused: `/api/companies`, `/api/programs`, `/api/cities`, `/api/provinces`, `/api/businessTypes`, `/api/countries`, `/api/articles` and `/api/users` all return 403 "You are not allowed to perform this action". Only reference data is open: `/api/industries` returns 200 (21 records, of which 5 come back) and `/api/media` returns 200 (15,440 media records).

**The search index is open.** The directory runs on Meilisearch at `https://startupindonesia.id/search`, and the search-only key it uses is in the public page bundle, so `POST /search/multi-search` answers from a script with no account. It carries four indexes: `startups`, `investors`, `programs`, `articles`. It supports keyword search, filters on the fields listed above, facets, sorting, and paging up to 1,000 hits per query, which is less than the 1,079 startups, so a full copy needs sharding by a filter such as operational status (714 plus 365 works). Everything on this page was counted that way.

**Our reading:** it is undocumented, unversioned and carries no promise. It is also the only way to answer a question the site will not answer for you, such as "how many of these are still alive", "how many have funding data" or "which provinces are actually covered". If it breaks, the directory breaks with it. Do not build anything on it that has to keep working; do use it to check a number before quoting it.

## What to trust and what not

- **"1,079 startups" is a registry, not a count of live companies.** 365 of them are marked inactive by the site itself.
- **Funding data is partial and old.** 246 of 1,079 have no round recorded, and many rounds show "Undisclosed" for the amount. Funding entries carry a news link and a month, not a valuation or a verified closing.
- **Founder and leadership rows are unverified.** They are names, roles and an active/inactive flag with no source link, unlike the funding entries.
- **Profiles drift.** One profile's Instagram field holds two accounts concatenated into one broken link; one startup has no province at all. Small things, but they mean a field being filled is not proof it is right.
- **Coverage is Jakarta and digital.** 81% of headquarters are in Jakarta and 965 of 1,079 carry the digital technology and infrastructure industry, so a query like "logistics startups in Sulawesi" has almost nothing behind it. The insight article on distribution makes the same point about support programs.
- **The English and Indonesian labels do not match the index.** Directory links the site generates from a profile return nothing; see above.
- **The ecosystem assessment is not data.** <https://startupindonesia.id/ecosystem> is a self-assessment instrument for city and regency governments, with the 2026 document submission closed on 5 June 2026. No index or results from it are published on the site, so the page is a method, not a finding.

## Sources

- <https://startupindonesia.id/about>, [the homepage](https://startupindonesia.id/), the [startup](https://startupindonesia.id/startups), [investor](https://startupindonesia.id/investors) and [program](https://startupindonesia.id/program) directories, [the insight centre](https://startupindonesia.id/insight-center) and [the ecosystem page](https://startupindonesia.id/ecosystem), read 11 December 2026.
- Profiles read in full: [Sribuu](https://startupindonesia.id/startups/sribuu) (a startup marked inactive), [East Ventures](https://startupindonesia.id/investors/east-ventures) (an investor with a Glasswall score), [Astranauts](https://startupindonesia.id/program/astranauts) (a program with registration open), and one insight article in full.
- The sitemaps at `/startups/sitemap.xml`, `/investors/sitemap.xml`, `/program/sitemap.xml` and `/insight-center/sitemap.xml`, and the JSON payloads and JavaScript bundle behind the directory pages.
- The site's own search endpoint, `POST https://startupindonesia.id/search/multi-search`, queried read-only on 11 December 2026 for the counts, facets and the 1,079-record set used above.
- Not checked: any startup or investor claim against a third source (funding rounds, founder roles, operating status), the Flourish charts behind the articles, the ID-language site, and anything behind the registration and correction forms. Nothing was submitted.
