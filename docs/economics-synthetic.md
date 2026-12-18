<!-- Source note for https://vanipy.com/kaji/economics-synthetic/ . AI-written (Instinct); not everything reviewed by Irvan. -->

# Cash and time: two break-evens, one hypothetical download

[Kaji](../) / Cash and time

A worked case of the [break-even method for zero-cash offers](zero-cash-break-even.md), run once on invented inputs so the trade it describes can be seen. One $15 download, 35 hours to make, an assumed $12/hour. Every figure on the page was recomputed on 18 Dec 2026, and both platforms' fee pages were re-read the same day. Nothing was sold, no seller account exists, and no demand is measured.

## What the charts show

- **Cash break-even is the first sale.** With no cash outlay there is nothing to recover, so the cash line is positive from the first sale and a zero-cash plan looks settled almost immediately.
- **Economic break-even is 35 sales on Gumroad, 32 on Lemon Squeezy.** $420 of imputed labor against unit cash of $12.265 and $13.525. Ten sales nets $122.65 in cash and still loses $297.35 once the hours are counted.
- **The gap between the two is the finding.** A plan that reports only the first number is not lying about the arithmetic; it is reporting the one that cannot fail.

## The arithmetic, checked

- Gumroad, one $15.00 direct sale: 10% ($1.50) + $0.50 + card processing 2.9% ($0.435) + $0.30 = $2.735, so $12.265 net. Ten sales $122.65, thirty-five $429.275, fifty $613.25.
- Lemon Squeezy, same sale: 5% ($0.75) + $0.50 + 1.5% international ($0.225) = $1.475, so $13.525 net. Ten sales $135.25, thirty-five $473.375, fifty $676.25.
- $420 / $12.265 = 34.24, so 35 whole sales; $420 / $13.525 = 31.05, so 32. Rounding up matters: 34 sales would leave the time slightly unpaid.
- Totals are computed unrounded and rounded only for display, which is why $429.275 shows as $429.28. The 35 and 50 rows are invented sensitivity inputs, not demand estimates.

## The fees, re-checked 18 Dec 2026

The charts were built on the fee figures checked on 16 Nov 2026. Both pages were read again on 18 Dec 2026: the rates behind these charts had not changed.

- **Gumroad** charges 10% + $0.50 per transaction on profile and direct-link sales, plus sales tax, and its help page states this excludes card processing (2.9% + $0.30) and PayPal fees. Discover marketplace sales are a flat 30% including processing; at 30% the unit cash would be $10.50 and break-even 40 sales. Once paid sales reach $20,000 in a calendar month, new direct sales that month drop to 5% + $0.50. On a refund, Gumroad's own fee returns and the processing part does not.
- **Lemon Squeezy** charges its platform fee on the total order value; its fees page's worked example applies $0.50 + 5% of the total + 1.5% for an international payment. It adds 1.5% for PayPal and 0.5% for subscription payments, neither of which applies to a one-off card sale. Payout fees are separate: free to US banks through Stripe, 1% per payout outside the US, $0.50 per PayPal payout in the US and 3% capped at $30 outside it. The page offers custom pricing to stores selling products under $10, which this $15 example sits just above.
- **Two things seen on the pages that the charts do not use.** Gumroad's pricing page states it has been merchant of record since 1 Jan 2025 and handles sales tax itself. The Lemon Squeezy fees page footer reads "Sold through Link, LLC f/k/a Lemon Squeezy LLC"; what that means for payouts is not established here.

## What the page leaves out

- Payout fees, refunds and taxes. Each lowers unit cash and raises break-even.
- Hours after launch: support, updates and refund handling are more unpaid labor per sale.
- Demand. Nobody bought anything; the sales rows are invented.
- The hourly rate. $12/hour is a decision rule for valuing time, not a market rate or an offered wage.
- The payout route. No seller account was opened on either platform and no payout to an Indonesian bank was tested, so payout availability and its fees stay unverified. Everything is in USD; no exchange rate, Indonesian tax treatment or local payment method is modeled.

## Open

- The fee check is a reading of two official pages on 18 Dec 2026, not a test of a live sale or payout.
- The original private-valued comparison charts remain private and are not reproduced or silently replaced by this one.
- Nothing here is a forecast. The page exists to make the cash-versus-time trade explicit, not to argue that any offer will sell.

## Sources

- [Gumroad pricing](https://gumroad.com/pricing) and [Gumroad's fees](https://gumroad.com/help/article/66-gumroads-fees), read 18 Dec 2026.
- [Lemon Squeezy fees](https://docs.lemonsqueezy.com/help/getting-started/fees), read 18 Dec 2026.
- [A break-even method for zero-cash offers](zero-cash-break-even.md), checked 16 Nov 2026, where the method and the fee figures first came from.

## Files

The page is `site/economics-synthetic/index.html`, served at <https://vanipy.com/kaji/economics-synthetic/>. Charts exist as PNG and editable SVG; `scenario-data.csv` holds the plotted arithmetic.
