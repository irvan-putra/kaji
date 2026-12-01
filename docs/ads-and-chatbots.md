# Who does the chatbot work for? Notes on internet advertising and agentic commerce

Markdown copy of https://vanipy.com/kaji/ads-and-chatbots/ . Irvan's own words (1 Dec 2026), lightly corrected for obvious typos only. An opinion, not research: the Meta Muse / Stripe Link claim is his impression and unverified, and the line attributed to Yoga is not a confirmed quote: Irvan asked Yoga afterwards, and neither is sure of the exact words, though Yoga agrees with the concept.

## Pay per view, pay per conversion

I have been thinking: initial internet advertising isn't really interesting, because it is just pay per view or pay per click, and a lot of fraud happens because of it. It is easy to automate digital visits.

It works better when pay per conversion happens, because it is harder to fake. It may not be good for derivative signals, though, because fraud with paying actual customers who leave good reviews does happen in ecommerce.

## Chatbots as advertising space

Now, with chatbots actually becoming a place for advertising, there is a principal-agent problem. The end user of the chatbot wants the best use of their money, but the advertisers paying the chatbot actually want to influence the customer candidates.

## Meta Muse and Stripe Link

Meta Muse seems okay with this arrangement? Their partnership with Stripe Link, to get a commission for each transaction from the chatbot, seems to be working. (This is my impression, not checked.)

## Something to read

Someone wrote about it: [Agentic Commerce and Cart Construction](https://stratechery.com/2026/agentic-commerce-and-cart-construction/) (Stratechery, 2026).

## What marketing is for

I think Yoga explained (but I am not exactly sure about his exact words) that marketing is ideally about the discovery of a proper match between customer and supplier, but maybe it is just corrupted: the supplier wants to sell bad products or services, and the customer just wants to buy at the least cost.

Update, 1 Dec 2026: I asked Yoga. He is no longer sure of his exact words either, but he agrees the concept is right.

Related idea, 1 Dec 2026: I suggested to Yoga that customers bargaining collectively could be one answer, for example through Customer Commons' "My Terms" work (IEEE 7012). In short, a customer's software agent points to a standard set of terms, mainly about personal data and privacy, and the seller's agent accepts one, instead of the customer accepting the seller's contract; negotiating individual terms is outside the standard. Overview: [My Terms Overview from IIW 40](https://customercommons.org/2025/04/18/my-terms-overview-from-iiw-40/) (Customer Commons, 18 Apr 2025).

Another idea, 1 Dec 2026: I also think customer data terms should not only cover which data a customer provides in exchange for which benefit. There should be a "data ambassador" that acts on the customer's behalf: for an important negotiation we don't send a message, we send an ambassador. The article I read that is closest to this is [Data stewardship: Collective bargaining for privacy](https://www.orfonline.org/expert-speak/data-stewardship-collective-bargaining-for-privacy-74488) by Astha Kapoor (ORF, 3 Oct 2020). It argues that data stewards, acting as representatives of a group, can collectivise bargaining with platforms. I recall it covering many solutions beyond collective bargaining alone, but I am not sure of the full list. Reading it again, it names trusts, cooperatives and unions as forms a steward can take. The word "ambassador" is my own; the article does not use it.

Another approach, 1 Dec 2026: I am also looking into [Solid](https://solidproject.org/), though I do not fully understand it yet. As its site describes it, Solid is a project from Tim Berners-Lee, the creator of the web, that gives people direct control over their own data: you get a personal online data store (a "Pod") and use Solid apps with it. It looks like a different flavor from collective negotiation through trusts or unions: individual control through infrastructure. Both seem to answer the same question, who the data works for.

Still exploring, 1 Dec 2026: my notes on the data-ownership landscape, which are my opinions and not a review. I think Google and Meta became centralized data processing factories because there was no way to do it in a decentralized way. That is why these projects matter to me. Related reading I was pointed to: Ben Thompson's [Data Factories](https://stratechery.com/2018/data-factories/) (Stratechery, 2 Oct 2018). It describes Facebook, and by extension Google, as a data factory that takes in data from users, content providers and advertisers and turns it into targetable profiles, and it argues regulators should make such companies show users that processed output and not only the raw data they uploaded. It is about how the factories work, not about why they ended up centralized; that part is my own opinion. Solid confuses me, and the name is too generic to search for. (It used to live at [solid.mit.edu](https://solid.mit.edu), now [solidproject.org](https://solidproject.org/).) I find the [AT Protocol's Personal Data Server](https://atproto.com/specs/account) model easier to grasp, at least for public data: its spec describes an account hosted on a PDS that provides repository hosting, authorization and blob storage. I also like [webxdc](https://webxdc.org), the mini apps you share in a chat such as Delta Chat. As I see it, the code travels to the data instead of the data being sent everywhere, so the mini app does not have to think about login or sync; its site says the chat messenger takes care of delivery, encryption and identity. It all feels like the Mastodon / ActivityPub / Fediverse world now. The one I am most interested in is the Spritely Institute's [Goblins](https://spritely.institute/goblins/), which its site calls a distributed object programming environment where objects can live anywhere on the network.
