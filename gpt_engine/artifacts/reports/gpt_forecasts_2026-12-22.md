# GPT challenger forecasts — 2026-12-22

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 3 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 3.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| TOR @ WAS | 114-111 | 38.1% home | 224.1 | — | — home |
| DET @ OKC | 111-112 | 52.8% home | 223.4 | — | — home |
| DAL @ GSW | 113-114 | 53.7% home | 226.1 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 189
- Win Brier score: 0.2385
- Win log-loss: 0.6708
- Winner accuracy: 61.9%
- Margin MAE: 10.34 points
- Total MAE: 14.29 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 134

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6518 | 0.6649 |
| Winner accuracy | 62.7% | 61.2% |
| Margin MAE (lower better) | 9.67 | 9.90 |
| Total MAE (lower better) | 14.64 | 14.61 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
