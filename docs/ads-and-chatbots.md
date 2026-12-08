# Who does the chatbot work for? Notes on internet advertising and agentic commerce

Markdown copy of https://vanipy.com/kaji/ads-and-chatbots/ . Irvan's own words (1 Dec 2026), lightly
corrected for obvious typos only; the sections from the Stratechery notes onward were added later
that day. An opinion, not research.

## Pay per view, pay per conversion

I have been thinking: initial internet advertising isn't really interesting, because it is just pay
per view or pay per click, and a lot of fraud happens because of it. It is easy to automate digital
visits.

It works better when pay per conversion happens, because it is harder to fake. It may not be good
for derivative signals, though, because fraud with paying actual customers who leave good reviews
does happen in ecommerce.

## Chatbots as advertising space

Now, with chatbots actually becoming a place for advertising, there is a principal-agent problem.
The end user of the chatbot wants the best use of their money, but the advertisers paying the
chatbot actually want to influence the customer candidates.

## Meta Muse and Stripe Link

Meta Muse seems okay with this arrangement? Their partnership with Stripe Link, to get a commission
for each transaction from the chatbot, seems to be working.

That last part is my impression. What the sources say, kept apart:

- **Announced.**
  [Stripe's announcement](https://stripe.com/newsroom/news/stripe-helps-meta-muse-shop-with-link) (8
  Sep 2026): Meta integrated Link's wallet for agents with Muse for US consumers, and the user
  approves each purchase total in the chat. It says nothing about a commission or results.
