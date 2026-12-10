# GPT challenger forecasts — 2026-12-11

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 1 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 1.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| SAS @ BOS | 110-111 | 50.6% home | 221.1 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 106
- Win Brier score: 0.2441
- Win log-loss: 0.6827
- Winner accuracy: 59.4%
- Margin MAE: 10.14 points
- Total MAE: 15.34 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 89

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6718 | 0.6865 |
| Winner accuracy | 59.6% | 58.4% |
| Margin MAE (lower better) | 10.10 | 10.27 |
| Total MAE (lower better) | 15.91 | 15.37 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
