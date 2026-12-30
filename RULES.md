# The rules

Nifty and Bank Nifty options, buying only. Paper trades from Mon 28 Dec 2026 with ₹2,00,000. **One judge, one account.**

**New since Thu 31 Dec 2026: the RSI filter for Ride and the Bollinger CE.** Both count from that day. No paper trade before it was touched. How the rules grew: `ONE_JUDGE.md`, `FAILOVER_2015_16.md` and `LOSS_YEARS_2011_2024.md` in `everything_else.zip`.

## The judge

| Plan | Buys | Sells |
|---|---|---|
| **Ride** | CE at the first check from 10:15 AM to 2:15 PM where the price is more than 1% above the last close and above its 50-day average, **with RSI(2) at 80 or more** | First day it is below its last close at 3:15 PM. After 10 trading days at the latest, or 3 days before expiry |
| **Pump CE** | The same, but still at or below the 50-day average, and only when VIX closed below 20 | Like Ride. **After a VIX jump: on the next trading day, 3:16 PM** |
| **Bollinger CE** | CE at the first check from 10:15 AM to 2:15 PM where the price is above the upper Bollinger Band (20, 2), when the bands were narrow last evening: width in the lowest 20% of the last 120 days | Like Ride |
| **OG plan** | Bank Nifty CE at 3:15 PM, above the highest price of the last 20 days, no close above that line in 10 days, VIX closed below 20 | Trading day 5, 3:16 PM |
| **Fall PE** | PE at 3:15 PM when the price is more than 1% below the last close and VIX closed below 14 | Trading day 5, 3:16 PM |

- Every trade: strike about 1.5% away (Nifty to the nearest 100, Bank Nifty to the nearest 500), first monthly expiry at least 15 days away, bought 1 minute after the check, **SL at half the premium**.
- RSI(2) and the bands are the ones of the daily chart with the live price, as you see them in Kite.
- **One Ride or Pump CE at a time, and one Bollinger CE at a time.** They can be open together, and the OG plan can be next to them. A Fall PE only when nothing else is open.
- At the same check the OG plan or the Bollinger CE goes first, then the bigger move.
- Ride, Pump CE and Bollinger CE do not buy the same name again on the day of a sale or an SL.
- BTST is only practice. It is in the tracker under Plans, not in the account, no alerts.

## For years like 2011 and 2024

In both years no trend lasted. A 1% rise often died the next day, and the big winners were missing. Most of the loss came from Ride CEs bought right after weak days.

- **RSI filter:** in 17 years a Ride CE bought with RSI(2) at 80 or more made +29% on average, below 80 only +5%. So below 80 Ride does not buy.
- **Bollinger CE:** the fallback for a calm market. Narrow bands mean a quiet time, and a break of the upper band is often the start of a new move. 118 trades in 17 years, 51% won, average win 4.6 times the average loss.

| Fresh ₹2,00,000 every January | Before | Now |
|---|---|---|
| 2010 | +272% | +320% |
| **2011** | -5% | **+11%** |
| 2012 | +68% | +78% |
| 2013 | +38% | +21% |
| 2014 | +234% | +278% |
| 2015 | +1% | +13% |
| 2016 | +22% | +48% |
| 2017 | +47% | +101% |
| 2018 | +94% | +82% |
| 2019 | +251% | +345% |
| 2020 | +233% | +402% |
| 2021 | +39% | +65% |
| 2022 | +26% | +15% |
| 2023 | +112% | +183% |
| **2024** | -9% | **+5%** |
| 2025 | +112% | +134% |
| 2026 | +49% | +50% |

17 of 17 years are in profit now, 15 before. 2013, 2018 and 2022 earn less than before, all other years more. **Do not expect that every new year will be green.** 2024 has only 5% of room.

## The failover for bad times

**VIX jump = VIX closed more than 8% above its average of the last 20 trading days.** A Pump CE bought on the day after such a close is sold on the next trading day, not after up to 10 days. SL as always. The 9:17 AM check says it when the VIX has jumped.