- **Claimed.**
  [Fortune](https://fortune.com/2026/10/22/mark-zuckerberg-meta-muse-stripe-credit-limit-shopping/)
  (22 Oct 2026) reports what Zuckerberg said on Meta's earnings call: more than 10 million people in
  the US and Canada set up Muse agents; a quarter of them use it daily; shopping is the most common
  use, with an average purchase over $200; Meta had partnered with Stripe from the start and had to
  work with it to raise credit limits in the first week, because volumes were above expectations.
  Fortune also reports that Meta plans to charge businesses a fee when Muse helps complete a sale,
  and Zuckerberg said he expects a model where Meta gets a percent of the value it helps create.
  These are his statements, not independent figures, and Stripe declined to comment to Fortune.
- **Still open.** Whether this is a proven business model. Thompson says it is not obvious and that
  Muse transactions are often blocked. Usage and spend are not the same as a business model.

## What the Stratechery article argues

Ben Thompson wrote about this on Stratechery:
[Agentic Commerce and Cart Construction](https://stratechery.com/2026/agentic-commerce-and-cart-construction/)
(30 Nov 2026). Below are my notes on what he argues. They are Thompson's claims as I read them, not
mine; my own take comes after. He discloses that Stratechery is presented by Stripe, and Stratechery
may be partly behind a subscription.

- **Definitions focus on the wrong thing.** He starts from Black Friday figures posted by Stripe's
  chief economist (agentic spend up 95% on the previous Friday, shoppers up 49%, a third of them
  buying with an agent for the first time) and Eric Seufert's three kinds of third-party agentic
  commerce (hard, soft and agentic discovery). He says these are over-focused on the transaction,
  which he sees as the least compelling part.
- **The real job is cart construction.** His example is his producer Jim filling a cart at B&H while
  Thompson only clicked buy, and the same workflow with Claude for studio monitors, where his
  requirements were themselves an output of the agent's work. He counts his many project purchases
  as agentic in spirit even though he clicked "buy" every time.
- **Partner, not purchaser.** The agent you want to buy with is the one that helped you work out the
  solution. He calls today's shopping agents, such as Amazon's Alexa for Shopping, a "V1" that moves
  the old model onto the new medium, like early banner ads.
- **The business model is not obvious.** He says Zuckerberg wants a meaningful percentage of Muse
  transactions, but that transactions are not the culmination of agentic shopping and that Muse
  transactions are being blocked often. Amazon's ads inside Alexa for Shopping seem reasonable to
  him for an agent that only transacts, but for a trusted partner he does not want to wonder whether
  recommendations are incentivized by a third party. Charging both the user and the purchases could
  work, but limits the market to people willing to pay.
- **His answer is ads outside the conversation.** He expects ads, but not inside the agent or
  mid-conversation. He argues Meta is the company placed to use what an agent learns about you, and
  that Instagram is the right place to show it. He calls Muse's launch promise not to share
  conversations with Meta's ad systems a mistake.
- **Consumer is different from enterprise.** Agents in enterprise are about automation of existing
  needs; he sees consumer agent spending as economically expansionary.

## Where I meet Thompson, and where I differ

Thompson's worry about a partner whose recommendations might be incentivized by a third party is the
same principal-agent problem as this essay's main point: the user wants the best use of their money,
while the party paying for the chatbot wants to influence them. His way out is to keep ads out of
the conversation and show them somewhere else, such as Instagram; this essay does not say that. On
Muse and Stripe Link, the Announced, Claimed and Still open labels above stand, and Thompson's "not
obvious" is the open part.

_My opinion:_ yes, Muse gets blocked, but I read that as just a transition thing, like internet ads
in the early days, when it was all about filling pages and misclicks.

## What marketing is for

I think Yoga explained (but I am not exactly sure about his exact words) that marketing is ideally
about the discovery of a proper match between customer and supplier, but maybe it is just corrupted:
the supplier wants to sell bad products or services, and the customer just wants to buy at the least
cost.

I asked Yoga. He is no longer sure of his exact words either, but he agrees the concept is right.

Marketing should ideally be about getting the proper fit, decreasing buyer remorse, and building
trust over time.

## On the customer's side: bargaining, ambassadors and personal data

**Collective bargaining.** I suggested to Yoga that customers bargaining collectively could be one
answer, for example through Customer Commons' "My Terms" work (IEEE 7012). In short, a customer's
software agent points to a standard set of terms, mainly about personal data and privacy, and the
seller's agent accepts one, instead of the customer accepting the seller's contract; negotiating
individual terms is outside the standard. Overview:
[My Terms Overview from IIW 40](https://customercommons.org/2025/04/18/my-terms-overview-from-iiw-40/)
(Customer Commons, 18 Apr 2025).

**A data ambassador.** I also think customer data terms should not only cover which data a customer
provides in exchange for which benefit. There should be a "data ambassador" that acts on the
customer's behalf: for an important negotiation we don't send a message, we send an ambassador. The
article I read that is closest to this is
[Data stewardship: Collective bargaining for privacy](https://www.orfonline.org/expert-speak/data-stewardship-collective-bargaining-for-privacy-74488)
by Astha Kapoor (ORF, 3 Oct 2020). It argues that data stewards, acting as representatives of a
group, can collectivise bargaining with platforms. I recall it covering many solutions beyond
collective bargaining alone, but I am not sure of the full list. Reading it again, it names trusts,
cooperatives and unions as forms a steward can take. The word "ambassador" is my own; the article
does not use it.

**Solid.** I am also looking into [Solid](https://solidproject.org/), though I do not fully
understand it yet: it confuses me, and the name is too generic to search for. (It used to live at
[solid.mit.edu](https://solid.mit.edu), now [solidproject.org](https://solidproject.org/).) As its
site describes it, Solid is a project from Tim Berners-Lee, the creator of the web, that gives
people direct control over their own data: you get a personal online data store (a "Pod") and use
Solid apps with it. It looks like a different flavor from collective negotiation through trusts or
unions: individual control through infrastructure. Both seem to answer the same question, who the
data works for.

## Still exploring: the data-ownership landscape

These are my opinions, not a review. I think Google and Meta became centralized data processing
factories because there was no way to do it in a decentralized way. That is why these projects
matter to me.

Related reading I was pointed to: Ben Thompson's
[Data Factories](https://stratechery.com/2018/data-factories/) (Stratechery, 2 Oct 2018). It
describes Facebook, and by extension Google, as a data factory that takes in data from users,
content providers and advertisers and turns it into targetable profiles, and it argues regulators
should make such companies show users that processed output and not only the raw data they uploaded.
It is about how the factories work, not about why they ended up centralized; that part is my own
opinion.

- I find the [AT Protocol's Personal Data Server](https://atproto.com/specs/account) model easier to
  grasp, at least for public data: its spec describes an account hosted on a PDS that provides
  repository hosting, authorization and blob storage.
- I also like [webxdc](https://webxdc.org), the mini apps you share in a chat such as Delta Chat. As
  I see it, the code travels to the data instead of the data being sent everywhere, so the mini app
  does not have to think about login or sync; its site says the chat messenger takes care of
  delivery, encryption and identity.
- The one I am most interested in is the Spritely Institute's
  [Goblins](https://spritely.institute/goblins/), which its site calls a distributed object
  programming environment where objects can live anywhere on the network.

It all feels like the Mastodon / ActivityPub / Fediverse world now.

## A web of trust for recommendations (speculation)

This is my speculation, not something I have checked. The Mastodon / ActivityPub / Fediverse world
may open a unique opportunity for a web of trust for commerce recommendations. Whether the Fediverse
itself is the vehicle is another discussion.

I would be tempted to ask for and accept recommendations from fellow humans. Reviews could be
identifiable to my friends, pseudonymous to friends of friends (a Chatham House rule kind of thing),
and anonymous to the public. I may also help recommend my friends' businesses, or even just fellow
club members I have met or worked with.

In this world, chatbots would initially be subsidized by governments or associations to promote
commerce, but I would be incentivized to run my own chatbots for extra opinions, not just the
generic one.
