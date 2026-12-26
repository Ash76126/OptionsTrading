# The five plans and the judge

Data to 24 Dec 2026. Nifty and Bank Nifty options, buying only. **Paper trades only, from Mon 28 Dec 2026.**

- **The rules of all five plans are unchanged.** The OG plan is in `AUDIT_REPORT.md`, inside `everything_else.zip`.
- New: **a judge**. At every check it decides for the ₹2 lakh paper account: **CE, PE or no trade.**
- **No hedge.** I tested 32 ways to hedge or to sell early. None of them earned clearly more.
- New on 26 Dec, before the first trade: **the SL is looked at every 30 minutes**, and **paper prices are 1% worse than the market**, like real orders. No rule changed.

## The judge

| What happens | What the judge does |
|---|---|
| Nifty or Bank Nifty is more than 1% up at an hourly check, no Ride or Pump CE is open (an open OG trade does not stop it) | **CE**, 1 lot |
| The same, but 1.5% up or more ("best setup") | **CE**, as many lots as both limits allow |
| More than 1% down at 3:15 PM, VIX closed below 14 the evening before, no CE and no PE is open | **PE**, 1 lot |
| The OG plan signals at 3:15 PM | **CE**, 1 lot, also next to another trade |
| Everything else | **No trade** |

- Below the 50-day average a CE also needs a VIX close under 20 the evening before.
- Several signals at the same check: the OG plan goes first, then the bigger move.
- An open PE does not stop a new CE.
- A trade is skipped when its stop could cost too much, or when free money is too low.
- BTST stays practice. It only works with very good fills.

**The two limits**

| Limit | Number |
|---|---|
| Locked, never used to buy | ₹1,00,000 |
| One stop may cost at most | 8% of the account, ₹16,000 at the start |

- With ₹2 lakh a best setup is nearly always 1 lot too. Since 2022 more lots fitted only 8 times out of 38. More lots come when the account grows.
- Bank Nifty CE is skipped when it is too costly. Since 2022 that was 26% of its signals.
- **The limit is not perfect.** If the price opens far below the stop, the loss is bigger. The worst Ride in 17 years lost 68% of the money paid, not 50%.

## Is the judge better than before?

₹2 lakh, every start month from 2010 to 2023, 3 years each, today's lot size, all charges.

| | Before: OG + Ride | Judge |
|---|---|---|
| **Average a year** | ₹1,52,667 | **₹1,96,935** |
| Middle result a year | ₹1,16,108 | ₹1,58,671 |
| **In loss after 1 year** | 20% of starts | **10% of starts** |
| In loss after 3 years | None | None |
| Usual / worst fall from the top | 24% / 36% | 25% / 38% |
| Lowest account value | ₹1,29,402 | ₹1,34,665 |
| Biggest loss in one trade | ₹1,14,671 | ₹88,862 |
| Trades a week | 0.6 | 0.8 |

**The judge's own trades, 17 years, 1 lot each:** 733 trades, 40% won, average win ₹21,329, average loss ₹7,672, so 2.8 : 1. Before: 548 trades, 42% won, 2.9 : 1. It earns more because it trades more, not because each trade is better.

**Where the judge is not better**

- One account from January 2010, never reset, real lots of each year, ended at ₹61,47,937. Before the judge: ₹73,95,299. Worst fall 28% against 29%.
- Accounts started in 2025 or 2026 did a bit worse with it. Middle value on 24 Dec 2026: ₹3,32,595 against ₹3,60,694 for 2025, ₹3,12,535 against ₹3,51,463 for 2026.
- If wins are only half as big in the future, 51% of starts are in loss after 3 years. Before: 39%.

| If the future is weaker | Average a year | Worst fall |
|---|---|---|
| Wins 30% smaller | ₹61,257 | 47% |
| Wins half as big | ₹9,502 | 63% |

**Real one-minute prices**

| | Before | Judge |
|---|---|---|
| Dec 2016 to Dec 2020, Nifty only + OG plan: ₹2,00,000 became | ₹7,24,442, worst fall 12% | ₹8,11,978, worst fall 19% |
| May 2021 to Jul 2026, both + OG plan | ₹9,54,073, worst fall 12% | ₹9,47,862, worst fall 14% |

