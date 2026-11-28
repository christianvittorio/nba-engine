# GPT challenger forecasts — 2026-11-28

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 5 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 5.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| ORL @ WAS | 114-112 | 42.7% home | 225.4 | 113-109 | 39.6% home |
| BKN @ CHA | 110-115 | 70.3% home | 224.9 | 102-110 | 70.9% home |
| IND @ CHI | 114-117 | 61.4% home | 231.3 | 116-118 | 55.2% home |
| OKC @ MIL | 117-110 | 26.4% home | 227.5 | 116-105 | 24.0% home |
| PHI @ HOU | 112-116 | 65.0% home | 228.5 | 108-114 | 66.7% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 45
- Win Brier score: 0.2321
- Win log-loss: 0.6526
- Winner accuracy: 55.6%
- Margin MAE: 9.31 points
- Total MAE: 17.50 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 45

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6526 | 0.6881 |
| Winner accuracy | 55.6% | 53.3% |
| Margin MAE (lower better) | 9.31 | 9.71 |
| Total MAE (lower better) | 17.50 | 16.75 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
