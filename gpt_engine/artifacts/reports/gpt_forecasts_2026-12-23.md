# GPT challenger forecasts — 2026-12-23

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 15 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 15.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| DET @ ATL | 111-112 | 51.1% home | 223.2 | 111-109 | 45.9% home |
| CHA @ ORL | 108-111 | 62.2% home | 219.4 | 103-106 | 59.1% home |
| CLE @ WAS | 115-112 | 39.7% home | 226.4 | 117-111 | 35.7% home |
| POR @ BOS | 108-115 | 72.7% home | 222.6 | 103-111 | 73.0% home |
| SAS @ BKN | 116-108 | 24.2% home | 223.6 | 113-103 | 22.7% home |
| CHI @ MIA | 112-118 | 72.0% home | 230.5 | 115-122 | 67.0% home |
| UTA @ NYK | 108-116 | 76.1% home | 224.4 | 106-117 | 77.8% home |
| HOU @ PHI | 114-111 | 37.6% home | 225.5 | 113-108 | 36.4% home |
| TOR @ MEM | 111-113 | 57.8% home | 223.5 | 110-111 | 52.0% home |
| MIN @ MIL | 117-110 | 24.9% home | 227.6 | 118-107 | 24.0% home |
| OKC @ NOP | 116-111 | 30.8% home | 226.7 | 116-109 | 30.2% home |
| IND @ PHX | 112-115 | 63.2% home | 226.7 | 110-114 | 58.9% home |
| DEN @ LAL | 112-116 | 66.0% home | 228.3 | 113-116 | 56.6% home |
| DAL @ SAC | 115-110 | 31.6% home | 225.1 | 117-110 | 32.8% home |
| GSW @ LAC | 114-112 | 41.5% home | 225.8 | 111-110 | 49.6% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 202
- Win Brier score: 0.2372
- Win log-loss: 0.6675
- Winner accuracy: 61.4%
- Margin MAE: 10.45 points
- Total MAE: 14.44 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 147

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6490 | 0.6635 |
| Winner accuracy | 61.9% | 60.5% |
| Margin MAE (lower better) | 9.89 | 10.14 |
| Total MAE (lower better) | 14.82 | 14.69 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
