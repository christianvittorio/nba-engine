# GPT challenger forecasts — 2026-12-28

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 4 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 4.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| NOP @ TOR | 110-115 | 69.2% home | 224.6 | 108-114 | 63.6% home |
| CLE @ BOS | 108-116 | 76.8% home | 224.6 | 106-115 | 73.3% home |
| GSW @ PHX | 112-114 | 58.1% home | 225.8 | 109-111 | 55.0% home |
| MIN @ DEN | 113-114 | 53.4% home | 226.6 | 113-114 | 52.7% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 242
- Win Brier score: 0.2354
- Win log-loss: 0.6638
- Winner accuracy: 62.4%
- Margin MAE: 10.91 points
- Total MAE: 14.25 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 187

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6480 | 0.6569 |
| Winner accuracy | 63.1% | 61.0% |
| Margin MAE (lower better) | 10.60 | 10.74 |
| Total MAE (lower better) | 14.50 | 14.19 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
