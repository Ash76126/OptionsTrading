# The five plans and the judge

Data to 24 Dec 2026. Nifty and Bank Nifty options, buying only. **Paper trades only, from Mon 28 Dec 2026.**

- **The rules of all five plans are unchanged.** The OG plan is in `AUDIT_REPORT.md`, inside `everything_else.zip`.
- New: **a judge**. At every check it decides for the ₹2 lakh paper account: **CE, PE or no trade.**
- **No hedge.** I tested 32 ways to hedge or to sell early. None of them earned clearly more.
- New on 26 Dec, before the first trade: **the SL is looked at every 30 minutes**, and **paper prices are 1% worse than the market**, like real orders. No rule changed.
- New on 27 Dec, before the first trade: **ChatGPT and Gemini reviewed everything two times**, first for bugs (87 points), then for a better strategy (42 points and 9 ideas). I tested all of it. Script, tracker and 17-year test are repaired. No rule of the judge changed.
- New on 28 Dec: **a new rule without a lock runs as Judge 2**, a second paper account next to the judge, see the next part. It takes the place of the Judge 2 of 27 Dec, which had no trade yet.

## Judge 2, the new rule

A second paper account with its own ₹2,00,000. Same signals and same sell rules as the judge. Since 28 Dec 2026, before its first trade, four things are different:

| | Judge | Judge 2, the new rule |
|---|---|---|
| Locked money | ₹1,00,000 | **None** |
| Strike | About 1.5% away | **About 2% away** |
| Lots | 1. Best setup: more | **As many as fit: one stop costs about 4% of the account.** Best setup: 8% |
| Ride and Pump CE at the 3:15 PM check | Can buy | **Do not buy** |

At least 1 lot, as long as its stop stays below 8% of the account. Lots go up when the account grows and down when it falls.

| ₹2,00,000, past test | Judge | Judge 2 |
|---|---|---|
| 1 Jan 2025 to 24 Dec 2026, real lots | ₹4,33,387 | **₹7,03,795** |
| Only 19 June to 30 October 2026 | -₹66,529 | -₹56,418 |
| Average a year, 168 start months, 3 years each | ₹1,81,320 | **₹2,63,914** |
| Middle result a year | ₹1,36,161 | **₹2,17,075** |
| In loss after 1 year (192 start months) | 12% of starts | 14% of starts |
| In loss after 3 years | None | None |
| Worst fall from the top | 38% | 38% |
| Average a year with 2.5% worse prices | ₹1,21,022 | **₹1,74,814** |

- **Per lot it is not better.** With always 1 lot: ₹1,59,671 a year against ₹1,65,131. The gain comes from more lots when the account can carry them.
- **The lead since 2025 comes from November 2026.** Until the end of October both were nearly equal.
- Without the lock the account can fall below ₹1,00,000 in a very bad time. Lowest value in the hardest test: ₹76,836.
- **Not proven.** So it only runs next to the judge, without phone alerts. You see it in the tracker (Portfolio, History, Stats) and in the chat of the 3:15 PM check.
- Why the lock is gone, what I tried for June to October 2026, and all numbers: `NEW_RULE.md` in `everything_else.zip`.

## Reviewed for bugs by ChatGPT and Gemini, 27 December 2026

| 87 points | |
|---|---|
| Right. Now repaired, corrected in the text, or measured | 49 |
| Right or only unclear, but a known limit or kept on purpose | 30 |
| Confirms my sums | 1 |
| Wrong | 7 |

- **Live script:** 14 real faults found and repaired in the first round, 3 more in the second. For example an SL alert that could get lost when prices came late.
- **17-year test:** strikes, SL times, short market days and the volume filter now work like in the live script. Buys since 2021 cost 2% more in the test, because my price estimate was too cheap there.
- **No future data needed:** with buy prices that know nothing of the running day, the result is not lower.

| | Old test | Repaired test |
|---|---|---|
| Judge, average a year with ₹2 lakh | ₹1,96,935 | **₹1,81,320** |
| Worst fall from the top | 38% | 38% |
| In loss after 3 years | None | None |
| ₹2,00,000 from January 2010 | ₹61,47,937 | **₹59,48,113** |

