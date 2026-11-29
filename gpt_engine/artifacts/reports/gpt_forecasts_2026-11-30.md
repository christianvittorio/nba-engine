# GPT challenger forecasts — 2026-11-30

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 7 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 7.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| WAS @ CHA | 109-114 | 68.2% home | 223.4 | — | — home |
| DEN @ DET | 112-115 | 62.9% home | 226.8 | — | — home |
| OKC @ BKN | 117-111 | 28.9% home | 228.1 | — | — home |
| LAL @ HOU | 112-115 | 61.0% home | 227.8 | — | — home |
| BOS @ DAL | 112-109 | 37.4% home | 221.5 | — | — home |
| SAS @ MIL | 118-108 | 18.8% home | 226.3 | — | — home |
| NOP @ SAC | 115-114 | 47.7% home | 228.8 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 50
- Win Brier score: 0.2387
- Win log-loss: 0.6678
- Winner accuracy: 56.0%
- Margin MAE: 10.00 points
- Total MAE: 16.77 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 50

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6678 | 0.7026 |
| Winner accuracy | 56.0% | 54.0% |
| Margin MAE (lower better) | 10.00 | 10.38 |
| Total MAE (lower better) | 16.77 | 16.44 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
