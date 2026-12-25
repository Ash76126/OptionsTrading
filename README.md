# Nifty and Bank Nifty options, paper trades

**Paper only. No real money, no orders.** Start: Mon 28 Dec 2026, 9:15 AM, with ₹2,00,000.

The rules were fixed on 25 Dec 2026, before the first trade. So the result from Monday on is a fair test.

## What happens on every market day

Checks at 9:15, 10:15, 11:15, 12:15, 1:15, 2:15 and 3:15 India time. A judge decides alone:

| Market | Judge |
|---|---|
| Nifty or Bank Nifty up more than 1% at an hourly check, no CE open | Buys CE |
| Down more than 1% at 3:15 PM, VIX closed below 14 the evening before, no CE and no PE open | Buys PE |
| OG plan signal at 3:15 PM | Buys CE |
| Anything else | No trade |

- No hedge. It lost money in the tests.
- ₹1,00,000 stays locked. One stop may cost 8% of the account at most.
- All rules: [RULES.md](RULES.md)

## What to compare the paper trades with

| 17-year test, ₹2 lakh | Judge |
|---|---|
| Win rate | 40% |
| Average win : average loss | 2.8 : 1 |
| Trades | 0.8 a week |
| Average a year | ₹1,96,935 |
| In loss after 1 year | 10% of starts |
| Worst fall from the top | 38% |

Past test, not a promise. It is not proven. Personal test, not advice for anyone.

## What is inside

| File | What it is |
|---|---|
| [tracker.html](tracker.html) | The tracker. Download it and open it in the browser |
| [check.py](check.py) | The script of the hourly check, exactly as it runs |
| [RULES.md](RULES.md) | The five plans, the judge, all test results |
| [everything_else.zip](everything_else.zip) | OG plan report, all 2,132 past trades, printed results, test scripts |

The check needs only Python 3 and no login: `python3 check.py`. Prices come from the public Upstox feed, contracts from the public Zerodha list.