Exactly the strikes of the live script in all years, no other strike instead: ₹1,74,437 a year, and ₹74,46,607 from January 2010. So the result does not hang on the strikes of old years.

Every point with its answer: `REVIEW_ANSWER.md` in `everything_else.zip`. All numbers below are from the repaired test, unless it says "old test". Old premiums are scaled to one price level: Nifty 25,526 and Bank Nifty 62,977.

## The judge

| What happens | What the judge does |
|---|---|
| Nifty or Bank Nifty is more than 1% up at an hourly check, no Ride or Pump CE is open (an open OG trade does not stop it) | **CE**, 1 lot |
| The same, but 1.5% up or more ("best setup") | **CE**, as many lots as both limits allow |
| More than 1% down at 3:15 PM, VIX closed below 14 the evening before, no CE and no PE is open | **PE**, 1 lot |
| The OG plan signals at 3:15 PM | **CE**, 1 lot, also next to another trade |
| Everything else | **No trade** |

- Below the 50-day average a CE also needs a VIX close under 20 the evening before.
- Several signals at the same check: the OG plan goes first, then the bigger move, up or down. If both are equal, Nifty first.
- A trade that the judge skips runs on as practice. As long as it runs, that plan gives no new signal on that name.
- An open PE does not stop a new CE.
- A trade is skipped when its stop could cost too much, or when free money is too low.
- BTST stays practice. It only works with very good fills.

**The two limits**

| Limit | Number |
|---|---|
| Locked, never used to buy | ₹1,00,000 |
| One stop may cost at most | 8% of the account, ₹16,000 at the start |

- With ₹2 lakh a best setup is nearly always 1 lot too. Since 2022 more lots fitted only 6 times out of 40. More lots come when the account grows.
- Bank Nifty CE is skipped when it is too costly. Since 2022 that was 26% of its signals.
- In other words: one buy may use at most 16% of the account. A normal SL then costs about 8% of it.
- **The limit is not perfect.** If the price opens far below the stop, the loss is bigger. Worst trades in 17 years: Ride lost 68% of the money paid, Fall PE 91%, Pump CE 99%.
- **The limit is for one trade.** An OG trade, one Ride or Pump CE and one Fall PE can be open together. If all three hit the SL, about 25% of the account is gone. In 17 years at most 2 were open together.
- Both limits count closed trades only. An open loss is not taken off before it is sold. The buy charges must fit into the free money.
- Near ₹1,15,000 almost nothing can be bought any more. That is the price of the lock.

## Is the judge better than before?

₹2 lakh, every start month from 2010 to 2023, 3 years each, all charges. Value of a contract as today: today's lot size, and old premiums scaled to today's level of Nifty and Bank Nifty.

| | Before: OG + Ride | Judge |
|---|---|---|
| **Average a year** | ₹1,30,901 | **₹1,81,320** |
| Middle result a year | ₹1,02,920 | ₹1,36,161 |
| **In loss after 1 year** | 21% of starts | **10% of starts** |
| In loss after 3 years | 2% of starts | None |
| Usual / worst fall from the top | 25% / 36% | 25% / 38% |
| Lowest account value | ₹1,29,459 | ₹1,34,980 |
| Biggest loss in one trade | ₹82,319 | ₹1,24,458 |
| Trades a week | 0.6 | 0.8 |

The 168 starts overlap, so they are not 168 separate tests. Blocks that do not overlap:

| ₹2,00,000 became | 2010-12 | 2013-15 | 2016-18 | 2019-21 | 2022-24 | Jan 2024 to Dec 2026 |
|---|---|---|---|---|---|---|
| Value of a contract as today | ₹7,68,098 | ₹7,96,078 | ₹4,37,672 | ₹15,07,200 | ₹4,15,443 | ₹5,26,150 |
| Judge 2, the same | ₹10,66,225 | ₹11,15,726 | ₹6,17,771 | ₹17,20,850 | ₹3,85,648 | ₹8,26,304 |
| Real lots of these years | ₹4,85,093 | ₹5,85,520 | ₹3,18,882 | ₹9,39,752 | ₹2,76,519 | ₹4,16,026 |

