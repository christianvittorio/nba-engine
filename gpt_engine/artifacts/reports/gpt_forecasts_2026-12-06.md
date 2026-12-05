# GPT challenger forecasts — 2026-12-06

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 7 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 7.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| PHX @ HOU | 110-116 | 72.2% home | 225.7 | — | — home |
| MIL @ UTA | 112-114 | 55.8% home | 226.3 | — | — home |
| ORL @ CLE | 112-114 | 57.0% home | 225.5 | — | — home |
| WAS @ NYK | 107-116 | 79.3% home | 223.4 | — | — home |
| LAC @ MIN | 108-116 | 77.5% home | 224.4 | — | — home |
| LAL @ OKC | 113-113 | 49.5% home | 226.2 | — | — home |
| SAC @ DEN | 108-118 | 80.6% home | 226.1 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 91
- Win Brier score: 0.2423
- Win log-loss: 0.6791
- Winner accuracy: 59.3%
- Margin MAE: 9.64 points
- Total MAE: 15.77 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 83

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6600 | 0.6782 |
| Winner accuracy | 61.5% | 60.2% |
| Margin MAE (lower better) | 9.63 | 9.79 |
| Total MAE (lower better) | 15.93 | 15.16 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
