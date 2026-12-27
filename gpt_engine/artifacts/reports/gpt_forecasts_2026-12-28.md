# GPT challenger forecasts — 2026-12-28

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 4 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 4.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| NOP @ TOR | 110-115 | 69.2% home | 224.6 | — | — home |
| CLE @ BOS | 108-116 | 76.8% home | 224.6 | — | — home |
| GSW @ PHX | 112-114 | 58.1% home | 225.8 | — | — home |
| MIN @ DEN | 113-114 | 53.4% home | 226.6 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 230
- Win Brier score: 0.2380
- Win log-loss: 0.6693
- Winner accuracy: 61.7%
- Margin MAE: 10.92 points
- Total MAE: 14.39 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 175

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6542 | 0.6644 |
| Winner accuracy | 62.3% | 60.0% |
| Margin MAE (lower better) | 10.60 | 10.82 |
| Total MAE (lower better) | 14.70 | 14.37 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
