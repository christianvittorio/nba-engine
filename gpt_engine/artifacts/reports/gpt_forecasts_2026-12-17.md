# GPT challenger forecasts — 2026-12-17

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 3 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 3.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| POR @ IND | 114-112 | 45.0% home | 226.0 | 113-113 | 50.3% home |
| DAL @ PHI | 112-113 | 57.1% home | 225.1 | 112-113 | 52.8% home |
| ATL @ DEN | 113-114 | 53.9% home | 228.0 | 114-117 | 57.5% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 160
- Win Brier score: 0.2418
- Win log-loss: 0.6777
- Winner accuracy: 60.6%
- Margin MAE: 10.82 points
- Total MAE: 14.47 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 105

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6570 | 0.6680 |
| Winner accuracy | 61.0% | 61.0% |
| Margin MAE (lower better) | 10.22 | 10.44 |
| Total MAE (lower better) | 15.02 | 14.87 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