**The judge's own trades, 17 years, 1 lot each:** 730 trades, 40% won, average win ₹20,992, average loss ₹7,525, so 2.8 : 1. Before: 545 trades, 41% won, 2.9 : 1. It earns more because it trades more, not because each trade is better.

**Where the judge is not better**

- One account from January 2010, never reset, real lots of each year, ended at ₹59,48,113. Before the judge: ₹67,82,818. Worst fall 29% against 31%.
- Accounts started in 2025 or 2026 did a bit worse with it. Middle value on 24 Dec 2026: ₹3,13,125 against ₹3,46,104 for 2025, ₹3,06,314 against ₹3,48,649 for 2026.
- **The very worst numbers hang on small things.** With prices only 1.5% higher the worst fall is 46%, not 38%: the start of August 2014 then falls to ₹1,08,584 and can hardly buy any more, because ₹1,00,000 is locked.
- If wins are only half as big in the future, 58% of starts are in loss after 3 years. Before: 52%.

| If the future is weaker | Average a year | Worst fall | In loss after 3 years |
|---|---|---|---|
| Wins 30% smaller | ₹53,069 | 57% | 7% of starts |
| Wins half as big | ₹2,426 | 74% | 58% of starts |

**Real one-minute prices** (run before the repair of 27 Dec)

| | Before | Judge |
|---|---|---|
| Dec 2016 to Dec 2020, Nifty only + OG plan: ₹2,00,000 became | ₹7,24,442, worst fall 12% | ₹8,11,978, worst fall 19% |
| May 2021 to Jul 2026, both + OG plan | ₹9,54,073, worst fall 12% | ₹9,47,862, worst fall 14% |

The free minute file of 2021-26 has almost only contracts with about 9 days left. The plans buy contracts with 15 days or more. So the second row is only a rough hint.

## ₹2,00,000 from January 2010 until 24 December 2026

The judge's rules on every market day. Real premiums, real lot sizes and real charges of each year. Nothing added, nothing taken out.

| Case | Money on 24 Dec 2026 |
|---|---|
| **The judge's rules** | **₹59,48,113** (22.1% a year) |
| Judge 2, the new rule, never more than 5 lots | ₹49,05,565 |
| Judge 2, never more than 20 lots | ₹1,88,75,822 |
| Exactly the strikes of the live script in all years | ₹74,46,607 |
| 30% income tax plus 4% cess paid every year | ₹26,67,805 |
| Never more than 1% of what traded in that option that day | ₹47,33,190 |
| Every buy before 3:15 PM 5% dearer than my estimate | ₹25,86,422 |
| Never more than 5 lots | ₹20,70,759 |
| The 10 best of 734 trades missed | ₹11,89,502 |
| Always only 1 lot | ₹11,63,796 |
| Wins 30% smaller | ₹10,52,030 |
| Wins half as big | ₹1,05,456, so half of the ₹2 lakh is lost |

- This is the money at the end, not the profit.
- Judge 2 has no number without a limit here. It would buy thousands of lots, and nobody can do that.
- Highest evening: ₹83,57,190 on 5 Dec 2023. On 24 Dec 2026 it was 29% lower. Worst fall in all years: 29%, on 7 Dec 2026.
- Years in loss: 2011, 2013, 2015, 2018, 2024, 2025 and 2026.
- **The 10 best trades made ₹82,91,712, more than the whole profit of ₹57,48,113.** All the others together lost ₹25,43,599.
- 127 trades with more than 1 lot made ₹50,04,060 of the profit. Since 2024 these big trades lost ₹20,04,746.
- Could the lots be bought? Usually yes, 0.02% of what traded in that option that day. Once it was 50%. The row with 1% shows the difference.
- **The rules were made in 2026 by looking at these same years.** Nobody had them in 2010. A real account would most likely have made less.
- Correction: this file used to say ₹1,10,61,598. That number used today's lot size in every old year.

## Why no hedge?

This part and the "other judge versions" ran on the old test, before the repair of 27 Dec. The judge had ₹1,96,935 a year there.

