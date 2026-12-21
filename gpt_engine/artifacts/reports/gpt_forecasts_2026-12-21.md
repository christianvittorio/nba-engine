# GPT challenger forecasts — 2026-12-21

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 10 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 10.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| PHI @ CHA | 111-111 | 51.9% home | 222.1 | 106-108 | 56.1% home |
| NYK @ CLE | 113-112 | 44.7% home | 225.1 | 112-110 | 46.2% home |
| SAC @ ORL | 107-115 | 78.0% home | 222.1 | 104-114 | 76.9% home |
| POR @ BKN | 115-111 | 36.6% home | 225.7 | 112-107 | 37.9% home |
| CHI @ MIA | 112-118 | 71.2% home | 230.2 | 115-121 | 66.7% home |
| PHX @ MIN | 111-115 | 66.7% home | 226.3 | 107-114 | 66.4% home |
| MEM @ NOP | 115-112 | 38.1% home | 227.8 | 115-113 | 46.0% home |
| MIL @ SAS | 107-120 | 87.3% home | 226.8 | 104-119 | 86.2% home |
| IND @ LAL | 110-117 | 74.4% home | 227.5 | 111-118 | 68.2% home |
| DEN @ LAC | 115-112 | 39.5% home | 226.9 | 114-112 | 45.0% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 189
- Win Brier score: 0.2385
- Win log-loss: 0.6708
- Winner accuracy: 61.9%
- Margin MAE: 10.34 points
- Total MAE: 14.29 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 134

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6518 | 0.6649 |
| Winner accuracy | 62.7% | 61.2% |
| Margin MAE (lower better) | 9.67 | 9.90 |
| Total MAE (lower better) | 14.64 | 14.61 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
