# GPT challenger forecasts — 2026-12-19

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 4 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 4.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| POR @ CHA | 111-110 | 48.1% home | 221.0 | 107-108 | 52.5% home |
| ORL @ ATL | 111-113 | 60.4% home | 224.0 | 109-112 | 56.1% home |
| CHI @ DAL | 112-116 | 63.8% home | 227.6 | 114-118 | 57.4% home |
| LAL @ DEN | 115-114 | 47.0% home | 229.0 | 116-115 | 48.7% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 175
- Win Brier score: 0.2425
- Win log-loss: 0.6797
- Winner accuracy: 60.6%
- Margin MAE: 10.61 points
- Total MAE: 14.29 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 120

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6625 | 0.6755 |
| Winner accuracy | 60.8% | 60.0% |
| Margin MAE (lower better) | 9.99 | 10.24 |
| Total MAE (lower better) | 14.69 | 14.66 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