- **Why:** after a jump the premium is dear and a rise below the 50-day average often dies. In 17 years 53 Pump CEs were bought after a jump: 28% won, average -23% of the premium. The 129 others: 48% won, average +35%.
- **Ride and the OG plan are not touched.** Selling every CE early was tested first. For Ride it cost money, so it was left out.

Numbers of the day the failover was built, without the two new rules above:

| ₹2,00,000 became | Before | With failover |
|---|---|---|
| 2010 | ₹7,43,808 | ₹7,43,808 |
| 2011-12 | ₹3,08,535 | ₹3,08,535 |
| 2013-14 | ₹8,20,347 | ₹9,30,005 |
| **2015-16** | **₹1,86,170** | **₹2,39,958** |
| 2017-18 | ₹6,05,142 | ₹6,05,142 |
| 2019-20 | ₹23,05,181 | ₹26,21,217 |
| 2021-22 | ₹3,85,674 | ₹3,85,674 |
| 2023-24 | ₹3,53,488 | ₹3,91,069 |
| 2025 to 24 Dec 2026 | ₹8,18,389 | ₹9,19,294 |

## Lots and SL

| | One SL costs about |
|---|---|
| Normal trade | 5% of the account |
| Best setup (Ride or Pump CE, up 1.5% or more) | 8% of the account |

- 1 lot is always possible as long as its SL stays below 8% (₹16,000 at the start). Otherwise the trade is left out.
- **Nothing is locked.** Lots go up when the account grows and down when it falls. That is the brake for a crash.
- With ₹2,00,000 it is mostly 1 lot. In the past test 86% of the first 20 trades were 1 lot.
- After a bad opening gap an SL can cost more. The worst trade in 17 years lost 91% of its premium.
- At most the OG plan, one Bollinger CE, one Ride or Pump CE and one PE are open together. In 17 years three or more trades were open on about 2 days in 100.

## Results of the past test

17 years, real premiums, all charges, every price 1% worse than the market, 2% at an SL. "Start" = a fresh ₹2,00,000 in one of 168 months since 2010, 3 years each.

| | |
|---|---|
| Average a year | **₹6,47,708** |
| Middle result a year | ₹3,94,860 |
| In loss after 1 year | 5% of 192 starts |
| In loss after 3 years | None of 168 starts |
| Usual / worst fall from the top | 29% / 39% |
| Lowest account value | ₹1,29,233 |
| Win rate | 45% |
| Average win : average loss | 3.0 : 1 |
| Trades | 0.73 a week. 49% of weeks have no new trade |

| ₹2,00,000 became, blocks that do not overlap | 2010-12 | 2013-15 | 2016-18 | 2019-21 | 2022-24 | Jan 2024 to Dec 2026 |
|---|---|---|---|---|---|---|
| | ₹18,45,901 | ₹14,78,886 | ₹11,20,327 | ₹80,65,923 | ₹7,38,691 | ₹10,69,958 |

**Since 1 January 2025, real lots: ₹2,00,000 became ₹9,31,410** by 24 Dec 2026. That is only 1% more than before the two new rules. 75 trades, 39% won, worst fall 28%. The PE of 21 December is not counted there, it was still open. Only 19 June to 30 October 2026: -₹41,231.

| A fresh ₹2,00,000 started in | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| Middle value on 24 Dec 2026 | ₹40,58,337 | ₹29,27,797 | ₹17,84,658 | ₹9,35,960 | ₹3,08,247 | ₹3,07,690 |

| Harder conditions, 168 starts | Average a year | In loss after 3 years | Worst fall |
|---|---|---|---|
| Prices 2.5% worse | ₹4,13,604 | 0 | 41% |
| Prices 4% worse | ₹2,51,881 | 1 | 53% |
| Wins 30% smaller | ₹1,35,510 | 0 | 45% |
| Wins half as big | ₹35,564 | 48 | 65% |