The free minute file of 2021-26 has almost only contracts with about 9 days left. The plans buy contracts with 15 days or more. So the second row is only a rough hint.

## ₹2,00,000 from January 2010 until 24 December 2026

The judge's rules on every market day. Real premiums, real lot sizes and real charges of each year. Nothing added, nothing taken out.

| Case | Money on 24 Dec 2026 |
|---|---|
| **The judge's rules** | **₹61,47,937** (22.4% a year) |
| 30% income tax plus 4% cess paid every year | ₹28,13,687 |
| The 10 best of 734 trades missed | ₹13,88,543 |
| Always only 1 lot | ₹12,29,857 |
| Wins 30% smaller | ₹11,04,021 |
| Wins half as big | ₹1,05,612 |

- Highest evening: ₹80,99,905 on 5 Dec 2023. On 24 Dec 2026 it was 24% lower. Worst fall in all years: 28%, in 2012.
- Years in loss: 2011, 2013, 2015, 2018, 2024, 2025 and 2026.
- 124 trades with more than 1 lot made ₹51,39,455 of the ₹59,47,937 profit. Since 2024 these big trades lost ₹16,16,065.
- The lots could be bought: usually 0.03% of what traded in that option that day, at most 13%.
- **The rules were made in 2026 by looking at these same years.** Nobody had them in 2010. A real account would most likely have made less.
- Correction: this file used to say ₹1,10,61,598. That number used today's lot size in every old year.

## Why no hedge?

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

| 17 years, always 1 lot, today's lot size | OG plan | BTST | Ride | Pump CE | Fall PE |
|---|---|---|---|---|---|
| **Win rate** | **56%** | **51%** | **42%** | **39%** | **42%** |
| **Average win : average loss** | **3.0 : 1** | **1.4 : 1** | **2.8 : 1** | **2.6 : 1** | **2.7 : 1** |
| Average win | ₹26,787 | ₹9,185 | ₹18,565 | ₹18,938 | ₹17,613 |
| Average loss | ₹9,058 | ₹6,425 | ₹6,695 | ₹7,206 | ₹6,518 |
| Trades a year | 4 | 58 | 42 | 13 | 7 |
| Average a year | ₹44,996 | ₹92,761 | ₹1,61,318 | ₹40,862 | ₹26,959 |
| Worst fall, checked daily | ₹63,474 | ₹1,90,008 | ₹2,32,473 | ₹1,81,688 | ₹80,166 |
| Longest losing run | 4 | 12 | 11 | 12 | 8 |

**BTST and Ride**

1. Check Nifty and Bank Nifty at 10:15, 11:15, 12:15, 1:15, 2:15 and 3:15.
2. **Buy a CE** at the first check where the price is **more than 1% above the last close** and **above its 50-day average**.
3. Buy in the next minute. Strike about 1.5% above the price. First monthly expiry at least 15 days away.
4. Stop (SL): half of the market premium at the buy.
5. **BTST** sells the next trading day at 3:16 PM.
6. **Ride** sells at 3:16 PM on the first day when the price is below its last close at 3:15 PM. Longest hold is 10 trading days. Never in the last 3 days before expiry.
7. One trade at a time per plan on each of the two. If a trade was open that morning, only the 3:15 PM check may buy again.

**Pump CE and Fall PE, for big moves**

| | Pump CE | Fall PE |
|---|---|---|
| Buys | CE at an hourly check, more than 1% above the last close | PE at 3:16 PM, when the 3:15 PM price is more than 1% below the last close |
| Only when | Price is still at or below its 50-day average, and VIX closed below 20 the evening before | VIX closed below 14 the evening before |
| Strike | About 1.5% above | About 1.5% below |
| Expiry, stop | Same as Ride | Same as Ride |
| Sells | Like Ride | Trading day 5, 3:16 PM |

## Delta, theta, IV, vega (the Greeks)

