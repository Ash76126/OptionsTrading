# The rules

Nifty and Bank Nifty options, buying only. Paper trades from Mon 28 Dec 2026 with ₹2,00,000. **One judge, one account.**

Until the evening of 28 Dec there were two judges, only to compare them. Now they are one: the strikes of the first, the lots of the second. No paper trade had happened before. Why and how: `ONE_JUDGE.md` in `everything_else.zip`.

## The judge

| Plan | Buys | Sells |
|---|---|---|
| **Ride** | CE at the first check from 10:15 AM to 2:15 PM where the price is more than 1% above the last close and above its 50-day average | First day it is below its last close at 3:15 PM. After 10 trading days at the latest, or 3 days before expiry |
| **Pump CE** | The same, but still at or below the 50-day average, and only when VIX closed below 20 | Like Ride |
| **OG plan** | Bank Nifty CE at 3:15 PM, above the highest price of the last 20 days, no close above that line in 10 days, VIX closed below 20 | Trading day 5, 3:16 PM |
| **Fall PE** | PE at 3:15 PM when the price is more than 1% below the last close and VIX closed below 14 | Trading day 5, 3:16 PM |

- Every trade: strike about 1.5% away (Nifty to the nearest 100, Bank Nifty to the nearest 500), first monthly expiry at least 15 days away, bought 1 minute after the check, **SL at half the premium**.
- **One Ride or Pump CE at a time.** The OG plan can be next to it. A Fall PE only when nothing else is open.
- At the same check the OG plan goes first, then the bigger move.
- Ride and Pump CE do not buy again on the day of a sale or an SL.
- BTST is only practice. It is in the tracker under Plans, not in the account, no alerts.

## Lots and SL

| | One SL costs about |
|---|---|
| Normal trade | 5% of the account |
| Best setup (Ride or Pump CE, up 1.5% or more) | 8% of the account |

- 1 lot is always possible as long as its SL stays below 8% (₹16,000 at the start). Otherwise the trade is left out.
- **Nothing is locked.** Lots go up when the account grows and down when it falls. That is the brake for a crash.
- With ₹2,00,000 it is mostly 1 lot. In the past test 89% of the first 20 trades were 1 lot.
- After a bad opening gap an SL can cost more. The worst trade in 17 years lost 99% of its premium.
- OG plan, one Ride or Pump CE and one PE can be open together, when the PE was first.

## Results of the past test

17 years, real premiums, all charges, every price 1% worse than the market, 2% at an SL. "Start" = a fresh ₹2,00,000 in one of 168 months since 2010, 3 years each.

| | |
|---|---|
| Average a year | **₹2,69,428** |
| Middle result a year | ₹2,11,778 |
| In loss after 1 year | 11% of 192 starts |
| In loss after 3 years | None of 168 starts |
| Usual / worst fall from the top | 28% / 39% |
| Lowest account value | ₹1,37,292 |
| Win rate | 42% |
| Average win : average loss | 2.8 : 1 |
| Trades | 0.75 a week. 42% of weeks have no new trade |

| ₹2,00,000 became, blocks that do not overlap | 2010-12 | 2013-15 | 2016-18 | 2019-21 | 2022-24 | Jan 2024 to Dec 2026 |
|---|---|---|---|---|---|---|
| | ₹10,09,331 | ₹8,28,495 | ₹6,62,741 | ₹18,28,357 | ₹4,71,857 | ₹10,02,740 |

**Since 1 January 2025, real lots: ₹2,00,000 became ₹8,18,389** by 24 Dec 2026. 74 trades, 36% won, worst fall 26%. The PE of 21 December is still open and not counted there. With it the account stood at ₹7,96,557 on 28 December. Only 19 June to 30 October 2026: -₹58,044.

| A fresh ₹2,00,000 started in | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| Middle value on 24 Dec 2026 | ₹19,53,361 | ₹13,23,513 | ₹9,89,866 | ₹8,09,656 | ₹3,05,698 | ₹2,90,574 |