| Ride, 17 years, 1 lot | A year |
|---|---|
| **As it is** | **₹1,61,318** |
| Buy a PE when the price is 1% down at a check | ₹1,24,860 |
| Sell the CE at once when the price is 1% down | ₹1,44,411 |
| Buy a PE together with every CE | ₹42,168 |
| Buy a PE every night | ₹9,084 |
| The best hedge: a PE once the CE is worth 3 times | ₹1,55,902 |

- The "PE when 1% down" was bought 150 times. Only 21% won. Together they lost ₹6,18,950.
- Ride and Pump CE already sell at 3:16 PM on the first down day. A PE on top comes too late.
- OG plan: no hedge earned more. Pump CE: the best one added ₹226 a year.
- Fall PE next to an open CE happened 3 times in 17 years. Those PEs lost ₹10,523 together. So the judge waits until the CE is sold.

**Other judge versions I tried**

| Version | Average a year | Worst fall | Taken? |
|---|---|---|---|
| Without PE | ₹1,57,558 | 36% | No |
| Without Pump CE | ₹1,86,240 | 38% | No, 18% of starts in loss after 1 year |
| Several PE at a time, also next to a CE | ₹2,07,840 | 40% | No, bigger falls |
| Only one trade at a time, CE or PE | ₹2,12,254 | 48% | No, much bigger falls |
| More lots for PE too | ₹2,25,683 | 38% | No, the gain came only after 2017 |
| Always 1 lot | ₹1,65,177 | 39% | No |
| One stop at most 5% / 12% | ₹1,25,167 / ₹2,60,156 | 36% / 49% | No, 8% stays |

## The five plans

| 17 years, always 1 lot, value of a contract as today | OG plan | BTST | Ride | Pump CE | Fall PE |
|---|---|---|---|---|---|
| **Win rate** | **56%** | **51%** | **41%** | **39%** | **43%** |
| **Average win : average loss** | **3.0 : 1** | **1.5 : 1** | **2.8 : 1** | **2.6 : 1** | **2.6 : 1** |
| Average win | ₹27,278 | ₹9,216 | ₹18,650 | ₹19,069 | ₹17,274 |
| Average loss | ₹9,081 | ₹6,349 | ₹6,717 | ₹7,250 | ₹6,751 |
| Trades a year | 4 | 58 | 42 | 13 | 7 |
| Average a year | ₹46,081 | ₹87,677 | ₹1,54,915 | ₹40,498 | ₹25,913 |
| Worst fall, checked daily | ₹64,148 | ₹1,95,895 | ₹2,05,092 | ₹1,76,651 | ₹79,101 |
| Longest losing run | 4 | 12 | 11 | 12 | 8 |
| Real premiums and lots of each year: ₹2,00,000 from 2010 became | ₹4,44,889 | ₹7,65,387 | ₹11,89,065 | ₹5,30,841 | ₹4,55,387 |

All 2,117 rows together are only 1,393 different buys on 969 days, because several plans often buy the same CE in the same minute.

**BTST and Ride**

1. Check Nifty and Bank Nifty at 10:15, 11:15, 12:15, 1:15, 2:15 and 3:15.
2. **Buy a CE** at the first check where the price is **more than 1% above the last close** and **above its 50-day average**.
3. Buy in the next minute. Strike about 1.5% above the price at the check (Judge 2: 2%), to the nearest 100 (Nifty) or 500 (Bank Nifty). First monthly expiry at least 15 days away.
4. Stop (SL): half of the market premium at the buy.
5. **BTST** sells the next trading day at 3:16 PM.
6. **Ride** sells at 3:16 PM on the first day when the price is below its last close at 3:15 PM. Longest hold is 10 trading days. Sold at the latest when expiry is 3 days away.
7. One trade at a time per plan on each of the two. If a trade was open that morning, only the 3:15 PM check may buy again. Bought and stopped on the same day: no new buy that day.

**Pump CE and Fall PE, for big moves**

| | Pump CE | Fall PE |
|---|---|---|
| Buys | CE at an hourly check, more than 1% above the last close | PE at 3:16 PM, when the 3:15 PM price is more than 1% below the last close |
| Only when | Price is still at or below its 50-day average, and VIX closed below 20 the evening before | VIX closed below 14 the evening before |
| Strike | About 1.5% above (Judge 2: 2%) | About 1.5% below (Judge 2: 2%) |
| Expiry, stop | Same as Ride | Same as Ride |
| Sells | Like Ride | Trading day 5, 3:16 PM |

