# Nifty and Bank Nifty options, paper trades

**Paper only. No real money, no orders.** Start: Mon 28 Dec 2026, with ₹2,00,000.

One judge decides alone: **CE, PE or no trade.** You only get a phone alert when it buys, sells or an SL is hit.

## The rules

| When | What the judge does |
|---|---|
| Nifty or Bank Nifty is up more than 1% at a check from 10:15 AM to 2:15 PM, above its 50-day average with RSI(2) at 80 or more (Ride), or below the average in calm times (Pump CE) | Buys a CE (one at a time) |
| Narrow Bollinger Bands break upwards at a check from 10:15 AM to 2:15 PM (Bollinger CE) | Buys a CE (one at a time) |
| Bank Nifty breaks its 20-day high at 3:15 PM (OG plan) | Buys a CE |
| Down more than 1% at 3:15 PM after a calm time (VIX closed below 14), nothing else open | Buys a PE |
| Anything else | No trade |

- **Lots follow the account.** One SL costs about 5% of it, on the best setups 8%. More lots when it grows, fewer when it falls. That is the brake for a crash. Nothing is locked.
- Strike about 1.5% away, monthly expiry at least 15 days away, SL at half the premium.
- A winner has no fixed target. It is sold on the first weak day, or after 5 to 10 trading days.
- **For bad times** there are three brakes, each made for years that lost money in the test. RSI filter: no Ride after a weak rise (2011, 2024). Bollinger CE: catches the breakout after a calm time (2024). VIX jump: a Pump CE is sold on the next trading day (2015-16).
- Paper prices are 1% worse than the market, 2% at an SL, like real orders.
- All rules and all test results: [RULES.md](RULES.md)

## Every market day

Full checks at 9:15, 10:15, 11:15, 12:15, 1:15, 2:15 and 3:15 India time. In between, at :45, only the SL is checked, the last time at 3:45 PM. All of it runs by itself.

## What to compare the paper trades with

| Past test with ₹2,00,000 | |
|---|---|
| Win rate | 45% |
| Average win : average loss | 3.0 : 1 |
| Trades | 0.73 a week |
| Average a year, since 2010 | ₹6,47,708 |
| Middle result a year | ₹3,94,860 |
| In loss after 1 year | 5% of starts |
| In loss after 3 years | None of 168 starts |
| Single years in profit | 17 of 17. The smallest: 2024 +5%, 2011 +11% |
| Worst fall from the top | 39% |
| 1 Jan 2025 to 24 Dec 2026, closed trades | ₹2,00,000 became ₹9,31,410 |

Past test, not a promise. It is not proven. Three trades made most of the profit since 2025. Personal test, not advice for anyone.

## What is inside

| File | What it is |
|---|---|
| [tracker.html](tracker.html) | The tracker. [Open it here](https://ash76126.github.io/OptionsTrading/tracker.html) |
| [check.py](check.py) | The script of the checks. They load it from here, so please do not change it |
| [RULES.md](RULES.md) | All rules and results |
| [everything_else.zip](everything_else.zip) | Every test, all past trades, answers to the reviews, older notes |

The script needs only Python 3 and no login: `python3 check.py`, only the SL: `python3 check.py sl`. Prices come from the public Upstox feed, contracts from the public Zerodha list.
