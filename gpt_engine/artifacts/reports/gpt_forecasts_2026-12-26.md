# GPT challenger forecasts — 2026-12-26

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 7 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 8.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| POR @ WAS | 114-110 | 35.9% home | 223.4 | 114-108 | 35.3% home |
| CHA @ ATL | 109-113 | 65.4% home | 221.9 | 106-110 | 60.1% home |
| IND @ UTA | 115-113 | 43.0% home | 227.3 | 118-114 | 40.6% home |
| NOP @ BKN | 111-114 | 62.7% home | 225.1 | 110-110 | 49.4% home |
| TOR @ ORL | 110-113 | 61.9% home | 222.7 | 106-110 | 58.3% home |
| DET @ CHI | 114-112 | 40.2% home | 226.4 | 115-111 | 41.5% home |
| PHX @ DAL | 111-114 | 58.6% home | 225.3 | 110-112 | 54.9% home |
| MEM @ LAC | 114-110 | 37.8% home | 223.8 | 111-110 | 45.8% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 222
- Win Brier score: 0.2385
- Win log-loss: 0.6703
- Winner accuracy: 61.3%
- Margin MAE: 11.04 points
- Total MAE: 14.57 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 167

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6549 | 0.6635 |
| Winner accuracy | 61.7% | 59.9% |
| Margin MAE (lower better) | 10.73 | 10.94 |
| Total MAE (lower better) | 14.95 | 14.65 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
