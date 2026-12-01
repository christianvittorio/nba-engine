# GPT challenger forecasts — 2026-12-01

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 8 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 8.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| IND @ CLE | 111-118 | 73.5% home | 229.0 | — | — home |
| MEM @ PHI | 113-115 | 58.3% home | 228.3 | — | — home |
| ATL @ MIA | 115-115 | 50.8% home | 230.3 | — | — home |
| NYK @ CHI | 115-111 | 34.6% home | 226.9 | — | — home |
| TOR @ HOU | 110-116 | 71.9% home | 225.7 | — | — home |
| LAC @ PHX | 111-116 | 68.2% home | 226.8 | — | — home |
| UTA @ GSW | 109-114 | 69.0% home | 223.6 | — | — home |
| MIN @ POR | 112-113 | 53.3% home | 224.5 | — | — home |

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
