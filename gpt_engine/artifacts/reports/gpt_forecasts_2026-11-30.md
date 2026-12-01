# GPT challenger forecasts — 2026-11-30

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 1 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 7.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| WAS @ CHA | 109-114 | 68.2% home | 223.4 | 105-113 | 70.8% home |
| DEN @ DET | 112-115 | 62.9% home | 226.8 | 109-113 | 62.6% home |
| OKC @ BKN | 117-111 | 28.9% home | 228.1 | 115-103 | 20.6% home |
| LAL @ HOU | 112-115 | 61.0% home | 227.8 | 108-113 | 61.6% home |
| BOS @ DAL | 112-109 | 37.4% home | 221.5 | 110-105 | 36.2% home |
| SAS @ MIL | 118-108 | 18.8% home | 226.3 | 117-105 | 20.3% home |
| NOP @ SAC | 115-114 | 47.7% home | 228.8 | 115-113 | 44.5% home |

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