| Greek | What it says | One Ride CE at the buy, 1 lot |
|---|---|---|
| Delta | How much the premium moves when Nifty or Bank Nifty moves 1 point | 0.43 |
| Theta | **Time decay.** Money the premium loses every day, even if nothing moves | -₹706 a day, 2.7% of the premium |
| IV | The volatility inside the premium | 16.7% |
| Vega | How much the premium moves when IV moves 1 point | ₹2,035 |

**No plan uses a Greek as a rule. But decay was never missing in the results.** Every test used the real premium at the buy and at the sale, so decay is already inside.

| Average trade, 1 lot | OG plan | BTST | Ride | Pump CE | Fall PE |
|---|---|---|---|---|---|
| The move earned | ₹17,155 | ₹3,707 | ₹7,541 | ₹6,426 | ₹6,456 |
| **Time decay took** | **-₹5,285** | **-₹1,319** | **-₹2,900** | **-₹2,588** | **-₹2,299** |
| Charges and 1% worse prices took | -₹957 | -₹803 | -₹831 | -₹727 | -₹525 |
| Left | ₹10,913 | ₹1,584 | ₹3,809 | ₹3,111 | ₹3,633 |

- All 2,132 trades together: out of every ₹100 the moves earned, decay took ₹37 and charges ₹13. ₹50 stayed.
- Decay gets much faster near expiry. A Nifty CE 1.7% above the price loses about 3% of its premium a day with 30 days left, 7% with 15 days, 31% with 5 days. That is why the plans buy 15 days or more and sell after a few days.
- I tried 25 rules with Greeks: IV, IV against VIX, delta, decay and days to expiry, for each plan. **None picked better trades.** So nothing was added.
- Worked out with the Black-Scholes formula and 6.5% interest. With 5% or 8% the picture is the same.

## Big days of 2% or more

March 2010 to 24 Dec 2026, close to close.

| | Days | OG + BTST + Ride had a trade | With Pump CE and Fall PE |
|---|---|---|---|
| Up 2% or more | 374 | 205 | 241 |
| Down 2% or more | 346 | 0 | 33 |

Example: on 3 Nov 2026 Pump CE bought the BANKNIFTY NOV 56500 CE at 393. It sold on 13 Nov at 4,607.

**Pump CE and Fall PE are the weakest part**

| | Pump CE | Fall PE |
|---|---|---|
| 2010-15 / 2016-21 / 2022-26, a year | ₹36,675 / ₹35,963 / ₹51,815 | -₹10,236 / ₹44,195 / ₹51,004 |
| All profit, 17 years | ₹6,93,734 | ₹4,57,697 |
| **The same without the 6 best trades** | **-₹32,604** | **₹74,485** |

- A handful of trades made nearly all of the profit.
- I found both after trying about 1,100 versions on the same data. That flatters them.
- The Fall PE idea lost money on US markets since 1990 (model prices).
- Look at both again after 30 paper trades each. At the pace since 2022 that is a bit over 2 years.

**Why big falls are hard to catch with a PE**

- About 1% is already gone at the open and 2% at the first check. On average 1% is left that day.
- After a fall of more than 1%, prices tend to come back. After a rise of more than 1%, they tend to go on.
- A PE gets costly during the fall. Real minute prices in 2021-26 were 7% to 13% above my estimate.
- "BTST with a PE" loses ₹8,139 to ₹26,370 a year. "Ride with a PE" loses ₹5,234 to ₹22,364.

## How the watch works

| Time | What happens | Phone alert |
|---|---|---|
| 9:16 AM | Looks for an SL hit, writes the CE and PE levels of the day in the chat | Only for an SL |
| 10:16 AM to 2:16 PM, every hour | The judge checks for a CE and looks for an SL hit | Only for a buy or an SL |
| 3:16 PM | Last CE check, PE check, OG plan, sells, account value | Only for a buy, a sale or an SL |
| **9:46 AM to 3:46 PM, every hour** | **SL check only, in between the full checks** | Only for an SL |

