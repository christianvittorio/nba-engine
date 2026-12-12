# GPT challenger forecasts — 2026-12-12

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 8 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 8.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| MIL @ MEM | 110-116 | 73.2% home | 226.0 | — | — home |
| CHA @ WAS | 112-111 | 43.4% home | 223.0 | — | — home |
| ORL @ PHI | 110-113 | 60.2% home | 223.5 | — | — home |
| GSW @ CLE | 112-115 | 59.2% home | 226.8 | — | — home |
| NYK @ MIA | 113-114 | 52.6% home | 226.5 | — | — home |
| MIN @ PHX | 113-111 | 40.4% home | 224.2 | — | — home |
| DEN @ UTA | 115-111 | 36.1% home | 225.9 | — | — home |
| ATL @ POR | 111-113 | 57.5% home | 224.8 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 119
- Win Brier score: 0.2502
- Win log-loss: 0.6969
- Winner accuracy: 58.8%
- Margin MAE: 10.78 points
- Total MAE: 15.04 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 89

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6718 | 0.6865 |
| Winner accuracy | 59.6% | 58.4% |
| Margin MAE (lower better) | 10.10 | 10.27 |
| Total MAE (lower better) | 15.91 | 15.37 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