## Delta, theta, IV, vega (the Greeks)

| Greek | What it says | One Ride CE at the buy, 1 lot |
|---|---|---|
| Delta | How much the premium moves when Nifty or Bank Nifty moves 1 point | 0.43 |
| Theta | **Time decay.** Money the premium loses every day, even if nothing moves | -₹709 a day, 2.7% of the premium |
| IV | The volatility inside the premium | 16.8% |
| Vega | How much the premium moves when IV moves 1 point | ₹2,027 |

**No plan uses a Greek as a rule. But decay was never missing in the results.** Every test used the real premium at the buy and at the sale, so decay is already inside.

| Average trade, 1 lot | OG plan | BTST | Ride | Pump CE | Fall PE |
|---|---|---|---|---|---|
| Everything else earned (the move, volatility) | ₹17,423 | ₹3,643 | ₹7,416 | ₹6,444 | ₹6,242 |
| **Time decay took** | **-₹5,282** | **-₹1,325** | **-₹2,903** | **-₹2,602** | **-₹2,257** |
| Charges and 1% worse prices took | -₹965 | -₹804 | -₹835 | -₹731 | -₹521 |
| Left | ₹11,176 | ₹1,513 | ₹3,678 | ₹3,111 | ₹3,464 |

- All 2,117 trades together: out of every ₹100 the moves earned, decay took ₹37 and charges ₹14. ₹49 stayed.
- Decay gets much faster near expiry. A Nifty CE 1.7% above the price loses about 3% of its premium a day with 30 days left, 7% with 15 days, 31% with 5 days. That is why the plans buy 15 days or more and sell after a few days.
- I tried 25 rules with Greeks: IV, IV against VIX, delta, decay and days to expiry, for each plan. **None picked better trades.** So nothing was added.
- This split comes from a model, not from the exchange. Worked out with the Black-Scholes formula and 6.5% interest. With 5% or 8% the picture is the same.

## Big days of 2% or more

March 2010 to 24 Dec 2026, close to close.

| | Days | OG + BTST + Ride had a trade | With Pump CE and Fall PE |
|---|---|---|---|
| Up 2% or more | 374 | 204 | 240 |
| Down 2% or more | 346 | 0 | 33 |

Of the 33 falls, a PE was open before the day on 20. On the other 13 it was bought at 3:16 PM of that day, when most of the fall was over. The judge itself held a PE before the day on 15.

Example: on 3 Nov 2026 Pump CE bought the BANKNIFTY NOV 56500 CE at about 400 (estimated). It sold on 13 Nov at about 4,607.

**Pump CE and Fall PE are the weakest part**

| | Pump CE | Fall PE |
|---|---|---|
| 2010-15 / 2016-21 / 2022-26, a year | ₹39,963 / ₹36,566 / ₹45,885 | -₹9,636 / ₹40,437 / ₹51,242 |
| All profit, 17 years | ₹6,87,558 | ₹4,39,928 |
| **The same without the 6 best trades** | **-₹37,855** | **₹57,743** |

- A handful of trades made nearly all of the profit.
- I found both after trying about 1,100 versions on the same data. That flatters them.
- The Fall PE idea lost money on US markets since 1990 (model prices).
- Look at both again after 30 paper trades each. At the pace since 2022 that is a bit over 2 years.

**Why big falls are hard to catch with a PE** (tests of 25 Dec, before the repair)

- About 1% is already gone at the open and 2% at the first check. On average 1% is left that day.
- After a fall of more than 1%, prices tend to come back. After a rise of more than 1%, they tend to go on.
- A PE gets costly during the fall. At the first hourly check of a falling day, real minute prices in 2021-26 were 7% to 13% above my estimate. At 3:16 PM they fit well.
- "BTST with a PE" loses ₹8,139 to ₹26,370 a year. "Ride with a PE" loses ₹5,234 to ₹22,364.

## How the watch works

