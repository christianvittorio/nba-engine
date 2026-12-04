# GPT challenger forecasts — 2026-12-04

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 2 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 2.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| PHI @ ATL | 112-114 | 57.7% home | 226.7 | 111-114 | 57.2% home |
| SAS @ DAL | 115-109 | 29.3% home | 224.6 | 116-108 | 29.1% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 89
- Win Brier score: 0.2448
- Win log-loss: 0.6842
- Winner accuracy: 58.4%
- Margin MAE: 9.76 points
- Total MAE: 15.58 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 81

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6652 | 0.6838 |
| Winner accuracy | 60.5% | 59.3% |
| Margin MAE (lower better) | 9.77 | 9.95 |
| Total MAE (lower better) | 15.73 | 14.95 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
