# GPT challenger forecasts — 2026-12-27

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 12 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 12.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| OKC @ HOU | 111-115 | 66.8% home | 225.6 | — | — home |
| WAS @ CLE | 110-116 | 70.7% home | 226.2 | — | — home |
| CHA @ MIA | 111-114 | 60.9% home | 225.1 | — | — home |
| BKN @ NYK | 108-114 | 70.1% home | 221.7 | — | — home |
| MIL @ ORL | 108-116 | 77.8% home | 224.6 | — | — home |
| UTA @ SAC | 114-113 | 45.2% home | 226.8 | — | — home |
| POR @ DET | 110-113 | 64.0% home | 222.7 | — | — home |
| ATL @ SAS | 108-114 | 70.0% home | 222.5 | — | — home |
| IND @ DEN | 112-116 | 64.9% home | 227.3 | — | — home |
| MIN @ GSW | 114-112 | 41.7% home | 225.7 | — | — home |
| PHI @ LAC | 113-111 | 42.4% home | 224.1 | — | — home |
| MEM @ LAL | 111-115 | 64.4% home | 225.6 | — | — home |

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
