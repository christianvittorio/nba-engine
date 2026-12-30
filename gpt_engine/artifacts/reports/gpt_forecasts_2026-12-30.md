# GPT challenger forecasts — 2026-12-30

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 6 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 6.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| NOP @ DET | 107-117 | 81.0% home | 223.4 | 105-115 | 75.9% home |
| WAS @ TOR | 109-114 | 68.3% home | 222.8 | 106-114 | 69.7% home |
| BOS @ CHI | 116-110 | 28.9% home | 225.6 | 115-107 | 27.9% home |
| PHI @ PHX | 111-113 | 56.1% home | 224.1 | 109-110 | 52.4% home |
| NYK @ UTA | 114-111 | 37.6% home | 224.5 | 115-108 | 31.8% home |
| HOU @ GSW | 115-111 | 36.0% home | 225.8 | 114-108 | 36.7% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 255
- Win Brier score: 0.2306
- Win log-loss: 0.6533
- Winner accuracy: 63.9%
- Margin MAE: 10.96 points
- Total MAE: 14.35 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 200

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6358 | 0.6475 |
| Winner accuracy | 65.0% | 62.0% |
| Margin MAE (lower better) | 10.68 | 10.80 |
| Total MAE (lower better) | 14.61 | 14.35 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