| Time | What happens | Phone alert |
|---|---|---|
| 9:17 AM | Looks for an SL hit, writes the CE and PE levels of the day in the chat | Only for an SL |
| 10:17 AM to 2:17 PM, every hour | The judge checks for a CE and looks for an SL hit | Only for a buy or an SL |
| 3:17 PM | Last CE check, PE check, OG plan, sells, account value | Only for a buy, a sale or an SL |
| **9:46 AM to 3:46 PM, every hour** | **SL check only, in between the full checks** | Only for an SL |

- A phone alert comes only when a paper trade is bought, sold or stopped. Nothing else. If a lot happens at once, two alerts can come.
- Buys and sales are at the price of 1 minute after the check, for example 10:16 AM. The script looks at 10:17 AM, when that minute is over.
- There is no fixed target. A winner is sold by the sell rule of its plan. The SELL alert shows the profit or loss.
- "practice" in an alert: BTST alone, or a trade the judge does not take. It does not count for the ₹2 lakh account.
- The chat of that check says why it was bought.
- Every trading day, holidays left out. Prices come from the free Upstox feed.
- If prices are missing, late or do not fit, the check tries again for about half an hour. It never trades on old prices, and never on a later price than the check minute. A VIX that is missing at Upstox comes from Yahoo. If that fails too, no alert comes. The tracker still shows the trade.
- **The SL is looked at every 30 minutes.** So that alert can come about 30 minutes late. The time in it is the real minute. With real money the SL must be an order at the broker.
- **Paper prices are 1% worse than the market**, like real orders and like the 17-year test: 1% more at the buy, 1% less at the sale, 2% less at an SL. The open profit or loss uses the plain market price.
- Every check loads `check.py` from the GitHub page and runs it only if it is exactly the tested version. If it is missing or changed, the check uses its own copy.
- Judge 2 gives no phone alert. Its value and its open trades stand in the chat of the 3:15 PM check.
- The judge had no new trade in 38% of weeks. Many days will end with "no trade".

## 1 to 24 December 2026 with the judge

Real one-minute prices, made 1% worse. **₹2,00,000 became ₹1,94,531 by 24 Dec, 3:45 PM.**

| | CE (Ride) | PE (Fall PE) |
|---|---|---|
| Bought | 4 Dec, 11:16 AM, BANKNIFTY DEC 65500 CE at 694.07 | 21 Dec, 3:16 PM, BANKNIFTY JAN 62000 PE at 656.50 |
| Sold | 7 Dec, 3:16 PM at 584.30 | Still open, 590 |
| 1 lot, after charges | -₹3,383 | -₹2,085 |

- 18 market days. A buy on 2 days, no new trade on 16 days.
- Nifty fell 3.3% and Bank Nifty 2.8%, but slowly. Only 4 of 18 days closed more than 1% up or down.
- 16 Dec: Bank Nifty closed 1.3% down. No PE, because VIX was 14.25 the evening before. It must be under 14.
- BTST had the same CE trade, also -₹3,383 in practice.
- OG plan: no trade. The closest day was 11 Dec, 1.1% below its line.
- Pump CE: no trade. Prices were above the 50-day average.
- A month without profit is normal. Over 17 years Ride made a profit in 89 of 204 months (44%). The best 20 months made more than all of its profit.

The paper account itself starts fresh with ₹2,00,000 on 28 Dec 2026. December was only a test.

## How BTST and Ride were chosen

These tests ran before the data was corrected on 25 Dec 2026, so their numbers differ a little from the ones above.

**1. Buy all day, not only at 3:15 PM.** Ride at the old 0.5% level:

| | 3:15 PM only | All day |
|---|---|---|
| 17 years, a year | ₹97,132 | ₹1,44,651 |
| Win rate and ratio | 33%, 2.9 : 1 | 40%, 2.3 : 1 |
| Real minutes, Nifty 2016-20, a year | ₹32,701 | ₹59,422 |

**2. Buy from 1% up, not 0.5%.** Strong days did better in both halves of the data.

| Ride, all day | 0.5% | 1% |
|---|---|---|
| 17 years, a year | ₹1,44,651 | ₹1,54,887 |
| Win rate and ratio | 40%, 2.3 : 1 | 41%, 2.7 : 1 |
| Worst fall, checked daily | ₹2,98,940 | ₹2,32,489 |
| Real minutes, average a trade, Nifty 2016-20 | ₹1,705 | ₹3,451 |

