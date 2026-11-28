# GPT challenger forecasts — 2026-11-29

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 10 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 10.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| MIA @ CLE | 115-117 | 54.5% home | 232.2 | — | — home |
| LAL @ MEM | 115-114 | 46.9% home | 228.8 | — | — home |
| BOS @ SAS | 109-112 | 63.1% home | 220.6 | — | — home |
| PHX @ UTA | 115-111 | 35.1% home | 226.1 | — | — home |
| ORL @ DET | 108-115 | 74.8% home | 223.3 | — | — home |
| ATL @ NYK | 110-113 | 62.3% home | 222.5 | — | — home |
| DEN @ TOR | 114-113 | 44.2% home | 227.0 | — | — home |
| NOP @ POR | 110-118 | 78.0% home | 228.6 | — | — home |
| LAC @ GSW | 111-115 | 63.7% home | 225.4 | — | — home |
| MIN @ SAC | 116-108 | 23.1% home | 224.8 | — | — home |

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
