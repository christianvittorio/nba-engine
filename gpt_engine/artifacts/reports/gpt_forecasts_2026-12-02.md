# GPT challenger forecasts — 2026-12-02

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 11 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 11.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| MEM @ DET | 110-115 | 67.9% home | 225.3 | — | — home |
| DEN @ PHI | 114-115 | 52.5% home | 229.2 | — | — home |
| CHA @ BOS | 106-113 | 74.6% home | 219.2 | — | — home |
| ORL @ DAL | 111-112 | 54.3% home | 223.7 | — | — home |
| NYK @ MIL | 116-109 | 26.1% home | 224.3 | — | — home |
| LAL @ NOP | 117-112 | 29.2% home | 229.1 | — | — home |
| BKN @ OKC | 110-119 | 79.4% home | 228.1 | — | — home |
| IND @ ATL | 109-118 | 79.0% home | 226.7 | — | — home |
| TOR @ SAS | 108-116 | 77.2% home | 224.3 | — | — home |
| SAC @ PHX | 109-117 | 77.5% home | 226.6 | — | — home |
| MIN @ LAC | 115-110 | 31.4% home | 224.7 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 60
- Win Brier score: 0.2417
- Win log-loss: 0.6741
- Winner accuracy: 55.0%
- Margin MAE: 10.25 points
- Total MAE: 16.19 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 60

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6741 | 0.7028 |
| Winner accuracy | 55.0% | 53.3% |
| Margin MAE (lower better) | 10.25 | 10.55 |
| Total MAE (lower better) | 16.19 | 15.63 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
