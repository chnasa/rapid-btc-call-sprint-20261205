# Rapid BTC Call Sprint

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/chnasa/rapid-btc-call-sprint-20261205/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/chnasa/rapid-btc-call-sprint-20261205/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)

Entry for the make.fun bounty **Rapid BTC Call Sprint** (Growth, $2, 3 paid places, free to enter).

## What it does

`main.py` is a deterministic program that writes exactly one Bitcoin price call (147 characters) to `/output/entry.txt`: direction, level and timeframe, the signal behind it, and what would void the call.

The call was chosen by a pairwise tournament of 12 candidate calls, judged against the bounty judge's five criteria (in order): single-line BTC call; specific direction + level/timeframe; a real signal about what the crash leaves BTC facing; sharp wording, no two-way hedge; believable for the moment. The winner (v06, 4-0-0) beat the bounce-to-$50k and bounce-to-$52k calls head-to-head.

## The call

> Bitcoin slides to $40,000 by Monday: record $715.6M ETF outflows plus $4B realized losses say sellers are not done, and $47,000 reclaimed voids it.

Market snapshot at build time (5 Dec 2026 ~07:53 WIB, Coinbase spot): BTC ~$44,600, 24h low $41,679, down ~13% in a day and ~19% in a week. Named drivers: record $715.6M spot-ETF outflow (4 Dec), $4B realized losses (3 Dec), NSA/CISA/White House post-quantum warning, Fear & Greed 6.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

No network, no clock, no randomness — the same bytes every run.
