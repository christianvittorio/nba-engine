# GPT challenger forecasts — 2026-12-29

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 9 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 9.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| CHI @ ATL | 111-116 | 67.5% home | 227.1 | 113-118 | 63.2% home |
| ORL @ CHA | 109-110 | 53.4% home | 219.5 | 105-105 | 49.6% home |
| LAC @ IND | 110-115 | 69.8% home | 225.1 | 109-113 | 59.2% home |
| MIA @ DAL | 114-115 | 55.5% home | 228.7 | 116-117 | 54.0% home |
| SAS @ MEM | 113-109 | 34.5% home | 221.3 | 112-107 | 37.9% home |
| MIL @ OKC | 108-118 | 82.7% home | 225.9 | 104-118 | 83.8% home |
| BKN @ POR | 109-114 | 66.8% home | 222.8 | 104-111 | 66.7% home |
| PHI @ SAC | 115-110 | 32.4% home | 224.5 | 114-109 | 34.9% home |
| HOU @ LAL | 113-113 | 52.0% home | 226.4 | 112-111 | 46.2% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 246
- Win Brier score: 0.2341
- Win log-loss: 0.6609
- Winner accuracy: 62.6%
- Margin MAE: 10.85 points
- Total MAE: 14.31 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 191

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6446 | 0.6542 |
| Winner accuracy | 63.3% | 61.3% |
| Margin MAE (lower better) | 10.53 | 10.66 |
| Total MAE (lower better) | 14.57 | 14.26 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
