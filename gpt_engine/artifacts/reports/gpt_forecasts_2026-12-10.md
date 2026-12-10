# GPT challenger forecasts — 2026-12-10

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 13 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 13.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| NYK @ CHA | 111-109 | 42.6% home | 220.1 | — | — home |
| CHI @ ORL | 110-116 | 70.0% home | 226.1 | — | — home |
| IND @ WAS | 114-113 | 45.6% home | 227.0 | — | — home |
| DET @ PHI | 112-111 | 46.5% home | 223.5 | — | — home |
| NOP @ BKN | 114-115 | 55.4% home | 229.3 | — | — home |
| CLE @ MIA | 114-117 | 60.0% home | 231.3 | — | — home |
| TOR @ MIL | 115-112 | 38.3% home | 227.0 | — | — home |
| POR @ DAL | 113-111 | 41.6% home | 224.3 | — | — home |
| OKC @ PHX | 113-113 | 49.8% home | 225.3 | — | — home |
| DEN @ GSW | 113-112 | 46.1% home | 225.3 | — | — home |
| UTA @ LAL | 109-117 | 78.7% home | 226.0 | — | — home |
| MIN @ SAC | 116-107 | 20.6% home | 223.5 | — | — home |
| HOU @ LAC | 116-110 | 28.7% home | 225.4 | — | — home |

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
