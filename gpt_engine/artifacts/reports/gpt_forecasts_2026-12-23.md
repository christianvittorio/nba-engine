# GPT challenger forecasts — 2026-12-23

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 15 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 15.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| DET @ ATL | 111-112 | 51.1% home | 223.2 | — | — home |
| CHA @ ORL | 108-111 | 62.2% home | 219.4 | — | — home |
| CLE @ WAS | 115-112 | 39.7% home | 226.4 | — | — home |
| POR @ BOS | 108-115 | 72.7% home | 222.6 | — | — home |
| SAS @ BKN | 116-108 | 24.2% home | 223.6 | — | — home |
| CHI @ MIA | 112-118 | 72.0% home | 230.5 | — | — home |
| UTA @ NYK | 108-116 | 76.1% home | 224.4 | — | — home |
| HOU @ PHI | 114-111 | 37.6% home | 225.5 | — | — home |
| TOR @ MEM | 111-113 | 57.8% home | 223.5 | — | — home |
| MIN @ MIL | 117-110 | 24.9% home | 227.6 | — | — home |
| OKC @ NOP | 116-111 | 30.8% home | 226.7 | — | — home |
| IND @ PHX | 112-115 | 63.2% home | 226.7 | — | — home |
| DEN @ LAL | 112-116 | 66.0% home | 228.3 | — | — home |
| DAL @ SAC | 115-110 | 31.6% home | 225.1 | — | — home |
| GSW @ LAC | 114-112 | 41.5% home | 225.8 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 199
- Win Brier score: 0.2360
- Win log-loss: 0.6651
- Winner accuracy: 62.3%
- Margin MAE: 10.45 points
- Total MAE: 14.39 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 144

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6452 | 0.6592 |
| Winner accuracy | 63.2% | 61.8% |
| Margin MAE (lower better) | 9.88 | 10.10 |
| Total MAE (lower better) | 14.76 | 14.59 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
