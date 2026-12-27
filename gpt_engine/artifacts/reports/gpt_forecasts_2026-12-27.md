# GPT challenger forecasts — 2026-12-27

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 12 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 12.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| OKC @ HOU | 111-115 | 66.8% home | 225.6 | 108-112 | 59.1% home |
| WAS @ CLE | 110-116 | 70.7% home | 226.2 | 110-119 | 73.7% home |
| CHA @ MIA | 111-114 | 60.9% home | 225.1 | 111-112 | 52.5% home |
| BKN @ NYK | 108-114 | 70.1% home | 221.7 | 100-110 | 74.6% home |
| MIL @ ORL | 108-116 | 77.8% home | 224.6 | 104-114 | 76.2% home |
| UTA @ SAC | 114-113 | 45.2% home | 226.8 | 116-115 | 47.1% home |
| POR @ DET | 110-113 | 64.0% home | 222.7 | 105-111 | 63.6% home |
| ATL @ SAS | 108-114 | 70.0% home | 222.5 | 107-113 | 65.5% home |
| IND @ DEN | 112-116 | 64.9% home | 227.3 | 112-118 | 63.9% home |
| MIN @ GSW | 114-112 | 41.7% home | 225.7 | 113-110 | 41.1% home |
| PHI @ LAC | 113-111 | 42.4% home | 224.1 | 110-109 | 48.5% home |
| MEM @ LAL | 111-115 | 64.4% home | 225.6 | 111-114 | 58.2% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 230
- Win Brier score: 0.2380
- Win log-loss: 0.6693
- Winner accuracy: 61.7%
- Margin MAE: 10.92 points
- Total MAE: 14.39 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 175

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6542 | 0.6644 |
| Winner accuracy | 62.3% | 60.0% |
| Margin MAE (lower better) | 10.60 | 10.82 |
| Total MAE (lower better) | 14.70 | 14.37 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