**3. The account limits.** Without them, the old 0.5% rules with all three plans at 1 lot lost almost the whole ₹2 lakh within 3 years in 21% of starts.

## What I tested and did not take

These ideas ran on the old test, before the repair of 27 Dec.

| Idea | Result |
|---|---|
| Hedges | See "Why no hedge?" |
| Indicators, optimizer, volatility forecast, FVG | See `GITHUB_TOOLS.md` in `everything_else.zip`. None earned more |
| Full ₹2 lakh on best setups | Half the money gone at some point in 40% of starts |
| Full ₹2 lakh after 3 losses in a row ("hard times") | Half gone in 61% of starts |
| Full ₹2 lakh on every trade | Half gone in 93%, almost all gone in 68% |
| Fixed target 1 : 3 on Ride | ₹1,09,532 a year instead of ₹1,44,651 |
| 47 other ways to buy and sell a Ride | None earned more. The highest ratio, 3.8 : 1, won only 28% |
| Sell a farther CE against it | Profit gone or much smaller |
| Buy a PE on every falling day | A loss over 17 years. My first test of this had a sign mistake and looked better than the truth |
| Pause after losses, VIX limit, month limit | No clear gain. The month limit helped Ride a little and hurt BTST |
| Tight stop | Left out, as you asked |
| More PE trades, a limit on the lots | See the next part |

## Weak spots, checked again on 26 December 2026

| Weak spot | What came out |
|---|---|
| On days that fell 2% or more, a PE was open only 33 times out of 349 | More PE trades tested, see below. Rule unchanged |
| Paper prices were too good | **Fixed.** 1% worse at the buy and the sale, 2% at an SL |
| The SL was looked at once an hour | **Fixed.** Now every 30 minutes |
| "Best setups" with more lots lost ₹20,04,746 since 2024 | Five limits on the lots tested, see below. Rule unchanged |
| A few big wins carry everything | Normal when you buy options. No signal may be skipped |
| No proof yet | Only new trades can show it. 30 judge trades (about 9 months) are too few, see Next steps |

The two tests below ran before the repair of 27 Dec.

**More PE trades?** Same Fall PE rule, only the VIX limit changes. 17 years, 1 lot.

| VIX closed below | Trades | Win rate, ratio | A year | Worst fall | Falls of 2%+ with a PE |
|---|---|---|---|---|---|
| **14 (the rule)** | 126 | 42%, 2.7 : 1 | ₹26,959 | ₹82,032 | 33 of 349 |
| 16 | 256 | 39%, 2.1 : 1 | ₹23,608 | ₹2,06,476 | 76 of 349 |
| 18 | 383 | 38%, 1.8 : 1 | ₹13,136 | ₹4,15,543 | 121 of 349 |
| 20 | 489 | 37%, 1.9 : 1 | ₹25,775 | ₹5,07,117 | 191 of 349 |

The judge's ₹2 lakh account with the same limits, 168 start months, 3 years each:

| VIX closed below | Average a year | Worst fall from the top | In loss after 3 years |
|---|---|---|---|
| **14 (the rule)** | ₹1,96,935 | 38% | None |
| 16 | ₹1,97,159 | 51% | 2% of starts |
| 18 | ₹1,76,941 | 52% | 3% of starts |
| 20 | ₹2,09,306 | 52% | 5% of starts |

- More falls caught, but hardly more money, and half of the account can go. So the rule stays.
- A PE at the first hourly check, not only at 3:15 PM: the same 33 falls. ₹32,422 a year with my estimated prices, ₹27,773 when a PE costs as much as in the real minute files. No clear gain.
- Falls are counted from January 2010 here. The table above starts in March 2010 and has 346.

**Fewer lots on a best setup?** I fixed the bar before the test: change only if the worst fall gets 5 points smaller in both halves of the years.

| Most lots | No limit (the rule) | 10 | 5 | 3 | 2 | 1 |
|---|---|---|---|---|---|---|
| Average a year | ₹1,96,935 | ₹1,96,698 | ₹1,97,677 | ₹1,98,191 | ₹1,91,772 | ₹1,65,177 |
| Worst fall from the top | 38% | 38% | 38% | 38% | 39% | 39% |

