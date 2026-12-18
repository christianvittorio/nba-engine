# GPT challenger forecasts — 2026-12-19

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 4 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 4.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| POR @ CHA | 111-110 | 48.1% home | 221.0 | — | — home |
| ORL @ ATL | 111-113 | 60.4% home | 224.0 | — | — home |
| CHI @ DAL | 112-116 | 63.8% home | 227.6 | — | — home |
| LAL @ DEN | 115-114 | 47.0% home | 229.0 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 163
- Win Brier score: 0.2415
- Win log-loss: 0.6771
- Winner accuracy: 60.7%
- Margin MAE: 10.72 points
- Total MAE: 14.41 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 108

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6566 | 0.6698 |
| Winner accuracy | 61.1% | 60.2% |
| Margin MAE (lower better) | 10.08 | 10.34 |
| Total MAE (lower better) | 14.91 | 14.73 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
