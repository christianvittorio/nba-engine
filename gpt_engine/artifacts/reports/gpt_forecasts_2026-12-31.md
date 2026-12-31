# GPT challenger forecasts — 2026-12-31

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 8 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 9.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| SAS @ CHA | 112-107 | 32.7% home | 219.5 | 107-103 | 40.2% home |
| MIL @ ATL | 108-118 | 80.7% home | 225.6 | 106-118 | 78.2% home |
| LAC @ CLE | 111-116 | 69.6% home | 227.0 | 110-116 | 64.5% home |
| ORL @ IND | 111-111 | 52.2% home | 221.8 | 109-109 | 49.3% home |
| DEN @ MIN | 111-114 | 59.7% home | 225.6 | 112-115 | 57.0% home |
| BKN @ SAC | 113-111 | 40.9% home | 224.1 | 110-109 | 46.5% home |
| LAL @ NOP | 117-110 | 25.1% home | 226.5 | 116-110 | 33.5% home |
| MIA @ OKC | 112-116 | 64.3% home | 227.7 | 111-118 | 67.7% home |
| NYK @ PHX | 111-111 | 50.3% home | 222.0 | 108-106 | 46.8% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 261
- Win Brier score: 0.2290
- Win log-loss: 0.6498
- Winner accuracy: 64.4%
- Margin MAE: 10.84 points
- Total MAE: 14.27 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 206

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6318 | 0.6432 |
| Winner accuracy | 65.5% | 62.6% |
| Margin MAE (lower better) | 10.54 | 10.65 |
| Total MAE (lower better) | 14.49 | 14.21 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
