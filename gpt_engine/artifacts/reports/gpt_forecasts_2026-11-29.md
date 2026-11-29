# GPT challenger forecasts — 2026-11-29

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 10 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 10.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| MIA @ CLE | 115-117 | 54.5% home | 232.2 | 117-120 | 57.4% home |
| LAL @ MEM | 115-114 | 46.9% home | 228.8 | 115-113 | 45.0% home |
| BOS @ SAS | 109-112 | 63.1% home | 220.6 | 105-107 | 54.5% home |
| PHX @ UTA | 115-111 | 35.1% home | 226.1 | 114-110 | 38.6% home |
| ORL @ DET | 108-115 | 74.8% home | 223.3 | 103-111 | 72.1% home |
| ATL @ NYK | 110-113 | 62.3% home | 222.5 | 106-111 | 61.1% home |
| DEN @ TOR | 114-113 | 44.2% home | 227.0 | 112-112 | 49.3% home |
| NOP @ POR | 110-118 | 78.0% home | 228.6 | 109-118 | 73.0% home |
| LAC @ GSW | 111-115 | 63.7% home | 225.4 | 108-110 | 55.7% home |
| MIN @ SAC | 116-108 | 23.1% home | 224.8 | 118-105 | 18.1% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 50
- Win Brier score: 0.2387
- Win log-loss: 0.6678
- Winner accuracy: 56.0%
- Margin MAE: 10.00 points
- Total MAE: 16.77 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 50

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6678 | 0.7026 |
| Winner accuracy | 56.0% | 54.0% |
| Margin MAE (lower better) | 10.00 | 10.38 |
| Total MAE (lower better) | 16.77 | 16.44 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
