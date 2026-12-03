# GPT challenger forecasts — 2026-12-03

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 3 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 3.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| WAS @ MIA | 110-119 | 78.4% home | 229.0 | 111-122 | 78.8% home |
| CLE @ CHI | 117-116 | 47.3% home | 232.8 | 120-116 | 40.4% home |
| UTA @ POR | 108-116 | 77.7% home | 224.6 | 108-118 | 74.6% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 86
- Win Brier score: 0.2496
- Win log-loss: 0.6949
- Winner accuracy: 57.0%
- Margin MAE: 9.91 points
- Total MAE: 15.75 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 78

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6763 | 0.6967 |
| Winner accuracy | 59.0% | 57.7% |
| Margin MAE (lower better) | 9.93 | 10.13 |
| Total MAE (lower better) | 15.92 | 15.14 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
