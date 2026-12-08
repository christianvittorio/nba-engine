# GPT challenger forecasts — 2026-12-08

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 2 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 2.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| BOS @ ATL | 111-111 | 47.3% home | 222.0 | — | — home |
| SAS @ MEM | 114-110 | 35.3% home | 224.7 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 100
- Win Brier score: 0.2435
- Win log-loss: 0.6814
- Winner accuracy: 59.0%
- Margin MAE: 9.82 points
- Total MAE: 15.29 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 85

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6665 | 0.6834 |
| Winner accuracy | 60.0% | 58.8% |
| Margin MAE (lower better) | 9.80 | 9.98 |
| Total MAE (lower better) | 15.97 | 15.35 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