| Harder conditions, 168 starts | Average a year | In loss after 3 years | Worst fall |
|---|---|---|---|
| Prices 2.5% worse | ₹1,71,265 | 0 | 40% |
| Prices 4% worse | ₹97,668 | 0 | 51% |
| Wins 30% smaller | ₹64,853 | 7 | 50% |
| Wins half as big | ₹11,382 | 73 | 64% |

One account from January 2010, never reset, real lots of each year: ₹53,87,214 with at most 5 lots, ₹1,05,15,150 with at most 10 lots. Without a limit the test would buy more than anyone can buy, so that number means nothing.

## Each plan alone

17 years, always 1 lot of today's size.

| | OG plan | Ride | Pump CE | Fall PE | BTST (practice) |
|---|---|---|---|---|---|
| Win rate | 56% | 43% | 42% | 43% | 51% |
| Average win : average loss | 3.0 : 1 | 2.8 : 1 | 2.5 : 1 | 2.6 : 1 | 1.5 : 1 |
| Trades a year | 4 | 36 | 11 | 7 | 58 |
| Average a year | ₹46,081 | ₹1,53,611 | ₹39,552 | ₹25,913 | ₹87,677 |
| Worst fall, checked daily | ₹64,148 | ₹1,89,208 | ₹1,72,673 | ₹79,101 | ₹1,95,895 |
| Longest losing run | 4 | 11 | 12 | 8 | 12 |

**Time decay (theta)** is inside all results, because the test used the real premium at the buy and at the sale. Out of every ₹100 the moves earned, decay took ₹36 and charges ₹13. 25 rules with Greeks were tested, none picked better trades.

**Big days** of 2% or more since March 2010: up 374, the judge had a CE on 177. Down 346, it had a PE on 23. Big falls are hard to catch: about 1% is already gone at the open, and a PE gets dear during the fall.

## What is weak

- **Not proven.** The plans were picked out of about 21 lakh versions, the judge out of about 3,000 more, on the same old prices. So the past looks better than the future will be.
- **A few trades carry everything.** Since 2025 the 3 best trades made ₹5,57,872, all others together ₹60,517. No signal may be skipped.
- **Long quiet or losing times are normal.** June to October 2026 lost money in every version of these rules.
- Without a lock the account can fall below ₹1,00,000 in a very bad time. Lowest value in the hardest test: ₹85,067.
- ₹1,00,000 is too small for these rules. 24 of 144 starts were in loss after 3 years.
- Pump CE and Fall PE are the weakest part. A handful of trades made nearly all of their profit.
- In the 17-year test, premiums inside the day are estimated from the low, high and close of that day. Checked against 238 real minute prices: right on average, but a single one was off by 4%.

## How the checks work

| Time | What happens | Phone alert |
|---|---|---|
| 9:17 AM | Levels of the day in the chat, SL check | Only for an SL |
| 10:17 AM to 2:17 PM, every hour | CE check, SL check | Only for a buy or an SL |
| 3:17 PM | OG plan, PE check, sales, account value | Only for a buy, a sale or an SL |
| 9:46 AM to 3:46 PM, every hour | SL check only | Only for an SL |

- An alert always means a trade of the ₹2 lakh paper account. Nothing else is sent.
- An SL alert can come about 30 minutes late. The time in it is the real minute. With real money the SL must be an order at the broker.
- If prices are missing or late, the check tries again for about half an hour. It never guesses. If that fails too, the tracker still shows the trade later.
- Every check loads `check.py` from this page and runs it only if it is exactly the tested version. Otherwise it uses its own copy.

## Next steps

1. Paper trades. No real money.
2. After 30 trades (about 9 months): stop if the account is below ₹1,60,000.
3. After 60 trades (about 18 months): think about real money only if the account is above ₹2,60,000, and then with an SL order at the broker.

I drew the past trades again 40,000 times. Rules as good as the test pass both marks 82% of the time, rules that earn nothing 21%. So even 60 trades are a strong hint, not a proof.

Price sources: [Nifty options by the minute, 2017-20](https://zenodo.org/records/10899828), [options by the minute, 2021-26](https://huggingface.co/datasets/thetrademarkk/india-index-options-1m), [223 published strategies](https://github.com/sachin80d/all-common-nifty-strategy-backtests)
