# Nifty and Bank Nifty options, paper trades

**Paper only. No real money, no orders.** Start: Mon 28 Dec 2026, 9:15 AM, with ₹2,00,000.

The rules were fixed on 25 Dec 2026, before the first trade. So the result from Monday on is a fair test. On 26 Dec only the paper prices and the SL check got stricter. On 27 Dec ChatGPT and Gemini reviewed everything: faults in the script, the tracker and the 17-year test are repaired, the rules are the same. The one idea that was better in the test runs next to it as a second paper account (Judge 2: Ride and Pump CE do not buy at 3:15 PM).

## What happens on every market day

Checks at 9:15, 10:15, 11:15, 12:15, 1:15, 2:15 and 3:15 India time. A judge decides alone:

| Market | Judge |
|---|---|
| Nifty or Bank Nifty up more than 1% at an hourly check, no Ride or Pump CE open | Buys CE |
| Down more than 1% at 3:15 PM, VIX closed below 14 the evening before, no CE and no PE open | Buys PE |
| OG plan signal at 3:15 PM | Buys CE |
| Anything else | No trade |

- The SL is looked at every 30 minutes: also at 9:45, 10:45, 11:45, 12:45, 1:45, 2:45 and 3:45.
- Paper prices are 1% worse than the market, 2% at an SL, like real orders.
- No hedge. It lost money in the tests.
- ₹1,00,000 stays locked. One buy uses at most 16% of the account, so a normal stop costs about 8%.
- All rules: [RULES.md](RULES.md)

## What to compare the paper trades with

| 17-year test, ₹2 lakh | Judge |
|---|---|
| Win rate | 40% |
| Average win : average loss | 2.8 : 1 |
| Trades | 0.8 a week |
| Average a year | ₹1,81,320 |
| Middle result a year | ₹1,36,161 |
| In loss after 1 year | 10% of starts |
| Worst fall from the top | 38% |

Past test, not a promise. It is not proven. Personal test, not advice for anyone.

## What is inside

| File | What it is |
|---|---|
| [tracker.html](tracker.html) | The tracker. [Open it here](https://ash76126.github.io/OptionsTrading/tracker.html) |
| [check.py](check.py) | The script of the hourly check and of the SL check. The checks load it from here, so please do not change it |
| [RULES.md](RULES.md) | The five plans, the judge, all test results |
| [everything_else.zip](everything_else.zip) | Answers to all review points and ideas, OG plan report, all 2,117 past trades, printed results, test scripts |

The check needs only Python 3 and no login: `python3 check.py`, only the SL: `python3 check.py sl`. Prices come from the public Upstox feed, contracts from the public Zerodha list.
