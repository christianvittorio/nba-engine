# GPT challenger forecasts — 2026-12-22

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 3 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 3.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| TOR @ WAS | 114-111 | 38.1% home | 224.1 | 113-108 | 36.5% home |
| DET @ OKC | 111-112 | 52.8% home | 223.4 | 107-110 | 56.8% home |
| DAL @ GSW | 113-114 | 53.7% home | 226.1 | 112-113 | 53.4% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 199
- Win Brier score: 0.2360
- Win log-loss: 0.6651
- Winner accuracy: 62.3%
- Margin MAE: 10.45 points
- Total MAE: 14.39 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 144

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6452 | 0.6592 |
| Winner accuracy | 63.2% | 61.8% |
| Margin MAE (lower better) | 9.88 | 10.10 |
| Total MAE (lower better) | 14.76 | 14.59 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