No limit made the falls smaller. So the rule stays.

## Is it real?

**The edge looks likely. It is not proven.**

**For it**

- Ride was profitable in 2010-15, 2016-21 and 2022-26. Its win rate: 43%, 40%, 39%.
- Buy levels from 0.5% to 1.5% all made money over 17 years. 1% is not one lucky setting.
- Drawing the 17 years again 20,000 times in whole blocks of 4 weeks, 1 lot: Ride made between ₹88,233 and ₹2,26,628 a year in 90% of cases, the judge between ₹95,300 and ₹2,40,864. Neither ended in loss. Pump CE did in 4% and Fall PE in 3% of cases.
- Buy prices without any future data: the judge made ₹2,07,456 a year, so not less.
- A buy 2 or 3 minutes after the check gives the same result, for Ride ₹1,55,416 and ₹1,54,992 a year. So a late look at the phone does not matter much.
- 1,125 other settings were tried by an optimizer. Tuned on old years, they earned less than Ride in the years after.
- Real one-minute prices of 2016-20 show the same picture.
- A fresh ₹2 lakh started in any month since January 2021 was in profit on 24 Dec 2026, with the judge too.

**Against it**

- The plans were picked out of about 21 lakh versions, the judge out of about 140 more, Judge 2 out of about 3,000 more. That makes past results look better than the future will be.
- In the 17-year test, option prices inside the day are **estimated** from the real low, high and close of that option on that day. I checked 238 CE buys against real minute prices. On average the estimate was right (-0.1%), but one single buy was off by 4%, the worst by 41%. Buys before 3:15 PM since 2021 were 1.4% too cheap, so they now cost 2% more in the test. 135 PE buys: +0.8% on average, off by 1.4%. Only 147 of these CEs and 90 of these PEs are exactly the option of the rule, since 2021 only 24 and 13.
- The SL price inside the day is taken as half of the premium. On real minute prices the first price was 0.2% lower on average, 14% at worst (7,985 cases).
- Since 2024 a best setup (1.5% up or more) wins as often as a normal one, 35%. Per rupee paid it still made more. Only 23 trades.
- Fall PE lost ₹78,610 in 2010-17 with 34 trades. All its profit came after that.
- The 10 best Ride trades made 53% of all its profit.
- Prices matter a lot. With 2.5% worse prices on each side BTST keeps only ₹31,297 a year and Ride ₹1,13,951.
- The judge's account from 2010, with the real lots of each year, lost money in 7 of 17 years: 2011 -12%, 2013 -1%, 2015 -2%, 2018 -11%, 2024 -15%, 2025 -3%, 2026 -6%.
- Fin Nifty and Midcap Nifty did not confirm the first version.

## Next steps

1. Paper trades from 28 Dec 2026. No real money.
2. After 30 judge trades (8 to 9 months): stop if the paper account is below ₹1,60,000.
3. After 60 judge trades (about 17 months): think about real money only if the paper account is above ₹2,60,000, and then with a stop order at the broker.

4. Judge 2 is looked at on the same days. It takes the place of the judge only if it is ahead then, and not only because of one trade.

**Why 60 and not 30?** I drew the judge's 730 past trades again, 40,000 times, with the money rule of the paper account. A plan that earns nothing is still in profit after 30 trades 37% of the time. With the two marks above, a plan as good as the test passes 76% of the time, a plan that earns nothing 22%. So even 60 trades are a strong hint, not a proof. The marks are my suggestion, written down before the first trade.

## Files

- `tracker.html`: the tracker with the judge, live paper trades, live Greeks and all past trades
- `check.py`: the script of the hourly check and of the SL check, exactly as it runs
- `everything_else.zip`: the new rule and what I tried for June to October 2026, answers to both rounds of reviews, audit report, GitHub tools, all 2,117 past trades, printed results of every test, test scripts

Price sources: [Nifty options by the minute, 2017-20](https://zenodo.org/records/10899828), [options by the minute, 2021-26](https://huggingface.co/datasets/thetrademarkk/india-index-options-1m), [223 published strategies](https://github.com/sachin80d/all-common-nifty-strategy-backtests)