- A phone alert comes only when a paper trade is bought, sold or stopped. Nothing else.
- There is no fixed target. A winner is sold by the sell rule of its plan. The SELL alert shows the profit or loss.
- "practice" in an alert: BTST alone, or a trade the judge does not take. It does not count for the ₹2 lakh account.
- The chat of that check says why it was bought.
- Every trading day, holidays left out. Prices come from the free Upstox feed.
- If prices cannot be read, the check tries again for about half an hour. If that fails too, no alert comes. The tracker still shows the trade.
- **The SL is looked at every 30 minutes.** So that alert can come about 30 minutes late. The time in it is the real minute. With real money the SL must be an order at the broker.
- **Paper prices are 1% worse than the market**, like real orders and like the 17-year test: 1% more at the buy, 1% less at the sale, 2% less at an SL. The open profit or loss uses the plain market price.
- Every check loads `check.py` from the GitHub page and runs it only if it is exactly the tested version. If it is missing or changed, the check uses its own copy.
- The judge had no new trade in 38% of weeks. Many days will end with "no trade".

## 1 to 24 December 2026 with the judge

Real one-minute prices, made 1% worse. **₹2,00,000 became ₹1,94,532 by 24 Dec, 3:45 PM.**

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
- A month without profit is normal. Over 17 years Ride made a profit in 90 of 204 months (44%). The best 20 months made nearly all of its profit.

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
| "Best setups" with more lots lost ₹16,16,065 since 2024 | Five limits on the lots tested, see below. Rule unchanged |
| A few big wins carry everything | Normal when you buy options. No signal may be skipped |
| No proof yet | Only new trades can show it. 30 judge trades (about 9 months) are too few, see Next steps |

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

- Ride was profitable in 2010-15, 2016-21 and 2022-26. Its win rate: 43%, 41%, 41%.
- Buy levels from 0.5% to 1.5% all made money over 17 years. 1% is not one lucky setting.
- Drawing the 17 years of trades again 5,000 times, 1 lot: Ride made between ₹1,04,407 and ₹2,21,987 a year in 90% of cases, the judge between ₹1,11,821 and ₹2,45,143. Neither ended in loss once.
- 1,125 other settings were tried by an optimizer. Tuned on old years, they earned less than Ride in the years after.
- Real one-minute prices of 2016-20 show the same picture.
- A fresh ₹2 lakh started in any month since January 2021 was in profit on 24 Dec 2026, with the judge too.

**Against it**

- The plans were picked out of about 21 lakh versions, the judge out of about 140 more. That makes past results look better than the future will be.
- In the 17-year test, option prices inside the day are **estimated** from the real low, high and close of that option on that day. The close is not known at that moment, so this is a weak point. On 398 buys with real minute prices the estimate was right on average (+0.3%), but one single buy can be 5% or more off.
- The 10 best Ride trades made half of all its profit.
- BTST needs good fills. With 2.5% worse prices on each side it keeps only ₹23,839 a year.
- The judge's account from 2010, with the real lots of each year, lost money in 7 of 17 years: 2011 -12%, 2013 -8%, 2015 -5%, 2018 -10%, 2024 -11%, 2025 -3%, 2026 -5%.
- Fin Nifty and Midcap Nifty did not confirm the first version.

## Next steps

1. Paper trades from 28 Dec 2026. No real money.
2. After 30 judge trades (8 to 9 months): stop if the paper account is below ₹1,60,000.
3. After 60 judge trades (about 17 months): think about real money only if the paper account is above ₹2,60,000, and then with a stop order at the broker.

**Why 60 and not 30?** I drew the judge's 733 past trades again, 40,000 times, with the money rule of the paper account. A plan that earns nothing is still in profit after 30 trades 37% of the time. With the two marks above, a plan as good as the test passes 79% of the time, a plan that earns nothing 22%. So even 60 trades are a strong hint, not a proof. The marks are my suggestion, written down before the first trade.

## Files

- `tracker.html`: the tracker with the judge, live paper trades, live Greeks and all past trades
- `check.py`: the script of the hourly check and of the SL check, exactly as it runs
- `everything_else.zip`: audit report, GitHub tools, all 2,132 past trades, printed results of every test, test scripts

Price sources: [Nifty options by the minute, 2017-20](https://zenodo.org/records/10899828), [options by the minute, 2021-26](https://huggingface.co/datasets/thetrademarkk/india-index-options-1m), [223 published strategies](https://github.com/sachin80d/all-common-nifty-strategy-backtests)