One account from January 2010, never reset, real lots of each year: ₹68,42,469 with at most 5 lots, ₹1,34,23,162 with at most 10 lots. Without a limit the test would buy more than anyone can buy, so that number means nothing.

## Each plan alone

17 years, always 1 lot of today's size.

| | OG plan | Ride | Pump CE | Bollinger CE | Fall PE | BTST (practice) |
|---|---|---|---|---|---|---|
| Win rate | 56% | 47% | 46% | 51% | 43% | 51% |
| Average win : average loss | 3.0 : 1 | 2.9 : 1 | 2.5 : 1 | 4.6 : 1 | 2.6 : 1 | 1.5 : 1 |
| Trades a year | 4 | 25 | 11 | 7 | 7 | 58 |
| Average a year | ₹46,081 | ₹1,43,052 | ₹49,886 | ₹58,601 | ₹25,913 | ₹87,677 |
| Worst fall, checked daily | ₹64,148 | ₹1,26,101 | ₹1,72,673 | ₹61,854 | ₹79,101 | ₹1,95,895 |
| Longest losing run | 4 | 10 | 12 | 5 | 8 | 12 |

**Time decay (theta)** is inside all results, because the test used the real premium at the buy and at the sale. Out of every ₹100 the moves earned, decay took ₹33 and charges ₹12. 25 rules with Greeks were tested, none picked better trades.

**Big days** of 2% or more since March 2010: up 374, the judge had a CE on 152. Down 346, it had a PE on 23. Big falls are hard to catch: about 1% is already gone at the open, and a PE gets dear during the fall.

## What is weak

- **Not proven.** The plans were picked out of about 21 lakh versions, the judge, the failover, the RSI filter and the Bollinger CE out of about 25,000 more, on the same old prices. So the past looks better than the future will be.
- **A few trades carry everything.** Since 2025 the 3 best trades made ₹6,34,792, all others together ₹96,617. No signal may be skipped.
- **The RSI filter is the weakest of the new rules.** I looked for it because 2011 and 2024 lost. The best of 317 random filters is often as good, and on 33 other markets it hardly helped. The Bollinger CE is stronger: 200 fakes with moved days never came close, and the same idea beat chance in 24 of 31 other markets. But it has only 7 trades a year.
- **The failover is not proven either.** The idea came from looking at 2015-16. 200 fake VIX signals (the real one moved in time) were tested the same way and none earned as much. When every fake may also pick its best plan, 4% did. Only new trades can prove it.
- **Long quiet or losing times are normal.** June to October 2026 lost money in every version of these rules.
- Without a lock the account can lose more than half in a very bad time. Lowest value in the hardest test: ₹96,038.
- ₹1,00,000 is too small for these rules. 31 of 144 starts were in loss after 3 years, because more trades are open at the same time.
- Pump CE and Fall PE are the weakest part. A handful of trades made most of their profit.
- In the 17-year test, premiums inside the day are estimated from the low, high and close of that day. Checked against 238 real minute prices: right on average, but a single one was off by 4%.

## How the checks work

| Time | What happens | Phone alert |
|---|---|---|
| 9:17 AM | Levels of the day and a VIX jump in the chat, SL check | Only for an SL |
| 10:17 AM to 2:17 PM, every hour | CE check (Ride, Pump CE, Bollinger CE), SL check | Only for a buy or an SL |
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

I drew the past trades again 40,000 times. Rules as good as the test pass both marks 93% of the time, rules half as good 58%, rules that earn nothing 21%. So even 60 trades are a strong hint, not a proof.

Price sources: [Nifty options by the minute, 2017-20](https://zenodo.org/records/10899828), [options by the minute, 2021-26](https://huggingface.co/datasets/thetrademarkk/india-index-options-1m), [223 published strategies](https://github.com/sachin80d/all-common-nifty-strategy-backtests)
