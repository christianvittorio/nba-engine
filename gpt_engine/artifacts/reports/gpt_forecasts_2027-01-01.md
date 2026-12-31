# GPT challenger forecasts — 2027-01-01

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 6 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 6.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| SAS @ WAS | 116-106 | 18.6% home | 222.0 | — | — home |
| ORL @ DET | 107-112 | 66.1% home | 219.2 | — | — home |
| LAC @ TOR | 109-114 | 69.0% home | 223.3 | — | — home |
| PHI @ MIL | 115-110 | 32.4% home | 225.6 | — | — home |
| DAL @ HOU | 111-115 | 65.9% home | 225.5 | — | — home |
| BOS @ UTA | 117-109 | 22.6% home | 225.2 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 261
- Win Brier score: 0.2290
- Win log-loss: 0.6498
- Winner accuracy: 64.4%
- Margin MAE: 10.84 points
- Total MAE: 14.27 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 206

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6318 | 0.6432 |
| Winner accuracy | 65.5% | 62.6% |
| Margin MAE (lower better) | 10.54 | 10.65 |
| Total MAE (lower better) | 14.49 | 14.21 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
